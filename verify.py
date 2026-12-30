#!/usr/bin/env python3
"""Check the source inventory, build in an empty directory and replay the three audits."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
LEAN_REV = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
AUDITS = ("tests.AuditBound", "Tests.AuditSolovay", "Tests.AuditReversal")
TREES = (Path("lean"), Path("checks/core"), Path("checks/supplement"))


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    paths = {}
    deps = {}
    for tree in TREES:
        for path in sorted(tree.rglob("*.lean")):
            mod = ".".join(path.relative_to(tree).with_suffix("").parts)
            check(mod not in paths and not path.is_symlink(), f"Unexpected source {path}")
            paths[mod] = (tree, path)
            deps[mod] = set()
            for name in re.findall(r"^import\s+([\w.]+)", path.read_text(encoding="utf8"), re.M):
                if name.split(".")[0] not in ("Mathlib", "Lean"):
                    deps[mod].add(name)
    todo = list(AUDITS)
    used = set()
    while todo:
        name = todo.pop()
        if name not in used:
            check(name in paths, f"Missing {name}")
            used.add(name)
            todo.extend(deps[name])
    check(used == set(paths), f"Unreferenced modules: {set(paths)-used}")
    return paths, deps


def inventory():
    for row in Path("SOURCES.sha256").read_text().splitlines():
        expected, name = row.split("  ", 1)
        path = Path(name)
        check(path.resolve() == ROOT / path and sha(path) == expected, f"Changed: {path}")
    paths, graph = sources()
    check(len(paths) == 527, "Wrong source count")
    print(f"{len(paths)} modules reachable from {len(AUDITS)} audits.", flush=True)
    return paths, graph


def query(*args):
    return subprocess.check_output(args, text=True).strip()


def upstream(parent):
    version = query("lean", "--version")
    check(LEAN_REV in version, f"Expected Lean 4.36.0 at {LEAN_REV}, found {version}")
    print(version, flush=True)
    imports = []
    for entry in json.loads(Path("lake-manifest.json").read_text())["packages"]:
        repo = (parent / entry["name"]).resolve()
        dest = repo / ".lake/build/lib/lean"
        check(repo.is_dir(), f"Missing {repo}. Run lake exe cache get first.")
        check(query("git", "-C", repo, "rev-parse", "HEAD") == entry["rev"], f"Wrong pin: {repo}")
        check(not query("git", "-C", repo, "status", "--porcelain", "--untracked-files=no"),
              f"Modified dependency: {repo}")
        imports.append(str(dest))
    return imports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="store_true", help="check files without invoking Lean")
    parser.add_argument("--packages", type=Path, default=Path(".lake/packages"),
                        help="directory containing pinned upstream checkouts and their builds")
    parser.add_argument("-j", type=int, default=2, help="number of concurrent Lean processes")
    args = parser.parse_args()
    os.chdir(ROOT)
    paths, graph = inventory()
    if args.inventory:
        return
    check(args.j > 0, "Use a positive job count")
    base = Path(".verification")
    base.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(dir=base, prefix="run-")).resolve()
    print(f"Build and logs in {work}", flush=True)
    os.environ.update(TMPDIR=str(work), GIT_OPTIONAL_LOCKS="0")
    packages = upstream(args.packages)
    # Keep the two differently capitalized audit namespaces on distinct search paths.
    outputs = {tree: work / tree for tree in TREES}
    for out in outputs.values():
        out.mkdir(parents=True)
    os.environ["LEAN_NUM_THREADS"] = "2"

    def run(name, args):
        tree, _ = paths[name.removesuffix("-replay")]
        local = [str(outputs[TREES[0]])]
        if tree != TREES[0]:
            local.append(str(outputs[tree]))
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(local + packages))
        log = work / (name + ".txt")
        with log.open("wb") as f:
            result = subprocess.run(args, env=env, stdout=f, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"{log} failed:\n" + log.read_text(errors="replace")[-2000:])

    def build(name):
        tree, source = paths[name]
        obj = outputs[tree] / source.relative_to(tree).with_suffix(".olean")
        obj.parent.mkdir(parents=True, exist_ok=True)
        run(name, ["lean", "-j2", "-DautoImplicit=false", "-DwarningAsError=true",
                   "--root=" + str(tree), "-o", str(obj), str(source)])
        return name

    order = TopologicalSorter(graph)
    order.prepare()
    pending = set()
    done = 0
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        while order.is_active():
            for name in sorted(order.get_ready()):
                pending.add(pool.submit(build, name))
            completed, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in completed:
                name = future.result()
                done += 1
                order.done(name)
                if done % 25 == 0 or name in AUDITS or done == len(paths):
                    print(f"{done}/{len(paths)} {name}", flush=True)

    def objects():
        return {p: sha(p) for dst in outputs.values() for p in dst.rglob("*.olean")}

    before = objects()
    check(len(before) == len(paths), "Unexpected object count")
    for name in AUDITS:
        print(f"Replaying {name}", flush=True)
        run(name + "-replay", ["leanchecker", "--fresh", "--verbose", name])
    check(before == objects(), "Objects changed during replay")
    inventory()
    print("All three Lean audits and fresh kernel replays passed.")


if __name__ == "__main__":
    main()
