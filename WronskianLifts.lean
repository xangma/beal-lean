import Mathlib.Tactic

/-! Arithmetic supporting the Wronskian layer reduction in WronskianLifts.md. -/
namespace Beal.WronskianLifts

/-- Cleared additivity and layer equations for the rows a,b,c = R z_i. -/
theorem row_offsets {X Y H a b c k : ℤ} (h : H = X + Y) (hh : H ≠ 0)
    (ha : X*a + Y*b = H*c) (hw : b - a = k*H) :
    c - a = k*Y ∧ c - b = -k*X := by
  constructor
  · apply mul_left_cancel₀ hh
    linear_combination -ha - a*h + Y*hw
  · apply mul_left_cancel₀ hh
    linear_combination -ha - b*h - X*hw

/-- In the block containing P, the other contributions are multiples of P.
The same holds for the entire reference block. -/
theorem forced_coordinate {P U x a b t : ℤ}
    (ha : P ∣ a - 3*U*x) (hb : P ∣ b) (ht : a - b = t) :
    3*U*x ≡ t [ZMOD P] := by
  apply Int.modEq_of_dvd
  rw [← ht, sub_right_comm]
  exact dvd_sub ha hb

/-- Exact compatibility for a change by kP at the sole large prime.
D = 0 includes the case where this block has no other coordinate. -/
theorem one_lift (D J k : ℤ) :
    (∃ t : ℤ, J ∣ t ∧ D ∣ t - 3*k) ↔ (Int.gcd D J : ℤ) ∣ 3*k := by
  constructor
  · rintro ⟨t, ht, hd⟩
    have h := dvd_sub ((Int.gcd_dvd_right D J).trans ht)
      ((Int.gcd_dvd_left D J).trans hd)
    simpa using h
  · rintro ⟨w, hw⟩
    refine ⟨J * (D.gcdB J * w), dvd_mul_right _ _, ?_⟩
    rw [hw, Int.gcd_eq_gcd_ab]
    exact ⟨-D.gcdA J * w, by ring⟩

/-- If other blocks can only translate by multiples of J, and the small
coordinates in this block generate h/U, the exact change in the retained
coordinate is measured by a gcd after clearing the denominators. -/
theorem lift_period {P U m h J x : ℤ} :
    (∃ a b : ℤ, P * U * (J * a) = m * U * x + P * h * b) ↔
      (P * (Int.gcd (U * J) h : ℤ)) ∣ m * U * x := by
  constructor
  · rintro ⟨a, b, eq⟩
    have ha := dvd_mul_of_dvd_left (Int.gcd_dvd_left (U * J) h) a
    have hb := dvd_mul_of_dvd_left (Int.gcd_dvd_right (U * J) h) b
    rw [show m * U * x = P * (U * J * a - h * b) by linear_combination -eq]
    exact mul_dvd_mul_left _ (dvd_sub ha hb)
  · rintro ⟨v, hv⟩
    refine ⟨(U * J).gcdA h * v, -(U * J).gcdB h * v, ?_⟩
    rw [hv, Int.gcd_eq_gcd_ab]
    ring

/-- A tie or improvement over a known first-layer upper bound must have
layer index at most that bound in units of the real minimum. -/
theorem competing_layer {j m lower upper : ℚ} (hm : 0 < m)
    (hl : j*m ≤ lower) (hu : lower ≤ upper) : j ≤ upper / m :=
  (le_div_iff₀ hm).mpr (hl.trans hu)

end Beal.WronskianLifts
