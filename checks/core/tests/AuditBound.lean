import UniversalDet.BoundScope
import UniversalDet.ComparisonDomains
import UniversalDet.ComparisonPreserveChain
import Lean.Util.CollectAxioms

/-! Recompute the kernel dependency closure without using the exported axiom extension. -/
open Lean in
run_cmd do
  let env := (← getEnv).setExporting false
  let mut roots : Array Name := #[]
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`UniversalDet).isPrefixOf mod then
      logInfo m!"SOURCE {mod}"
      roots := roots ++ data.constNames
  if roots.isEmpty then throwError "empty declaration scope"
  for n in #[``UniversalDet.Bound.final,
      ``UniversalDet.Bound.canonical,
      ``UniversalDet.Bound.games,
      ``UniversalDet.Bound.high,
      ``UniversalDet.Bound.common_order,
      ``UniversalDet.Bound.uniform,
      ``UniversalDet.Bound.ordinal_pairs,
      ``UniversalDet.Bound.reindex,
      ``UniversalDet.Bound.Lottery.includes,
      ``UniversalDet.Construction.main,
      ``UniversalDet.Construction.obtain_model,
      ``UniversalDet.Construction.canonical_games,
      ``UniversalDet.Construction.canonical,
      ``UniversalDet.Construction.weak_companion,
      ``UniversalDet.Construction.Witness.weak_by_tape,
      ``UniversalDet.Construction.nonvacuity,
      ``UniversalDet.Companion.external_high,
      ``UniversalDet.Companion.pair_high,
      ``UniversalDet.Companion.subalphabet,
      ``UniversalDet.ClubGame.decide,
      ``UniversalDet.ClubGame.ordinal_subsets,
      ``UniversalDet.Fixed.extract,
      ``UniversalDet.Measure.equal,
      ``UniversalDet.Construction.simultaneous,
      ``UniversalDet.Construction.global_canonical,
      ``UniversalDet.Construction.with_normal,
      ``UniversalDet.Construction.two_universes,
      ``UniversalDet.Companion.same_wadge,
      ``UniversalDet.Companion.cofinal_tests,
      ``UniversalDet.Companion.comparison_high,
      ``UniversalDet.Companion.wadge_iff,
      ``UniversalDet.Companion.reduction_test,
      ``UniversalDet.Companion.graph_old,
      ``UniversalDet.Companion.strategy_old,
      ``UniversalDet.ClubGame.agreement,
      ``UniversalDet.Supremum.decide,
      ``UniversalDet.Omega.normal,
      ``UniversalDet.Omega.traceSet_od,
      ``UniversalDet.OrdinalDefinition.equivalence,
      ``UniversalDet.HOD.ultra,
      ``UniversalDet.HOD.every] do
    unless roots.contains n do throwError "Missing target {n}"
  let mut todo := roots
  let mut seen : NameSet := {}
  let mut axioms : NameSet := {}
  while let some c := todo.back? do
    todo := todo.pop
    if seen.contains c then continue
    seen := seen.insert c
    let some info := env.checked.get.find? c | throwError "missing {c}"
    todo := todo ++ info.type.getUsedConstants
    match info with
    | .defnInfo d => todo := todo ++ d.value.getUsedConstants
    | .thmInfo d => todo := todo ++ d.value.getUsedConstants
    | .opaqueInfo d => todo := todo ++ d.value.getUsedConstants
    | .inductInfo d => todo := todo ++ d.ctors.toArray
    | .axiomInfo _ =>
      axioms := axioms.insert c
      unless #[``propext, ``Classical.choice, ``Quot.sound].contains c do
        throwError "unapproved axiom {c}"
    | _ => pure ()
  logInfo m!"Uncached dependency closure of {roots.size} declarations. Visited {seen.size}. Axioms {axioms.toArray}."

#print UniversalDet.Bound.SmallExtension
#print UniversalDet.Bound.Uniform
#print UniversalDet.Bound.AllOrdinalPairs
#print UniversalDet.AbsolutePair
#print UniversalDet.PairTrees.Covers
#print UniversalDet.PairTrees.Represents
#print UniversalDet.Construction.Global
#print UniversalDet.Construction.Both
#print UniversalDet.Construction.Witness
#print UniversalDet.Construction.PairsAtEveryOrder
#print UniversalDet.Construction.BerkeleyInput
#print UniversalDet.Construction.SolovayInput
#print UniversalDet.NeemanAtExtendibles
#print UniversalDet.Successor.Literature
#print UniversalDet.ClubGame.Detection
#print UniversalDet.Measure.Literature
#print UniversalDet.Companion.PaperHigh
#print UniversalDet.Companion.Disjunctions
#print UniversalDet.MainStatement
#print UniversalDet.FinalWorld
#print UniversalDet.UniversalOD
#print UniversalDet.OD
#print UniversalDet.HOD.NormalUltra
#print UniversalDet.Weak.Universal
#check UniversalDet.Bound.final
#print axioms UniversalDet.Bound.final
#check UniversalDet.Bound.canonical
#print axioms UniversalDet.Bound.canonical
#check UniversalDet.Bound.games
#print axioms UniversalDet.Bound.games
#check UniversalDet.Bound.high
#print axioms UniversalDet.Bound.high
#check UniversalDet.Bound.common_order
#print axioms UniversalDet.Bound.common_order
#check UniversalDet.Bound.uniform
#print axioms UniversalDet.Bound.uniform
#check UniversalDet.Bound.ordinal_pairs
#print axioms UniversalDet.Bound.ordinal_pairs
#check UniversalDet.Bound.reindex
#print axioms UniversalDet.Bound.reindex
#check UniversalDet.Bound.Lottery.includes
#print axioms UniversalDet.Bound.Lottery.includes
#check UniversalDet.Construction.main
#print axioms UniversalDet.Construction.main
#check UniversalDet.Construction.obtain_model
#print axioms UniversalDet.Construction.obtain_model
#check UniversalDet.Construction.canonical_games
#print axioms UniversalDet.Construction.canonical_games
#check UniversalDet.Construction.canonical
#print axioms UniversalDet.Construction.canonical
#check UniversalDet.Construction.weak_companion
#print axioms UniversalDet.Construction.weak_companion
#check UniversalDet.Construction.Witness.weak_by_tape
#print axioms UniversalDet.Construction.Witness.weak_by_tape
#check UniversalDet.Construction.nonvacuity
#print axioms UniversalDet.Construction.nonvacuity
#check UniversalDet.Companion.external_high
#print axioms UniversalDet.Companion.external_high
#check UniversalDet.Companion.pair_high
#print axioms UniversalDet.Companion.pair_high
#check UniversalDet.Companion.subalphabet
#print axioms UniversalDet.Companion.subalphabet
#check UniversalDet.ClubGame.decide
#print axioms UniversalDet.ClubGame.decide
#check UniversalDet.ClubGame.ordinal_subsets
#print axioms UniversalDet.ClubGame.ordinal_subsets
#check UniversalDet.Fixed.extract
#print axioms UniversalDet.Fixed.extract
#check UniversalDet.Measure.equal
#print axioms UniversalDet.Measure.equal
#check UniversalDet.Construction.simultaneous
#print axioms UniversalDet.Construction.simultaneous
#check UniversalDet.Construction.global_canonical
#print axioms UniversalDet.Construction.global_canonical
#check UniversalDet.Construction.with_normal
#print axioms UniversalDet.Construction.with_normal
#check UniversalDet.Construction.two_universes
#print axioms UniversalDet.Construction.two_universes
#check UniversalDet.Companion.same_wadge
#print axioms UniversalDet.Companion.same_wadge
#check UniversalDet.Companion.cofinal_tests
#print axioms UniversalDet.Companion.cofinal_tests
#check UniversalDet.Companion.comparison_high
#print axioms UniversalDet.Companion.comparison_high
#check UniversalDet.Companion.wadge_iff
#print axioms UniversalDet.Companion.wadge_iff
#check UniversalDet.Companion.reduction_test
#print axioms UniversalDet.Companion.reduction_test
#check UniversalDet.Companion.graph_old
#print axioms UniversalDet.Companion.graph_old
#check UniversalDet.Companion.strategy_old
#print axioms UniversalDet.Companion.strategy_old
#check UniversalDet.ClubGame.agreement
#print axioms UniversalDet.ClubGame.agreement
#check UniversalDet.Supremum.decide
#print axioms UniversalDet.Supremum.decide
#check UniversalDet.Omega.normal
#print axioms UniversalDet.Omega.normal
#check UniversalDet.Omega.traceSet_od
#print axioms UniversalDet.Omega.traceSet_od
#check UniversalDet.OrdinalDefinition.equivalence
#print axioms UniversalDet.OrdinalDefinition.equivalence
#check UniversalDet.HOD.ultra
#print axioms UniversalDet.HOD.ultra
#check UniversalDet.HOD.every
#print axioms UniversalDet.HOD.every
open UniversalDet in
example (b : Construction.BerkeleyInput) (s : Construction.SolovayInput)
    (n : NeemanAtExtendibles) (Ω : Cardinal.{0}) (v : Vopenka Ω) :
    ∃ W : Z, ModelsZFC W ∧
      (∀ α : Ord, α.toZFSet ∈ W → ∃ κ > α, ExtendibleIn W κ) ∧
      (∀ lam : Ord, lam.toZFSet ∈ W → 0 < lam →
        ∀ A : Z, IsPayoff W lam.toZFSet A → OD W A →
          (worldGames W lam.toZFSet).Determined (fun x => playZ x ∈ A)) ∧
      (∀ κ, Omega.Big W κ → ∃ U, HOD.NormalUltra W κ U) ∧
      (∀ μ : Ord, μ.toZFSet ∈ W → ∀ lam : Ord, lam.toZFSet ∈ W → 0 < lam →
        ∀ A : Z, IsPayoff W lam.toZFSet A → OD W A →
          AbsolutePair W lam.toZFSet A (Bound.SmallExtension W μ)) := by
  obtain ⟨_,_,W,_,_,p,z,e,g,h⟩ := Bound.final b s n v
  exact ⟨W,z,e,g,h,p⟩
