import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Prod

namespace Beal.CommonTraceNorm

/-- The two root degrees divide the degree of their compositum over a common base. -/
theorem joint_root_degree {p q d : ℕ} (cop : p.Coprime q) (hd : 0 < d)
    (hp : p ∣ d) (hq : q ∣ d) (upper : d ≤ p*q) : d = p*q :=
  le_antisymm upper (Nat.le_of_dvd hd (cop.mul_dvd_of_dvd_of_dvd hp hq))

/-- Weight each contributing Frobenius orbit by its length in the geometric fibre. -/
theorem weighted_common_residues {α β ι : Type*} [Fintype α] [Fintype β]
    [DecidableEq α] [DecidableEq β] (a : α) (b : β) (places : Finset ι)
    (orbit : ι → Finset (α × β)) (disjoint : (↑places : Set ι).PairwiseDisjoint orbit)
    (cover : places.biUnion orbit = (Finset.univ.erase a) ×ˢ (Finset.univ.erase b)) :
    (∑ u ∈ places, (orbit u).card) = (Fintype.card α - 1) * (Fintype.card β - 1) := by
  rw [← Finset.card_biUnion disjoint, cover, Finset.card_product]
  simp only [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]

/-- The signed action on a residue of exact order r is a condition on the rational prime. -/
theorem signed_frobenius {G : Type*} [Group G] (x : G) (ell sign : ℤ) :
    x^ell = x^sign ↔ (orderOf x : ℤ) ∣ ell - sign := by
  rw [← mul_inv_eq_one, ← zpow_sub, orderOf_dvd_iff_zpow_eq_one]

#print axioms joint_root_degree
#print axioms weighted_common_residues
#print axioms signed_frobenius

end Beal.CommonTraceNorm
