import Mathlib.Tactic

namespace Beal.SimultaneousBinomial

/-- At fourth-root depth three the scaled correction reduces to y+y² at 2. -/
theorem fourth_correction (y : ℤ) :
    (1+2*y)^4 - 1 = 8*(y+y^2+2*(y^2+2*y^3+y^4)) := by ring

/-- Cancellation of the root in the determinant. R measures the overlap
at the real place, M the bound on the auxiliary pair (including costs). -/
theorem real_overlap (V Q A B w T M R : ℝ)
    (hw : 0 ≤ w) (hr : 0 ≤ R)
    (hQ : w*|Q| ≤ T) (hB : w*|B| ≤ M)
    (hV : R*|V-w*Q| ≤ T) (hA : R*|A-w*B| ≤ M) :
    w*R*|V*B-Q*A| ≤ 2*T*M := by
  have hid : V*B-Q*A = (V-w*Q)*B-Q*(A-w*B) := by ring
  rw [hid]
  have h₁ := abs_sub ((V-w*Q)*B) (Q*(A-w*B))
  rw [abs_mul, abs_mul] at h₁
  have h₂ := mul_le_mul hV hB (by positivity) (show 0 ≤ T by exact le_trans (by positivity) hQ)
  have h₃ := mul_le_mul hQ hA (by positivity) (show 0 ≤ T by exact le_trans (by positivity) hQ)
  linarith only [mul_le_mul_of_nonneg_left h₁ (mul_nonneg hw hr), h₂, h₃]

/-- The first diagonal approximant started at the given fraction.
X and Y are the two signed companion terms. -/
theorem first_step (V Q X Y k : ℤ) :
    V*(Q*((k+1)*X+(k-1)*Y)) - Q*(V*((k-1)*X+(k+1)*Y)) =
      2*V*Q*(X-Y) := by ring

/-- The determinant test cannot give a strict gain for any seed with
M ≥ T and F ≥ T^k. G includes both possible cross factors. -/
theorem full_seed (w G I T M F K : ℝ) (k n : ℕ)
    (hi : 0 ≤ I)
    (ht : 1 ≤ T) (hm : T ≤ M) (hf : T^k ≤ F)
    (hK : 1 ≤ K) (hk : (k : ℝ) ≤ K) (hn : 1 ≤ n)
    (hcredit : w*G ≤ T^2) (hcap : I ≤ k*T^k) :
    w*G*I ≤ 2*T*M*(K*F)^n := by
  have ht' : 0 ≤ T := by linarith
  have hfone : 1 ≤ F := le_trans (one_le_pow₀ ht) hf
  have hkf : 1 ≤ K*F := one_le_mul_of_one_le_of_one_le hK hfone
  have hstep : K*F ≤ (K*F)^n := by
    simpa using pow_le_pow_right₀ hkf hn
  calc
    w*G*I ≤ T^2*(k*T^k) := mul_le_mul hcredit hcap hi (sq_nonneg T)
    _ ≤ (2*T*M)*(K*F) := by
      apply mul_le_mul _ _ (by positivity) (by have : 0 ≤ M := ht'.trans hm; positivity)
      · nlinarith [mul_le_mul_of_nonneg_left hm ht']
      · gcongr
    _ ≤ _ := mul_le_mul_of_nonneg_left hstep (by have : 0 ≤ M := ht'.trans hm; positivity)

/-- Logarithmic necessary condition for the strict comparison test.
i is log overlap, s log seed precision, t log target size, l log(k/κ),
c the log cost after dividing out T. -/
theorem seed_threshold (k n i s t l c : ℝ) (hk : 1 ≤ k)
    (hcap : i ≤ k*t+l) (hseed : i ≤ (2*n+1)*s) (hwin : t+c < i) :
    k*c-l < (2*n+1)*(k-1)*s := by
  linarith only [hcap, mul_le_mul_of_nonneg_left hseed (sub_nonneg.mpr hk),
    mul_lt_mul_of_pos_left hwin (show 0 < k by linarith)]

/-- With a=kn, g=λ^k and D the prescribed product, the area threshold on a certified
size bound M already pays at least S^((a+1)/2) after the credits. -/
theorem area_cost (M S w D l : ℝ) (a : ℕ)
    (hs : 0 ≤ S) (hw : 0 ≤ w) (hd : 0 ≤ D) (hl : 0 ≤ l)
    (ha : 1 ≤ a) (hroot : l ≤ w*D)
    (harea : w*D*l*S ≤ M^2) :
    (w*D*l^a)^2*S^(a+1) ≤ (M^2)^(a+1) := by
  have hp := pow_le_pow_left₀ hl hroot (a-1)
  calc
    (w*D*l^a)^2*S^(a+1) = ((w*D)^2*l^(a+1)*S^(a+1))*l^(a-1) := by
      have hx : l^(a+1)*l^(a-1) = (l^a)^2 := by
        rw [← pow_add, ← pow_mul, show a+1+(a-1) = a*2 by omega]
      rw [mul_pow (w*D) _ 2, ← hx]
      ring
    _ ≤ ((w*D)^2*l^(a+1)*S^(a+1))*(w*D)^(a-1) := by
      exact mul_le_mul_of_nonneg_left hp (by positivity)
    _ = (w*D*l*S)^(a+1) := by
      have hx : (w*D)^2*(w*D)^(a-1) = (w*D)^(a+1) := by
        rw [← pow_add, show 2+(a-1) = a+1 by omega]
      rw [mul_pow (w*D*l) S, mul_pow (w*D) l, ← hx]
      ring
    _ ≤ _ := pow_le_pow_left₀ (by positivity) harea _

/-- The exact degree margin between the area cost and the two
upper bounds on overlap. It vanishes only for k=3, n=1. -/
theorem area_margin (k n : ℝ) (hk : 3 ≤ k) (hn : 1 ≤ n) :
    2*(2*n+1)*(k-1) ≤ k*(k*n+1) ∧
      (2*(2*n+1)*(k-1) = k*(k*n+1) ↔ k=3 ∧ n=1) := by
  have ht : 0 < k-2 := by linarith
  have hc : 0 ≤ n*(k-2)-1 := by nlinarith
  have hfactor : k*(k*n+1)-2*(2*n+1)*(k-1) = (k-2)*(n*(k-2)-1) := by ring
  constructor
  · linarith [mul_nonneg ht.le hc]
  constructor
  · intro eq
    have hu : n*(k-2)-1 = 0 :=
      (mul_eq_zero.mp (show (k-2)*(n*(k-2)-1) = 0 by linarith)).resolve_left ht.ne'
    constructor <;> nlinarith
  · rintro ⟨rfl, rfl⟩
    norm_num

#print axioms area_cost
#print axioms area_margin
#print axioms fourth_correction
#print axioms real_overlap
#print axioms first_step
#print axioms full_seed
#print axioms seed_threshold

end Beal.SimultaneousBinomial
