import Mathlib.Tactic

namespace Beal.WitnessThrough3510

/-- For any prime `p ≥ 17`, Hasse's bound `|a|, |b| ≤ 2√p` forces `a ≡ b (mod p)`
to be an exact integer equality `a = b`. -/
theorem hasse_forces_exact_trace_eq {p : ℕ} (hp : 17 ≤ p) {a b : ℤ}
    (ha : a ^ 2 ≤ 4 * (p : ℤ)) (hb : b ^ 2 ≤ 4 * (p : ℤ)) (hdvd : (p : ℤ) ∣ (a - b)) :
    a = b := by
  rcases hdvd with ⟨k, hk⟩
  have hpZ : (17 : ℤ) ≤ p := Int.ofNat_le.mpr hp
  have hdiff_sq : (a - b) ^ 2 ≤ 16 * (p : ℤ) := by
    have hnonneg : (a + b) ^ 2 ≥ 0 := sq_nonneg (a + b)
    nlinarith
  have hlt : ((p : ℤ) * k) ^ 2 < (p : ℤ) ^ 2 := by
    have h1 : (a - b) ^ 2 = ((p : ℤ) * k) ^ 2 := by rw [hk]
    have h2 : 16 * (p : ℤ) < (p : ℤ) ^ 2 := by nlinarith
    linarith
  have hk_sq : k ^ 2 < 1 := by nlinarith
  have hk0 : k = 0 := by nlinarith
  rw [hk0, mul_zero] at hk
  omega

theorem mod_24_and_cm_identities :
    1093 % 24 = 13 ∧ 3511 % 24 = 7 ∧
      4 * 1093 = 22 ^ 2 + 3 * 36 ^ 2 ∧
      1093 = 33 ^ 2 + 2 ^ 2 ∧
      4 * 3511 = 79 ^ 2 + 3 * 51 ^ 2 := by
  norm_num

theorem square_mod_4_ne_two : ∀ n : ℤ, n ^ 2 % 4 ≠ 2 := by
  intro n
  have h01 : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases h01 with h | h
  · obtain ⟨k, rfl⟩ : ∃ k : ℤ, n = 2 * k := ⟨n / 2, by omega⟩
    have : (2 * k) ^ 2 = 4 * (k ^ 2) := by ring
    omega
  · obtain ⟨k, rfl⟩ : ∃ k : ℤ, n = 2 * k + 1 := ⟨n / 2, by omega⟩
    have : (2 * k + 1) ^ 2 = 4 * (k ^ 2 + k) + 1 := by ring
    omega

private theorem zmod8_odd_quartic_plus_six_cube (k : ZMod 8) :
    ((2 * k + 1) ^ 2) ^ 2 + (6 : ZMod 8) ^ 3 = 1 := by
  revert k
  decide

private theorem zmod8_pow_3511_eq_one (r : ZMod 8) (hr : r ^ 3511 = 1) : r = 1 := by
  revert r hr
  decide

/-- On the sole surviving `288a1` configuration at `p = 3511` (`A` odd, `B ≡ -2 mod 8`),
the equation `(A^2)^2 + B^3 = C^3511` forces `C ≡ 1 (mod 8)`. -/
theorem survivor_3511_c_mod_8 {A B C : ℤ} (hA : A % 2 = 1) (hB : B % 8 = 6)
    (hEq : (A ^ 2) ^ 2 + B ^ 3 = C ^ 3511) : C % 8 = 1 := by
  have hcast : ((A : ZMod 8) ^ 2) ^ 2 + (B : ZMod 8) ^ 3 = (C : ZMod 8) ^ 3511 := by
    simpa using congrArg (Int.cast : ℤ → ZMod 8) hEq
  have hA_repr : A = 2 * (A / 2) + 1 := by omega
  have hAZ : (A : ZMod 8) = 2 * ((A / 2 : ℤ) : ZMod 8) + 1 := by
    conv_lhs => rw [hA_repr]
    push_cast
    ring
  have hB_repr : B = 8 * (B / 8) + 6 := by omega
  have hBZ : (B : ZMod 8) = 6 := by
    conv_lhs => rw [hB_repr]
    push_cast
    simp [show (8 : ZMod 8) = 0 by decide]
  rw [hAZ, hBZ, zmod8_odd_quartic_plus_six_cube] at hcast
  have hCZ : (C : ZMod 8) = (1 : ℤ) := by
    simpa using zmod8_pow_3511_eq_one (C : ZMod 8) hcast.symm
  have hdvd : (8 : ℤ) ∣ C - 1 := by
    have hm : C ≡ 1 [ZMOD (8 : ℕ)] := (ZMod.intCast_eq_intCast_iff C 1 8).mp hCZ
    exact Int.modEq_iff_dvd.mp hm.symm
  omega

theorem trace_disjointness_1093 :
    let j0 : Finset ℤ := {-65, -43, -22, 22, 43, 65}
    let j1728 : Finset ℤ := {-66, -4, 4, 66}
    (-54 : ℤ) ∉ j0 ∧ (6 : ℤ) ∉ j0 ∧
      (22 : ℤ) ∉ j1728 ∧ (-54 : ℤ) ∉ j1728 ∧ (6 : ℤ) ∉ j1728 := by
  decide

theorem trace_disjointness_3511 :
    let j0 : Finset ℤ := {-116, -79, -37, 37, 79, 116}
    (20 : ℤ) ∉ j0 ∧ (100 : ℤ) ∉ j0 ∧ (0 : ℤ) ∉ j0 ∧
      (84 : ℤ) ∉ j0 ∧ (3 : ℤ) ∉ j0 ∧ (-49 : ℤ) ∉ j0 ∧
      (20 : ℤ) ≠ 0 ∧ (100 : ℤ) ≠ 0 ∧ (84 : ℤ) ≠ 0 ∧ (3 : ℤ) ≠ 0 ∧ (-49 : ℤ) ≠ 0 := by
  decide

#print axioms hasse_forces_exact_trace_eq
#print axioms mod_24_and_cm_identities
#print axioms square_mod_4_ne_two
#print axioms survivor_3511_c_mod_8
#print axioms trace_disjointness_1093
#print axioms trace_disjointness_3511

end Beal.WitnessThrough3510
