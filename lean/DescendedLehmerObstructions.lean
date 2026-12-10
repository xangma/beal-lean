import Std

namespace Beal.DescendedLehmerObstructions

variable {R : Type} [Lean.Grind.CommRing R]

/-- Subtract the signed Lehmer factors with both denominators retained. -/
theorem cofactor_difference_numerator (a b : R) (m : Nat) :
    (a^(m+1)+b^(m+1))*(a-b) - (a^(m+1)-b^(m+1))*(a+b) =
      -2*a*b*(a^m-b^m) := by
  simp only [Lean.Grind.Semiring.pow_succ]
  grind

/-- The signed roots can be compared even if they lie on opposite sides of zero. -/
theorem short_signed_roots (c h j : Int) (hh : h*h < c) (hj : j*j < c) :
    (h-j)*(h-j) < 4*c := by
  have hsum : 0 ≤ (h+j)*(h+j) := by
    simpa [Int.pow_succ] using Int.sq_nonneg (h+j)
  have hid : (h-j)*(h-j)+(h+j)*(h+j) = 2*(h*h) + 2*(j*j) := by grind
  omega

/-- Multiplication of the squared units and the linear combination from the norm. -/
theorem first_order_identities (l m p x y : R) :
    (1+p*x)*(1+p*y) = 1+p*(x+y)+p^2*x*y ∧
    l*(1+p*x)+m*(1+p*y)-(l+m) = p*(l*x+m*y) := by
  constructor <;> grind

#print axioms cofactor_difference_numerator
#print axioms short_signed_roots
#print axioms first_order_identities

end Beal.DescendedLehmerObstructions
