import Mathlib.Tactic

/-! Arithmetic for TangentBox.md. The signed endpoint comparison is applied
after ordering the two summands by their relative tangent changes. -/
namespace Beal.TangentBox

/-- A uniform margin for floor(log₂ H) ≥ 80, using 5/16 < 34/105. -/
theorem margin (n : ℕ) (hn : 80 ≤ n) : (2^18*n)^16 < 2^(5*n) := by
  induction n, hn using Nat.le_induction with
  | base => set_option exponentiation.threshold 512 in decide
  | succ n hn ih =>
    have h : 80 * (2^18 * (n+1)) ≤ 81 * (2^18 * n) := by omega
    have hp := Nat.pow_le_pow_left h 16
    rw [mul_pow, mul_pow 81] at hp
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ (80:ℕ)^16 by positivity)
    calc
      _ ≤ _ := hp
      _ < 81^16 * 2^(5*n) := Nat.mul_lt_mul_of_pos_left ih (by decide)
      _ ≤ 80^16 * 2^(5*(n+1)) := by
        rw [Nat.mul_add, pow_add]
        have hc : (81:ℕ)^16 ≤ 80^16 * 2^5 := by decide
        exact (Nat.mul_le_mul_right (2^(5*n)) hc).trans (by apply le_of_eq; ring)

/-- U = A'BC, V = AB'C, Z = ABC, T = H^σ. Only the coordinate
whose relative change is larger needs an upper bound. -/
theorem ordered_cap {r s n U V Z T b : ℝ}
    (hr : 0 < r) (hs : 0 < s) (hrn : r ≤ n) (hsn : s ≤ n)
    (hv : 0 < V) (hz : 0 < Z) (ht : Z ≤ T) (hb : 1 ≤ b) (hu : U ≤ b*T) :
    r*(U-Z) - s*(V-Z) < n*(b*T) := by
  have hzt : Z ≤ b*T := ht.trans (le_mul_of_one_le_left (hz.le.trans ht) hb)
  have h₁ := mul_le_mul_of_nonneg_left hu hr.le
  have h₂ := mul_le_mul_of_nonneg_right hrn (sub_nonneg.mpr hzt)
  have h₃ := mul_le_mul_of_nonneg_right hsn hz.le
  nlinarith [mul_pos hs hv]

/-- A rational step scales the signed difference by the same factor.
The derivative convention is W = XY(β−α). -/
theorem step_wronskian {X Y W α β t : ℚ} (h : W = X*Y*(β-α))
    (hw : W ≠ 0) (ht : t ≠ 0) : t*α ≠ t*β := by
  intro he
  rw [mul_left_cancel₀ ht he, sub_self, mul_zero] at h
  exact hw h

/-- Exact lower threshold on a common divisor for strict decrease.
The application has g dividing h, so h/g is the normalized height. -/
theorem normalization_cutoff {H h g : ℕ} (hH : 0 < H) (hg : 0 < g) :
    h / g < H ↔ h / H + 1 ≤ g := by
  rw [Nat.succ_le_iff, Nat.div_lt_iff_lt_mul hg, Nat.div_lt_iff_lt_mul hH, mul_comm H]

end Beal.TangentBox
