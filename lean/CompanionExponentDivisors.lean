import Std

namespace Beal.CompanionExponentDivisors

variable {R : Type} [Lean.Grind.CommRing R]

/-- The signed quadratic norm before division of the numerator by two. -/
theorem signed_norm (f g x y s root : R) (hs : root^2 = s*f*g) :
    (f*x+y*root)*(f*x-y*root) = f*(f*x^2-s*g*y^2) := by grind

/-- Equality of truncated depths fixes the untruncated depth below the cutoff. -/
theorem recover_depth {w d a : Nat} (ht : min w (a+1) = min d (a+1))
    (hw : w ≤ a) : d = w := by omega

/-- The norm of the Gaussian seed shared by all the local prescriptions. -/
theorem norm_seventeen (f g : R) :
    (f^2-g^2-8*f*g)^2 + (4*(f^2-g^2)+2*f*g)^2 = 17*(f^2+g^2)^2 := by grind

#print axioms signed_norm
#print axioms recover_depth
#print axioms norm_seventeen

end Beal.CompanionExponentDivisors
