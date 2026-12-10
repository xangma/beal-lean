import Std

namespace Beal.HeightBaseFrobenius

variable {R : Type} [Lean.Grind.CommRing R]

/-- In the ring modulo the entire odd base, multiply the squared cofactor residue by 4L. -/
theorem odd_norm_residue (L V : R) (k : Nat) (hv : V = (4*L)^k) :
    4*(L*V^2) = (4*L)^(2*k+1) := by
  rw [hv, show 2*k+1 = (k+k)+1 by omega, Lean.Grind.Semiring.pow_succ (4*L) (k+k),
    Lean.Grind.Semiring.pow_add (4*L) k k]
  grind

/-- The conjugate local equation and the rational norm give the selected dyadic digit. -/
theorem selected_dyadic_digit (h x n a b : R)
    (conjugate : h*x+4*b=0) (norm : a+b=h*n) :
    h*(-2*(4*n+x)) = -8*a := by grind

/-- The additional power residue at a complementary prime from the actual norm. -/
theorem complementary_norm_residue (L M h j : R) (p : Nat)
    (norm : (L+M)^p = L*(h^p)^2+M*(j^p)^2) (same : h^p = j^p) :
    (L+M)^p = (L+M)*(h^p)^2 := by
  rw [← same] at norm
  grind

#print axioms odd_norm_residue
#print axioms selected_dyadic_digit
#print axioms complementary_norm_residue

end Beal.HeightBaseFrobenius
