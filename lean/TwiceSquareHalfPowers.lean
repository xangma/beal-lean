import Mathlib.Tactic

namespace Beal.TwiceSquareHalfPowers

/-- The dyadic depth k and half of the next depth j carry no factor of e. -/
theorem depth_coprimalities {e h k j : ℕ} (hk : k + 2 = e * (2 * h + 1))
    (hj : k + 1 = 2 * j) :
    k.Coprime (2 * e) ∧ j.Coprime e ∧ k.Coprime j := by
  have h₁ : (k : ℤ) + 2 = e * (2 * (h : ℤ) + 1) := by exact_mod_cast hk
  have h₂ : (k : ℤ) + 1 = 2 * (j : ℤ) := by exact_mod_cast hj
  have htwo : k.Coprime 2 := by
    apply Nat.isCoprime_iff_coprime.mp
    refine ⟨-1, (j : ℤ), ?_⟩
    push_cast
    linear_combination -h₂
  have he : k.Coprime e := by
    apply Nat.isCoprime_iff_coprime.mp
    refine ⟨-(j + 1 : ℤ), (j : ℤ) * (2 * (h : ℤ) + 1), ?_⟩
    linear_combination -(j : ℤ) * h₁ - h₂
  refine ⟨htwo.mul_right he, ?_, ?_⟩
  · apply Nat.isCoprime_iff_coprime.mp
    refine ⟨-2, 2 * (h : ℤ) + 1, ?_⟩
    linear_combination h₂ - h₁
  · apply Nat.isCoprime_iff_coprime.mp
    refine ⟨-1, 2, ?_⟩
    linear_combination -h₂

/-- Insert the gcd m of all odd multiplicities of u, including m=0. -/
theorem half_multiplicities {e h k j : ℕ} (m : ℕ) (hk : k + 2 = e * (2 * h + 1))
    (hj : k + 1 = 2 * j) :
    k.gcd (2 * e * m) = k.gcd m ∧
    (k + 1).gcd (2 * e * m) = 2 * j.gcd m := by
  obtain ⟨hke, hje, _⟩ := depth_coprimalities hk hj
  constructor
  · exact Nat.Coprime.gcd_mul_left_cancel_right m hke.symm
  · rw [hj, Nat.mul_assoc, Nat.gcd_mul_left, Nat.Coprime.gcd_mul_left_cancel_right m hje.symm]

/-- Coefficient tests for all scalar linear identities among the four signed integers. -/
theorem linear_identity_iff (i j h l : ℚ) :
    (∀ o k : ℚ, i*o + j*k + h*(o+k) + l*(o-k) = 0) ↔
      i = -h-l ∧ j = -h+l := by
  constructor
  · intro hrel
    have ho := hrel 1 0
    have hk := hrel 0 1
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩ o k
    ring

#print axioms depth_coprimalities
#print axioms half_multiplicities
#print axioms linear_identity_iff

end Beal.TwiceSquareHalfPowers
