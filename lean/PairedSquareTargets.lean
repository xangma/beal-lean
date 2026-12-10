import Std

namespace Beal.PairedSquareTargets

variable {R : Type} [Lean.Grind.CommRing R]

/-- On the double root for a vanishing first input, translate x to -τh + u.
    The coefficient of u² in the translated cubic is -τh. -/
theorem tangent_first (u τ h c j : R) (hs : h^2 = c*j) :
    (u-τ*h)*((u-τ*h)^2 + 2*τ*h*(u-τ*h) + τ^2*c*j)
      = u^2*(u-τ*h) := by grind

/-- The other two specializations are the node at the second input and
    the good cubic when the square root vanishes. -/
theorem tangent_second_and_square_side (x τ h c j : R) :
    x*(x^2+2*τ*h*x+τ^2*c*0) = x^2*(x+2*τ*h) ∧
    x*(x^2+2*τ*0*x+τ^2*c*j) = x^3+τ^2*c*j*x := by
  constructor <;> grind

/-- Numerators and denominators of the second j-map in both possible input
    orders, using the signed parameter from the first curve. -/
theorem exchanged_j_coordinates (u v w : R) (hs : u+v+w = 0) :
    ((4*u+w)^3 = (3*u-v)^3 ∧ u*w^2 = u*(u+v)^2) ∧
    ((4*w+u)^3 + (3*u+4*v)^3 = (0 : R) ∧ w*u^2+(u+v)*u^2 = 0) := by
  have hw : w = -(u+v) := by grind
  rw [hw]
  constructor <;> constructor <;> grind

#print axioms tangent_first
#print axioms tangent_second_and_square_side
#print axioms exchanged_j_coordinates

end Beal.PairedSquareTargets
