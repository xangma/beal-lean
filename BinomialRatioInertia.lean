import Mathlib.Tactic

namespace Beal.BinomialRatioInertia

/-- If the common product is trivial in an additive module of classes,
pairwise ratios generate every factor, provided the count is invertible. -/
theorem span_of_differences {F I W : Type*} [Field F] [Fintype I]
    [AddCommGroup W] [Module F W] (f : I → W) (S : Submodule F W)
    (n : (Fintype.card I : F) ≠ 0) (total : ∑ i, f i = 0)
    (diff : ∀ i j, f i - f j ∈ S) (i : I) : f i ∈ S := by
  have h : (∑ j, (f i - f j)) ∈ S :=
    S.sum_mem fun j _ => diff i j
  rw [Finset.sum_sub_distrib, total, sub_zero, Finset.sum_const,
      Finset.card_univ, ← Nat.cast_smul_eq_nsmul F] at h
  simpa only [smul_smul, inv_mul_cancel₀ n, one_smul] using
    S.smul_mem (Fintype.card I : F)⁻¹ h

/-- For T = g*h and B = g*b with coprime h,b, the kernel of
multiplication by B modulo T consists of the multiples of h. -/
theorem cyclic_kernel {A : Type*} [CommRing A] [IsDomain A]
    {g h b : A} (hg : g ≠ 0) (hb : IsCoprime h b) (x : A) :
    g * h ∣ x * (g * b) ↔ h ∣ x := by
  rw [show x * (g * b) = g * (x * b) by ring, mul_dvd_mul_iff_left hg]
  exact ⟨fun hx => hb.dvd_of_dvd_mul_right hx, fun hx => dvd_mul_of_dvd_left hx _⟩

/-- The two projections recover the first of four factor classes.
Cyclic shifts recover the others. -/
theorem quartic_projections {W : Type*} [AddCommGroup W] {a b c d : W}
    (total : a + b + c + d = 0) :
    4 • a = 2 • (a - c) + (a - b + c - d) := by
  calc
    _ = 2 • (a - c) + (a - b + c - d) + (a + b + c + d) := by abel
    _ = _ := by rw [total, add_zero]

/-- At a high dyadic index, compute both projected valuations
in twice-normalized units. -/
theorem quartic_depths (D : ℤ) :
    2 * (D - 2) - 2 = 2 * (D - 3) ∧
    2 * (D - 2) - 1 + 2 - 1 = 2 * (D - 2) := by
  constructor <;> ring

/-- When m divides Z in the quartic case, the product determines
the missing log. The adjacent equal logs have twice-value 2A+B. -/
theorem quartic_logs {F : Type*} [CommRing F] {A B x y : F}
    (adjacent : 2 * y = 2 * A + B)
    (total : x + y + (A + B) + y = 0) :
    x - (A + B) = -(4 * A + 3 * B) ∧
    x - y + (A + B) - y = -(4 * A + 2 * B) := by
  constructor
  · linear_combination total - adjacent
  · linear_combination total - 2 * adjacent

/-- Away from k=m-1 the first integral depth past k already
exceeds the strict local lifting threshold. -/
theorem deep_threshold {d k m : ℝ} (hk : 0 < k) (hd : k + 1 ≤ d)
    (hm : k + 1 < m) : m / (m - 1) < d / k := by
  rw [div_lt_div_iff₀ (by linarith : 0 < m - 1) hk]
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (show 0 ≤ m - 1 by linarith)]

end Beal.BinomialRatioInertia
