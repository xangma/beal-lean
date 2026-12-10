import Mathlib.Tactic

namespace Beal.WieferichTotalFailure

theorem prime_1093 : Nat.Prime 1093 := by norm_num

theorem prime_3511 : Nat.Prime 3511 := by norm_num

theorem prime_21067 : Nat.Prime 21067 := by norm_num

theorem wieferich_1093 : (2 : ZMod (1093 ^ 2)) ^ 1092 = 1 := by decide

theorem wieferich_3511 : (2 : ZMod (3511 ^ 2)) ^ 3510 = 1 := by decide

theorem even_label_forces_large_P {w P : ℕ}
    (hw : 6700000000000000 < w) (hP : 2 * w + 1 ≤ P) :
    13400000000000000 < P := by
  omega

theorem small_P_forces_even_label_small {w P : ℕ}
    (hP_small : P ≤ 13400000000000000) (hP_bound : 2 * w + 1 ≤ P)
    (hdk : w ≤ 4 ∨ 6700000000000000 < w) :
    w ≤ 4 := by
  rcases hdk with hw | hw
  · exact hw
  · omega

private theorem add_four_le_five_pow {k : ℕ} (hk : 1 ≤ k) : k + 4 ≤ 5 ^ k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    calc m + 1 + 4 = (m + 4) + 1 := by ring
      _ ≤ 5 ^ m + 1 := by omega
      _ ≤ 5 ^ m * 5 := by
        have : 1 ≤ 5 ^ m := Nat.one_le_pow m 5 (by norm_num)
        omega
      _ = 5 ^ (m + 1) := (pow_succ 5 m).symm

/-- For every prime `p ≥ 5` and integer `t ≥ 5`, the `p`-adic exponent drop
`t - v_p(t) - v_p(t - 1)` in Faulhaber's remainder terms is at least `4`. -/
theorem faulhaber_padic_lower_bound {p t : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (ht5 : 5 ≤ t) :
    4 ≤ t - t.factorization p - (t - 1).factorization p := by
  set k₁ := t.factorization p
  set k₂ := (t - 1).factorization p
  have ht0 : t ≠ 0 := by omega
  have ht1 : t - 1 ≠ 0 := by omega
  have not_both : ¬ (p ∣ t ∧ p ∣ t - 1) := by
    rintro ⟨hd1, hd2⟩
    have hsub : p ∣ t - (t - 1) := Nat.dvd_sub hd1 hd2
    rw [show t - (t - 1) = 1 by omega] at hsub
    exact hp.not_dvd_one hsub
  have bound_pow : ∀ {n : ℕ}, n ≠ 0 → 5 ^ (n.factorization p) ≤ n := by
    intro n hn
    have hpow_le : 5 ^ (n.factorization p) ≤ p ^ (n.factorization p) :=
      Nat.pow_le_pow_left hp5 _
    exact hpow_le.trans (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) (Nat.ordProj_dvd n p))
  by_cases hpt : p ∣ t
  · have hpt1 : ¬ p ∣ t - 1 := fun h => not_both ⟨hpt, h⟩
    have hk₂ : k₂ = 0 := Nat.factorization_eq_zero_of_not_dvd hpt1
    have hk₁_pos : 1 ≤ k₁ := Nat.Prime.factorization_pos_of_dvd hp ht0 hpt
    have hle : k₁ + 4 ≤ t := (add_four_le_five_pow hk₁_pos).trans (bound_pow ht0)
    rw [hk₂]
    omega
  · have hk₁ : k₁ = 0 := Nat.factorization_eq_zero_of_not_dvd hpt
    by_cases hpt1 : p ∣ t - 1
    · have hk₂_pos : 1 ≤ k₂ := Nat.Prime.factorization_pos_of_dvd hp ht1 hpt1
      have hle : k₂ + 4 ≤ t - 1 := (add_four_le_five_pow hk₂_pos).trans (bound_pow ht1)
      rw [hk₁]
      omega
    · have hk₂ : k₂ = 0 := Nat.factorization_eq_zero_of_not_dvd hpt1
      rw [hk₁, hk₂]
      omega

theorem chen_siksek_excludes_known_wieferich : 1093 ≤ 10 ^ 9 ∧ 3511 ≤ 10 ^ 9 := by
  norm_num

theorem extra_label_exceeds_even_label {P g r : ℕ} (hP : 3 ≤ P) (hg : 33 ≤ g)
    (hr : r ≤ (P - 1) / 2) :
    r < (4 * max 163 ((4 * P) ^ g)) ^ g := by
  set M := max 163 ((4 * P) ^ g)
  have hP_pos : 1 ≤ 4 * P := by omega
  have hg1 : 1 ≤ g := by omega
  have hrP : r ≤ P := hr.trans ((Nat.div_le_self (P - 1) 2).trans (Nat.sub_le P 1))
  have hP_pow : 4 * P ≤ (4 * P) ^ g := by simpa using Nat.pow_le_pow_right hP_pos hg1
  have hr_lt_M : r < M := lt_of_le_of_lt hrP (lt_of_lt_of_le (by omega : P < 4 * P)
    (hP_pow.trans (le_max_right _ _)))
  have hM1 : 1 ≤ M := le_trans (by decide : 1 ≤ 163) (le_max_left _ _)
  have hM_le : M ≤ (4 * M) ^ g := by
    calc M ≤ 4 * M := by omega
      _ = (4 * M) ^ 1 := (pow_one _).symm
      _ ≤ (4 * M) ^ g := Nat.pow_le_pow_right (by omega) hg1
  exact lt_of_lt_of_le hr_lt_M hM_le

#print axioms prime_1093
#print axioms prime_3511
#print axioms prime_21067
#print axioms wieferich_1093
#print axioms wieferich_3511
#print axioms even_label_forces_large_P
#print axioms small_P_forces_even_label_small
#print axioms faulhaber_padic_lower_bound
#print axioms chen_siksek_excludes_known_wieferich
#print axioms extra_label_exceeds_even_label

end Beal.WieferichTotalFailure
