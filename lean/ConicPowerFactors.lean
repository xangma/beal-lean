import Std

namespace Beal.ConicPowerFactors

variable {R : Type} [Lean.Grind.CommRing R]

/-- The branch fields of the three rational quadratic coordinate forms. -/
theorem coordinate_discriminants (f g c x y z : R)
    (conic : f*x^2+g*y^2 = c*z^2) :
    (-2*g*y)^2-4*x*(-f*g*x) = (2*z)^2*g*c ∧
    (2*f*x)^2-4*y*(-f*g*y) = (2*z)^2*f*c ∧
    -(4*z*(f*g*z)) = -(2*z)^2*f*g := by
  constructor
  · grind
  · constructor <;> grind

/-- The two tangent values at an omitted coordinate, with signed coefficients. -/
theorem tangent_product (a b c x y z l : R)
    (conic : a*x^2 + b*y^2 + c*z^2 = 0) (root : l^2 = -(b*c)) :
    (b*y+l*z)*(b*y-l*z) = -(a*b)*x^2 := by grind

/-- Both affine quadratic equations before division by the square of the same tangent. -/
theorem chart_quadratics (a b x y z l : R)
    (prod : (b*y+l*z)*(b*y-l*z) = -(a*b)*x^2) :
    (b*y+l*z)^2 - a*b*x^2 = 2*b*y*(b*y+l*z) ∧
    (b*y+l*z)^2 + a*b*x^2 = 2*l*z*(b*y+l*z) := by
  constructor <;> grind

/-- Recover the same projective point in all three coordinates, without division. -/
theorem chart_reconstruction (a b c t l : R) (root : l^2 = -(b*c)) :
    a*(2*b*l*t)^2 + b*(l*(1-a*b*t^2))^2 + c*(b*(1+a*b*t^2))^2 = 0 := by
  grind

/-- The first-order coefficient used at all three CRT primes, for arbitrary exponent. -/
theorem power_at_one (x : Int) (n : Nat) :
    ∃ k : Int, (1+x)^n = 1+(n : Int)*x+x^2*k := by
  induction n with
  | zero => exact ⟨0, by grind⟩
  | succ n ih =>
    obtain ⟨k, hk⟩ := ih
    exact ⟨(n : Int)+k*(1+x), by rw [Int.pow_succ, hk]; grind⟩

/-- The reciprocal bound for sorted indices, after clearing positive denominators. -/
theorem reciprocal_majorant {a₀ a b c : Nat} (ha : a₀ ≤ a) (hc : b ≤ c) :
    a₀*(a*b+a*c+b*c) ≤ a*b*c+2*a₀*a*c := by
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hc
  have h : (a₀+i)*b*(b+j)+2*a₀*(a₀+i)*(b+j) =
      a₀*((a₀+i)*b+(a₀+i)*(b+j)+b*(b+j)) + i*b*(b+j)+a₀*(a₀+i)*j := by grind
  rw [h]
  omega

/-- At K=7/2 and median index at least 56 the strict height bound is H<D^28. -/
theorem seven_halves_height {H R D : Nat} (h : H^2 ≤ R^7)
    (hRad : R^56 < D^28 * H^15) : H < D^28 := by
  have hh : H^16 ≤ R^56 := by
    simpa only [← Nat.pow_mul] using Nat.pow_le_pow_left h 8
  have bound := Nat.lt_of_le_of_lt hh hRad
  rw [show H^16 = H * H^15 by rw [Nat.pow_succ, Nat.mul_comm]] at bound
  by_cases ok : H < D^28
  · exact ok
  · exact False.elim ((Nat.not_le_of_gt bound)
      (Nat.mul_le_mul_right (H^15) (Nat.le_of_not_gt ok)))

/-- Primitive neighboring-square control once k is a positive even integer. -/
theorem neighboring_squares (k : Int) : (k-1)^2+4*k = (k+1)^2 := by grind

#print axioms coordinate_discriminants
#print axioms tangent_product
#print axioms chart_quadratics
#print axioms chart_reconstruction
#print axioms power_at_one
#print axioms reciprocal_majorant
#print axioms seven_halves_height
#print axioms neighboring_squares

end Beal.ConicPowerFactors
