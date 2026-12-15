module
public import Mathlib.Analysis.Complex.ExponentialBounds
public import Mathlib.Tactic.Linarith

/-! Numerical part of the small-prime estimates in `proofs/SpectralFactors.md`.
The chart bounds and the corrections to the height are inputs from the written argument. -/

public section
namespace Beal.SpectralSmallPrimes

/-- The two cases at 2, with the correction m/12 on the height branch. -/
theorem atTwo {m : ℕ} (hm : m = 1 ∨ m = 2) :
    (2 - (m : ℝ) / 4) / 2 - 1 / 3 ≤ 13 / 24 ∧
    0.10729 * (m : ℝ) + (1 + 2 * (m / 4 : ℝ)) / 2 - 1 / 3 - m / 12 ≤ 0.71458 := by
  rcases hm with rfl | rfl <;> norm_num

/-- The two cases at 3. In the last quarter the correction b offsets the chart loss. -/
theorem atThree {m : ℕ} (hm : m = 1 ∨ m = 2) {b : ℝ} (hb : 0 ≤ b) :
    (3 / 2 - (m : ℝ) / 4) / 2 - 1 / 9 ≤ 37 / 72 ∧
    0.10729 * (m : ℝ) + (2 * ((3 / 2 - (m : ℝ) / 3) / 2 - 1 / 9) +
      (1 / 4 - 1 / 9) + ((1 + b) / 2 - 1 / 9 - b)) / 4 < 1 / 2 := by
  rcases hm with rfl | rfl <;> constructor <;> linarith

theorem logBounds : Real.log 2 < 0.693148 ∧ Real.log 3 < 1.098613 := by
  exact ⟨Real.log_two_lt_d9.trans (by norm_num), Real.log_three_lt_d9.trans (by norm_num)⟩

/-- The global constant before rounding, with mean local losses x and y at 2 and 3. -/
noncomputable def cost (x y : ℝ) : ℝ :=
  0.368 + Real.log 3 / 4 - 0.31891 + x * Real.log 2 + y * Real.log 3

private theorem cost_mono {x y a b : ℝ} (hx : x ≤ a) (hy : y ≤ b) :
    cost x y ≤ cost a b :=
  add_le_add (add_le_add le_rfl (mul_le_mul_of_nonneg_right hx (Real.log_nonneg (by norm_num))))
    (mul_le_mul_of_nonneg_right hy (Real.log_nonneg (by norm_num)))

theorem general {x y : ℝ} (hx : x ≤ 0.71458) (hy : y ≤ 37 / 72) :
    cost x y < 1.384 := by
  apply (cost_mono hx hy).trans_lt
  unfold cost
  linarith [logBounds.1, logBounds.2]

theorem highOrder {x y : ℝ} (hx : x ≤ 7 / 24) (hy : y ≤ 5 / 36) :
    cost x y < 0.679 := by
  apply (cost_mono hx hy).trans_lt
  unfold cost
  linarith [logBounds.1, logBounds.2]

end Beal.SpectralSmallPrimes
