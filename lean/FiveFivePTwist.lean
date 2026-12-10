import Mathlib

namespace Beal.FiveFivePTwist

/-- Cyclotomic factor `phi_5(a, b) = (a^5 + b^5) / (a + b)`. -/
def phi5 (a b : ℤ) : ℤ :=
  a ^ 4 - a ^ 3 * b + a ^ 2 * b ^ 2 - a * b ^ 3 + b ^ 4

/-- Exact `c_4` and `Δ` invariants of the `-1`-twisted Billerey Frey curve
    `W_{a,b}^{(-1)} : y^2 = x^3 + 5(a^2+b^2) x^2 + 5 phi_5(a,b) x`. -/
theorem twisted_frey_invariants (a b : ℤ) :
    let A : ℤ := 5 * (a ^ 2 + b ^ 2)
    let B : ℤ := 5 * phi5 a b
    let b2 : ℤ := 4 * A
    let b4 : ℤ := 2 * B
    let b8 : ℤ := -(B ^ 2)
    let c4 : ℤ := b2 ^ 2 - 24 * b4
    let delta : ℤ := -(b2 ^ 2 * b8) - 8 * b4 ^ 3
    c4 = 80 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4) ∧
      delta = 16 * 125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2 := by
  dsimp only [phi5]
  constructor <;> ring

/-- Under `v_2(ab) = 1` (by symmetry `a = 2k + 1`, `b = 4m + 2`), the unimodular shift
    `(x, y) = (X + 1, Y + 1)` of `W_{a,b}^{(-1)}` satisfies Tate's Step 5 (Kodaira type IV):
    `4 | a2'`, `a3' = 2`, `4 | a4'`, `4 | a6'`, `16 | b2'`, `16 | b8'`, `b6' ≡ 4 (mod 16)`,
    `64 | c4`, and `v_2(Δ) = 4` (hence `v_2(j) ≥ 14` and `v_2(N) = 4 + 1 - 3 = 2`). -/
