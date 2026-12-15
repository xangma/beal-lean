module
public import CoupledSiegel

/-! Local support and discriminant costs for the three S-unit estimates. -/
public section
namespace Beal.JointSiegel
open Real
set_option exponentiation.threshold 512

/-- At a finite place the tame different and selected support cost at most ef. -/
theorem localCost {e f t : ℝ} (hf : 0 ≤ f) (ht : t ≤ 1) :
    f*(e-1)+t*f ≤ e*f := by nlinarith

/-- Determinant identities when an automorphism fixes b,d. -/
theorem twoRows {F : Type} [Field F] {a b c d a' c' : F}
    (h : a*b+c*d = 1) (h' : a'*b+c'*d = 1) :
    (a*c'-a'*c)*b = c'-c ∧ (a*c'-a'*c)*d = a-a' ∧
      (a*c'-a'*c = 0 → a = a' ∧ c = c') := by
  have hb : (a*c'-a'*c)*b = c'-c := by linear_combination c'*h-c*h'
  have hd : (a*c'-a'*c)*d = a-a' := by linear_combination a*h'-a'*h
  refine ⟨hb,hd,fun hz => ?_⟩
  rw [hz,zero_mul] at hb hd
  exact ⟨sub_eq_zero.mp hd.symm,(sub_eq_zero.mp hb.symm).symm⟩

theorem sharedHeight {h C B r s u : ℝ} (hc : 100 ≤ C) (hb : 2 ≤ B)
    (hh : 0 < h) (hr : 0 < r) (hs : 0 < s) (hu : 0 < u) (hl : u ≤ 2*h)
    (hr' : r ≤ 5*C)
    (e₂ : h ≤ r*C*h/s + r*C*h/u + r*(2+C*B))
    (e₃ : h ≤ r*s*C*h/u + r*s*(3+C*B)) :
    u ≤ 150*C^4*B := by
  have pc : 0 < C := by linarith
  have pb : 0 < B := by linarith
  have small : 6+C ≤ C*B := by nlinarith
  by_contra! hn
  have l : 150*C^2*B ≤ 150*C^4*B := by
    gcongr
    · linarith
    · decide
  have hrc : r*C ≤ 5*C^2 := by nlinarith
  have a : r*C*h/u ≤ h/4 := by
    rw [div_le_iff₀ hu]
    have ha : 4*(r*C) ≤ u := by nlinarith [mul_le_mul_of_nonneg_left hb (sq_nonneg C)]
    linarith [mul_le_mul_of_nonneg_left ha hh.le]
  have b : r*(2+C*B) ≤ h/4 := by
    have ha : r*(2+C*B) ≤ 5*C*(2*C*B) :=
      mul_le_mul hr' (by linarith) (by positivity) (by positivity)
    linarith
  have s' : s ≤ 2*r*C := by
    have ha : h/2 ≤ r*C*h/s := by linarith
    rw [le_div_iff₀ hs] at ha
    apply le_of_mul_le_mul_left _ hh
    linarith
  have rs : r*s ≤ 50*C^3 := by
    have h₁ : s ≤ 10*C^2 := by linarith
    exact (mul_le_mul hr' h₁ hs.le (by positivity)).trans (by apply le_of_eq; ring)
  have e : h*u ≤ r*s*C*h + r*s*(3+C*B)*u := by
    simpa only [add_mul, div_mul_cancel₀ _ hu.ne'] using mul_le_mul_of_nonneg_right e₃ hu.le
  have f := mul_le_mul_of_nonneg_left hl (show 0 ≤ r*s*(3+C*B) by positivity)
  have g := mul_le_mul_of_nonneg_left small (show 0 ≤ r*s*h by positivity)
  have k := mul_le_mul_of_nonneg_right rs (show 0 ≤ 3*C*B*h by positivity)
  linarith [mul_lt_mul_of_pos_left hn hh]

#print axioms twoRows
#print axioms sharedHeight
end Beal.JointSiegel
