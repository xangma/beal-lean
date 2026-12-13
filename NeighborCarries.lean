import Mathlib.Tactic

namespace Beal.NeighborCarries

/-- The complementary division has quotient d-1-q and complementary
remainder whenever the first remainder is strictly between 0 and H. -/
theorem complement {d h H q l : ℤ} (hdiv : d*h=q*H+l) (lo : 0<l) (hi : l<H) :
    d*(H-h)=(d-1-q)*H+(H-l) ∧ 0<H-l ∧ H-l<H := by
  refine ⟨?_, by omega, by omega⟩
  linear_combination -hdiv

theorem compose {d e h H q l r n : ℤ}
    (h1 : d*h=q*H+l) (h2 : e*l=r*H+n) :
    (e*d)*h=(e*q+r)*H+n := by
  linear_combination e*h1+h2

/-- Determinant between two rows in the ordinary unimodular frame. -/
theorem cross {X Y x y : ℤ} (seed : x*Y-y*X=1) (a b c d : ℤ) :
    (a*x-b*X)*(c*y-d*Y)-(a*y-b*Y)*(c*x-d*X)=b*c-a*d := by
  linear_combination (b*c-a*d)*seed

/-- A fixed complementary pair of zero positions forces the three
successive depth multipliers to equal one in the residue field. -/
theorem fixed_positions {K : Type*} [Field K] {A B C D : K}
    (hd : D ≠ 0) (ha : D*A=D) (hb : D*B=D) (hc : D*C=D)
    (r s u : ℕ) (add : A^r+B^s=C^u) : False := by
  have h (z : K) (hz : D*z=D) : z=1 := mul_left_cancel₀ hd (by simpa using hz)
  rw [h A ha, h B hb, h C hc, one_pow, one_pow, one_pow] at add
  exact one_ne_zero (add_left_cancel (show (1:K)+1=1+0 by simpa only [add_zero] using add))

end Beal.NeighborCarries
