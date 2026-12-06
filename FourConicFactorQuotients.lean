import Std

namespace Beal.FourConicFactorQuotients

variable {R : Type} [Lean.Grind.CommRing R]

/-- Norm pairs and the relation between their two ratios, with denominators cleared. -/
theorem conic_factor_identities (u v w : R) (conic : u^2 + v^2 = w^2) :
    (w+v)*(w-v) = u^2 ∧ (w+u)*(w-u) = v^2 ∧
    v*(w+v+u) = (w+u)*(w+v-u) := by
  constructor
  · grind
  · constructor <;> grind

/-- The two lifted involutions preserve the homogeneous equation on the powered coordinates. -/
theorem signed_branch_symmetries (a b c d : R) :
    ((-a+b)*d - (-a-b)*c = (a+b)*c-(a-b)*d) ∧
    ((b+a)*(-c) - (b-a)*d = -((a+b)*c-(a-b)*d)) := by
  constructor <;> grind

/-- Riemann–Hurwitz when each nonidentity element has two fixed points. -/
theorem quotient_genus_product (g h d : Int)
    (rh : 2*g-2 = d*(2*h-2) + 2*(d-1)) : g = d*h := by grind

end Beal.FourConicFactorQuotients
