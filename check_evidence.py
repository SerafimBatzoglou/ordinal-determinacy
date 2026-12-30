#!/usr/bin/env python3
"""Cross-check the saved transcripts against the source tree. No proof checker runs here."""
from __future__ import annotations

import ast
import hashlib
import os
from pathlib import Path
import re

from verify import AUDITS, LEAN_REV, ROOT, check, inventory, sha

E = Path("evidence")
RUNS = (
    ("bound", 501, 41, "UniversalDet.BoundScope"),
    ("solovay", 22, 10, "Foundations.AfterSolovay"),
    ("reversal", 5, 10, "Foundations.Reversal"),
)


def main():
    os.chdir(ROOT)
    paths, _ = inventory()
    core = {key: sha(E / f"bound-{key}.sha256") for key in ("sources", "objects")}
    covered = set()
    for (name, count, n, module), root in zip(RUNS, AUDITS):
        lean = E / f"{name}-lean.txt"
        log = lean.read_text(encoding="utf8")
        sec = (E / f"{name}-secondary.txt").read_text(encoding="utf8")
        rows = re.findall(r"^Building ([\w.]+) ([0-9a-f]{64})$", log, re.M)
        check(len(rows) == len(dict(rows)) == count and root in dict(rows), name)
        for mod, digest in rows:
            check(mod in paths and sha(paths[mod][1]) == digest, f"Mismatch in {mod}")
            covered.add(mod)
        ledger = "".join(f"{h}  {mod.replace('.', '/')}.lean\n" for mod, h in sorted(rows))
        digest = hashlib.sha256(ledger.encode()).hexdigest()
        if name == "bound":
            check(core["sources"] == digest, "Core source ledger")
        else:
            for key, fingerprint in core.items():
                frozen = f"Frozen {key} {fingerprint} 500"
                check(frozen in log and frozen in sec, frozen)
        obj = re.search(r"^objects ([0-9a-f]{64}) \d+$", log, re.M)
        check(obj and (name != "bound" or obj[1] == core["objects"]), "Object ledger")
        start, _, end = log.partition(f"replaying {root} with --fresh")
        for row in (f"sources {digest} {count}", f"objects {obj[1]} {count}"):
            check(all(row in text.splitlines() for text in (start, end, sec)), row)
        check(LEAN_REV in log and f"Passed: {root}" in end and "error:" not in log, root)
        check("Axioms [Quot.sound, Classical.choice, propext]" in log, root)
        prefix = f"Lean {LEAN_REV} log {sha(lean)} module {module} targets "
        matches = [line[len(prefix):] for line in sec.splitlines() if line.startswith(prefix)]
        check(len(matches) == 1, "Transcript link")
        targets = ast.literal_eval(matches[0])
        check(len(targets) == len(set(targets)) == n, name)
        check(f"Secondary check passed for {targets}" in sec, "Export list")
        check("['Classical.choice', 'Quot.sound', 'propext'] axioms" in sec, name)
        check(f"Control changes only the proof reference of {targets[0]} to its type" in sec, name)
        for code, verdict in enumerate(("accepts", "rejects")):
            check(sec.count(f"native result {code} Lean default kernel {verdict} the solution") == 1,
                  f"{name} native {code}")
        trials = re.findall(r"^TRIAL /proofs/(\w+)\.ndjson (\d+) (\d+) ", sec, re.M)
        expected = [(case, str(i), str(code)) for code, case in enumerate(("proof", "negative"))
                    for i in range(1, 4)]
        check(sorted(trials) == sorted(expected) and "GUEST COMPLETE" in sec, f"{name} trials")
        print(f"{name}: {count} modules, {n} exports, recorded checks and controls agree.")
    check(covered == set(paths), "A source is missing from the records")


if __name__ == "__main__":
    main()
