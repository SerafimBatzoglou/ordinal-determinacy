# Building the paper and checking the proofs

Use a clean checkout of tag `v2.0.0`. Run commands from its root in a POSIX shell. The paper build and the Lean checks are independent.

## Check the release files

With Python 3.11 or later and only the standard library, run

```sh
python3 -B verify.py
```

This checks [the release manifest](SOURCES.sha256), the two replay archives and the recorded logs. It compares all 2,342 production files and 30 separate Lean checks to the archived inputs. It also validates the recorded Lean, Doppio and Nanoda results for nine pairs of proofs and corrupted controls. A fresh kernel replay requires the tools and steps below.

## Build the paper

Use pdfLaTeX with the packages listed in [main.tex](paper/main.tex), including `newtxtext` and `newtxmath`. A full TeX Live installation provides these.

```sh
sh paper/build.sh
```

The script runs four passes, checks the final log and writes [paper/determinacy.pdf](paper/determinacy.pdf). It leaves intermediate files in `paper/build/`. A different TeX installation can produce different PDF bytes. Run the release file check before rebuilding in place.

## Extract the replay kits

The archives preserve the original verification inputs byte for byte. This includes historical working titles, prepublication wording and earlier verification notes. For the released text, licensing and final scope see the [paper](paper/determinacy.pdf), [license](LICENSE.md) and [verification guide](VERIFICATION.md).

| Input | SHA-256 |
| --- | --- |
| [Core](verification/core.tar.gz) | `ba75643f96a709d88d08e6917b955b1c4ae789a6ca6e500b675fea6c6360f3ef` |
| [Goldberg and integration](verification/goldberg-full.tar.gz) | `fd609d50bd23beb43c667c243f368baf5334e0bf2450f0fed4b2fd7e7a5f5f6d` |

Use new directories, absolute paths without colons and Python with assertions enabled. The following steps only require Python.

```sh
python3 -B verify.py --unpack .verification/v2
P="$PWD/.verification/v2/core"
F="$PWD/.verification/v2/full"
OUT="$PWD/.verification/base-run"
RUN="$PWD/.verification/full-run"
python3 -B "$P/verify.py" files
python3 -B "$F/verify_full.py" files
```

## Rebuild from source and replay

Follow the [dependency guide](verification/DEPENDENCIES.md) to set `LEAN` to the Lean 4.36.0 installation, `PKGS` to the built packages directory, `VM` to the prepared Doppio guest directory and `CHECKER` to the Nanoda executable. The tested configuration uses Apple silicon, macOS and local virtualization. The verifiers check exact toolchain, dependency and checker identities. The repository omits these external binaries. Allow tens of gigabytes for dependencies and temporary data.

```sh
python3 -B "$P/verify.py" extract --out "$OUT"
python3 -B "$P/verify.py" build --out "$OUT" --toolchain "$LEAN" --packages "$PKGS" --jobs 2
python3 -B "$P/verify.py" check --out "$OUT" --toolchain "$LEAN" --packages "$PKGS" \
    --guest "$VM" --nanoda "$CHECKER" --label audited
python3 -B "$F/verify_full.py" --core "$P" --out "$OUT" --toolchain "$LEAN" --packages "$PKGS" \
    --guest "$VM" --nanoda "$CHECKER" --run "$RUN"
```

The core check replays 19 proof and corruption pairs. The final command builds the extension and checks nine pairs including the joint theorem, the relative comparison and their combination. Look for the final success reports and compare `$RUN/evidence` with the [recorded results](evidence/clean-logs/). To retain regenerated proof streams, pass `--keep` to the respective check commands. Use fresh output directories for interrupted builds.