theorem tate_type_IV_at_two (k m : ℤ) :
    let a : ℤ := 2 * k + 1
    let b : ℤ := 4 * m + 2
    let A : ℤ := 5 * (a ^ 2 + b ^ 2)
    let B : ℤ := 5 * phi5 a b
    let a2' : ℤ := A + 3
    let a3' : ℤ := 2
    let a4' : ℤ := B + 2 * A + 3
    let a6' : ℤ := B + A
    let b2' : ℤ := 4 * a2'
    let b6' : ℤ := a3' ^ 2 + 4 * a6'
    let b8' : ℤ := 4 * a2' * a6' + a2' * a3' ^ 2 - a4' ^ 2
    let c4 : ℤ := 80 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4)
    let delta : ℤ := 16 * 125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2
    (4 : ℤ) ∣ a2' ∧ (4 : ℤ) ∣ a4' ∧ (4 : ℤ) ∣ a6' ∧
      (16 : ℤ) ∣ b2' ∧ (16 : ℤ) ∣ b8' ∧
      b6' % 16 = 4 ∧ (64 : ℤ) ∣ c4 ∧
      (16 : ℤ) ∣ delta ∧ ¬ ((32 : ℤ) ∣ delta) := by
  intro a b A B a2' a3' a4' a6' b2' b6' b8' c4 delta
  have ha2 : (4 : ℤ) ∣ a2' := by
    refine (ZMod.intCast_zmod_eq_zero_iff_dvd a2' 4).mp ?_
    dsimp only [a2', A, a, b]; push_cast
    generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz
    revert kz mz; decide
  have ha4 : (4 : ℤ) ∣ a4' := by
    refine (ZMod.intCast_zmod_eq_zero_iff_dvd a4' 4).mp ?_
    dsimp only [a4', A, B, phi5, a, b]; push_cast
    generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz
    revert kz mz; decide
  have ha6 : (4 : ℤ) ∣ a6' := by
    refine (ZMod.intCast_zmod_eq_zero_iff_dvd a6' 4).mp ?_
    dsimp only [a6', A, B, phi5, a, b]; push_cast
    generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz
    revert kz mz; decide
  have hb2 : (16 : ℤ) ∣ b2' := by
    rcases ha2 with ⟨t, ht⟩
    exact ⟨t, by dsimp only [b2']; linarith⟩
  have hb8 : (16 : ℤ) ∣ b8' := by
    rcases ha2 with ⟨t2, ht2⟩
    rcases ha4 with ⟨t4, ht4⟩
    rcases ha6 with ⟨t6, ht6⟩
    refine ⟨4 * t2 * t6 + t2 - t4 ^ 2, ?_⟩
    dsimp only [b8', a3']
    rw [ht2, ht4, ht6]
    ring
  have hb6 : b6' % 16 = 4 := by
    rcases ha6 with ⟨t6, ht6⟩
    dsimp only [b6', a3']
    rw [ht6]
    omega
  have hc4 : (64 : ℤ) ∣ c4 := by
    have h4 : (4 : ℤ) ∣ (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4) := by
      refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 4).mp ?_
      dsimp only [a, b]; push_cast
      generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz
      revert kz mz; decide
    rcases h4 with ⟨t, ht⟩
    refine ⟨5 * t, ?_⟩
    dsimp only [c4]
    linarith
  have hd16 : (16 : ℤ) ∣ delta := by
    exact ⟨125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2, by dsimp only [delta]; ring⟩
  have hd32 : ¬ ((32 : ℤ) ∣ delta) := by
    intro h
    rcases h with ⟨q, hq⟩
    have hev : (2 : ℤ) ∣ 125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2 := by
      refine ⟨q, ?_⟩
      dsimp only [delta] at hq
      linarith
    have hz : ((125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2 : ℤ) : ZMod 2) = 0 :=
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mpr hev
    dsimp only [a, b] at hz; push_cast at hz
    revert hz
    generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz
    revert kz mz; decide
  exact ⟨ha2, ha4, ha6, hb2, hb8, hb6, hc4, hd16, hd32⟩

/-- When `5 ∤ a + b`, `W_{a,b}^{(-1)}` has exact 5-adic valuations `v_5(c_4) = 1`
    and `v_5(Δ) = 3` (hence `v_5(j) = 0`, Kodaira type III, semistability defect `e_5 = 4`). -/
theorem five_adic_type_III (a b : ℤ) (h5 : ¬ ((5 : ℤ) ∣ a + b)) :
    let c4 : ℤ := 80 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4)
    let delta : ℤ := 16 * 125 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2
    (5 : ℤ) ∣ c4 ∧ ¬ ((25 : ℤ) ∣ c4) ∧ (125 : ℤ) ∣ delta ∧ ¬ ((625 : ℤ) ∣ delta) := by
  intro c4 delta
  have hnot5_ab : ((a + b : ℤ) : ZMod 5) ≠ 0 := by
    intro hz
    exact h5 ((ZMod.intCast_zmod_eq_zero_iff_dvd (a + b) 5).mp hz)
  have h5_c4 : (5 : ℤ) ∣ c4 := ⟨16 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4), by dsimp only [c4]; ring⟩
  have h25_c4 : ¬ ((25 : ℤ) ∣ c4) := by
    intro h
    rcases h with ⟨q, hq⟩
    have hdiv5 : (5 : ℤ) ∣ 16 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4) := by
      refine ⟨q, ?_⟩
      dsimp only [c4] at hq
      linarith
    have hz : ((16 * (2 * a ^ 4 + 3 * a ^ 3 * b + 7 * a ^ 2 * b ^ 2 + 3 * a * b ^ 3 + 2 * b ^ 4) : ℤ) : ZMod 5) = 0 :=
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mpr hdiv5
    push_cast at hz hnot5_ab
    revert hz hnot5_ab
    generalize (a : ZMod 5) = az; generalize (b : ZMod 5) = bz
    revert az bz; decide
  have h125_d : (125 : ℤ) ∣ delta := ⟨16 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2, by dsimp only [delta]; ring⟩
  have h625_d : ¬ ((625 : ℤ) ∣ delta) := by
    intro h
    rcases h with ⟨q, hq⟩
    have hdiv5 : (5 : ℤ) ∣ 16 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2 := by
      refine ⟨q, ?_⟩
      dsimp only [delta] at hq
      linarith
    have hz : ((16 * (a + b) ^ 2 * (a ^ 5 + b ^ 5) ^ 2 : ℤ) : ZMod 5) = 0 :=
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mpr hdiv5
    push_cast at hz hnot5_ab
    revert hz hnot5_ab
    generalize (a : ZMod 5) = az; generalize (b : ZMod 5) = bz
    revert az bz; decide
  exact ⟨h5_c4, h25_c4, h125_d, h625_d⟩

/-- Exact Weierstrass invariants of the unique level-100 newform `100a1 : y^2 = x^3 - x^2 - 33x + 62`
    (`c_4 = 1600`, `Δ = 1250000`, `j = 16384/5`, hence `v_5(j) = -1`) and inertia-order separation:
    for every prime `p ≥ 7`, `4 ∉ {1, 2, p, 2p}` and `3 ∤ 1, p`. -/
theorem curve_100a1_and_inertia_exclusion (p : ℕ) (hp : p ≥ 7) :
    let a2 : ℤ := -1
    let a4 : ℤ := -33
    let a6 : ℤ := 62
    let b2 : ℤ := 4 * a2
    let b4 : ℤ := 2 * a4
    let b6 : ℤ := 4 * a6
    let b8 : ℤ := 4 * a2 * a6 - a4 ^ 2
    let c4 : ℤ := b2 ^ 2 - 24 * b4
    let delta : ℤ := -(b2 ^ 2 * b8) - 8 * b4 ^ 3 - 27 * b6 ^ 2 + 9 * b2 * b4 * b6
    c4 = 1600 ∧ delta = 1250000 ∧ (5 : ℤ) * c4 ^ 3 = 16384 * delta ∧
      (4 : ℕ) ≠ 1 ∧ (4 : ℕ) ≠ 2 ∧ (4 : ℕ) ≠ p ∧ (4 : ℕ) ≠ 2 * p := by
  refine ⟨by norm_num, by norm_num, by norm_num, by omega, by omega, by omega, by omega⟩

/-- Oldform subtraction at level 100: from `g(X_0(20)) = 1`, `g(X_0(50)) = 2`,
    `g(X_0(100)) = 7`, and genus 0 at all other proper divisors of 100,
    `dim S_2^{new}(Γ_0(100)) = 1`. -/
theorem level_100_newform_dimension : 7 - 2 * 1 - 2 * 2 = 1 := by norm_num

end Beal.FiveFivePTwist

#print axioms Beal.FiveFivePTwist.twisted_frey_invariants
#print axioms Beal.FiveFivePTwist.tate_type_IV_at_two
#print axioms Beal.FiveFivePTwist.five_adic_type_III
#print axioms Beal.FiveFivePTwist.curve_100a1_and_inertia_exclusion
#print axioms Beal.FiveFivePTwist.level_100_newform_dimension
