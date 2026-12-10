import Std

namespace Beal.FourthPowerAndSquare

/-- Signed half factors for a difference of squares. -/
theorem half_product (x y : Int) : (x+y)*(x-y) = x^2-y^2 := by grind

/-- Both coordinates recovered from the odd cube factors, including a negative factor. -/
theorem odd_cubic_factors (l j : Int) :
    (l+j)^3+(l-j)^3 = 2*l*(l^2+3*j^2) ∧
    (l+j)^3-(l-j)^3 = 2*j*(3*l^2+j^2) := by constructor <;> grind

/-- Clearing the two halves gives the original signed cubic difference. -/
theorem even_cube_converse (u v : Int) :
    (v^3+2*u^3)^2-(v^3-2*u^3)^2 = (2*u*v)^3 := by grind

#print axioms half_product
#print axioms odd_cubic_factors
#print axioms even_cube_converse

end Beal.FourthPowerAndSquare
