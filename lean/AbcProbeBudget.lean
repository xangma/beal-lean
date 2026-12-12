import Mathlib.Tactic
import Mathlib.Analysis.Complex.ExponentialBounds

namespace Beal.AbcProbeBudget
open Finset

/-- Distinct helper primes. A signed lift may equal zero and the same lift
may serve many primes. The product estimate has no prime-size hypothesis. -/
theorem helper_product {b Z s : ℕ} (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime)
    (hZ : Z < b) (lift : ∀ p ∈ P, ∃ y : ℤ, y.natAbs ≤ Z ∧ (p : ℤ)^s ∣ (b : ℤ) - y) :
    ∏ p ∈ P, p^s ≤ b^(2*Z+1) := by
  let f (i : ℕ) := b^2 - (i+1)^2
  have hi (i : ℕ) (h : i ∈ range Z) : (i+1)^2 < b^2 :=
    Nat.pow_lt_pow_left (lt_of_le_of_lt (mem_range.mp h) hZ) (by decide)
  let w := b * ∏ i ∈ range Z, f i
  have hpos : 0 < w :=
    Nat.mul_pos (by omega) (prod_pos fun i h => Nat.sub_pos_of_lt (hi i h))
  have hdiv : ∏ p ∈ P, (p : ℤ)^s ∣ (w : ℤ) := by
    refine prod_dvd_of_coprime ?_ ?_
    · intro p hp q hq hpq
      exact ((Nat.coprime_primes (hP p hp) (hP q hq)).mpr hpq).isCoprime.pow
    intro p hp
    obtain ⟨y, hy, hd⟩ := lift p hp
    by_cases hy0 : y = 0
    · rw [hy0, sub_zero] at hd
      exact dvd_trans hd (by unfold w; rw [Nat.cast_mul]; exact dvd_mul_right ..)
    let i := y.natAbs - 1
    have hm : i ∈ range Z := mem_range.mpr (by unfold i; omega)
    have he : i+1 = y.natAbs := by unfold i; omega
    have hf : (f i : ℤ) = (b-y)*(b+y) := by
      unfold f
      rw [Nat.cast_sub (hi i hm).le, Nat.cast_pow, Nat.cast_pow, he, Int.natAbs_sq]
      ring
    have hw : f i ∣ w := dvd_mul_of_dvd_right (dvd_prod_of_mem f hm) _
    refine dvd_trans ?_ (Int.natCast_dvd_natCast.mpr hw)
    rw [hf]
    exact dvd_mul_of_dvd_left hd _
  have hd' : ∏ p ∈ P, p^s ∣ w := by exact_mod_cast hdiv
  refine (Nat.le_of_dvd hpos hd').trans ?_
  have hu : ∏ i ∈ range Z, f i ≤ ∏ _i ∈ range Z, b^2 :=
    prod_le_prod (fun _ _ => Nat.sub_le _ _)
  unfold w
  rw [prod_const, card_range, ← pow_mul] at hu
  rw [pow_succ']
  exact Nat.mul_le_mul_left _ hu

/-- Logs divided by T. The first two inequalities come from column zero
of the target, the third pays for the full base monomial in block zero. -/
theorem saving_cap {h u r r₀ y d₀ d₁ d₂ a cost saving : ℝ}
    (h0 : d₀ ≤ a) (h12 : d₁+d₂ ≤ (y+h-r+r₀)/2)
    (hc : u + (h+r₀)/2 ≤ cost) (hs : a+cost ≤ d₀+d₁+d₂-saving) (hy : y < h) :
    saving + u < (h-r)/2 := by linarith

/-- K counts weighted digits. The target needs both enough digits and
enough Witt length even with no grouping or Taylor losses. -/
theorem digit_trade {h u r : ℝ} {K s : ℕ}
    (hh : 0 < h) (hr : 0 ≤ r) (hk : 0 < K) (hs : 0 < s)
    (base : h < K*u) (cap : h/s + u < (h-r)/2) :
    3 ≤ s ∧ 24 < s*(K+2) := by
  have hK : (0:ℝ) < K := by exact_mod_cast hk
  have hS : (0:ℝ) < s := by exact_mod_cast hs
  have h1 : h/s + h/K < h/2 :=
    (add_lt_add_right (div_lt_iff₀' hK |>.mpr base) _).trans
      (cap.trans_le (by linarith))
  rw [div_add_div _ _ hS.ne' hK.ne', div_lt_div_iff₀ (mul_pos hS hK) (by norm_num)] at h1
  have t : 2*(K+s) < s*K := by
    have t' : (2:ℝ)*(K+s) < (s:ℝ)*K :=
      (mul_lt_mul_iff_right₀ hh).mp (by linarith)
    exact_mod_cast t'
  have t3 : 3 ≤ s := by
    by_contra! H
    have h2 := Nat.mul_le_mul_right K (show s ≤ 2 by omega)
    omega
  refine ⟨t3, ?_⟩
  have ts := Nat.mul_lt_mul_of_pos_left t hs
  have g : 7*s ≤ s*s + 12 := by
    rcases eq_or_lt_of_le t3 with e|e
    · subst s; decide
    · nlinarith [Nat.mul_le_mul_right s (show 4 ≤ s by omega)]
  by_contra! no
  have no' := Nat.mul_le_mul_left (s-2) no
  nlinarith [Nat.sub_add_cancel (show 2 ≤ s by omega),
    congrArg (fun n => n*(s*(K+2))) (Nat.sub_add_cancel (show 2 ≤ s by omega))]

/-- Combining the relaxed height separation and the necessary log size
of the helper coordinate. No external modular or abc theorem is used. -/
theorem height_floor {h s K sep L a c : ℝ}
    (ht : 24 < s*(K+2)) (hk : 0 ≤ K) (hc : 0 < c)
    (ha : 0 < a) (hsep : c*s ≤ sep)
    (hl : a < L) (hu : sep*(K+2)*L ≤ 6*h) : 4*c*a < h := by
  have h1 : 24*c < sep*(K+2) := by
    have h2 := mul_le_mul_of_nonneg_right hsep (show 0 ≤ K+2 by linarith)
    linarith [mul_lt_mul_of_pos_left ht hc]
  linarith [mul_lt_mul_of_pos_right h1 (show 0 < L by linarith),
    mul_lt_mul_of_pos_left hl hc]

/-- Numerical input for the activation range, without expanding any tower. -/
theorem log_scales :
    5770 * Real.log 2 < 4000 ∧
    17821 * Real.log 2 < 420000 / 34 ∧
    420000 / 34 < 17822 * Real.log 2 ∧
    (64000 / (34/105:ℝ)) > 197647 ∧ (64000 / (34/105:ℝ)) ≤ 197648 := by
  have l := Real.log_two_gt_d9
  have u := Real.log_two_lt_d9
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  norm_num

theorem scale_arithmetic :
    197648 * 50 = 9882400 ∧ 17821 * 300 = 5346300 ∧
    17822 * 300 + 15 = 5346615 ∧ 5770 * 300 = 1731000 ∧
    20000 + 11 < 2^15 ∧ 2000 < 2^11 ∧
    2^21 < 3005 * (3^6 + 2) ∧ 2^9 < 3^6 + 2 ∧
    4 * 64 * 21 = 5376 ∧ 4 * 3 * 9 = 108 := by decide

#print axioms log_scales
#print axioms scale_arithmetic
#print axioms helper_product
#print axioms saving_cap
#print axioms digit_trade
#print axioms height_floor

end Beal.AbcProbeBudget
