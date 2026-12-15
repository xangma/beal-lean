import Mathlib.Tactic

namespace Beal.CubicSigned

/-- Fractional coordinates after subtracting one unit from any one axis.
Each complementary pair must exceed one to escape the closed body. -/
theorem escape {a b c z : ℚ} (hs : a+b+c = 1+z)
    (hab : 1 < a+b) (hac : 1 < a+c) (hbc : 1 < b+c) :
    1/2 < z ∧ (1-z < a ∧ a < z) ∧ (1-z < b ∧ b < z) ∧ (1-z < c ∧ c < z) := by
  refine ⟨?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> linarith

/-- With two units to subtract the two signed sums already fit. -/
theorem two_units {a b c z : ℚ} (hs : a+b+c = 2+z) (hz : 0 ≤ z)
    (ha : a < 1) (hb : b < 1) (hc : c < 1) :
    c < 1 ∧ (1-a)+(1-b) < 1 ∧ 0 < c := by
  exact ⟨hc, by linarith, by linarith⟩

/-- Complementation separates the two sets in the counting box. -/
theorem complement {a b c R S U : ℚ} (hs : a+b+c ≤ 1) (ht : R+S+U < 1) :
    1 < (1-R-a)+(1-S-b)+(1-U-c) := by
  linarith

end Beal.CubicSigned
