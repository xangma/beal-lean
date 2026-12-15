module
public import Mathlib.Tactic

/-! Consequences of the three S-unit height estimates, without a bound on the radical. -/
public section
namespace Beal.CoupledSiegel
open Real
set_option exponentiation.threshold 512

/-- A single constant absorbs the field terms for both auxiliary extensions. -/
theorem overhead {N E : ℕ} (hn : N = 2^420) (he : E = 2^55) {C q : ℝ} (hc : C = 3^N) (hq : 1 ≤ q)
    (hb : q ≤ C^5) : 6*log q + (1+2*log q)^E ≤ C := by
  have hp : 0 < C := by rw [hc]; positivity
  have hl := log_le_log (by linarith : 0 < q) hb
  rw [log_pow, hc, log_pow] at hl
  rw [hn] at hl
  push_cast at hl
  have hx : log q ≤ 2^424 := by
    linarith [log_le_sub_one_of_pos (show (0:ℝ) < 3 by norm_num)]
  have hy : 1 + 2*log q ≤ 2^426 := by linarith
  have hz : 6*log q ≤ ((2:ℝ)^426)^E := by
    rw [← pow_mul]
    exact (show 6*log q ≤ 2^427 by linarith).trans
      (pow_le_pow_right₀ (by norm_num) (by rw [he]; decide))
  calc
    _ ≤ ((2:ℝ)^426)^E + (2^426)^E := by
      have hn := log_nonneg hq
      exact add_le_add hz (pow_le_pow_left₀ (by linarith) hy _)
    _ ≤ C := by
      rw [← two_mul, ← pow_mul, ← pow_succ', hc]
      exact (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
        (by rw [he, hn]; decide : 426 * E + 1 ≤ N)).trans
          (pow_le_pow_left₀ (by norm_num) (by norm_num) _)

private theorem first {h C r : ℝ} (hc : 10 ≤ C) (hh : 0 < h)
    (hr : 0 < r) (hl : r ≤ 2*h) (he : h ≤ C*(3*h/r+1)) : r ≤ 5*C := by
  field_simp at he
  apply le_of_mul_le_mul_left _ hh
  nlinarith [mul_le_mul_of_nonneg_left hl (show 0 ≤ C by linarith)]

private theorem step {h C q p : ℝ} (hc : 10 ≤ C) (hh : 0 < h)
    (hq : 0 < q) (hp : 0 < p) (hl : p ≤ 2*h)
    (he : h ≤ 3*q + q*C*(3*h/p+C)) : p ≤ 4*q*C^2 := by
  field_simp at he
  apply le_of_mul_le_mul_left _ hh
  have h₁ := mul_le_mul_of_nonneg_left hl (show 0 ≤ 3*q+q*C^2 by positivity)
  have h₂ : 0 ≤ q*h*(2*C^2-3*C-6) :=
    mul_nonneg (by positivity) (by nlinarith)
  linarith

/-- No dependence on the size or prime support of any base survives. -/
theorem couple {E : ℕ} {h C r s u : ℝ} (hc : 100 ≤ C) (hh : 0 < h)
    (hr : 3 ≤ r) (hs : r ≤ s) (hu : s ≤ u) (hl : u ≤ 2*h)
    (e₁ : h ≤ C*(3*h/r+1))
    (e₂ : h ≤ 2*r + r*C*(3*h/s + 4*log r + (1+2*log r)^E))
    (e₃ : h ≤ 3*(r*s) + r*s*C*(2*h/u + 6*log (r*s) + (1+2*log (r*s))^E))
    (bound : ∀ q : ℝ, 1 ≤ q → q ≤ C^5 →
      6*log q + (1+2*log q)^E ≤ C) :
    r ≤ 5*C ∧ s ≤ 20*C^3 ∧ u ≤ 400*C^6 := by
  have cr : 0 < r := by linarith
  have cs : 0 < s := by linarith
  have cu : 0 < u := by linarith
  have cc : 0 < C := by linarith
  have h₁ := first (show 10 ≤ C by linarith) hh cr (by linarith) e₁
  have h₀ : 5*C ≤ C^5 := by
    rw [pow_succ]
    gcongr
    exact (by norm_num : (5:ℝ) ≤ 100^4).trans (by gcongr)
  have h₂ : s ≤ 4*r*C^2 := by
    apply step (show 10 ≤ C by linarith) hh cr cs (hu.trans hl)
    refine e₂.trans (add_le_add (by linarith) (mul_le_mul_of_nonneg_left ?_ (by positivity)))
    linarith [bound r (by linarith) (h₁.trans h₀), log_nonneg (by linarith : 1 ≤ r)]
  have h₃ : s ≤ 20*C^3 := h₂.trans (by nlinarith [mul_le_mul_of_nonneg_right h₁ (sq_nonneg C)])
  have hr₁ : 1 ≤ r*s := by nlinarith
  have hr₂ : r*s ≤ 100*C^4 := by
    exact (mul_le_mul h₁ h₃ cs.le (by positivity)).trans (by apply le_of_eq; ring)
  have h₄ : u ≤ 4*(r*s)*C^2 := by
    apply step (show 10 ≤ C by linarith) hh (by positivity) cu hl
    refine e₃.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left ?_ (by positivity)))
    have hb := bound _ hr₁ (hr₂.trans (by rw [pow_succ' C 4]; exact mul_le_mul_of_nonneg_right hc (by positivity)))
    linarith [show 2*h/u ≤ 3*h/u by gcongr; linarith]
  exact ⟨h₁,h₃,h₄.trans (by linarith [mul_le_mul_of_nonneg_right hr₂ (sq_nonneg C)])⟩

/-- Instantiate the field overhead at the same constant in both extensions. -/
theorem exponentBounds {N E : ℕ} (hn : N = 2^420) (he : E = 2^55)
    {h C r s u : ℝ} (hc : C = 3^N) (hh : 0 < h) (hr : 3 ≤ r)
    (hs : r ≤ s) (hu : s ≤ u) (hl : u ≤ 2*h)
    (e₁ : h ≤ C*(3*h/r+1))
    (e₂ : h ≤ 2*r + r*C*(3*h/s + 4*log r + (1+2*log r)^E))
    (e₃ : h ≤ 3*(r*s) + r*s*C*(2*h/u + 6*log (r*s) + (1+2*log (r*s))^E)) :
    r ≤ 5*C ∧ s ≤ 20*C^3 ∧ u ≤ 400*C^6 := by
  have hp : 100 ≤ C := by
    rw [hc]
    exact (by norm_num : (100:ℝ) ≤ 3^5).trans
      (pow_le_pow_right₀ (by norm_num) (by rw [hn]; decide))
  exact couple hp hh hr hs hu hl e₁ e₂ e₃ fun _ => overhead hn he hc

#print axioms exponentBounds
#print axioms overhead
#print axioms couple
end Beal.CoupledSiegel
