module
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Tactic

/-! Arithmetic after the spectral estimates in proofs/SpectralFactors.md.
The estimates on the cover are inputs, not assertions of this file. -/
public section
namespace Beal.SpectralFactors

theorem scaled {p : ℕ} [Fact p.Prime] {a q : ℚ} (ha : a ≠ 0) (hq : q ≠ 0)
    (hu : padicValRat p q = 0) (b : ℕ) :
    padicValRat p (a / q ^ b) = padicValRat p a := by
  rw [padicValRat.div ha (pow_ne_zero _ hq), padicValRat.pow, hu, mul_zero, sub_zero]

noncomputable def loss : ℕ → ℝ
  | 1 => 3 / 8
  | 2 => 1 / 4
  | 3 => 1 / 8
  | _ => 0

theorem measured {m : ℕ} (h : m = 1 ∨ m = 2) :
    0.10729 * m + (1 - (m : ℝ) / 3) / 4 - (if m = 2 then 1 / 12 else 0) ≤ loss m := by
  rcases h with rfl | rfl <;> norm_num [loss]

theorem measuredThree : 3 * (0.10729 - 0.10009) ≤ loss 3 := by
  norm_num [loss]

theorem other {m : ℕ} (hm : 1 ≤ m) :
    max (0 : ℝ) (4 - m) / 8 ≤ loss m := by
  by_cases h : m ≤ 3
  · interval_cases m <;> norm_num [loss]
  · have he : loss m = 0 := by unfold loss; split <;> first | rfl | omega
    have hh : (4 : ℝ) ≤ m := by exact_mod_cast (show 4 ≤ m by omega)
    rw [he, max_eq_left (by linarith : (4 : ℝ) - m ≤ 0)]
    norm_num

/-- w and u are the local orders of W and U. No coprimality is needed. -/
theorem localCharge (w u d : ℕ) (hd : 1 ≤ d) :
    loss (w + d * u) ≤ (if w = 0 then 0 else 3 / 8) +
       (if u = 0 then 0 else loss d) := by
  have hn : 0 ≤ loss d := by unfold loss; split <;> norm_num
  by_cases hw : w = 0
  · subst w
    simp only [zero_add, ↓reduceIte]
    by_cases hu : u = 0
    · simp [hu, loss]
    rw [ite_eq_right hu]
    by_cases hm : d * u ≤ 3
    · have hd' : d ≤ 3 := (Nat.le_mul_of_pos_right d (Nat.pos_of_ne_zero hu)).trans hm
      have hu' : u ≤ 3 := (Nat.le_mul_of_pos_left u hd).trans hm
      interval_cases d <;> interval_cases u <;> norm_num [loss] at *
    · unfold loss at *
      split <;> first | exact hn | omega
  · rw [ite_eq_right hw]
    have hc : (0 : ℝ) ≤ (if u = 0 then 0 else loss d) := by split <;> simp [hn]
    have ha : loss (w + d * u) ≤ 3 / 8 := by unfold loss; split <;> norm_num
    linarith

theorem totalCharge {ι : Type*} (s : Finset ι) (w u d : ι → ℕ)
    (hd : ∀ i, 1 ≤ d i) (l : ι → ℝ) (hl : ∀ i, 0 ≤ l i) :
    ∑ i ∈ s, loss (w i + d i * u i) * l i ≤
      ∑ i ∈ s, ((if w i = 0 then 0 else 3 / 8) +
        (if u i = 0 then 0 else loss (d i))) * l i :=
  Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (localCharge _ _ _ (hd i)) (hl i)

noncomputable def gap : ℝ := 0.10729 - 1 / 12

theorem combine {h C E R b : ℝ} (hs : gap * h < C + E)
    (hc : E ≤ R) (hb : h < b) : h < min b ((C + R) / gap) := by
  exact lt_min hb ((lt_div_iff₀ (by norm_num [gap] : 0 < gap)).2 (by linarith))

theorem smallRemainder {h C E r : ℝ} (hs : gap * h < C + E)
    (hc : E ≤ 3 / 8 * r) (hr : 33 * r ≤ h) :
    (C ≤ 1.384 → h < 110) ∧ (C ≤ 0.679 → h < 54) := by
  unfold gap at hs
  constructor <;> intro <;> linarith

/-- Apply the spectral comparison to local orders w + d*u for d ≥ 4.
The sum on the right of hr measures the remaining prime support. -/
theorem fourthOrHigher {ι : Type*} (s : Finset ι) (w u d : ι → ℕ)
    (hd : ∀ i, 4 ≤ d i) (l : ι → ℝ) (hl : ∀ i, 0 ≤ l i)
    {h C : ℝ}
    (hs : gap * h < C + ∑ i ∈ s, loss (w i + d i * u i) * l i)
    (hr : 33 * (∑ i ∈ s, if w i = 0 then 0 else l i) ≤ h) :
    (C ≤ 1.384 → h < 110) ∧ (C ≤ 0.679 → h < 54) := by
  apply smallRemainder hs _ hr
  refine (totalCharge s w u d (fun i => le_trans (by decide : 1 ≤ 4) (hd i)) l hl).trans ?_
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have hz : loss (d i) = 0 := by
    have := hd i
    unfold loss
    split <;> first | rfl | omega
  rw [hz]
  by_cases hw : w i = 0 <;> simp [hw]

end Beal.SpectralFactors
