import Std

namespace Beal.MarkedTenSquare

/-- The marked map in shifted homogeneous coordinates, with signed inputs. -/
theorem square_target_numerator (m n : Int) :
    m^5 * (m - 4*n) + 64*n^5*(m+n) =
      (m^2+4*n^2) * (m^2-2*m*n-4*n^2)^2 := by grind

/-- Even m cancels the complete visible factor 64 on the even-input side
when n is odd. The remaining factor n⁵(2k+n) is odd. -/
theorem even_parameter_content (k n : Int) :
    (2*k)^5 * (2*k - 4*n) = 64 * (k^5 * (k-2*n)) := by grind

/-- Neither quadratic factor vanishes on a primitive pair modulo three. -/
theorem unit_target_at_three : ∀ a b : Fin 3, (a.val ≠ 0 ∨ b.val ≠ 0) →
    let m : Int := a.val
    let n : Int := b.val
    (m^2+4*n^2) % 3 ≠ 0 ∧ (m^2-2*m*n-4*n^2) % 3 ≠ 0 := by decide

/-- If m and the square root are odd, the conic determines exactly
which parity of n is possible for content 5^d, d in {0,1}. -/
theorem conic_parity : ∀ m n h : Fin 8, ∀ d : Fin 2,
    m.val % 2 = 1 → h.val % 2 = 1 →
    (m.val^2+4*n.val^2) % 8 = (5^d.val*h.val^2) % 8 →
    n.val % 2 = d.val := by decide

/-- Common odd prime divisors of the two quadratics must divide 5n.
At m=-n modulo five the second quadratic is a unit. -/
theorem common_factor_identities (m n : Int) :
    (6*n-m)*(m^2+4*n^2) + (m-4*n)*(m^2-2*m*n-4*n^2) = 40*n^3 ∧
    m^2-2*m*n-4*n^2 = (m+n)*(m-3*n)-n^2 := by constructor <;> grind

/-- After cancellation at five the first factor is a sum of squares.
The final substitution produces the fourth power in the primitive equation. -/
theorem factor_after_five (c d u : Int) :
    (c+4*d)^2+4*(c-d)^2 = 5*(c^2+4*d^2) ∧
    c^2+4*(2*u^2)^2 = c^2+(2*u)^4 := by constructor <;> grind

#print axioms square_target_numerator
#print axioms even_parameter_content
#print axioms unit_target_at_three
#print axioms conic_parity
#print axioms common_factor_identities
#print axioms factor_after_five

end Beal.MarkedTenSquare
