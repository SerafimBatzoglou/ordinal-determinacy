import Foundations.AfterSolovay
import Tests.Traversal

open UniversalDet UniversalDet.Search.Code UniversalDet.Forcing
open UniversalDet.Foundations ZFSet

example : Construction.SolovayInput := solovay

example (M : Z) (m : ModelsZFC M) (c : (M : Set Z).Countable)
    (δ : Ord) (e : ExtendibleIn M δ) (H : Z) (full : FullCollapse M δ H)
    (g : Z) (inside : g ∈ H)
    (small : ∃ T ∈ H, T.IsTransitive ∧ g ⊆ T ∧ ∃ β < δ, ∃ f ∈ H,
      IsFunc β.toZFSet T f ∧ ∀ x ∈ T, ∃ i ∈ β.toZFSet, pair i x ∈ f)
    (P R : Z) (o : GroundOrder M P R) (k : Generic M P R g) :
    extension M g ⊆ H ∧ ∃ G, MeetsGround (extension M g) (LevyCondition δ)
      (fun p q => q ⊆ p) G ∧ ∃ val, Valuation (extension M g) H G val :=
  solovay_at m c e H full g inside small P R o k

example (b : Construction.BerkeleyInput) (n : NeemanAtExtendibles) :
    ∀ Ω : Cardinal.{0}, Vopenka Ω → ∃ W : Z, ModelsZFC W ∧
      (∀ α : Ord, α.toZFSet ∈ W → ∃ κ > α, ExtendibleIn W κ) ∧
      ∀ lam : Ord, lam.toZFSet ∈ W → 0 < lam →
        ∀ A, IsPayoff W lam.toZFSet A → OD W A →
          (worldGames W lam.toZFSet).Determined (fun x => playZ x ∈ A) :=
  main_of_berkeley_neeman b n

run_cmd inspectProofs #[``solovay, ``solovay_at, ``absorption, ``local_range, ``prepare_local,
  ``change_order, ``main_of_berkeley_neeman, ``final_of_berkeley_neeman,
  ``simultaneous_of_literature_neeman, ``canonical_of_inputs]
#print UniversalDet.Construction.SolovayInput
#print UniversalDet.Search.Code.Solovay
#print UniversalDet.Search.Code.SolovayAt
#print UniversalDet.Search.Code.HereditarilySmall
#print UniversalDet.Search.Code.FullCollapse
#print UniversalDet.Search.Code.LevyCondition
#print UniversalDet.Foundations.solovay
#print UniversalDet.Foundations.main_of_berkeley_neeman
#print UniversalDet.MainStatement
#print axioms UniversalDet.Foundations.solovay
#print axioms UniversalDet.Foundations.main_of_berkeley_neeman
