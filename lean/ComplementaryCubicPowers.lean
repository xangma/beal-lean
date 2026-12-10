import Std

namespace Beal.ComplementaryCubicPowers

def norm (x y z : Int) := x^3 + 2*y^3 + 4*z^3 - 6*x*y*z

/-- The square of an arbitrary integral element in the pure cubic power basis. -/
theorem square_norm (x y z : Int) :
    norm (x^2+4*y*z) (2*x*y+2*z^2) (y^2+2*x*z) = (norm x y z)^2 := by
  unfold norm
  grind

/-- Multiplication by the positive unit θ−1 preserves the norm. -/
theorem unit_norm (a b c : Int) :
    norm (2*c-a) (a-b) (b-c) = norm a b c := by unfold norm; grind

/-- The entire opposite norm in the trivial positive unit square class. -/
theorem split_sextics (r s : Int) :
    (r*(r^3-16*s^3))^3 - 2*(4*s*(r^3+2*s^3))^3 =
    (r^6+32*s^6)*(r^6-176*r^3*s^3-32*s^6) := by grind

/-- Write R=r³ and S=s³. Both signed products use the same two factors. -/
theorem sum_and_difference (R S : Int) :
    (R^2+32*S^2) + (R^2-176*R*S-32*S^2) = 2*R*(R-88*S) ∧
    (R^2+32*S^2) - (R^2-176*R*S-32*S^2) = 16*S*(11*R+4*S) := by
  constructor <;> grind

#print axioms square_norm
#print axioms unit_norm
#print axioms split_sextics
#print axioms sum_and_difference

end Beal.ComplementaryCubicPowers
