import Mathlib.Tactic

namespace Beal.JointRemainderTraces

/-- Replace a changing fourth-free coefficient B k² and root y by
the fixed square class B and its actual square coordinate k y². -/
theorem absorb_square {R : Type*} [CommRing R] (B k y C ε w : R)
    (hw : w^2 = -ε*C*B) :
    (k*w)^2 = -ε*C*(B*k^2) ∧ (C*y^2)*(k*w) = C*(k*y^2)*w := by
  rw [mul_pow, hw]
  constructor <;> ring

/-- Either sign on the first (cubic) input of the mixed comparison. -/
theorem cubic_input {R : Type*} [CommRing R] (a c z : R) :
    a*(c*z^2)^3 = (a*c^3)*z^6 ∧ a*(-c*z^2)^3 = -((a*c^3)*z^6) := by
  constructor <;> ring

/-- Scaling a 2 x 2 matrix does not change the cleared projective trace. -/
theorem scalar {R : Type*} [CommRing R] (a b c d k : R) :
    (k*a+k*d)^2 * (a*d-b*c) =
      (a+d)^2 * ((k*a)*(k*d)-(k*b)*(k*c)) := by ring

/-- For D = μ Frob at an inert prime, det D = 2q and
tr(D²) = -2 χ_{-2}(q) t_{q²}. -/
theorem inert {R : Type*} [CommRing R] (a b c d q χ t : R)
    (det : a*d-b*c = 2*q)
    (sq : (a*a+b*c)+(c*b+d*d) = -2*χ*t) :
    (a+d)^2 = 2*(2*q-χ*t) := by
  linear_combination 2*det + sq

/-- A degree-two endomorphism cannot have scalar action at large labels. -/
theorem degree_two {m p : ℤ} (h : m^2 ≤ 8) (hp : p > 8) : ¬ p ∣ m^2-8 := by
  have hm : -2 ≤ m ∧ m ≤ 2 := by constructor <;> nlinarith
  obtain ⟨lo, hi⟩ := hm
  have lt : m^2 < 8 := by interval_cases m <;> decide
  intro hd
  have ha := Int.le_of_dvd (show 0 < -(m^2-8) by omega) (dvd_neg.mpr hd)
  nlinarith [sq_nonneg m]

/-- The same two parameters give both odd roots and the controlled difference.
Specializing N to zero makes the power term vanish modulo a test prime. -/
theorem common_point {R : Type*} [CommRing R] (M N k : R) (d : ℕ) :
    (M^d + k*N^d)^2 - (M^d - k*N^d)^2 = 4*k*(M*N)^d := by
  rw [mul_pow]
  ring

#print axioms absorb_square
#print axioms cubic_input
#print axioms scalar
#print axioms inert
#print axioms degree_two
#print axioms common_point

end Beal.JointRemainderTraces
