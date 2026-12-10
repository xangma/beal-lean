import Mathlib.Tactic

namespace Beal.SquareSummandThree

/-- Write the signed roots as B+v, B, B+λv to recover the primitive ratio. -/
theorem cross_ratio_progression {F : Type*} [CommRing F] (b v l : F) :
    (b + v)^2 + (b + l*v)^2 - 2*b^2 =
      v*(2*b*(1+l) + (1+l^2)*v) := by ring

theorem recovered_ratio {F : Type*} [Field F] {b v l Y : F}
    (hv : v ≠ 0) (h : (b+v)^2 + (b+l*v)^2 = 2*b^2)
    (hy : Y = b^2 - (b+v)^2) :
    4*l*(l-1)*(l+1)*b^2 = (1+l^2)^2 * Y := by
  have hz : v*(2*b*(1+l) + (1+l^2)*v) = 0 := by
    rw [← cross_ratio_progression, h, sub_self]
  have hb := (mul_eq_zero.mp hz).resolve_left hv
  rw [hy]
  linear_combination (2*b*(l-1)*l + (1+l^2)*v) * hb

/-- The reference coefficient is the signed half-sum of the endpoints. -/
theorem endpoint_product {F : Type*} [CommRing F] {a b c d : F}
    (h : a^2+c^2=2*b^2) (hd : a+c = -2*d) (h2 : IsUnit (2 : F)) :
    a*c = 2*d^2-b^2 := by
  apply h2.mul_left_cancel
  linear_combination (a+c-2*d) * hd - h

/-- After extracting the same twist the perturbation is divisible by t. -/
theorem reference_difference {F : Type*} [CommRing F] (x t : F) :
    (x-t)*(x^2+2*x+2-t^2) - x*(x^2+2*x+2) =
       -t*(x^2+(t+2)*x+2-t^2) := by ring

/-- The flex used for the common integral good model of the two curves. -/
theorem flex_polynomial {F : Type*} [CommRing F] (r : F) :
    4*(r^3+2*r^2+2*r)*(2+3*r) - (3*r^2+4*r+2)^2 =
      3*r^4+8*r^3+12*r^2-4 := by ring

#print axioms cross_ratio_progression
#print axioms recovered_ratio
#print axioms endpoint_product
#print axioms reference_difference
#print axioms flex_polynomial

end Beal.SquareSummandThree
