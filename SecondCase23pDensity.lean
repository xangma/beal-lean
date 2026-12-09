import Mathlib.Tactic

namespace Beal.SecondCase23pDensity

theorem j1728_trace_disc_square {p u v : ℤ} (hp : p = u ^ 2 + v ^ 2) :
    4 * p - (2 * u) ^ 2 = (2 * v) ^ 2 := by
  subst hp
  ring

theorem j0_trace_disc_three_square {p A B : ℤ} (hp : 4 * p = A ^ 2 + 3 * B ^ 2) :
    (2 : ℤ) ∣ (A - B) ∧ (2 : ℤ) ∣ (A + B) ∧
      4 * p - A ^ 2 = 3 * B ^ 2 ∧
      4 * p - ((A + 3 * B) / 2) ^ 2 = 3 * ((A - B) / 2) ^ 2 ∧
      4 * p - ((A - 3 * B) / 2) ^ 2 = 3 * ((A + B) / 2) ^ 2 := by
  have hparity : (2 : ℤ) ∣ (A - B) := by
    rcases Int.emod_two_eq_zero_or_one A with hA | hA <;>
      rcases Int.emod_two_eq_zero_or_one B with hB | hB
    · exact ⟨A / 2 - B / 2, by omega⟩
    · obtain ⟨a, rfl⟩ : ∃ a : ℤ, A = 2 * a := ⟨A / 2, by omega⟩
      obtain ⟨b, rfl⟩ : ∃ b : ℤ, B = 2 * b + 1 := ⟨B / 2, by omega⟩
      have hcalc : (2 * a) ^ 2 + 3 * (2 * b + 1) ^ 2 = 4 * (a ^ 2 + 3 * b ^ 2 + 3 * b) + 3 := by ring
      omega
    · obtain ⟨a, rfl⟩ : ∃ a : ℤ, A = 2 * a + 1 := ⟨A / 2, by omega⟩
      obtain ⟨b, rfl⟩ : ∃ b : ℤ, B = 2 * b := ⟨B / 2, by omega⟩
      have hcalc : (2 * a + 1) ^ 2 + 3 * (2 * b) ^ 2 = 4 * (a ^ 2 + a + 3 * b ^ 2) + 1 := by ring
      omega
    · exact ⟨A / 2 - B / 2, by omega⟩
  have hsum : (2 : ℤ) ∣ (A + B) := by
    rcases hparity with ⟨k, hk⟩
    exact ⟨k + B, by linarith⟩
  refine ⟨hparity, hsum, ?_, ?_, ?_⟩
  · linarith
  · rcases hparity with ⟨x, hx⟩
    have h1 : A + 3 * B = 2 * (x + 2 * B) := by linarith
    have hdiv1 : (A + 3 * B) / 2 = x + 2 * B := by omega
    have hdiv2 : (A - B) / 2 = x := by rw [hx]; omega
    rw [hdiv1, hdiv2, hp]
    have hA : A = 2 * x + B := by linarith
    rw [hA]
    ring
  · rcases hsum with ⟨y, hy⟩
    have h1 : A - 3 * B = 2 * (y - 2 * B) := by linarith
    have hdiv1 : (A - 3 * B) / 2 = y - 2 * B := by omega
    have hdiv2 : (A + B) / 2 = y := by rw [hy]; omega
    rw [hdiv1, hdiv2, hp]
    have hA : A = 2 * y - B := by linarith
    rw [hA]
    ring

theorem j0_traces_nonzero {p : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) {A B : ℤ}
    (h : 4 * (p : ℤ) = A ^ 2 + 3 * B ^ 2) :
    A ≠ 0 ∧ A + 3 * B ≠ 0 ∧ A - 3 * B ≠ 0 := by
  have hnot3 : ¬ (3 : ℤ) ∣ (p : ℤ) := by
    intro hd
    have hdN : 3 ∣ p := Int.ofNat_dvd.mp hd
    rcases (Nat.dvd_prime hp).mp hdN with h3 | h3
    · omega
    · omega
  refine ⟨?_, ?_, ?_⟩
  · intro hA
    rw [hA] at h
    have hd4p : (3 : ℤ) ∣ 4 * (p : ℤ) := ⟨B ^ 2, by linarith⟩
    have hd3 : (3 : ℤ) ∣ (p : ℤ) := by
      have : Int.gcd 3 4 = 1 := by decide
      have hcop : IsCoprime (3 : ℤ) 4 := by
        refine ⟨-1, 1, by norm_num⟩
      exact hcop.dvd_of_dvd_mul_left hd4p
    exact hnot3 hd3
  · intro hsum
    have hA : A = -3 * B := by linarith
    rw [hA] at h
    have : (p : ℤ) = 3 * B ^ 2 := by linarith
    exact hnot3 ⟨B ^ 2, this⟩
  · intro hdiff
    have hA : A = 3 * B := by linarith
    rw [hA] at h
    have : (p : ℤ) = 3 * B ^ 2 := by linarith
    exact hnot3 ⟨B ^ 2, this⟩

theorem gl2_partition_identity {l : ℕ} (hl : 2 ≤ l) :
    l * (l + 1) * (l - 1) * (l - 2) + l ^ 2 * (l - 1) ^ 2 + 2 * l ^ 2 * (l - 1) =
      2 * (l * (l - 1) ^ 2 * (l + 1)) := by
  rcases Nat.exists_eq_add_of_le hl with ⟨k, rfl⟩
  rw [show 2 + k - 1 = 1 + k by omega, show 2 + k - 2 = k by omega]
  ring

theorem gl2_density_uniform_bounds {l : ℕ} (hl : 5 ≤ l) :
    8 * (l + 2) ≤ 5 * (2 * (l + 1)) ∧
      8 * l ≤ 5 * (2 * (l - 1)) ∧
      24 * l ≤ 5 * (l ^ 2 - 1) := by
  rcases Nat.exists_eq_add_of_le hl with ⟨k, rfl⟩
  rw [show 5 + k - 1 = 4 + k by omega]
  refine ⟨by omega, by omega, ?_⟩
  rw [show (5 + k) ^ 2 = 25 + 10 * k + k ^ 2 by ring,
    show 25 + 10 * k + k ^ 2 - 1 = 24 + 10 * k + k ^ 2 by omega]
  nlinarith

theorem non_cm_j_invariants_outside_cm :
    let cm : Finset ℚ := {0, 1728, -3375, 8000, -32768, 54000, 287496, 16581375,
      -12288000, -884736, -147197952000, -884736000, -262537412640768000}
    (9261 : ℚ) / 8 ∉ cm ∧ (21952 : ℚ) / 9 ∉ cm ∧ (-216 : ℚ) ∉ cm ∧
      (-13824 : ℚ) ∉ cm ∧ (1536 : ℚ) ∉ cm := by
  norm_num

#print axioms j1728_trace_disc_square
#print axioms j0_trace_disc_three_square
#print axioms j0_traces_nonzero
#print axioms gl2_partition_identity
#print axioms gl2_density_uniform_bounds
#print axioms non_cm_j_invariants_outside_cm

end Beal.SecondCase23pDensity
