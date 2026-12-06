import Std

namespace Beal.SharedPrimeGauss

variable {R : Type} [Lean.Grind.CommRing R]

/-- Clearing the rational denominator in the norm-square descent. -/
theorem norm_square (g h k : R) (hn : g*h = k^2) :
    (g+k)^2 = g*(g+h+2*k) := by grind

/-- The two conjugates at 7 give four times the homogeneous cofactor. -/
theorem gauss_seven (a b : R) :
    ((a-b)*(2*a^2+3*a*b+2*b^2))^2 + 7*(a*b*(a+b))^2 =
      4*(a^6+a^5*b+a^4*b^2+a^3*b^3+a^2*b^4+a*b^5+b^6) := by grind

/-- A rational unit square modulo 8 in the algebra with t² = t+k.
    The t-coordinate of the square is 2xy+y². -/
theorem dyadic_unit_squares : ∀ k r : Fin 8, r.val % 2 = 1 →
    ((∃ x y : Fin 8, (2*x.val*y.val + y.val^2) % 8 = 0 ∧
      (x.val^2 + k.val*y.val^2) % 8 = r.val) ↔
      (r.val = 1 ∨ (k.val % 2 = 1 ∧ r.val = 5))) := by decide

#print axioms norm_square
#print axioms gauss_seven
#print axioms dyadic_unit_squares

end Beal.SharedPrimeGauss
