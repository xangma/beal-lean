import Mathlib.Tactic

namespace Beal.YaoDivision

/-- Both marks and the cleared quotient identities, for every cyclic sign. -/
theorem marks {R : Type*} [CommRing R] (s : R) :
    let B := -s*(1-s)^2
    let C := s^2*(1-s)^3
    let x := s*(s-1)
    let y := s*(s-1)^2
    y^2 = x^3 + B*x ∧ y^2 = x^3 + C ∧ -x^2 = s*B ∧ -x^3 = s*C := by
  dsimp
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- Compare these identities at two non-branch points of the same twist. -/
theorem twist4 {R : Type*} [Field R] (B x y : R)
    (hB : B ≠ 0) (he : y^2 = x^3 + B*x) :
    let z := -x^2/B
    z*(1-z)^2 = -y^4/B^3 := by
  dsimp
  rw [show y^4 = (y^2)^2 by ring, he]
  field_simp
  ring

theorem twist6 {R : Type*} [Field R] (C x y : R)
    (hC : C ≠ 0) (he : y^2 = x^3 + C) :
    let z := -x^3/C
    z^2*(1-z)^3 = (x*y)^6/C^5 := by
  dsimp
  rw [mul_pow x y, show y^6 = (y^2)^3 by ring, he]
  field_simp
  ring

/-- At zero, one and infinity the two twist monomials have orders
(1,2,-3) and (2,3,-5), respectively. -/
theorem indices (m : ℤ) :
    (4 ∣ 2*m ↔ 2 ∣ m) ∧ (4 ∣ -3*m ↔ 4 ∣ m) ∧
    (6 ∣ 2*m ↔ 3 ∣ m) ∧ (6 ∣ 3*m ↔ 2 ∣ m) ∧ (6 ∣ -5*m ↔ 6 ∣ m) := by
  omega

/-- Evaluate both homogeneous duplication pairs. The right sides are the
negatives of the homogeneous quotient coordinates after elliptic doubling. -/
theorem duplication {R : Type*} [CommRing R] (B C x : R) :
    (-x^2+B)^4 = (x^2-B)^4 ∧
    16*(-x^2)*B*(-x^2-B)^2 = -16*B*(x^3+B*x)^2 ∧
    (-x^3)*(-x^3+8*C)^3 = x^3*(x^3-8*C)^3 ∧
    64*C*(-x^3-C)^3 = -64*C*(x^3+C)^3 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- Archimedean lower bound for the first homogeneous pair. -/
theorem lower4 (A D : ℝ) :
    (max |A| |D|)^4 / 16 ≤ max (|A+D|^4) (16 * |A| * |D| * |A-D|^2) := by
  let M := max |A| |D|
  have hM : 0 ≤ M := le_trans (abs_nonneg A) (le_max_left _ _)
  by_cases ht : M/2 ≤ |A+D|
  · apply le_max_of_le_left
    calc
      _ = (M/2)^4 := by unfold M; ring
      _ ≤ _ := by gcongr
  · apply le_max_of_le_right
    have he : M/2 ≤ |A| ∧ M/2 ≤ |D| ∧ M ≤ |A-D| := by
      unfold M at ht ⊢
      simp only [abs_eq_max_neg] at ht ⊢
      grind
    rcases he with ⟨ha,hd,had⟩
    calc
      _ ≤ 16*(M/2)*(M/2)*M^2 := by
        change M^4/16 ≤ _
        nlinarith [show 0 ≤ M^4 by positivity]
      _ ≤ _ := by gcongr

/-- Improved archimedean lower bound for the second homogeneous pair. -/
theorem lower6 (A D : ℝ) :
    (max |A| |D|)^4 / 8 ≤ max (|A| * |A+8*D|^3) (64 * |D| * |A-D|^3) := by
  rcases le_total |D| |A| with h|h
  · rw [max_eq_left h]
    by_cases ht : |A|/2 ≤ |A+8*D|
    · apply le_max_of_le_left
      calc
        _ = |A| * (|A|/2)^3 := by ring
        _ ≤ _ := by gcongr
    · apply le_max_of_le_right
      have hD : |A|/16 ≤ |D| := by
        rw [abs_eq_max_neg, abs_eq_max_neg] at ht ⊢
        grind
      have hAD : |A| ≤ |A-D| := by
        rw [abs_eq_max_neg, abs_eq_max_neg] at ht ⊢
        grind
      calc
        _ ≤ 64*(|A|/16) * |A|^3 := by nlinarith [show 0 ≤ |A|^4 by positivity]
        _ ≤ _ := by gcongr
  · rw [max_eq_right h]
    by_cases ht : |D|/2 ≤ |A-D|
    · apply le_max_of_le_right
      calc
        _ ≤ 64 * |D| * (|D|/2)^3 := by nlinarith [show 0 ≤ |D|^4 by positivity]
        _ ≤ _ := by gcongr
    · apply le_max_of_le_left
      have ha : |D|/2 ≤ |A| := by
        rw [abs_eq_max_neg, abs_eq_max_neg] at ht ⊢
        grind
      have hb : |D| ≤ |A+8*D| := by
        rw [abs_eq_max_neg, abs_eq_max_neg] at ht ⊢
        grind
      calc
        _ ≤ (|D|/2) * |D|^3 := by nlinarith [show 0 ≤ |D|^4 by positivity]
        _ ≤ _ := by gcongr

/-- Integer constants in the height comparison and smallest nonempty mass. -/
theorem constants :
    16*64 ≤ 12^3 ∧ 8*46656 = 72^3 ∧ 72 < 5^3 ∧ 72^3 < 8192*46656 ∧
    4*12 < 7^2 ∧ 4*72 < 7^3 := by
  decide

/-- From the first pole denominator and the duplication estimate to
a lower bound on the quotient height of a nontrivial division point. -/
theorem division_gap (M c h : ℝ) (hc : 0 < c) (hM : 4*c < M)
    (hpole : Real.log M - Real.log c ≤ 4*h) :
    Real.log 2 / 2 < h := by
  have ht := Real.log_lt_log (show 0 < 4*c by positivity) hM
  rw [Real.log_mul (by norm_num) hc.ne',
    show (4 : ℝ) = 2^2 by norm_num, Real.log_pow] at ht
  norm_num at ht
  linarith

/-- The exact depth left at the owner after its maximal local division.
The last inequality converts division to full valuation mass. -/
theorem residual (r : ℕ) (hr : 3 ≤ r) :
    let k := (r-1)/2
    (r-2*k = 1 ∨ r-2*k = 2) ∧ r ≤ 4*k := by
  dsimp
  omega

#print axioms marks
#print axioms twist4
#print axioms twist6
#print axioms indices
#print axioms duplication
#print axioms lower4
#print axioms lower6
#print axioms constants
#print axioms division_gap
#print axioms residual

end Beal.YaoDivision
