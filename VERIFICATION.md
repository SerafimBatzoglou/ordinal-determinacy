# What the Lean development proves

Start at [Foundations/Solovay.lean](lean/Foundations/Solovay.lean). The last theorem in that file is the principal implication. Names below omit the common prefix `UniversalDet`.

```lean
theorem main_of_berkeley_neeman (b : Construction.BerkeleyInput)
    (n : NeemanAtExtendibles) : MainStatement :=
  Construction.main b solovay n
```

## A single witness

Read [Statement.lean](lean/UniversalDet/Statement.lean) from `MainStatement` back to `worldGames`. For every Vopěnka cardinal the conclusion supplies a transitive set $W$ satisfying ZFC, with internally unbounded extendibles. In that same $W$, for every nonzero ordinal $λ$ and every payoff on $λ$ ordinal definable over $W$, some player has a strategy in $W$ winning against all plays in $W$. All finite tuples of ordinal parameters in $W$ are allowed. There is no requirement that a winning strategy be definable.

External countability follows from the construction. It is absent from the predicate `FinalWorld`. The set witness in this statement is distinct from a model of the original height in an outer forcing extension. This is a semantic existence theorem. The inference to relative consistency is mathematical prose.

## Which premises remain?

1. [Construction.BerkeleyInput](lean/UniversalDet/FinalModel.lean) asks for one assignment of expanded models $N$ and one pair of formulas $L$. They must work uniformly in **all** countable transitive ZFC worlds with unbounded extendibles. [Successor.Literature](lean/UniversalDet/SuccessorInput.lean) groups the model, tower, comparison and approximation conditions. These include stationary tower facts as well as results about the canonical model. See [SuccessorLedger.lean](lean/UniversalDet/SuccessorLedger.lean) and the paper, §§3, 8 and 13–14.
2. [NeemanAtExtendibles](lean/UniversalDet/Neeman.lean) quantifies over **every** transitive ZFC world and every internal extendible $ν$. For each allowed alphabet, witness ordinal, tree and extension collapsing $ν$ itself, it states the ground/extension alternatives in both player orientations. [Reversal.lean](lean/Foundations/Reversal.lean) derives the second from the first by inserting a dummy move. The first is still external. See [Neeman, Corollaries 6.7 and 6.10](https://math.ucla.edu/~ineeman/detLR.pdf#page=54).

[Construction.main](lean/UniversalDet/FinalModel.lean) also takes `Construction.SolovayInput`. The term `solovay` in the display proves it. This concerns absorption for the collapse **below** an extendible in a countable transitive ground. Compare [Sakai and Tanno, Fact 5](https://doi.org/10.60866/CAM.289). It is a different collapse from the one in the second premise.

## Three further targets

The exact declarations are in [BoundScope.lean](lean/UniversalDet/BoundScope.lean). [AfterSolovay.lean](lean/Foundations/AfterSolovay.lean) supplies the absorption proof to the construction and identification targets.

| Declaration | Meaning and scope |
| --- | --- |
| `Bound.final` | Given the construction inputs and a Vopěnka cardinal, the same witnesses $D,K,W$ realize the joint conclusions. These include referee instructions in $D$, ordinary strategies in $W$, tree pairs uniform up to each forcing bound, and the HOD ultrafilter conclusion. |
| `Bound.canonical` | Fix $N,L$ in advance and use their literature assumptions. Identification of $D$ with the carrier of $N^W$ additionally uses [ClubGame.Detection](lean/UniversalDet/ClubCriterion.lean) and [Measure.Literature](lean/UniversalDet/MeasureInput.lean) for this same $N$. Instantiating the predicates with the published mathematical definitions is an external step. |
| `Bound.games` | Over a **countable transitive** ZFC ground $M$, assume [Search.Code.Small.Canonical](lean/UniversalDet/SearchBerkeley.lean), [Companion.PaperHigh and Companion.Disjunctions](lean/UniversalDet/CompanionGames.lean). One obtains bounded tree pairs, ordinary winners in $M$ for games belonging to $N^M$, continuous comparisons and local tests. The game alternatives here are required cofinally often. |

The [Berkeley Inner Model Theory Group manuscript](https://math.berkeley.edu/~goldberg/Papers/CanonicalModel.pdf) cited in the paper is the version dated 28 December 2026, especially §§2–3. The linked document may change. The SHA-256 of the version consulted is `17fd4321ed9e91a99fad8a692cd6fb0c8f9fd7fa44a46cde23b69def5b3a2a57`. Section 14 of the paper gives the source for each use, including the stationary tower inputs.

## How far the checks go

The checks traverse declaration dependencies and record three axiom constants, `propext`, `Classical.choice` and `Quot.sound`. Hypotheses passed as arguments never show up on that list. Evaluating those hypotheses and their correspondence to the literature requires separate mathematical review.

The examples, countable parameters, variable legal moves, strict inclusions, Corollary 11.3, Proposition 11.4, high homogeneity and the proper-class specialization of the tree theorem are prose arguments. Use §13 of the paper for the correspondence between results and declarations. Earlier section numbers in source comments can differ from the paper.

[Reproduction instructions](BUILDING.md) explain how to run Lean and how to inspect the recorded secondary checks.
