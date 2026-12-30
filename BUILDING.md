# Reproducing the results

Run the commands below from the repository root. The Python scripts use the standard library and require Python 3.9 or later. The proof checks and the PDF build are independent.

## Inspect the saved record

```sh
python3 -B check_evidence.py
```

This works offline. It verifies the [file inventory](SOURCES.sha256) and matches the 527 Lean files, by module name and SHA-256, to the [recorded runs](evidence). It checks the links between the build and secondary logs, including target lists, positive trials and negative controls. Run `python3 -B verify.py --inventory` for just the inventory and import graph.

| Run | Audit source | Files in run | Exported targets |
| --- | --- | ---: | ---: |
| Construction and bounds | [AuditBound](checks/core/tests/AuditBound.lean) | 501 | 41 |
| Collapse absorption | [AuditSolovay](checks/supplement/Tests/AuditSolovay.lean) | 22 | 10 |
| Player reversal | [AuditReversal](checks/supplement/Tests/AuditReversal.lean) | 5 | 10 |

The supplementary audits share [Traversal.lean](checks/supplement/Tests/Traversal.lean) and use the same 500 core library modules. The three rows therefore cover 527 distinct files. The source and object ledgers preserve the original module-relative paths. The object hashes identify that run and may differ between builds. The historical Lake manifest fingerprint in the log predates packaging this repository under its own name. The dependency revisions are preserved in [lake-manifest.json](lake-manifest.json).

The secondary transcripts record checks by the Lean kernel and Doppio on exported declarations and deliberately corrupted controls. The script checks the **record** of those runs. The exports, virtual machine, and checker binaries are not bundled. File hashes can detect changes against a trusted copy of the inventory. They do not authenticate the original computations or validate the exporter.

## Compile and replay the proofs

Use [Elan](https://github.com/leanprover/elan) and Git. The repository selects [Lean 4.36.0](lean-toolchain) and pins [mathlib](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842) and its dependencies. With network access for the toolchain and upstream packages, run

```sh
lake exe cache get
python3 -B verify.py -j 2
```

If the pinned packages are already checked out and built together, the second command can instead use `--packages /path/to/.lake/packages`. That directory should contain `mathlib` and the other eight upstream checkouts. The script checks the Lean revision, each package's Git revision and tracked working tree. It uses the upstream build products in place. Those products and the local toolchain are trusted inputs.

Each run creates a new directory under `.verification/` and prints its location. The script compiles all project modules with warnings as errors, then runs `leanchecker --fresh --verbose` separately on each audit. It compares the project object hashes before and after replay. The two audit namespaces, `tests` and `Tests`, have separate import roots so the build also works on case-insensitive filesystems. Use `-j 1` to reduce memory use. Each compiler process has two Lean threads.

The final success line is `All three Lean audits and fresh kernel replays passed.` Inspect the build directory for per-module transcripts. For an ordinary library build, `lake build` includes the two libraries and skips these audit entry points.

See [the theorem guide](VERIFICATION.md) for the premises of the verified implications.

## Build the paper

Use a TeX Live installation with pdfLaTeX, NewTX and the packages listed at the beginning of [main.tex](paper/main.tex). The bibliography is included in the source. No shell escape or bibliography processor is needed.

```sh
sh paper/build.sh
```

The script runs four passes, checks the final log and writes `paper/build/main.pdf`. The [distributed PDF](paper/determinacy.pdf) is separate. Different TeX distributions and font versions can change pagination or PDF bytes.
