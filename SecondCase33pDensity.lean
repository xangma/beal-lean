import Mathlib.Tactic

namespace Beal.SecondCase33pDensity

theorem curve_24a4_invariants :
    let a1 : ℤ := 0; let a2 : ℤ := -1; let a3 : ℤ := 0; let a4 : ℤ := 1; let a6 : ℤ := 0
    let b2 := a1 * a1 + 4 * a2
    let b4 := 2 * a4 + a1 * a3
    let b6 := a3 * a3 + 4 * a6
    let b8 := a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    let c4 := b2 * b2 - 24 * b4
    let disc : ℤ := -b2 * b2 * b8 - 8 * b4 ^ 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    b2 = -4 ∧ b4 = 2 ∧ b6 = 0 ∧ b8 = -1 ∧ c4 = -32 ∧ disc = -48 ∧
      (c4 : ℚ) ^ 3 / (disc : ℚ) = 2048 / 3 ∧
      ∀ n : ℤ, (n : ℚ) ≠ 2048 / 3 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, ?_⟩
  intro n hn
  have hZ : (n : ℚ) * 3 = 2048 := by linarith
  have hInt : n * 3 = 2048 := by exact_mod_cast hZ
  omega

theorem frey_33p_discriminant (a b : ℤ) :
    -16 * (4 * (3 * a * b) ^ 3 + 27 * (b ^ 3 - a ^ 3) ^ 2) = -432 * (a ^ 3 + b ^ 3) ^ 2 := by
  ring

theorem even_trace_reduces_four_p_to_p {p a y : ℤ}
    (ha : (2 : ℤ) ∣ a) (h : 4 * p - a ^ 2 = 3 * y ^ 2) :
    (2 : ℤ) ∣ y ∧ p = (a / 2) ^ 2 + 3 * (y / 2) ^ 2 := by
  rcases ha with ⟨k, rfl⟩
  have hy_even : (2 : ℤ) ∣ y := by
    rcases Int.emod_two_eq_zero_or_one y with hy | hy
    · exact ⟨y / 2, by omega⟩
    · obtain ⟨m, rfl⟩ : ∃ m : ℤ, y = 2 * m + 1 := ⟨y / 2, by omega⟩
      have h1 : 3 * (2 * m + 1) ^ 2 = 4 * (3 * m ^ 2 + 3 * m) + 3 := by ring
      have h2 : 4 * p - (2 * k) ^ 2 = 4 * (p - k ^ 2) := by ring
      omega
  refine ⟨hy_even, ?_⟩
  rcases hy_even with ⟨m, rfl⟩
  have h1 : (2 * k) / 2 = k := by omega
  have h2 : (2 * m) / 2 = m := by omega
  rw [h1, h2]
  linarith

theorem two_torsion_discriminant_24a4 : (1 : ℤ) ^ 2 - 4 * 1 * 1 = -3 := by
  norm_num

theorem two_cube_second_case_even_rhs {a b : ℤ} {p : ℕ} :
    ((p : ℤ) ∣ a → -27 * (b ^ 3 - a ^ 3) ≡ (-3 * b) ^ 3 [ZMOD p]) ∧
      ((p : ℤ) ∣ b → -27 * (b ^ 3 - a ^ 3) ≡ (3 * a) ^ 3 [ZMOD p]) := by
  constructor
  · rintro ⟨k, rfl⟩
    rw [Int.modEq_iff_dvd]
    refine ⟨-27 * (p : ℤ) ^ 2 * k ^ 3, ?_⟩
    ring
  · rintro ⟨k, rfl⟩
    rw [Int.modEq_iff_dvd]
    refine ⟨27 * (p : ℤ) ^ 2 * k ^ 3, ?_⟩
    ring

#print axioms curve_24a4_invariants
#print axioms frey_33p_discriminant
#print axioms even_trace_reduces_four_p_to_p
#print axioms two_torsion_discriminant_24a4
#print axioms two_cube_second_case_even_rhs

end Beal.SecondCase33pDensity
