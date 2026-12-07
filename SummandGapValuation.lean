import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic

namespace Beal.SummandGap

/-- The actual square class of the product gives a rational point. -/
theorem marked_point {N V X Y : ℚ} (hY : Y ≠ 0)
    (h : N * V ^ 2 = X * Y * (X + Y) * (X - Y)) :
    (N ^ 2 * V / Y ^ 2) ^ 2 = (N * X / Y) ^ 3 - N ^ 2 * (N * X / Y) := by
  calc
    _ = N ^ 3 * (N * V ^ 2) / Y ^ 4 := by field_simp [hY]
    _ = _ := by rw [h]; field_simp [hY]; ring

/-- The three abscissae from the two-torsion addition formula, with t = X/Y. -/
theorem translated_abscissae {N t : ℚ} (hN : N ≠ 0) (ht : t ≠ 0)
    (hm : t - 1 ≠ 0) (hp : t + 1 ≠ 0) :
    -(N ^ 2) / (N * t) = -N / t ∧
    N + 2 * N ^ 2 / (N * t - N) = N * (t + 1) / (t - 1) ∧
    -N + 2 * N ^ 2 / (N * t + N) = -N * (t - 1) / (t + 1) := by
  rw [show N * t - N = N * (t - 1) by ring, show N * t + N = N * (t + 1) by ring]
  constructor
  · field_simp [hN, ht]
  constructor <;> field_simp [hN, hm, hp] <;> ring

/-- On the even-height chart the gap contributes exactly one factor of two. -/
theorem even_height_gap {X Y : ℤ} (hY : Y % 2 = 1) (hH : (X + Y) % 4 = 0) :
    (X - Y) % 4 = 2 := by omega

/-- Pole depth on each signed abscissa after all rational cancellation. -/
theorem signed_depth {p : ℕ} [Fact p.Prime] {N A B : ℚ}
    (hN : N ≠ 0) (hA : A ≠ 0) (hB : B ≠ 0) :
    -padicValRat p (N * A / B) = padicValRat p B - padicValRat p N - padicValRat p A ∧
    -padicValRat p (-(N * A / B)) = padicValRat p B - padicValRat p N - padicValRat p A := by
  rw [padicValRat.neg, padicValRat.div (mul_ne_zero hN hA) hB, padicValRat.mul hN hA]
  omega

/-- Both dyadic pole depths are positive even integers in the power range. -/
theorem dyadic_poles {k : ℤ} (hk : 3 ≤ k) :
    2 ≤ k - k % 2 ∧ (k - k % 2) % 2 = 0 ∧
    2 ≤ k - 1 - (k + 1) % 2 ∧ (k - 1 - (k + 1) % 2) % 2 = 0 := by omega

/-- Each duplication adds two to the pole depth, ruling out torsion. -/
theorem doubling_at_pole {x N : ℚ} (hx : x ≠ 0) (hN : N ≠ 0)
    (pole : padicValRat 2 x < 0) (integral : 0 ≤ padicValRat 2 N) :
    padicValRat 2 ((x ^ 2 + N ^ 2) ^ 2 / (4 * x * (x ^ 2 - N ^ 2))) =
      padicValRat 2 x - 2 := by
  have hlt : padicValRat 2 (x ^ 2) < padicValRat 2 (N ^ 2) := by
    simp only [padicValRat.pow, Nat.cast_ofNat]; omega
  have hdiff : x ^ 2 - N ^ 2 ≠ 0 := by
    intro h
    exact hlt.ne (congrArg _ (sub_eq_zero.mp h))
  have hsum : x ^ 2 + N ^ 2 ≠ 0 := by positivity
  have hplus := padicValRat.add_eq_of_lt hsum (pow_ne_zero 2 hx) (pow_ne_zero 2 hN) hlt
  have hminus : padicValRat 2 (x ^ 2 - N ^ 2) = padicValRat 2 (x ^ 2) := by
    rw [sub_eq_add_neg] at hdiff ⊢
    exact padicValRat.add_eq_of_lt hdiff (pow_ne_zero 2 hx) (neg_ne_zero.mpr (pow_ne_zero 2 hN))
      (by simpa only [padicValRat.neg] using hlt)
  have htwo : padicValRat 2 (2 : ℚ) = 1 := padicValRat.self (by decide : 1 < 2)
  have hfour : padicValRat 2 (4 : ℚ) = 2 := by
    rw [show (4 : ℚ) = 2 ^ 2 by norm_num, padicValRat.pow, htwo]
    norm_num
  rw [padicValRat.div (pow_ne_zero 2 hsum) (mul_ne_zero (mul_ne_zero (by norm_num) hx) hdiff),
    padicValRat.pow, hplus, padicValRat.mul (mul_ne_zero (by norm_num) hx) hdiff,
    padicValRat.mul (by norm_num) hx, hfour, hminus, padicValRat.pow]
  omega

#print axioms marked_point
#print axioms translated_abscissae
#print axioms even_height_gap
#print axioms signed_depth
#print axioms dyadic_poles
#print axioms doubling_at_pole

end Beal.SummandGap
