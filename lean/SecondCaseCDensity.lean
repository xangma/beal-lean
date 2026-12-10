import Mathlib.Tactic

namespace Beal.SecondCaseCDensity

theorem hasse_forces_pm_one {p : ℕ} (hp : 7 ≤ p) {a : ℤ}
    (ha : a ^ 2 ≤ 4 * (p : ℤ))
    (hdvd : (p : ℤ) ∣ (a - 1) ∨ (p : ℤ) ∣ (a + 1)) :
    a = 1 ∨ a = -1 := by
  have hpZ : (7 : ℤ) ≤ p := Int.ofNat_le.mpr hp
  rcases hdvd with ⟨k, hk⟩ | ⟨k, hk⟩
  · by_cases hk0 : k = 0
    · left; rw [hk0, mul_zero] at hk; omega
    · have h1 : 1 ≤ k ∨ k ≤ -1 := by omega
      rcases h1 with hkpos | hkneg
      · have : (p : ℤ) * k ≥ p := by nlinarith
        nlinarith
      · have : (p : ℤ) * k ≤ -p := by nlinarith
        nlinarith
  · by_cases hk0 : k = 0
    · right; rw [hk0, mul_zero] at hk; omega
    · have h1 : 1 ≤ k ∨ k ≤ -1 := by omega
      rcases h1 with hkpos | hkneg
      · have : (p : ℤ) * k ≥ p := by nlinarith
        nlinarith
      · have : (p : ℤ) * k ≤ -p := by nlinarith
        nlinarith

theorem even_trace_ne_pm_one {a : ℤ} (ha : (2 : ℤ) ∣ a) : a ≠ 1 ∧ a ≠ -1 := by
  omega

theorem three_torsion_54a1_check :
    let a1 : ℚ := 1; let a2 : ℚ := -1; let a3 : ℚ := 0; let a4 : ℚ := 12; let a6 : ℚ := 8
    let x1 : ℚ := 1; let y1 : ℚ := 4
    let lam := (3 * x1 ^ 2 + 2 * a2 * x1 + a4 - a1 * y1) / (2 * y1 + a1 * x1 + a3)
    let x2 := lam ^ 2 + a1 * lam - a2 - 2 * x1
    let y2 := -y1 - a1 * x2 - a3 + lam * (x1 - x2)
    y1 ^ 2 + a1 * x1 * y1 + a3 * y1 = x1 ^ 3 + a2 * x1 ^ 2 + a4 * x1 + a6 ∧
      lam = 1 ∧ x2 = 1 ∧ y2 = -5 ∧ y2 = -y1 - a1 * x1 - a3 := by
  norm_num

theorem three_torsion_trace_excludes_2mod3 {p a : ℤ} (hdvd : (3 : ℤ) ∣ (p + 1 - a)) :
    (p % 3 = 2 → a ≠ 1 ∧ a ≠ -1) ∧ (p % 3 = 1 → a ≠ 1) := by
  omega

theorem gl2_trace_pm_one_count_and_bound {l : ℕ} (hl : 5 ≤ l) :
    2 * (2 * l - 1) + (l - 2) * (l - 1) = l ^ 2 + l ∧
      l ^ 3 - (l ^ 2 + l) = l * (l ^ 2 - l - 1) ∧
      48 * (2 * (l ^ 2 - l - 1)) ≤ 19 * ((l - 1) ^ 2 * (l + 1)) := by
  rcases Nat.exists_eq_add_of_le hl with ⟨k, rfl⟩
  have hk1 : 5 + k - 1 = 4 + k := by omega
  have hk2 : 5 + k - 2 = 3 + k := by omega
  have hk2' : 2 * (5 + k) - 1 = 9 + 2 * k := by omega
  have hsq : (5 + k) ^ 2 - (5 + k) - 1 = 19 + 9 * k + k ^ 2 := by
    rw [show (5 + k) ^ 2 = 25 + 10 * k + k ^ 2 by ring]
    omega
  rw [hk1, hk2, hk2', hsq]
  refine ⟨by ring, ?_, ?_⟩
  · have hcube : (5 + k) ^ 2 + (5 + k) ≤ (5 + k) ^ 3 := by nlinarith
    have hcalc : (5 + k) ^ 3 - ((5 + k) ^ 2 + (5 + k)) = (5 + k) * (19 + 9 * k + k ^ 2) := by
      zify [hcube]
      ring
    exact hcalc
  · nlinarith

#print axioms hasse_forces_pm_one
#print axioms even_trace_ne_pm_one
#print axioms three_torsion_54a1_check
#print axioms three_torsion_trace_excludes_2mod3
#print axioms gl2_trace_pm_one_count_and_bound

end Beal.SecondCaseCDensity
