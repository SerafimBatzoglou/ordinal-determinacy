# Scope of the Lean verification

[Section 22 of the paper](paper/determinacy.pdf#page=75) explains the transitive-set interpretation, differences between the written and formal proofs and the limits of the checks. The mathematical attribution of the relative ordinal comparison theorem is to Gabriel Goldberg.

## Statements

| Declaration | Scope |
| --- | --- |
| [VerificationMaster.result](lean/VerificationMaster/Result.lean) | One premise, `Standard.StructureVopenka Ω`. One tuple of witnesses and one restoration for all five clauses of the main theorem, including the identification of the actual canonical model. |
| [GoldIntegration.negative](lean/GoldIntegration/Comparison.lean) | In the indicated transitive ZF model with AD, two measures on a single surjective image of Cantor space have no internal comparison. |
| [VerificationMaster.Goldberg.ordinal_ua](lean/Goldberg/AllOrdinals.lean) | For a transitive ZFC model and its relative inner model $L(\mathbb R)$ satisfying integer determinacy, comparison holds for all ordinal domains of the inner model. The two domains may differ. |
| [VerificationMaster.Goldberg.commonreal](lean/Goldberg/CommonReal.lean) | The relative model has both ordinal comparison and the obstruction on a real image. |
| [GoldIntegration.paper](lean/GoldIntegration/Paper.lean) | The joint theorem and Corollary 5.4. The relative models in the second conjunct have their own quantifiers. |

See the [printed Lean types](verification/types.txt), [declaration index](verification/endpoints.tsv), [direct type checks](checks/integration/CheckDirect.lean) and [proof dependency tests](checks/integration/ProofRoutes.lean). The proofs do not establish the existence of a Vopěnka cardinal or formalize the syntactic consistency inference. The correspondence of the formal definitions to the paper is a matter for mathematical review.

## What the records show

The core replay rebuilt 2,005 production modules and 22 audit modules. The extension added 335 Goldberg proof modules, three specialist checks, two integration modules and four checks. The two stages have separate replay kits. The compiler used Lean 4.36.0 with implicit variables disabled and warnings promoted to errors.

| Selected export | Named roots | Declarations reached through types and bodies | Export records |
| --- | ---: | ---: | ---: |
| [Joint theorem](evidence/clean-logs/original/acceptance.json) | 1 | 25,779 | 26,441 |
| [Ordinal comparison](evidence/clean-logs/positive/acceptance.json) | 1 | 14,974 | 15,343 |
| [Combined theorem](evidence/clean-logs/paper/acceptance.json) | 1 | 29,655 | 30,377 |
| [Combined audit selection](evidence/clean-logs/aggregate/acceptance.json) | 1,515 | 29,839 | 30,561 |

The counts overlap. The [nine export cases](verification/cases.tsv) include proofs and deliberate corruptions. Lean, offline Doppio and Nanoda each accepted the proof and rejected the corruption in every case. Doppio ran each verdict three times. The [declaration comparison](evidence/clean-logs/paper/report.txt) checked normalized statements and bodies against the live environment. Separate tests rejected [well-typed changes to the intended theorem](evidence/clean-logs/paper/substitutions.json) and duplicate selections.

The uncached dependency walks permit only `propext`, `Classical.choice` and `Quot.sound`. Stored axiom summaries omitted dependencies on 118 declarations in the combined selection, affecting four requested roots. The explicit walks and export checks agreed. See the [recorded differences](evidence/clean-logs/aggregate/live/differences.tsv) and [per-root results](evidence/clean-logs/aggregate/live/roots.tsv). Choice in Lean's metatheory does not supply a choice principle to the inner model.

## Reproducing the checks

The [build guide](BUILDING.md) separates the fast file check, the manuscript build and the full proof replay. The original verifier inputs are preserved byte for byte, including historical build documentation. The source files in this repository correspond to the proof modules inside those archives. The current manuscript and verification scope are given here and in [the public PDF](paper/determinacy.pdf).
