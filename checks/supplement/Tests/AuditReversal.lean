import Foundations.Reversal
import Tests.Traversal
open UniversalDet UniversalDet.Foundations ZFSet Descriptive

example (M : Z) (m : ModelsZF M) (δ : Ord) (h : OneSide M δ) :
    ∀ X ∈ rankIn M δ, X.Nonempty →
    ∀ γ : Ord, γ.toZFSet ∈ M → ∀ T : tree (Letter X × Letter γ.toZFSet), treeZ T ∈ M →
    ∀ E : Z, Collapsed M δ E →
      ((worldGames M X).Can .second (Projects T (Tracks M _)) ∨
        (worldGames E X).Can .first (fun x => ¬ Projects T (Tracks E _) x)) ∧
      ((worldGames M X).Can .first (Projects T (Tracks M _)) ∨
        (worldGames E X).Can .second (fun x => ¬ Projects T (Tracks E _) x)) :=
  reversal m h

example (h : ∀ W : Z, ModelsZFC W → ∀ δ : Ord, ExtendibleIn W δ → OneSide W δ) :
    NeemanAtExtendibles := neeman_of_one_side h

run_cmd inspectProofs #[``reversal, ``neeman_iff, ``neeman_of_one_side, ``disjunctions_of_one_side,
  ``reverse_hit, ``reverse_avoid, ``project_delay, ``delay_mem, ``afterMove_mem, ``skip_mem]
#print OneSide
#print Companion.NeemanAt
#print UniversalDet.Collapsed
#print UniversalDet.FiniteCollapse
#print axioms reversal
