import Mathlib.Tactic

namespace Beal.CubicCollisions

private theorem zero_minor {X Y a b p q : ℤ} (bez : p*X+q*Y=1)
    (det : a*Y-b*X=0) : ∃ n : ℤ, a=n*X ∧ b=n*Y := by
  refine ⟨p*a+q*b, ?_, ?_⟩
  · linear_combination -a * bez + q * det
  · linear_combination -b * bez - p * det

/-- The two oriented short lattice tests after clearing the denominator.
Use again with a and b swapped for the inverse orientations. -/
theorem oriented {X Y a b p q : ℤ} (hx : 0 < X) (hy : 0 < Y)
    (bez : p*X+q*Y=1) (ha : 0 < a) (hb : 0 < b)
    (ua : a < X+Y) (ub : b < X+Y) :
    ((X^2+X*Y+Y^2 ∣ a*Y-b*X) → a=X ∧ b=Y) ∧
    ¬ (X^2+X*Y+Y^2 ∣ a*Y+b*X) := by
  have hG : 0 < X^2+X*Y+Y^2 := by positivity
  have ay := mul_lt_mul_of_pos_right ua hy
  have bx := mul_lt_mul_of_pos_right ub hx
  have pa := mul_pos ha hy
  have pb := mul_pos hb hx
  constructor
  · rintro ⟨k,hk⟩
    have h0 : k=0 := by
      by_contra hn
      rcases lt_or_gt_of_ne hn with h|h
      · nlinarith [mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) hG.le]
      · nlinarith [mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) hG.le]
    rw [h0, mul_zero] at hk
    obtain ⟨n,h1,h2⟩ := zero_minor bez hk
    have hn : n=1 := by
      by_contra h
      rcases lt_or_gt_of_ne h with h|h
      · nlinarith [mul_nonpos_of_nonpos_of_nonneg (show n ≤ 0 by omega) hx.le]
      · nlinarith [mul_le_mul_of_nonneg_right (show 2 ≤ n by omega) (add_pos hx hy).le]
    subst n; simpa only [one_mul] using And.intro h1 h2
  · rintro ⟨k,hk⟩
    have h1 : k=1 := by
      by_contra hn
      rcases lt_or_gt_of_ne hn with h|h
      · nlinarith [mul_nonpos_of_nonneg_of_nonpos hG.le (show k ≤ 0 by omega)]
      · nlinarith [mul_le_mul_of_nonneg_left (show 2 ≤ k by omega) hG.le]
    rw [h1, mul_one] at hk
    obtain ⟨n,hn,hm⟩ := zero_minor (a:=a-Y) (b:=X+Y-b) bez (by linarith)
    by_cases h : n ≤ 0
    · nlinarith [mul_nonpos_of_nonpos_of_nonneg h hy.le]
    · nlinarith [mul_le_mul_of_nonneg_right (show 1 ≤ n by omega) hx.le]

end Beal.CubicCollisions
