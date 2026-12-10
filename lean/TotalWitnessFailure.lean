import Mathlib.Tactic

namespace Beal.TotalWitnessFailure

/-- Failure of the retained-prime test on all odd primes other than `p`. -/
def Misses (p n : ℕ) : Prop :=
  ∀ t : ℕ, t.Prime → t ≠ 2 → t ≠ p → p ∣ n.factorization t

private theorem power_of_depths {p n : ℕ} (hn : n ≠ 0)
    (depths : ∀ t ∈ n.primeFactors, p ∣ n.factorization t) : ∃ x, n = x ^ p := by
  refine ⟨n.factorization.prod (fun t v => t ^ (v / p)), ?_⟩
  rw [← powMonoidHom_apply, map_finsuppProd]
  nth_rw 1 [← Nat.prod_factorization_pow_eq_self hn]
  refine Finsupp.prod_congr (fun t ht => ?_)
  rw [powMonoidHom_apply, ← pow_mul, Nat.div_mul_cancel (depths t ht)]

/-- Under total witness failure at `p`, an odd third term that is not a whole `p`-th
power must contain `p` at a depth indivisible by `p`. -/
theorem odd_companion_char_dvd_of_misses_and_not_pow {p W : ℕ} (hW : W ≠ 0)
    (odd : ¬ 2 ∣ W) (h : Misses p W) (unshared : ¬ ∃ z, W = z ^ p) :
    p ∣ W ∧ ¬ p ∣ W.factorization p := by
  have bad : ¬ p ∣ W.factorization p := by
    intro hd
    apply unshared
    apply power_of_depths hW
    intro t ht
    by_cases heq : t = p
    · simpa [heq] using hd
    · have htwo : t ≠ 2 := fun he => odd (he ▸ Nat.dvd_of_mem_primeFactors ht)
      exact h t (Nat.prime_of_mem_primeFactors ht) htwo heq
  refine ⟨?_, bad⟩
  by_contra hp
  exact bad (by simp [Nat.factorization_eq_zero_of_not_dvd hp])

/-- If an odd positive integer has even multiplicity at every odd prime, it is a square
(as happens on both odd terms when `D ∈ {1, 2}`). -/
theorem odd_square_of_no_odd_sqfree_prime {U : ℕ} (odd : ¬ 2 ∣ U)
    (hU : ∀ t : ℕ, t.Prime → t ≠ 2 → Even (U.factorization t)) : IsSquare U := by
  rw [Nat.isSquare_iff_even_factorization]
  intro t ht
  by_cases htwo : t = 2
  · have hnd : ¬ 2 ∣ U := odd
    rw [htwo, Nat.factorization_eq_zero_of_not_dvd hnd]
    exact Even.zero
  · exact hU t ht htwo

/-- A nonsquare odd `p`-th power supplies an odd prime divisor in its squarefree part
whose multiplicity in `w ^ p` is divisible by `p`. -/
theorem nonsquare_odd_input_prime {w p : ℕ} (odd : ¬ 2 ∣ w ^ p) (ns : ¬ IsSquare (w ^ p)) :
    ∃ t : ℕ, t.Prime ∧ t ≠ 2 ∧ t ∣ w ^ p ∧
      Odd ((w ^ p).factorization t) ∧ p ∣ (w ^ p).factorization t := by
  rw [Nat.isSquare_iff_even_factorization] at ns
  push Not at ns
  obtain ⟨t, ht, hdepth⟩ := ns
  have hd : t ∣ w ^ p := by
    by_contra hn
    rw [Nat.factorization_eq_zero_of_not_dvd hn] at hdepth
    exact (by decide : ¬ Odd (0 : ℕ)) hdepth
  refine ⟨t, ht, fun he => odd (he ▸ hd), hd, hdepth, ?_⟩
  simp [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]

