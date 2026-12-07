import Mathlib.Tactic

namespace Beal.ExtractedHeightGap

/-- Odd trace (a^(2k+1)+b^(2k+1))/(a+b), with t=(a+b)^2, n=a*b. -/
def oddTrace {R : Type*} [CommRing R] (t n : R) : ℕ → R
  | 0 => 1
  | 1 => t-3*n
  | k+2 => (t-2*n)*oddTrace t n (k+1)-n^2*oddTrace t n k

theorem trace_factor {R : Type*} [CommRing R] (a b : R) (k : ℕ) :
    (a+b)*oddTrace ((a+b)^2) (a*b) k = a^(2*k+1)+b^(2*k+1) := by
  induction k using Nat.twoStepInduction with
  | zero => simp [oddTrace]
  | one => norm_num [oddTrace]; ring
  | more k hk hk1 =>
    rw [oddTrace, mul_sub, mul_left_comm (a+b), mul_left_comm (a+b), hk1, hk]
    rw [show 2*(k+2)+1 = (2*k+1)+4 by omega,
        show 2*(k+1)+1 = (2*k+1)+2 by omega]
    simp only [pow_add]
    ring

theorem odd_trace_mod_eight (k : ℕ) : oddTrace (4 : ZMod 8) 1 k = 1 := by
  induction k using Nat.twoStepInduction with
  | zero => rfl
  | one => decide
  | more k hk hk1 => rw [oddTrace, hk, hk1]; decide

theorem sign_classes : ∀ p w : ZMod 8, w.val % 2 = 1 →
    ((p*w^2 = 1) ↔ p=1) ∧ ((-p*w^2 = 1) ↔ p=7) := by decide

theorem product_square_class (l m c h u v w d : ℤ) (k : ℕ) :
    (l*v^2)*(m*u^2)*c^(2*k+1)*(h*(d*w^2)) =
    (l*m*c*h)*d*(v*u*c^k*w)^2 := by
  rw [show 2*k+1 = k*2+1 by omega, pow_succ c (k*2), pow_mul c k 2]
  ring

theorem dyadic_obstruction {p : ℤ} (hp : 2<p) (k : ℤ) : ¬ p ∣ p*k-2 := by
  intro hd
  have h : p ∣ 2 := by
    have hdiff := dvd_sub (dvd_mul_right p k) hd
    simpa using hdiff
  exact (not_le_of_gt hp) (Int.le_of_dvd (by decide) h)

end Beal.ExtractedHeightGap

#print axioms Beal.ExtractedHeightGap.trace_factor
#print axioms Beal.ExtractedHeightGap.odd_trace_mod_eight
#print axioms Beal.ExtractedHeightGap.sign_classes
#print axioms Beal.ExtractedHeightGap.product_square_class
#print axioms Beal.ExtractedHeightGap.dyadic_obstruction
