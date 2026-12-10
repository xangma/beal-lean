import Mathlib.Tactic

namespace Beal.CompanionGapDenominators

/-- The translated degree-two abscissa minus either nonzero branch value. -/
theorem quotient_square {F : Type*} [CommRing F] (u a k : F) :
    u^2 + a*u + k^2 - u*(a+2*k) = (u-k)^2 := by ring

/-- Numerators of the three abscissae after substituting x/N = -z. -/
theorem quotient_numerators {F : Type*} [CommRing F] (z : F) :
    (-z)^2-1 = -(1-z^2) ∧
    (1-z)^2-3*(1-z)+2 = z*(1+z) ∧
    (-1-z)^2+3*(-1-z)+2 = -z*(1-z) := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- The squared-root differences on the conjugate-pair model. -/
theorem imaginary_pair {F : Type*} [CommRing F] (t s i : F) (hi : i^2 = -1) :
    (t^2-s^2)-(t+i*s)^2 = -2*i*t*s ∧
    (t+i*s)^2-(t-i*s)^2 = 4*i*t*s := by
  constructor
  · linear_combination -s^2 * hi
  · ring

/-- Twice the first squared-root difference, with the signs cleared of halves. -/
theorem real_pair {F : Type*} [CommRing F] (t s k : F) (hk : k^2 = 2) :
    2*s*(t+s)-(2*t+k*(t-s))^2 = -2*(3+2*k)*t*(t-s) ∧
    (3+2*k)*(3-2*k) = 1 := by
  constructor
  · linear_combination -(t-s)^2 * hk
  · linear_combination -4 * hk

end Beal.CompanionGapDenominators

#print axioms Beal.CompanionGapDenominators.quotient_square
#print axioms Beal.CompanionGapDenominators.quotient_numerators
#print axioms Beal.CompanionGapDenominators.imaginary_pair
#print axioms Beal.CompanionGapDenominators.real_pair