/-- Every prime factor of `φ(m)` is at most some prime factor of `m` (in fact `< q` or `= q`). -/
private theorem prime_dvd_totient_le {p m : ℕ} (hm : m ≠ 0) (hp : p.Prime)
    (hdiv : p ∣ m.totient) : ∃ ℓ : ℕ, ℓ.Prime ∧ ℓ ∣ m ∧ p ≤ ℓ := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    rcases eq_or_ne m 1 with rfl | hm1
    · simp at hdiv
      exact absurd hdiv hp.ne_one
    · obtain ⟨ℓ, hℓ, hℓm⟩ := Nat.exists_prime_and_dvd hm1
      set k := m.factorization ℓ
      have hk_pos : 0 < k := Nat.Prime.factorization_pos_of_dvd hℓ hm hℓm
      have hsplit : ∃ r, m = ℓ ^ k * r ∧ ¬ ℓ ∣ r := by
        refine ⟨m / ℓ ^ k, ?_, ?_⟩
        · exact (Nat.mul_div_cancel' (Nat.ordProj_dvd m ℓ)).symm
        · exact Nat.not_dvd_ordCompl hℓ hm
      obtain ⟨r, hmr, hℓr⟩ := hsplit
      have hr0 : r ≠ 0 := by
        intro hr
        rw [hr, mul_zero] at hmr
        exact hm hmr
      have hcop : (ℓ ^ k).Coprime r := (hℓ.coprime_iff_not_dvd.mpr hℓr).pow_left k
      rw [hmr, Nat.totient_mul hcop] at hdiv
      rcases hp.dvd_mul.mp hdiv with hpow | hr_div
      · rw [Nat.totient_prime_pow hℓ hk_pos] at hpow
        rcases hp.dvd_mul.mp hpow with hp_pow | hp_pred
        · have hpℓ : p = ℓ := (Nat.prime_dvd_prime_iff_eq hp hℓ).mp (hp.dvd_of_dvd_pow hp_pow)
          exact ⟨ℓ, hℓ, hℓm, hpℓ.le⟩
        · have hp_le : p ≤ ℓ - 1 := Nat.le_of_dvd (Nat.sub_pos_of_lt hℓ.one_lt) hp_pred
          exact ⟨ℓ, hℓ, hℓm, hp_le.trans (Nat.sub_le ℓ 1)⟩
      · have hr_lt : r < m := by
          have h1 : 1 < ℓ ^ k := one_lt_pow₀ hℓ.one_lt hk_pos.ne'
          calc r = 1 * r := (one_mul r).symm
            _ < ℓ ^ k * r := Nat.mul_lt_mul_of_pos_right h1 (Nat.pos_of_ne_zero hr0)
            _ = m := hmr.symm
        obtain ⟨q, hq, hqr, hpq⟩ := ih r hr_lt hr0 hr_div
        exact ⟨q, hq, hqr.trans (hmr ▸ dvd_mul_left r (ℓ ^ k)), hpq⟩

/-- When `p > 2` exceeds every prime divisor of an odd positive integer `d`,
`p` does not divide `φ(256 * d ^ 2)` (hence the lowered weight-two newform has trivial character). -/
theorem not_dvd_totient_level {p d : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hd0 : d ≠ 0) (hd_odd : ¬ 2 ∣ d) (hlt : ∀ ℓ : ℕ, ℓ.Prime → ℓ ∣ d → ℓ < p) :
    ¬ p ∣ (256 * d ^ 2).totient := by
  have hcop : Nat.Coprime 256 (d ^ 2) := by
    have h2d : Nat.Coprime 2 d := Nat.prime_two.coprime_iff_not_dvd.mpr hd_odd
    simpa [show (256 : ℕ) = 2 ^ 8 by norm_num] using (h2d.pow_left 8).pow_right 2
  rw [Nat.totient_mul hcop]
  intro hdiv
  rcases hp.dvd_mul.mp hdiv with h256 | hd2
  · have hval : (256 : ℕ).totient = 128 := by
      rw [show (256 : ℕ) = 2 ^ 8 by norm_num, Nat.totient_prime_pow Nat.prime_two (by norm_num)]
      norm_num
    rw [hval] at h256
    have hp2' : p ∣ 2 ^ 7 := by simpa [show (128 : ℕ) = 2 ^ 7 by norm_num] using h256
    have : p = 2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow hp2')
    omega
  · obtain ⟨q, hq, hqd2, hpq⟩ := prime_dvd_totient_le (pow_ne_zero 2 hd0) hp hd2
    have hqd : q ∣ d := hq.dvd_of_dvd_pow hqd2
    exact absurd (hlt q hq hqd) (not_lt.mpr hpq)

/-- The genus `h_D = dim S_2(Γ_0(256 d^2))` dominates the disjoint-case genus `g` and is at least `21`. -/
theorem disjoint_genus_le_shared_genus {d q : ℕ} (hd : 1 ≤ d) (hq : 1 ≤ q) :
    1 + 4 * (d - 1) * q ≤ 1 + 4 * (8 * d - 3) * q ∧ 21 ≤ 1 + 4 * (8 * d - 3) * q := by
  have h1 : d - 1 ≤ 8 * d - 3 := by omega
  have h2 : 5 ≤ 8 * d - 3 := by omega
  refine ⟨by gcongr, ?_⟩
  have : 4 * 5 * 1 ≤ 4 * (8 * d - 3) * q := by gcongr
  omega

/-- Elementary bound `(1 + √t)^2 ≤ 4t` used in the removed-prime trace norm estimate. -/
theorem trace_factor_le_four_mul {t : ℝ} (ht : 1 ≤ t) :
    (1 + Real.sqrt t) ^ 2 ≤ 4 * t := by
  have ht0 : 0 ≤ t := by linarith
  have hs : 1 ≤ Real.sqrt t := by simpa using Real.sqrt_le_sqrt ht
  nlinarith [Real.sq_sqrt ht0]

/-- Unified computable bound `B(D) = max(163, (4P)^{h_D})`. -/
def unifiedBound (P h : ℕ) : ℕ := max 163 ((4 * P) ^ h)

/-- `B(D)` dominates the shared odd-`W` bound `(P - 1)/2`, the disjoint-case bound `M(D)`,
and every removed-prime bound `(4t)^{h_D}` for `t ≤ P`, while remaining at most `K(D)`. -/
theorem unified_bound_dominates {P g h : ℕ} (hP : 1 ≤ P) (hg : g ≤ h) (hh : 1 ≤ h) :
    (P - 1) / 2 ≤ unifiedBound P h ∧
      max 163 ((4 * P) ^ g) ≤ unifiedBound P h ∧
      (∀ t : ℕ, t ≤ P → (4 * t) ^ h ≤ unifiedBound P h) ∧
      unifiedBound P h ≤ max (max 163 P) ((1 + max 163 P) ^ (2 * h)) := by
  have h4P_pos : 1 ≤ 4 * P := by omega
  have hP_le_pow : P ≤ (4 * P) ^ h := by
    calc P ≤ 4 * P := by omega
      _ = (4 * P) ^ 1 := (pow_one (4 * P)).symm
      _ ≤ (4 * P) ^ h := Nat.pow_le_pow_right h4P_pos hh
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact ((Nat.div_le_self (P - 1) 2).trans (Nat.sub_le P 1)).trans
      (hP_le_pow.trans (le_max_right _ _))
  · exact max_le_max_left 163 (Nat.pow_le_pow_right h4P_pos hg)
  · intro t ht
    exact (Nat.pow_le_pow_left (by omega) h).trans (le_max_right _ _)
  · set b := max 163 P
    have h4P_le : 4 * P ≤ (1 + b) ^ 2 := by
      have hb163 : 163 ≤ b := le_max_left _ _
      have hbP : P ≤ b := le_max_right _ _
      nlinarith
    have hpow : (4 * P) ^ h ≤ (1 + b) ^ (2 * h) := by
      calc (4 * P) ^ h ≤ ((1 + b) ^ 2) ^ h := Nat.pow_le_pow_left h4P_le h
        _ = (1 + b) ^ (2 * h) := (pow_mul (1 + b) 2 h).symm
    exact max_le ((le_max_left 163 P).trans (le_max_left _ _)) (hpow.trans (le_max_right _ _))

/-- On total witness failure, the extracted signed equations have reciprocal sum at most `11/12 < 1`. -/
theorem reciprocal_sum_le_eleven_twelfths {r₁ r₂ : ℕ}
    (hr₁ : r₁ = 4 ∨ 3 ≤ r₁) (hr₂ : 3 ≤ r₂) :
    (1 : ℚ) / (if r₁ = 4 then 4 else 2 * r₁) + (1 : ℚ) / (2 * r₂) + 1 / 2 ≤ 11 / 12 ∧
      (1 : ℚ) / (if r₁ = 4 then 4 else 2 * r₁) + (1 : ℚ) / (2 * r₂) + 1 / 2 < 1 := by
  have he₁_nat : 4 ≤ if r₁ = 4 then 4 else 2 * r₁ := by
    rcases hr₁ with rfl | h
    · decide
    · split_ifs <;> omega
  have he₁ : (4 : ℚ) ≤ if r₁ = 4 then (4 : ℚ) else 2 * (r₁ : ℚ) := by
    rcases hr₁ with rfl | h
    · norm_num
    · split_ifs
      · norm_num
      · exact_mod_cast (by omega : 4 ≤ 2 * r₁)
  have he₂ : (6 : ℚ) ≤ 2 * (r₂ : ℚ) := by exact_mod_cast (by omega : 6 ≤ 2 * r₂)
  have h1 : (1 : ℚ) / (if r₁ = 4 then 4 else 2 * r₁) ≤ 1 / 4 := by
    rcases hr₁ with rfl | h
    · norm_num
    · split_ifs
      · norm_num
      · have hpos : (0 : ℚ) < 4 := by norm_num
        have hle : (4 : ℚ) ≤ 2 * (r₁ : ℚ) := by exact_mod_cast (by omega : 4 ≤ 2 * r₁)
        simpa using one_div_le_one_div_of_le hpos hle
  have h2 : (1 : ℚ) / (2 * r₂) ≤ 1 / 6 := by
    have hpos : (0 : ℚ) < 6 := by norm_num
    simpa using one_div_le_one_div_of_le hpos he₂
  constructor
  · linarith
  · linarith

#print axioms odd_companion_char_dvd_of_misses_and_not_pow
#print axioms odd_square_of_no_odd_sqfree_prime
#print axioms nonsquare_odd_input_prime
#print axioms not_dvd_totient_level
#print axioms disjoint_genus_le_shared_genus
#print axioms trace_factor_le_four_mul
#print axioms unified_bound_dominates
#print axioms reciprocal_sum_le_eleven_twelfths

end Beal.TotalWitnessFailure
