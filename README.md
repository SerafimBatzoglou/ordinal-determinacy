# Determinacy on Every Ordinal and the Ultrapower Axiom

[Serafim Batzoglou](https://orcid.org/0009-0009-1513-8452) · 30 December 2026 · Version 2 · 81 pages

**[Read the paper](paper/determinacy.pdf)** · [LaTeX source](paper/main.tex) · [Lean theorem](lean/GoldIntegration/Paper.lean) · [Verification guide](VERIFICATION.md) · [Build and replay](BUILDING.md)

Two universes can agree on every possible play of an infinite game and disagree about how measures compare. Assuming a Vopěnka cardinal, we construct a countable transitive model $W$ of ZFC and study the [Berkeley Inner Model Theory Group’s canonical model](https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf) $D=N^W$. Both models have unboundedly many extendible cardinals. They share all countable sequences of ordinals.

* In $W$, every length-$\omega$ game on a nonzero ordinal is determined if its payoff is definable from ordinals and a countable sequence of ordinals. In $D$, Taranovsky’s axiom allows the winning player to call on a referee who makes arbitrary legal choices.
* The Ultrapower Axiom on ordinals holds in $D$ and fails in $W$. Over ZF with dependent choice, the positive implication follows from Taranovsky’s axiom alone. The restriction to ordinal domains matters.
* For each measurable $\kappa$ of $W$, every normal measure there has a normal trace in $D$. At least $2^\kappa$ pairwise incomparable normal measures in $W$ share its trace and its Mitchell rank.

## Where to start

The main theorem is on page 4. Sections 2–8 develop the comparison theory, §§9–19 construct and identify the models, and §§20–21 study the exterior measures and apply the construction. Sections 22–23 describe the scope of formal verification, authorship and sources.

The [joint proof](lean/VerificationMaster/Result.lean) uses the same pair of models throughout. The [combined proof](lean/GoldIntegration/Paper.lean) adds both clauses of Corollary 5.4, including [Goldberg’s comparison theorem for all ordinal domains](lean/Goldberg/AllOrdinals.lean) under the stated relative hypotheses. The [index](verification/endpoints.tsv) links the main declarations to source lines, dependency counts and export cases.

Lean 4.36.0, Doppio and Nanoda checked the exported proofs. The release includes the [Lean sources](lean/), [independent statement checks](checks/), [replay inputs](verification/) and [recorded results](evidence/clean-logs/). Run `python3 -B verify.py` for a local integrity check. [BUILDING.md](BUILDING.md) gives the separate commands for a fresh proof replay.

## Authorship and reuse

Serafim Batzoglou directed the investigation. OpenAI Codex, including GPT 6.3 Astra, developed the proofs, prepared the manuscript and produced the Lean formalization. The paper and documentation use CC BY 4.0. The code uses Apache 2.0. See [licenses and attribution](LICENSE.md) and [citation metadata](CITATION.cff).
