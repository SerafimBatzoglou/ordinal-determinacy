#!/usr/bin/env python3
"""Check the v2 release against the pinned proof archives, without rebuilding Lean."""
from pathlib import Path, PurePosixPath
import argparse
import csv
import hashlib
import io
import json
import tarfile

ROOT = Path(__file__).resolve().parent
V = ROOT / 'verification'
LOGS = ROOT / 'evidence'
CORE = 'ba75643f96a709d88d08e6917b955b1c4ae789a6ca6e500b675fea6c6360f3ef'
FULL = 'fd609d50bd23beb43c667c243f368baf5334e0bf2450f0fed4b2fd7e7a5f5f6d'


def require(ok, what):
    if not ok:
        raise SystemExit(f'FAILED: {what}')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ledger(raw):
    pairs = [s.split('  ', 1) for s in raw.decode().splitlines()]
    table = {p: h for h, p in pairs}
    require(len(pairs) == len(table), 'duplicate manifest path')
    return table


def unpack(blob, index='MANIFEST.sha256'):
    entries = {}
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as archive:
        for m in archive:
            name = PurePosixPath(m.name)
            require(m.isfile() and not name.is_absolute() and '..' not in name.parts
                    and str(name) == m.name and m.name not in entries, m.name)
            entries[m.name] = archive.extractfile(m).read()
    expected = ledger(entries[index])
    require({k: sha(b) for k, b in entries.items() if k != index} == expected, index)
    return entries


def archive(name, pin):
    blob = (V / name).read_bytes()
    require(sha(blob) == pin, name)
    return unpack(blob)


def sources(base, ext):
    files = {}

    def add(dest, raw):
        require(dest not in files, dest)
        files[dest] = sha(raw)

    for name, raw in base.items():
        if name.startswith('src/') and name.endswith('.lean'):
            _, group, rest = name.split('/', 2)
            folder = f'checks/{group}' if group in {'firstaudit1', 'lowaudit1'} else 'lean'
            add(f'{folder}/{rest}', raw)
        elif name.startswith('checker/') and name.endswith('.lean'):
            add('checks/' + name, raw)
    for name, raw in ext.items():
        if name.startswith(('proof/', 'src/')) and name.endswith('.lean'):
            first, rest = name.split('/', 1)
            folder = 'checks/relative' if first == 'proof' else 'checks/integration'
            if rest.startswith(('Goldberg/', 'GoldIntegration/')):
                folder = 'lean'
            add(f'{folder}/{rest}', raw)
    actual = {p.relative_to(ROOT).as_posix(): sha(p.read_bytes())
              for d in ['lean', 'checks'] for p in (ROOT / d).rglob('*.lean')}
    require(len(files) == 2372 and actual == files, 'Lean tree differs from the exported sources')
    print('Exact source match for 2,342 production files and 30 separate checks.')


def read(path):
    return json.loads(path.read_bytes())


def records():
    for name, pin in [('base-logs', '569c10a763967073b81f06e447996266d3f518570d72ec3340e9af5f8fd06e4d'),
                      ('clean-logs', 'aafad6545ab026f26ab409bd3eb0d07a6a7f79c820fee0970085832901a5187c')]:
        d = LOGS / name
        raw = (d / 'MANIFEST.sha256').read_bytes()
        require(sha(raw) == pin, name)
        for path, digest in ledger(raw).items():
            require(sha((d / path).read_bytes()) == digest, path)
    d = LOGS / 'clean-logs'
    cases = read(d / 'cases.json')
    reexports = read(d / 'reexport.json')
    with (V / 'cases.tsv').open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    require({row['case'] for row in rows} == set(cases) == set(reexports)
            and len(rows) == 9, 'case inventory')
    for row in rows:
        name = row['case']
        case = d / name
        hashes = {'proof.ndjson': row['proof'], 'negative.ndjson': row['corruption']}
        result = read(case / 'acceptance.json')
        ident = read(case / 'identity.json')
        require(result['hashes'] == ident['hashes'] == hashes
                and reexports[name] == row['proof'], name)
        require(ident['total'] == len(cases[name]) == int(row['roots']), name)
        stats = result['report']
        for key in ['roots', 'records', 'audit_reachable']:
            require(stats[key] == int(row[key]), (name, key))
        require(stats['axiom_mask'] == 7 and stats['axiom'] == 3 and
                result['summary']['audit_vs_package'] == result['summary']['uncached_vs_audit'] == 0
                and (case / 'report.txt').read_text().rstrip().endswith('MATCH'), name)
        native = (case / 'native.txt').read_text()
        guest = (case / 'guest.txt').read_text().splitlines()
        require(guest[-1] == 'GUEST COMPLETE', name)
        for stream, digest in hashes.items():
            bad = int(stream == 'negative.ndjson')
            verdict = 'rejects' if bad else 'accepts'
            require(f'{stream} {digest} {bad} Lean default kernel {verdict}' in native, name)
            require(f'{digest}  /proofs/{stream}' in guest, name)
            trials = [x.split()[2:4] for x in guest if x.startswith(f'TRIAL /proofs/{stream} ')]
            require(trials == [[str(i), str(bad)] for i in (1, 2, 3)], (name, 'guest'))
            n = read(case / (stream + '.nanoda.json'))
            require(n['sha256'] == digest and n['code'] == (101 if bad else 0), (name, 'Nanoda'))
            require('self.def_eq' in n['stderr'] if bad else 'with no errors' in n['stdout'], name)
        if name in {'paper', 'positive'}:
            controls = read(case / 'substitutions.json')
            require(len(controls['rejected']) == 6 and 'duplicate' in controls['duplicate'], name)
    print('Matched nine proof and corruption pairs for Lean, Doppio and Nanoda.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--unpack', type=Path, help='write checked replay kits to a new directory')
    args = parser.parse_args()
    for rel, digest in ledger((ROOT / 'SOURCES.sha256').read_bytes()).items():
        require(sha((ROOT / rel).read_bytes()) == digest, rel)
    core = archive('core.tar.gz', CORE)
    ext = archive('goldberg-full.tar.gz', FULL)
    base = unpack(core['sources.tar.gz'], 'SHA256SUMS')
    sources(base, ext)
    records()
    if args.unpack:
        args.unpack.mkdir(parents=True, exist_ok=False)
        for label, files in [('core', core), ('full', ext)]:
            for name, raw in files.items():
                p = args.unpack / label / name
                p.parent.mkdir(exist_ok=True, parents=True)
                p.write_bytes(raw)
        print('Replay inputs extracted under', args.unpack)
    print('Release data verified. For fresh kernel replay see BUILDING.md.')


if __name__ == '__main__':
    main()
