module

public import Mathlib.Analysis.Complex.ExponentialBounds
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Algebra.DualNumber
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Algebra.Polynomial.Taylor
public import Mathlib.Algebra.QuadraticAlgebra.Defs
public import Mathlib.Algebra.Squarefree.Basic
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Rat.Lemmas
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Dynamics.PeriodicPts.Lemmas
public import Mathlib.FieldTheory.Finite.Basic
public import Mathlib.GroupTheory.Goursat
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.LinearAlgebra.Matrix.SpecialLinearGroup
public import Mathlib.NumberTheory.FLT.Three
public import Mathlib.NumberTheory.Multiplicity
public import Mathlib.NumberTheory.Padics.Hensel
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.RingTheory.Ideal.Quotient.Defs
public import Mathlib.RingTheory.Polynomial.Dickson
public import Mathlib.RingTheory.UniqueFactorizationDomain.Nat
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum.Prime
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-! Arithmetic certificates for ThreePowers.md, JointMultiplicities.md
and the quadratic descent notes. -/

public section

namespace Beal

noncomputable def logFactor (t : ℝ) : ℝ := max 10 (Real.log (5 * t))

private theorem logFactor_scale {T x : ℝ} (hT : 0 < T) (hx : 1 ≤ x) :
    logFactor (T * x) ≤ logFactor T * Real.sqrt x := by
  have hxpos : 0 < x := by linarith
  have hs : 1 ≤ Real.sqrt x := Real.one_le_sqrt.mpr hx
  have hl := Real.log_le_sub_one_of_pos (Real.sqrt_pos.2 hxpos)
  rw [Real.log_sqrt hxpos.le] at hl
  have hm : 10 ≤ logFactor T := le_max_left _ _
  have hm' : Real.log (5 * T) ≤ logFactor T := le_max_right _ _
  unfold logFactor at ⊢
  apply max_le
  · change 10 ≤ logFactor T * Real.sqrt x
    nlinarith [mul_nonneg (by linarith : 0 ≤ logFactor T) (sub_nonneg.mpr hs)]
  · rw [← mul_assoc, Real.log_mul (by positivity) hxpos.ne']
    change Real.log (5 * T) + Real.log x ≤ logFactor T * Real.sqrt x
    nlinarith [mul_nonneg (by linarith : 0 ≤ logFactor T - 2) (sub_nonneg.mpr hs)]

/-- Check an explicit threshold once to resolve the implicit logarithmic estimate. -/
theorem logFactor_cutoff {t T c d : ℝ} (hT : 0 < T)
    (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h : t ≤ 1 + c * logFactor t ^ 2 + d * logFactor t)
    (hcheck : 1 + c * logFactor T ^ 2 + d * logFactor T < T) : t < T := by
  by_contra! hlarge
  let x := t / T
  have hx : 1 ≤ x := (le_div_iff₀ hT).2 (by simpa using hlarge)
  have heq : T * x = t := by dsimp [x]; field_simp
  have hs := Real.one_le_sqrt.mpr hx
  have hs2 := Real.sq_sqrt (by linarith : 0 ≤ x)
  have hscale := logFactor_scale hT hx
  rw [heq] at hscale
  have hm : 0 ≤ logFactor T := (by norm_num : (0 : ℝ) ≤ 10).trans (le_max_left _ _)
  have hmt : 0 ≤ logFactor t := (by norm_num : (0 : ℝ) ≤ 10).trans (le_max_left _ _)
  have hsq := pow_le_pow_left₀ hmt hscale 2
  rw [mul_pow, hs2] at hsq
  have hsx : Real.sqrt x ≤ x := by nlinarith [mul_nonneg (sub_nonneg.mpr hs) (Real.sqrt_nonneg x)]
  have hlin := hscale.trans (mul_le_mul_of_nonneg_left hsx hm)
  have hscaled := mul_lt_mul_of_pos_right hcheck (by linarith : 0 < x)
  nlinarith [mul_le_mul_of_nonneg_left hsq hc, mul_le_mul_of_nonneg_left hlin hd]

private theorem log_lt_nat_of_decimal {z : ℝ} {n : ℕ} (hz : 0 < z)
    (h : z < (2.7 : ℝ) ^ n) : Real.log z < (n : ℝ) := by
  apply (Real.log_lt_iff_lt_exp hz).2
  calc
    z < (2.7 : ℝ) ^ n := h
    _ ≤ Real.exp 1 ^ n := pow_le_pow_left₀ (by norm_num) (by linarith [Real.exp_one_gt_d9]) _
    _ = Real.exp (n : ℝ) := by rw [← Real.exp_nat_mul]; simp

/-- The normalized height bound when the even base satisfies log(w)/v₂(w) ≤ 2. -/
theorem height_cutoff_even_base {t : ℝ} (h : t ≤ 1 + 66 * logFactor t ^ 2) :
    t < 10000 := by
  have hl := log_lt_nat_of_decimal (n := 11) (z := 50000) (by norm_num) (by norm_num)
  have hm : logFactor 10000 ≤ 11 := by
    apply max_le (by norm_num)
    norm_num at hl ⊢
    exact hl.le
  have hm0 : 0 ≤ logFactor 10000 := (by norm_num : (0 : ℝ) ≤ 10).trans (le_max_left _ _)
  apply logFactor_cutoff (c := 66) (d := 0) (by norm_num) (by norm_num) (by norm_num) (by simpa using h)
  nlinarith [pow_le_pow_left₀ hm0 hm 2]

/-- The normalized height bound at arbitrary log(w)/v₂(w) ≤ D, with D ≥ 1. -/
theorem height_cutoff_all_bases {t D : ℝ} (hD : 1 ≤ D)
    (h : t ≤ 1 + 26 * logFactor t ^ 2 + 200000 * D * logFactor t) :
    t < 4000000 * D * (1 + Real.log D) := by
  let L := 1 + Real.log D
  have hDp : 0 < D := by linarith
  have hL : 1 ≤ L := by dsimp [L]; linarith [Real.log_nonneg hD]
  have hLp : 0 < L := by linarith
  have hLD : L ≤ D := by dsimp [L]; linarith [Real.log_le_sub_one_of_pos hDp]
  have hconst := log_lt_nat_of_decimal (n := 17) (z := 20000000) (by norm_num) (by norm_num)
  let T := 4000000 * D * L
  have hT : 0 < T := by dsimp [T]; positivity
  have hm : logFactor T ≤ 17 * L := by
    apply max_le (by linarith)
    have heq : 5 * T = 20000000 * D * L := by dsimp [T]; ring
    rw [heq, Real.log_mul (by positivity) hLp.ne', Real.log_mul (by norm_num) hDp.ne']
    have hlog := Real.log_le_log hLp hLD
    dsimp [L] at hL ⊢
    norm_num at hconst
    linarith
  have hm0 : 0 ≤ logFactor T := (by norm_num : (0 : ℝ) ≤ 10).trans (le_max_left _ _)
  have hs := pow_le_pow_left₀ hm0 hm 2
  have hDL : 1 ≤ D * L := one_le_mul_of_one_le_of_one_le hD hL
  apply logFactor_cutoff hT (by norm_num) (by positivity) h
  dsimp [T] at ⊢
  change 1 + 26 * logFactor T ^ 2 + 200000 * D * logFactor T < 4000000 * D * L
  nlinarith [mul_le_mul_of_nonneg_right hLD hLp.le, mul_le_mul_of_nonneg_left hm hDp.le]

/-- The common depth of the two signed units saves a factor E after inserting
the height and coefficient bounds in Miyazaki–Pink, Proposition 3.1. -/
theorem least_exponent_depth_saving {E M B V P : ℝ} (hE : 0 < E) (hP : 0 ≤ P)
    (hB : 0 ≤ B) (hBM : B ≤ E*M)
    (hv : V * (Real.log 2)^4 * E^3 ≤ 36.1 * 8 * P * B^2) :
    V * E ≤ 1500 * P * M^2 := by
  have hlog : (2:ℝ)/3 ≤ Real.log 2 := by linarith [Real.log_two_gt_d9]
  have hc : (36.1:ℝ) * 8 ≤ 1500 * (Real.log 2)^4 := by
    linarith [pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2/3) hlog 4]
  have hpos : 0 < (Real.log 2)^4 * E^2 := by positivity
  apply (mul_le_mul_iff_left₀ hpos).mp
  calc
    V*E * ((Real.log 2)^4 * E^2) = V * (Real.log 2)^4 * E^3 := by ring
    _ ≤ _ := hv
    _ ≤ 36.1 * 8 * P * (E*M)^2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hB hBM 2) (by positivity)
    _ ≤ 1500 * P * M^2 * ((Real.log 2)^4 * E^2) := by
      have h := mul_le_mul_of_nonneg_right hc (mul_nonneg hP (sq_nonneg (E*M)))
      nlinarith only [h]

/-- Resolve the height inequality including the odd-base depths and the
even-base multiplicity, retaining the dependence on their ratio G. -/
theorem least_exponent_depth_cutoff {t G : ℝ} (hG : 1 ≤ G)
    (h : t ≤ 1 + 1600 * G * logFactor t ^ 2) :
    t < 400000 * G * (1 + Real.log G)^2 := by
  let w := 1 + Real.log G
  have hGp : 0 < G := by linarith
  have hw : 1 ≤ w := by dsimp [w]; linarith [Real.log_nonneg hG]
  have hwp : 0 < w := by linarith
  have hwG : w ≤ G := by dsimp [w]; linarith [Real.log_le_sub_one_of_pos hGp]
  have hn := log_lt_nat_of_decimal (n := 15) (z := 2000000) (by norm_num) (by norm_num)
  let T := 400000 * G * w^2
  have hT : 0 < T := by dsimp [T]; positivity
  have hm : logFactor T ≤ 15*w := by
    apply max_le (by linarith)
    have heq : 5*T = 2000000 * G * w^2 := by dsimp [T]; ring
    rw [heq, Real.log_mul (by positivity) (pow_ne_zero 2 hwp.ne'),
      Real.log_pow, Real.log_mul (by norm_num) hGp.ne']
    have hl := Real.log_le_log hwp hwG
    norm_num at hn ⊢
    dsimp [w] at hl ⊢
    linarith [Real.log_nonneg hG]
  have hm0 : 0 ≤ logFactor T :=
    (by norm_num : (0:ℝ) ≤ 10).trans (le_max_left _ _)
  have hsq := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hm0 hm 2)
    (show 0 ≤ 1600*G by positivity)
  have hbase : 1 ≤ G*w^2 :=
    one_le_mul_of_one_le_of_one_le hG (by nlinarith [sq_nonneg (w-1)])
  apply logFactor_cutoff (T := T) (c := 1600*G) (d := 0) hT
    (by positivity) (by norm_num) (by simpa using h)
  dsimp [T] at ⊢
  nlinarith only [hsq, hbase]

/-- The cube of the least pair product is bounded by the square of the
product of all three ordered exponents, including ties. -/
theorem least_exponent_pair_cube {a b c : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) :
    (a*b)^3 ≤ (a*b*c)^2 := by
  have h := mul_le_mul (hab.trans hbc) hbc (ha.trans hab) (ha.trans (hab.trans hbc))
  calc
    (a*b)^3 = (a*b)^2 * (a*b) := by ring
    _ ≤ (a*b)^2 * (c*c) := mul_le_mul_of_nonneg_left h (sq_nonneg _)
    _ = (a*b*c)^2 := by ring

#print axioms least_exponent_depth_saving
#print axioms least_exponent_depth_cutoff
#print axioms least_exponent_pair_cube

/-- Successive squarings of any residue 5 modulo 8 gain exactly one dyadic
digit each. This gives its order in the subgroup congruent to 1 modulo 4. -/
theorem full_dyadic_generator_squares (z : ℤ) (j : ℕ) :
    ∃ h : ℤ, (5+8*z)^(2^j) = 1 + (2:ℤ)^(j+2)*(2*h+1) := by
  induction j with
  | zero => exact ⟨z, by norm_num; ring⟩
  | succ j ih =>
    obtain ⟨h, hh⟩ := ih
    refine ⟨h + (2:ℤ)^j*(2*h+1)^2, ?_⟩
    rw [pow_succ (2:ℕ) j, pow_mul, hh]
    simp only [pow_succ]
    ring

/-- The chosen odd exponent class gives the required residue for the signed
difference, where M denotes the exact 2-part of the even power. -/
theorem full_dyadic_signed_residue {A B M : ℤ} (ha : Odd A)
    (hb : B ≡ A*(1+M) [ZMOD 2*M]) : A-B ≡ M [ZMOD 2*M] := by
  obtain ⟨j, hj⟩ := ha
  rw [Int.modEq_iff_dvd] at hb ⊢
  obtain ⟨t, ht⟩ := hb
  refine ⟨j+1-t, ?_⟩
  rw [hj] at ht ⊢
  linear_combination -ht

/-- Congruence to an odd multiple of M modulo 2M specifies the exact
dyadic valuation when M is a power of two. -/
theorem full_dyadic_exact_part {M V : ℤ} (hM : M ≠ 0) (u : ℤ) :
    2*M ∣ V - M*(2*u+1) ↔ M ∣ V ∧ ¬ 2*M ∣ V := by
  constructor
  · rintro ⟨t, ht⟩
    have h : V = M*(2*(u+t)+1) := by linear_combination ht
    refine ⟨⟨_, h⟩, ?_⟩
    rintro ⟨z, hz⟩
    have heq : M*(2*(u+t)+1) = M*(2*z) := by rw [← h, hz]; ring
    have := mul_left_cancel₀ hM heq
    omega
  · rintro ⟨⟨x, rfl⟩, h⟩
    have hx : ¬ (2:ℤ) ∣ x := by
      rintro ⟨t, rfl⟩
      exact h ⟨t, by ring⟩
    have hodd : x = 2*(x/2)+1 := by omega
    refine ⟨x/2-u, ?_⟩
    linear_combination M*hodd

/-- Below twice the required modulus, the size condition forces zero defect. -/
theorem full_dyadic_small_defect {D modulus smaller : ℤ} (hmod : 0 < modulus)
    (hD : modulus ∣ D) (hsize : 2*|D| ≤ smaller) (hsmall : smaller < 2*modulus) :
    D = 0 := by
  obtain ⟨z, rfl⟩ := hD
  by_contra hn
  have hz : z ≠ 0 := fun h => hn (by simp [h])
  have hzabs : 1 ≤ |z| := by have := abs_pos.mpr hz; omega
  rw [abs_mul, abs_of_pos hmod] at hsize
  linarith [mul_le_mul_of_nonneg_left hzabs hmod.le]

#print axioms full_dyadic_generator_squares
#print axioms full_dyadic_signed_residue
#print axioms full_dyadic_exact_part
#print axioms full_dyadic_small_defect

/-- Positive odd root distances with this prime support force the even distance
to have valuation exactly one. All three possible placements are included. -/
theorem even_distance_mod_four {a b e : ℕ} (ha : a % 12 = 1) (hb : b % 12 = 1)
    (he : ¬ 3 ∣ e) (hsum : a + b = e ∨ a + e = b ∨ b + e = a) : e % 4 = 2 := by
  omega

/-- The prescribed residues at a growing prime pass exactly k powers of it. -/
theorem prescribed_power_divisibility {q k r s a b : ℕ} (hq : 0 < q) (hk : 0 < k)
    (hr : Odd r) (hqr : ¬ q ∣ r)
    (ha : (a : ZMod (q ^ (k + 1))) = -1 + (q ^ k : ℕ))
    (hb : (b : ZMod (q ^ (k + 1))) = 1) :
    q ^ k ∣ a ^ r + b ^ s ∧ ¬ q ^ (k + 1) ∣ a ^ r + b ^ s := by
  let c : ZMod (q ^ (k + 1)) := (q ^ k : ℕ)
  have hc : c ^ 2 = 0 := by
    dsimp [c]
    rw [← Nat.cast_pow, ZMod.natCast_eq_zero_iff, ← pow_mul]
    exact pow_dvd_pow q (by omega)
  have hbin (j : ℕ) : (1 - c) ^ j = 1 - j * c := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [pow_succ (1 - c) j, ih, Nat.cast_succ]
      linear_combination (j : ZMod (q ^ (k + 1))) * hc
  have hmod : a ^ r + b ^ s ≡ r * q ^ k [MOD q ^ (k + 1)] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_add, Nat.cast_pow a, Nat.cast_pow b, Nat.cast_mul, ha, hb, one_pow]
    change (-1 + c) ^ r + 1 = r * c
    rw [show -1 + c = -(1 - c) by ring, hr.neg_pow, hbin]
    ring
  refine ⟨(hmod.dvd_iff (pow_dvd_pow q (by omega))).mpr (dvd_mul_left _ _), ?_⟩
  intro h
  have hh := (hmod.dvd_iff (dvd_refl _)).mp h
  rw [pow_succ, Nat.mul_comm r] at hh
  exact hqr ((Nat.mul_dvd_mul_iff_left (pow_pos hq k)).mp hh)

private theorem common_unit_parameter {G : Type*} [CommGroup G] {r s : ℕ}
    (hrs : r.Coprime s) {a b : G} (hab : a ^ r = b ^ s) :
    ∃ z : G, z ^ s = a ∧ z ^ r = b := by
  have bezout := Nat.gcd_eq_gcd_ab r s
  rw [hrs.gcd_eq_one, Nat.cast_one] at bezout
  have combine (x : G) : (x ^ r) ^ r.gcdA s * (x ^ s) ^ r.gcdB s = x := by
    rw [← zpow_natCast x r, ← zpow_mul, ← zpow_natCast x s, ← zpow_mul,
      ← zpow_add, ← bezout, zpow_one]
  have commute (x : G) (i : ℤ) (n : ℕ) : (x ^ i) ^ n = (x ^ n) ^ i := by
    rw [← zpow_natCast (x ^ i) n, ← zpow_mul, ← zpow_natCast x n, ← zpow_mul, mul_comm]
  refine ⟨b ^ r.gcdA s * a ^ r.gcdB s, ?_, ?_⟩
  · rw [mul_pow, commute, commute, ← hab]
    exact combine a
  · rw [mul_pow, commute, commute, hab]
    exact combine b

private theorem unit_sum_iff {N r s : ℕ} (hN : 1 < N) (a b : (ZMod N)ˣ) :
    (a : ZMod N).val ^ r + (b : ZMod N).val ^ s = N ↔
    (a : ZMod N) ^ r + (b : ZMod N) ^ s = 0 ∧
    (a : ZMod N).val ^ r < N ∧ (b : ZMod N).val ^ s < N := by
  let : NeZero N := ⟨by omega⟩
  let : Fact (1 < N) := ⟨hN⟩
  have hA := pow_pos (ZMod.val_pos.mpr a.ne_zero) r
  have hB := pow_pos (ZMod.val_pos.mpr b.ne_zero) s
  constructor
  · intro he
    have he0 := congrArg (fun n : ℕ => (n : ZMod N)) he
    simp only [Nat.cast_add, Nat.cast_pow, ZMod.natCast_zmod_val, ZMod.natCast_self] at he0
    exact ⟨he0, by omega, by omega⟩
  · rintro ⟨hzero, ha, hb⟩
    have hd : N ∣ (a : ZMod N).val ^ r + (b : ZMod N).val ^ s := by
      apply (ZMod.natCast_eq_zero_iff _ _).mp
      simpa only [Nat.cast_add, Nat.cast_pow, ZMod.natCast_zmod_val] using hzero
    obtain ⟨j, hj⟩ := hd
    have hjlt : j < 2 := Nat.lt_of_mul_lt_mul_left (by omega : N * j < N * 2)
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl
    · simp only [Nat.mul_zero] at hj
      omega
    · simpa using hj

/-- An exact test at the full right-hand modulus. Unit values are the positive
least residues. Distinct reduced left exponents can be ordered with r odd. -/
theorem power_sum_iff_short_residues {N r s : ℕ} (hN : 1 < N)
    (hr : Odd r) (hrs : r.Coprime s) :
    (∃ a b : (ZMod N)ˣ, (a : ZMod N).val ^ r + (b : ZMod N).val ^ s = N) ↔
    ∃ z : (ZMod N)ˣ, (-(z : ZMod N) ^ s).val ^ r < N ∧
      ((z : ZMod N) ^ r).val ^ s < N := by
  constructor
  · rintro ⟨a, b, he⟩
    obtain ⟨he0, hA, hB⟩ := (unit_sum_iff hN a b).mp he
    have hab : (-a) ^ r = b ^ s := by
      apply Units.ext
      change (-(a : ZMod N)) ^ r = (b : ZMod N) ^ s
      rw [hr.neg_pow]
      linear_combination -he0
    obtain ⟨z, hz, hz'⟩ := common_unit_parameter hrs hab
    have ha : (z : ZMod N) ^ s = -a := congrArg Units.val hz
    have hb : (z : ZMod N) ^ r = b := congrArg Units.val hz'
    exact ⟨z, by simpa only [ha, neg_neg] using hA, by simpa only [hb] using hB⟩
  · rintro ⟨z, hA, hB⟩
    refine ⟨-(z ^ s), z ^ r, (unit_sum_iff hN _ _).mpr ⟨?_, hA, hB⟩⟩
    change (-(z : ZMod N) ^ s) ^ r + ((z : ZMod N) ^ r) ^ s = 0
    rw [hr.neg_pow, ← pow_mul, ← pow_mul, Nat.mul_comm s r, neg_add_cancel]

/-- The equal-left-exponent branch, including fourth powers. -/
theorem equal_power_sum_iff_short_residues {N e : ℕ} (hN : 1 < N) :
    (∃ a b : (ZMod N)ˣ, (a : ZMod N).val ^ e + (b : ZMod N).val ^ e = N) ↔
    ∃ t b : (ZMod N)ˣ, t ^ e = -1 ∧
      ((t * b : (ZMod N)ˣ) : ZMod N).val ^ e < N ∧ (b : ZMod N).val ^ e < N := by
  constructor
  · rintro ⟨a, b, he⟩
    obtain ⟨h0, hA, hB⟩ := (unit_sum_iff hN a b).mp he
    have hneg : a ^ e = -(b ^ e) := by
      apply Units.ext
      change (a : ZMod N) ^ e = -(b : ZMod N) ^ e
      linear_combination h0
    refine ⟨a / b, b, ?_, ?_, hB⟩
    · rw [div_pow, hneg, div_eq_mul_inv, neg_mul, mul_inv_cancel]
    · simpa using hA
  · rintro ⟨t, b, ht, hA, hB⟩
    refine ⟨t * b, b, (unit_sum_iff hN _ _).mpr ⟨?_, hA, hB⟩⟩
    have ht' : (t : ZMod N) ^ e = -1 := congrArg Units.val ht
    change ((t : ZMod N) * (b : ZMod N)) ^ e + (b : ZMod N) ^ e = 0
    rw [mul_pow, ht', neg_one_mul, neg_add_cancel]

/-- An intertwiner of two nontrivial Tate inertia matrices fixes their common
invariant line. Its determinant times the source valuation is the target
valuation times a square. The hypotheses are the two top entries of MU = U'M. -/
theorem tame_inertia_determinant {K : Type*} [Field K] {a b c d n n' : K}
    (hn' : n' ≠ 0) (h₁ : a = a + n' * c) (h₂ : a * n + b = b + n' * d) :
    c = 0 ∧ (a * d - b * c) * n = n' * d ^ 2 := by
  have hz : n' * c = 0 := by linear_combination -h₁
  have hc := (mul_eq_zero.mp hz).resolve_left hn'
  refine ⟨hc, ?_⟩
  rw [hc, mul_zero, sub_zero]
  linear_combination d * h₂

/-- Two local inertia identities with one global multiplier force a square
product of the four discriminant valuations. -/
theorem common_tame_multiplier {K : Type*} [Field K] {δ n₁ n₂ m₁ m₂ d₁ d₂ : K}
    (hδ : δ ≠ 0) (h₁ : δ * n₁ = m₁ * d₁ ^ 2) (h₂ : δ * n₂ = m₂ * d₂ ^ 2) :
    ∃ w : K, n₁ * n₂ * (m₁ * m₂) = w ^ 2 := by
  refine ⟨m₁ * m₂ * d₁ * d₂ / δ, ?_⟩
  rw [div_pow, eq_div_iff (pow_ne_zero 2 hδ)]
  calc
    _ = (δ * n₁) * (δ * n₂) * (m₁ * m₂) := by ring
    _ = _ := by rw [h₁, h₂]; ring

/-- The three forbidden square classes from the two possible levels of the septic. -/
theorem septic_incompatible_multipliers : ∀ d : ZMod 7,
    d ^ 2 ≠ (3 - 4) * (3 * 6) ∧ d ^ 2 ≠ 6 * 2 ∧ d ^ 2 ≠ 2 * 6 * 2 := by
  decide +kernel

/-- One CRT modulus handles 7³ and every prime below 1000 that is 1 mod 7. -/
def septicLocalModulus : ℕ :=
  152448453932030585989529206591242084474609753512907793724306326349281165499

set_option maxRecDepth 4096 in
theorem septic_local_coverage : 343 ∣ septicLocalModulus ∧
    ∀ j : Fin 143, Nat.Prime (7 * j.val + 1) → 7 * j.val + 1 ∣ septicLocalModulus := by
  decide +kernel

/-- A unit solution to the diagonal septic simultaneously at these moduli. -/
theorem septic_local_units : ∃ x y : ℕ, (x * y).Coprime septicLocalModulus ∧
    8 * x ^ 7 + 729 * y ^ 7 ≡ 25 [MOD septicLocalModulus] := by
  refine ⟨128601147166198569079370197481585945362007066698265781128475129173377484414,
    137585580705802676472836415196373479863861440143681870024319781825499749811, ?_⟩
  decide +kernel

/-- A cube and a fourth power realize the dyadic trace condition, with the
last odd prime appearing only once. -/
theorem odd_cofactor_trace_example :
    1663 ^ 3 + 223 ^ 4 = 2 ^ 11 * 3453181 ∧
    Nat.Prime 1663 ∧ Nat.Prime 223 ∧ Nat.Prime 3453181 := by
  norm_num

/-- The real and imaginary components of a power cannot both have
small Lehmer factors when its norm is large. -/
theorem paired_factor_bound {H C P Q U V L : ℤ}
    (hP : 0 ≤ P) (hQ : 0 ≤ Q) (hs : P + Q = 4 * C)
    (hn : 4 * H = P * V ^ 2 + Q * U ^ 2)
    (hu : U ^ 2 ≤ L ^ 2) (hv : V ^ 2 ≤ L ^ 2) : H ≤ C * L ^ 2 := by
  have h := add_le_add (mul_le_mul_of_nonneg_left hv hP) (mul_le_mul_of_nonneg_left hu hQ)
  rw [← hn, ← add_mul, hs] at h
  linarith

theorem paired_factor_size {n : ℕ} (hn : 4 ≤ n) : (n + 1) ^ 2 < 3 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    calc
      (n + 1 + 1) ^ 2 ≤ 3 * (n + 1) ^ 2 := by nlinarith
      _ < 3 * 3 ^ n := Nat.mul_lt_mul_of_pos_left ih (by decide)
      _ = 3 ^ (n + 1) := by rw [pow_succ, Nat.mul_comm]

/-- Recover the full order from its involution and its tests at the
odd primes dividing the supplied exponent, including repeated prime factors. -/
theorem exact_order_from_prime_divisors {G : Type*} [Monoid G] {j : G} {u : ℕ}
    (hne : j ^ u ≠ 1) (hsq : (j ^ u) ^ 2 = 1)
    (hodd : ∀ p : ℕ, p.Prime → p ≠ 2 → p ∣ u → (j ^ (u / p)) ^ 2 ≠ 1) :
    orderOf j = 2 * u := by
  have hj : j ^ (2 * u) = 1 := by rwa [Nat.mul_comm, pow_mul]
  obtain ⟨m, hm⟩ := orderOf_dvd_of_pow_eq_one hj
  by_cases hm1 : m = 1
  · simpa [hm1] using hm.symm
  obtain ⟨p, hp, ⟨t, ht⟩⟩ := Nat.exists_prime_and_dvd hm1
  have hprod : 2 * u = p * (orderOf j * t) := by rw [hm, ht]; ring
  exfalso
  by_cases hp2 : p = 2
  · subst p
    have hu : u = orderOf j * t := by omega
    exact hne (by rw [hu, pow_mul, pow_orderOf_eq_one, one_pow])
  · have hpu : p ∣ u := (hp.dvd_mul.mp ⟨_, hprod⟩).resolve_left
      (fun h => ((Nat.dvd_prime Nat.prime_two).mp h).elim hp.ne_one hp2)
    have hquot : 2 * (u / p) = orderOf j * t := by
      apply Nat.eq_of_mul_eq_mul_left hp.pos
      calc
        p * (2 * (u / p)) = 2 * ((u / p) * p) := by ring
        _ = p * (orderOf j * t) := by rwa [Nat.div_mul_cancel hpu]
    exact hodd p hp hp2 hpu (by rw [← pow_mul, Nat.mul_comm _ 2, hquot, pow_mul,
      pow_orderOf_eq_one, one_pow])

/-- Count the reduced positive binary quadratic forms at negative fundamental
discriminant −D, using |b| ≤ a ≤ c and the usual boundary sign convention. -/
def reducedFormCount (D : ℕ) : ℕ :=
  ((List.range (D / 3).sqrt).map fun i =>
    let a := i + 1
    ((List.range (a + 1)).map fun b =>
      let n := b ^ 2 + D
      let c := n / (4 * a)
      if n % (4 * a) ≠ 0 ∨ c < a then 0
      else if b = 0 ∨ b = a ∨ c = a then 1 else 2).sum).sum

theorem quadratic_form_counts :
    reducedFormCount 104 = 6 ∧ reducedFormCount 167 = 11 ∧ reducedFormCount 424 = 6 ∧
    reducedFormCount 591 = 22 ∧ reducedFormCount 1663 = 17 := by decide +kernel

/-- The underlying rational sum is an eleventh power modulo 683. Both
dyadic corrections to its quadratic ratio fail the eleventh-power test. -/
theorem quadratic_control_at_683 :
    let w : ZMod 683 := 200
    let a : ZMod 683 := 1663 ^ 2
    let b : ZMod 683 := 223 ^ 2 * w
    w ^ 2 = -1663 ∧ a - b ≠ 0 ∧ a + b = 628 * (a - b) ∧
    209 - 17 * w ≠ 0 ∧ 209 + 17 * w = 568 * (209 - 17 * w) ∧
    (34 : ZMod 683) ^ 11 = 1663 ^ 3 + 223 ^ 4 ∧
    (628 : ZMod 683) ^ 17 = 43 * 568 ^ 2 ∧ (628 : ZMod 683) ^ 17 * 568 ^ 2 = 96 ∧
    (43 : ZMod 683) ^ 62 = 341 ∧ (96 : ZMod 683) ^ 62 = 4 := by decide +kernel

theorem quadratic_norm_witnesses :
    Nat.Prime 167 ∧ Nat.Prime 197 ∧ Nat.Prime 263 ∧ Nat.Prime 311 ∧ Nat.Prime 683 ∧
    209 ^ 2 + 1663 * 17 ^ 2 = 4 * 2 ^ 17 ∧
    311 = 12 ^ 2 + 167 ∧ (126 : ZMod 263) ^ 2 = -167 ∧
    (4 : ZMod 23) ^ 2 = -7 ∧ (1 + 4 : ZMod 23) = 6 * (1 - 4) ∧
    (6 : ZMod 23) ^ 2 = 13 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, ?_⟩
  decide +kernel

/-- Frobenius kills the linear coefficient in the quadratic algebra modulo
a ramified prime. -/
theorem ramified_power_linear_zero (p : ℕ) (w : DualNumber (ZMod p)) :
    (w ^ p).snd = 0 := by
  simp [TrivSqZeroExt.snd_pow, nsmul_eq_mul]

/-- A dyadic correction with nonzero linear coefficient still has a
nonzero coefficient after squaring in odd characteristic. -/
theorem ramified_correction_not_power {p : ℕ} {v w : DualNumber (ZMod p)}
    (hf : v.fst = 1) (hs : (2 : ZMod p) * v.snd ≠ 0) : v ^ 2 ≠ w ^ p := by
  intro he
  have hz : (v ^ 2).snd = 0 := he ▸ ramified_power_linear_zero p w
  rw [pow_two, DualNumber.snd_mul, hf, one_mul, mul_one, ← two_mul] at hz
  exact hs hz

/-- In the narrow class quotient, the contribution from outside the given
prime must have nontrivial square when the two classes disagree. -/
theorem quartic_outside_factor {G : Type*} [Monoid G] {a g j : G} {s k : ℕ}
    (hg : g ^ 2 = 1) (hs : Odd s) (hne : g ≠ a) (h : g ^ (s + 2 * k) * j ^ 2 = a) :
    j ^ 2 ≠ 1 := by
  intro hj
  obtain ⟨n, hn⟩ := hs
  have he : s + 2 * k = 2 * (n + k) + 1 := by omega
  rw [he, pow_add, pow_mul, hg, one_pow, pow_one, one_mul, hj, mul_one] at h
  exact hne h

/-- The discriminant of the cubic for the real part of a cube root of the
quadratic ratio; the quadratic resolvent has square class 3XY. -/
theorem reflected_cubic_discriminant {X Y c : ℤ} (h : c ^ 3 = X + Y) :
    -4 * (-3 * c ^ 2) ^ 3 - 27 * (-2 * (X - Y)) ^ 2 = 432 * X * Y := by
  linear_combination 108 * (c ^ 3 + X + Y) * h

theorem moving_dyadic_norm (p h : ℤ) :
    (p - h) ^ 2 + p * (2 * h - p) = h ^ 2 := by ring

/-- The explicit quartic Frobenius and the prime class behind the
ray-class control with left bases 2 and 101. -/
theorem generator_prime_witnesses :
    Nat.Prime 73 ∧ Nat.Prime 1753 ∧ 13 ^ 2 = 73 + 6 * 4 ^ 2 ∧
    (449 : ZMod 1753) ^ 2 = 6 ∧ (13 + 4 * 449 : ZMod 1753) ^ 876 = -1 ∧
    Nat.Prime 101 ∧ 2 * 11 ^ 2 + 101 = 7 ^ 3 ∧ (2 : ZMod 9) ^ 5 = 5 ∧
    (2 : ZMod 9) ^ 6 = 1 ∧ (101 : ZMod 9) = 2 ∧
    (∀ x : ZMod 13, x ^ 2 ≠ 606) ∧ (∀ x : ZMod 17, x ^ 2 ≠ 606) ∧
    24 ^ 2 + 30 = 606 ∧ 26 ^ 2 = 606 + 70 ∧ 23 ^ 2 + 77 = 606 ∧
    25 ^ 2 = 606 + 19 ∧ 49 ^ 2 + 23 = 606 * 2 ^ 2 := by decide +kernel

theorem reflection_certificates :
    reducedFormCount 696 = 12 ∧ 3 * 47 ^ 2 + 58 * 2 ^ 2 = 19 ^ 3 ∧
    15 ^ 2 + 7 = 58 * 2 ^ 2 ∧ 7 ^ 2 + 9 = 58 ∧
    (∀ x : ZMod 5, x ^ 2 ≠ 318) ∧ (∀ x : ZMod 7, x ^ 2 ≠ 318) ∧
    (∀ x : ZMod 11, x ^ 2 ≠ 318) ∧ (∀ x : ZMod 13, x ^ 2 ≠ 318) ∧
    (∀ x : ZMod 17, x ^ 2 ≠ 318) ∧
    Nat.Prime 509 ∧ 9 ^ 2 * (2 ^ 9 - 509) < 509 ∧ 253 ^ 2 + 3 * 509 = 2 ^ 16 := by
  decide +kernel

/-- The same square coordinates select the prime in the real field and
recover a square root from the imaginary norm. -/
theorem common_orientation_root {k : Type*} [Field k] {E F x z : k}
    (hx : x ≠ 0) (h : E * z ^ 2 = F * x ^ 2) :
    (-(E * z) / x) ^ 2 = E * F ∧ E * z + x * (-(E * z) / x) = 0 := by
  constructor
  · rw [div_pow]
    apply (div_eq_iff (pow_ne_zero 2 hx)).2
    linear_combination E * h
  · rw [mul_comm x _, div_mul_cancel₀ _ hx, add_neg_cancel]

/-- On the 2-primary part, invert an odd exponent in the common
congruence. Both bases then belong to the same cyclic subgroup. -/
theorem orientation_cyclic_source {G : Type*} [Monoid G] {a c : G} {r u m k d : ℕ}
    (h : a ^ r = c ^ u) (hc : c ^ m = 1) (hinv : u * d = m * k + 1) :
    (a ^ r) ^ d = c := by
  rw [h, ← pow_mul, hinv, pow_add, pow_mul, hc, one_pow, pow_one, one_mul]

/-- Canonical orientations of the two noncentral primes in the even
right-base example. The imaginary coordinates are coefficients of √6. -/
theorem joint_orientation_control :
    let v₁ : QuadraticAlgebra (ZMod 11) 6 0 := ⟨0, 1⟩
    let v₂ : QuadraticAlgebra (ZMod 1327) 6 0 := ⟨0, 1⟩
    Nat.Prime 1327 ∧ 3 + 11 * 1327 = 146 * 10 ^ 2 ∧
    (v₁ * (⟨13, 4⟩ : QuadraticAlgebra (ZMod 11) 6 0) ^ 6).re = 3 ∧
    (v₂ * (⟨13, 4⟩ : QuadraticAlgebra (ZMod 1327) 6 0) ^ 664).re = 133 ∧
    (6 : ZMod 11) ^ 5 = -1 ∧ (6 : ZMod 1327) ^ 663 = -1 ∧
    (3 : ZMod 11) ^ 5 = 1 ∧ (133 : ZMod 1327) ^ 663 = 1 ∧
    (26 : ZMod 73) ^ 36 = -1 := by decide +kernel

/-- A positive base C congruent to 3 at this middle prime forces the
outside exponents to agree modulo four. Both possible roots for its
square factor have the same quadratic character. -/
theorem orientation_lock_at_73 :
    (3 : ZMod 73) ^ 6 = -1 ∧ (3 : ZMod 73) ^ 4 ≠ 1 ∧
    (15 : ZMod 73) ^ 2 = 6 ∧
    ∀ c : ZMod 73, 2 * c ^ 2 = 3 → c ^ 36 = -1 := by decide +kernel

theorem all_exponent_orientation_control :
    let v₁ : QuadraticAlgebra (ZMod 59) 6 0 := ⟨0, 1⟩
    let v₂ : QuadraticAlgebra (ZMod 7) 6 0 := ⟨0, 1⟩
    43 ^ 2 = 1753 + 6 * 4 ^ 2 ∧ 73 * 59 * 7 = 30149 ∧
    (v₁ * (⟨-43, 4⟩ : QuadraticAlgebra (ZMod 59) 6 0) ^ 30).re = 55 ∧
    (v₂ * (⟨-43, 4⟩ : QuadraticAlgebra (ZMod 7) 6 0) ^ 4).re = 5 ∧
    (-86 : ZMod 1753) ^ 876 = -1 ∧ (55 : ZMod 59) ^ 29 = -1 ∧
    (5 : ZMod 7) ^ 3 = -1 ∧ (17 : ZMod 73) ^ 36 = -1 := by decide +kernel

/-- Applying an additive-valued character to a unit power relation
gives one row of the exponent system. -/
theorem base_character_row {G : Type*} [Monoid G] {p r s : ℕ}
    (f : G →* Multiplicative (ZMod p)) {a b : G} (h : a ^ r = b ^ s) :
    (f a).toAdd * r = (f b).toAdd * s := by
  have hp := (map_pow f a r).symm.trans ((congrArg f h).trans (map_pow f b s))
  have hr := congrArg Multiplicative.toAdd hp
  change r • (f a).toAdd = s • (f b).toAdd at hr
  simpa only [nsmul_eq_mul, mul_comm] using hr

/-- The three base characters constrain the same exponent vector. -/
theorem three_base_character_kernel {K : Type*} [Field K]
    {bA cA aB cB aC bC r s u : K}
    (hA : bA * s = cA * u) (hB : aB * r = cB * u) (hC : aC * r = bC * s)
    (hD : bA * cB * aC - cA * aB * bC ≠ 0) : r = 0 ∧ s = 0 ∧ u = 0 := by
  set D := bA * cB * aC - cA * aB * bC with hDef
  have hr : D * r = 0 := by
    rw [hDef]
    linear_combination bC * cB * hA - cA * bC * hB + bA * cB * hC
  have hs : D * s = 0 := by
    rw [hDef]
    linear_combination cB * aC * hA - cA * aC * hB + cA * aB * hC
  have hu : D * u = 0 := by
    rw [hDef]
    linear_combination bC * aB * hA - bA * aC * hB + bA * aB * hC
  exact ⟨(mul_eq_zero.mp hr).resolve_left hD, (mul_eq_zero.mp hs).resolve_left hD,
    (mul_eq_zero.mp hu).resolve_left hD⟩

theorem three_base_character_divisibility {p r s u : ℕ} [Fact p.Prime]
    {bA cA aB cB aC bC : ZMod p}
    (hA : bA * s = cA * u) (hB : aB * r = cB * u) (hC : aC * r = bC * s)
    (hD : bA * cB * aC - cA * aB * bC ≠ 0) : p ∣ r ∧ p ∣ s ∧ p ∣ u := by
  obtain ⟨hr, hs, hu⟩ := three_base_character_kernel (K := ZMod p)
    (r := (r : ZMod p)) (s := (s : ZMod p)) (u := (u : ZMod p)) hA hB hC hD
  exact ⟨(ZMod.natCast_eq_zero_iff _ _).mp hr, (ZMod.natCast_eq_zero_iff _ _).mp hs,
    (ZMod.natCast_eq_zero_iff _ _).mp hu⟩

/-- Two exponent pairs admitted by the same unit relation have determinant
divisible by the orders of both units. -/
theorem base_order_determinant {G : Type*} [Group G] {y z : G} {i j k l : ℕ}
    (h : y ^ i = z ^ j) (h' : y ^ k = z ^ l) :
    i * l ≡ k * j [MOD (orderOf y).lcm (orderOf z)] := by
  have eqpow {a b : G} {v w t f : ℕ} (hv : a ^ v = b ^ w) (ht : a ^ t = b ^ f) :
      a ^ (v * f) = a ^ (t * w) := by
    calc
      a ^ (v * f) = (b ^ w) ^ f := by rw [pow_mul, hv]
      _ = (b ^ f) ^ w := by rw [← pow_mul, ← pow_mul, Nat.mul_comm w]
      _ = a ^ (t * w) := by rw [pow_mul, ht]
  have hy := pow_eq_pow_iff_modEq.mp (eqpow h h')
  have hz : i * l ≡ k * j [MOD orderOf z] := by
    simpa only [Nat.mul_comm] using (pow_eq_pow_iff_modEq.mp (eqpow h'.symm h.symm))
  apply Nat.modEq_iff_dvd.mpr
  exact Int.natCast_dvd.mpr (Nat.lcm_dvd (Int.natCast_dvd.mp (Nat.modEq_iff_dvd.mp hy))
    (Int.natCast_dvd.mp (Nat.modEq_iff_dvd.mp hz)))

/-- Given the exponent cap, the unequal next digits in the balanced
controls exclude a different odd exponent at the same growing prime. -/
theorem unequal_digit_excludes_equality {q k a b c r s u : ℕ} (hq : 0 < q) (hk : 0 < k)
    (hr : Odd r) (hrpos : 0 < r) (hrq : r < q) (hku : k < u) (hc : q ∣ c)
    (ha : (a : ZMod (q ^ (k + 1))) = -1 + (q ^ k : ℕ))
    (hb : (b : ZMod (q ^ (k + 1))) = 1) : a ^ r + b ^ s ≠ c ^ u := by
  have hqr : ¬ q ∣ r := fun h => hrq.not_ge (Nat.le_of_dvd hrpos h)
  have hfail := (prescribed_power_divisibility (s := s) hq hk hr hqr ha hb).2
  intro he
  apply hfail
  rw [he]
  obtain ⟨m, rfl⟩ := hc
  rw [mul_pow]
  exact (pow_dvd_pow q hku).trans (Nat.dvd_mul_right _ _)

/-- Distinct monomials below half the modulus stay distinct after
identifying a residue with its negative. -/
theorem small_monomials_injective {y z m a b c d : ℕ} (hy : 1 < y) (hz : 1 < z)
    (hcop : y.Coprime z) (h₁ : 2 * (y ^ a * z ^ b) < m) (h₂ : 2 * (y ^ c * z ^ d) < m)
    (h : (y ^ a * z ^ b ≡ y ^ c * z ^ d [MOD m]) ∨ m ∣ y ^ a * z ^ b + y ^ c * z ^ d) :
    a = c ∧ b = d := by
  have he : y ^ a * z ^ b = y ^ c * z ^ d := by
    rcases h with h | h
    · exact h.eq_of_lt_of_lt (by omega) (by omega)
    · have hpos : 0 < y ^ a * z ^ b + y ^ c * z ^ d := by positivity
      have := Nat.le_of_dvd hpos h
      omega
  have hdiv {i j k l : ℕ} (hk : y ^ i * z ^ j = y ^ k * z ^ l) : y ^ i ∣ y ^ k := by
    apply (hcop.pow i l).dvd_of_dvd_mul_right
    rw [← hk]
    exact Nat.dvd_mul_right _ _
  have hac := (Nat.pow_right_inj hy).mp (Nat.dvd_antisymm (hdiv he) (hdiv he.symm))
  subst c
  exact ⟨rfl, (Nat.pow_right_inj hz).mp (Nat.eq_of_mul_eq_mul_left (by positivity) he)⟩

/-- Margins for the two placements of the largest base in the
half-precision exponent comparison. -/
theorem balanced_band_margin {x : ℝ} (hx : 50 ≤ x) :
    2 * (7 / 10) * (2 * (x ^ 2 / 13) + 8 / 5) < (x / 2 - 7 / 10) ^ 2 ∧
    2 * (11 / 10) * (x ^ 2 / 13 + 11 / 10) < (x / 2) ^ 2 := by
  have h := mul_nonneg (by linarith : 0 ≤ x) (sub_nonneg.mpr hx)
  constructor <;> nlinarith

/-- Four iterations of x ↦ x²/13 pass the published exponent ceiling. -/
theorem balanced_four_band_ceiling {x t : ℝ} (ht : 0 < t)
    (hx : 50 ≤ x) (hxt : 3 * t ≤ x) : 6500 * t ^ 4 < 13 * (x / 13) ^ 16 := by
  have h₁ : (3 : ℝ) ^ 12 ≤ (x / 13) ^ 12 := by
    gcongr
    linarith
  have h₂ : (3 * t / 13) ^ 4 ≤ (x / 13) ^ 4 := by gcongr
  have hprod := mul_le_mul h₁ h₂ (by positivity) (by positivity)
  calc
    6500 * t ^ 4 < 13 * ((3 : ℝ) ^ 12 * (3 * t / 13) ^ 4) := by
      nlinarith [show 0 < t ^ 4 by positivity]
    _ ≤ 13 * ((x / 13) ^ 12 * (x / 13) ^ 4) := by linarith only [hprod]
    _ = 13 * (x / 13) ^ 16 := by ring

/-- Removing cubes from the three terms only uses their exponents modulo three. -/
theorem cubic_support_product (A B C r s u : ℕ) :
    A ^ r * B ^ s * C ^ u =
      (A ^ (r % 3) * B ^ (s % 3) * C ^ (u % 3)) *
        (A ^ (r / 3) * B ^ (s / 3) * C ^ (u / 3)) ^ 3 := by
  have split (a e : ℕ) : a ^ e = a ^ (e % 3) * (a ^ (e / 3)) ^ 3 := by
    rw [← pow_mul, ← pow_add, Nat.mul_comm (e / 3), Nat.mod_add_div]
  calc
    _ = (A ^ (r % 3) * (A ^ (r / 3)) ^ 3) *
        (B ^ (s % 3) * (B ^ (s / 3)) ^ 3) *
        (C ^ (u % 3) * (C ^ (u / 3)) ^ 3) := by
          rw [← split, ← split, ← split]
    _ = _ := by ring

/-- The Mordell point of a sum and its value under the rational 3-descent map. -/
theorem cubic_support_point {X Y n t : ℚ} (ht : t ≠ 0)
    (h : X * Y * (X + Y) = n * t ^ 3) :
    let x := -4 * X * Y / t ^ 2
    let y := 4 * X * Y * (X - Y) / t ^ 3
    y ^ 2 = x ^ 3 + 16 * n ^ 2 ∧ y - 4 * n = (-2 / t) ^ 3 * X * Y ^ 2 := by
  have hn : n = X * Y * (X + Y) / t ^ 3 := (eq_div_iff (pow_ne_zero 3 ht)).2 h.symm
  dsimp
  rw [hn]
  constructor <;> field_simp <;> ring

/-- The cube-free part of the product of a positive additive triple is a rational cube sum. -/
theorem cubic_support_cube_sum {X Y n t : ℚ} (hX : 0 < X) (hY : 0 < Y) (ht : 0 < t)
    (h : X * Y * (X + Y) = n * t ^ 3) : ∃ a b : ℚ, a ^ 3 + b ^ 3 = n := by
  let D := 3 * (X ^ 2 + X * Y + Y ^ 2) * t
  have hD : D ≠ 0 := by dsimp [D]; positivity
  refine ⟨(-X ^ 3 + 3 * X ^ 2 * Y + 6 * X * Y ^ 2 + Y ^ 3) / D,
    (X ^ 3 + 6 * X ^ 2 * Y + 3 * X * Y ^ 2 - Y ^ 3) / D, ?_⟩
  have hn : n = X * Y * (X + Y) / t ^ 3 := (eq_div_iff (by positivity)).2 h.symm
  rw [hn]
  field_simp
  dsimp [D]
  ring

/-- On the fixed cubic model, the three torsion translates retain the
entire square of the term omitted from their respective numerators. -/
theorem cubic_translate_coordinates {X Y H n t : ℚ} (hx : X ≠ 0) (hy : Y ≠ 0)
    (hh : H ≠ 0) (ht : t ≠ 0) (hsum : X + Y = H)
    (hprod : X * Y * H = n * t ^ 3) :
    let x := -4 * X * Y / t ^ 2
    let y := 4 * X * Y * (X - Y) / t ^ 3
    let xp := ((y - 4 * n) / x) ^ 2 - x
    let xm := ((y + 4 * n) / x) ^ 2 - x
    (y - 4 * n) / (8 * n) = -Y / H ∧
      x ^ 3 / (64 * n ^ 2) = -X * Y / H ^ 2 ∧
      xp ^ 3 / (64 * n ^ 2) = Y * H / X ^ 2 ∧
      xm ^ 3 / (64 * n ^ 2) = X * H / Y ^ 2 := by
  subst H
  have he : n = X * Y * (X + Y) / t ^ 3 :=
    (eq_div_iff (pow_ne_zero _ ht)).2 hprod.symm
  dsimp
  rw [he]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> field_simp <;> ring

/-- The two homogeneous coordinates of duplication on w²+w=z³
satisfy a resultant bound supported at three. -/
theorem cubic_duplication_resultant {K : Type*} [CommRing K] (a b : K) :
    4 * b * (a^4 - 2*a*b^3) - a * (4*a^3*b + b^4) = -9*a*b^4 := by ring

/-- The tangent formula on the fixed curve gives the duplication map
used in the canonical-height estimate. -/
theorem cubic_fixed_duplication {K : Type*} [Field K] {z w : K} (h : w^2 + w = z^3)
    (hd : 2*w + 1 ≠ 0) :
    (3*z^2/(2*w+1))^2 - 2*z = (z^4-2*z)/(4*z^3+1) := by
  have he : 4*z^3+1 = (2*w+1)^2 := by linear_combination (-4) * h
  calc
    _ = (9*z^4 - 2*z*(2*w+1)^2)/(2*w+1)^2 := by field_simp; ring
    _ = _ := by rw [← he]; ring

/-- The ordinate after doubling, expressed entirely in the marked ordinate. -/
theorem cohn_marked_doubling {R : Type*} [CommRing R] {z w m : R}
    (hz : w^2 + w = z^3) (hm : m*(2*w+1) = 3*z^2) :
    (-1 - w + m*(3*z - m^2))*(2*w+1)^3 = (w+1)*(w-1)^3 := by
  calc
    _ = (-1-w)*(2*w+1)^3 + 3*z*(m*(2*w+1))*(2*w+1)^2 - (m*(2*w+1))^3 := by ring
    _ = (-1-w)*(2*w+1)^3 + 9*z^3*(2*w+1)^2 - 27*(z^3)^2 := by rw [hm]; ring
    _ = _ := by rw [← hz]; ring

/-- The two possible primitive normalizations have δk = 3. Signed odd
outputs and the even output are expressed in the same two integers. -/
theorem cohn_even_coordinates {R : Type*} [CommRing R] {δ k : R}
    (h : δ*k = 3) (u v : R) :
    (δ*v-u)*(k*u+v)^3 + (u+δ*v)*(k*u-v)^3 = 16*u*v^3 := by
  linear_combination (2*k^2*u^3*v + 6*u*v^3) * h

/-- The linear factors retain a multiple of three after division by three,
and the six original forms cover every slope modulo five. -/
theorem cohn_forced_primes :
    (∀ a k : ZMod 3, a ≠ 0 → k*(a+k)*(a+2*k) = 0) ∧
    (∀ a b : ZMod 5, a*b*(a+b)*(a+2*b)*(2*a+b)*(b-a) = 0) := by decide

/-- Away from a shared prime the coordinate retains its exponent. The
linear factor does as well when the exponent is coprime to three. -/
theorem cohn_coprime_factors {a f z e : ℕ} (hc : a.Coprime f)
    (h : a*f^3 = z^e) :
    (∃ b : ℕ, a = b^e) ∧ (Nat.Coprime 3 e → ∃ b : ℕ, f = b^e) := by
  have hunit : IsUnit (gcd a (f^3)) := by
    change IsUnit (Nat.gcd a (f^3))
    rw [(hc.pow_right 3).gcd_eq_one]
    exact isUnit_one
  refine ⟨exists_eq_pow_of_mul_eq_pow hunit h, ?_⟩
  intro he
  rw [mul_comm] at h
  rw [gcd_comm] at hunit
  obtain ⟨d, hd⟩ := exists_eq_pow_of_mul_eq_pow hunit h
  obtain ⟨b, hb, _⟩ := Nat.exists_eq_pow_of_exponent_coprime_of_pow_eq_pow he hd
  exact ⟨b, hb⟩

/-- Either consecutive triple in a Cohn progression recovers its spacing
and centre, with two possible choices for the centre. -/
theorem cohn_finite_progressions {triples : Set (ℤ × ℤ × ℤ)} (ht : triples.Finite) :
    {v : ℤ × ℤ |
      (v.1 - 3*v.2, v.1 - v.2, v.1 + v.2) ∈ triples ∨
      (v.1 - v.2, v.1 + v.2, v.1 + 3*v.2) ∈ triples}.Finite := by
  let gap (t : ℤ × ℤ × ℤ) := (t.2.2 - t.1) / 4
  let first (t : ℤ × ℤ × ℤ) := (t.2.1 + gap t, gap t)
  let last (t : ℤ × ℤ × ℤ) := (t.2.1 - gap t, gap t)
  refine ((ht.image first).union (ht.image last)).subset ?_
  rintro ⟨D, E⟩ (h | h)
  · left
    refine ⟨(D-3*E, D-E, D+E), h, ?_⟩
    apply Prod.ext <;> dsimp [first, gap] <;> omega
  · right
    refine ⟨(D-E, D+E, D+3*E), h, ?_⟩
    apply Prod.ext <;> dsimp [last, gap] <;> omega

/-- At a coprime odd label, a cube-free base with exponent coprime to
three forces the corresponding Cohn form to be one. -/
theorem cohn_cubefree_base_form {i f z e : ℕ} (hc : i.Coprime f)
    (h : i*f^3 = z^e) (he : Nat.Coprime 3 e) (he0 : e ≠ 0)
    (hz : ∀ m : ℕ, m^3 ∣ z → m = 1) : f = 1 := by
  obtain ⟨⟨a, ha⟩, hf⟩ := cohn_coprime_factors hc h
  obtain ⟨b, hb⟩ := hf he
  have hprod : a*b^3 = z := by
    apply Nat.pow_left_injective he0
    calc
      (a*b^3)^e = a^e*(b^e)^3 := by rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm 3 e]
      _ = z^e := by simpa only [ha, hb] using h
  have hb1 := hz b ⟨a, by rw [← hprod, Nat.mul_comm]⟩
  simp [hb, hb1]

open Polynomial in
/-- A sufficiently deep perturbation of a unit power has a local root,
including when the residue characteristic divides the exponent. -/
theorem cohn_local_unit_power {q : ℕ} [Fact q.Prime] (s : ℕ) {a t : ℤ_[q]}
    (ha : ‖a‖ = 1) (h : ‖a^s - t‖ < ‖(s : ℤ_[q])‖^2) :
    ∃ b : ℤ_[q], b^s = t := by
  let F : Polynomial ℤ_[q] := X^s - C t
  have hn : ‖F.aeval a‖ < ‖F.derivative.aeval a‖^2 := by
    simpa [F, derivative_X_pow, ha] using h
  obtain ⟨b, hb, _⟩ := hensels_lemma hn
  exact ⟨b, sub_eq_zero.mp (by simpa [F] using hb)⟩

/-- Each possible residue of the dyadic exponent in the shared gap
lies outside the exceptional coefficients zero and one. -/
theorem cohn_shared_gap_coefficient {p k : ℕ} (hp : 5 ≤ p)
    (hk : k ≡ 2 [MOD p] ∨ k+2 ≡ 0 [MOD p] ∨ 3*k ≡ 2 [MOD p]) : 2 ≤ k := by
  by_contra! h
  simp only [Nat.ModEq, Nat.mod_eq_of_lt (show k < p by omega),
    Nat.mod_eq_of_lt (show 2 < p by omega), Nat.mod_eq_of_lt (show k+2 < p by omega),
    Nat.mod_eq_of_lt (show 3*k < p by omega), Nat.zero_mod] at hk
  omega

/-- Dividing the sum and difference of two odd fourth roots by two
expresses their gap and its odd quadratic factor in coprime coordinates. -/
theorem cohn_fourth_power_gap {R : Type*} [CommRing R] (h j : R) :
    (h+j)^4 - (h-j)^4 = 8*h*j*(h^2+j^2) ∧
    (h+j)^2 + (h-j)^2 = 2*(h^2+j^2) := by constructor <;> ring

/-- Extract the three bases of Ribet's equation from the odd part of
the quartic gap. Here h and 2^t*j are the coprime half-sum and half-difference
in either order, with h and j the odd parts in the application. -/
theorem cohn_fourth_gap_fermat {h j t z p : ℕ} (hc : h.Coprime (2^t*j))
    (hz : h*j*(h^2+(2^t*j)^2) = z^p) :
    ∃ a b c : ℕ, h = a^p ∧ j = b^p ∧ h^2+(2^t*j)^2 = c^p ∧
      (a^2)^p + 2^(2*t)*(b^2)^p = c^p := by
  have hj := (Nat.coprime_mul_iff_right.mp hc).2
  have hprod : (h*j).Coprime (h^2+(2^t*j)^2) := by
    apply Nat.coprime_mul_iff_left.mpr
    constructor
    · exact (Nat.coprime_add_iff_right (dvd_pow_self h (by decide))).mpr (hc.pow_right 2)
    · have hd := dvd_trans (dvd_mul_left j (2^t)) (dvd_pow_self (2^t*j) (by decide : 2 ≠ 0))
      exact (Nat.coprime_add_iff_left hd).mpr (hj.symm.pow_right 2)
  have extract {u v w : ℕ} (huv : u.Coprime v) (hw : u*v = w^p) : ∃ a : ℕ, u = a^p := by
    apply exists_eq_pow_of_mul_eq_pow ?_ hw
    change IsUnit (Nat.gcd u v)
    rw [huv.gcd_eq_one]
    exact isUnit_one
  obtain ⟨w, hw⟩ := extract hprod hz
  obtain ⟨c, hc'⟩ := extract hprod.symm (by simpa only [mul_comm (h*j)] using hz)
  obtain ⟨a, ha⟩ := extract hj hw
  obtain ⟨b, hb⟩ := extract hj.symm (by simpa only [mul_comm h] using hw)
  refine ⟨a, b, c, ha, hb, hc', ?_⟩
  rw [← hc', ha, hb, mul_pow]
  simp only [← pow_mul, Nat.mul_comm 2 p, Nat.mul_comm 2 t]

/-- The odd homogeneous cyclotomic cofactor modulo eight. Both pairs of
roots have y = x + 4E there, and any signed odd x has the form 2b + 1. -/
theorem cohn_odd_gap_cofactor (E b : ZMod 8) (n : ℕ) :
    ∑ i ∈ Finset.range (2*n+1), (2*b+1+4*E)^i * (2*b+1)^(2*n-i) =
      (1+2*E)*((2*n+1 : ℕ) : ZMod 8)-2*E := by
  let x := 2*b+1
  have units : ∀ b E : ZMod 8, (2*b+1)^2 = 1 ∧ (2*b+1)*(2*b+1+4*E) = 1+4*E := by
    decide
  obtain ⟨hx, hxy⟩ : x^2 = 1 ∧ x*(x+4*E) = 1+4*E := units b E
  trans ∑ i ∈ Finset.range (2*n+1), (1+4*E)^i
  · apply Finset.sum_congr rfl
    intro i hi
    have hle := Finset.mem_range.mp hi
    have hflip : x^(2*n-i) = x^i := calc
      _ = x^(2*n-i) * x^(2*i) := by rw [pow_mul, hx, one_pow, mul_one]
      _ = x^(2*n) * x^i := by rw [← pow_add, ← pow_add]; congr 1; omega
      _ = x^i := by rw [pow_mul, hx, one_pow, one_mul]
    change (x+4*E)^i * x^(2*n-i) = _
    rw [hflip, ← hxy, mul_pow, mul_comm]
  have h2 : ∀ z : ZMod 8, (1+4*z)^2 = 1 := by decide
  have hpow (j : ℕ) : (1+4*E)^(2*j) = 1 := by rw [pow_mul, h2, one_pow]
  induction n with
  | zero => simp
  | succ n ih =>
      rw [show 2*(n+1)+1 = (2*n+1)+1+1 by omega,
        Finset.sum_range_succ, Finset.sum_range_succ, ih,
        show 2*n+1+1 = 2*(n+1) by omega, hpow, pow_succ, hpow, one_mul]
      push_cast
      ring

/-- If a preimage retains a denominator of size D², the fixed-curve
height bounds force an absolute upper bound on its logarithm. -/
theorem cubic_multiple_height_bound {d h lo hi q p : ℝ}
    (hl : d / 3 - lo / 6 ≤ q) (hu : p ≤ h / 3 + hi / 6)
    (hm : 4 * q ≤ p) : 8 * d ≤ 2 * h + 4 * lo + hi := by linarith

set_option exponentiation.threshold 2000 in
/-- Integer comparisons discharging the small-height alternatives for a multiple. -/
theorem cubic_multiple_constants :
    (33 : ℕ)^6 > 30*80^4 ∧ (2:ℕ)^112 > 400^12*5^3 ∧
    (2:ℕ)^(80*21) > 2^25*80^50*5^2 ∧ (2:ℕ)^(80*2) > 2^4*5*80^4 ∧
    (2:ℕ)^(80*6) > 2^32*5*80^4 := by norm_num

/-- The exact 2-descent class of a translate, after multiplying by a square. -/
theorem cubic_local_square_class {K : Type*} [Field K] {x y θ : K}
    (hx : x ≠ 0) (hy : y ≠ 0) (h : y^2 = x^3 - θ^3) :
    (x - θ) * (x / y)^2 * (1 + θ/x + (θ/x)^2) = 1 := by
  calc
    _ = (x^3 - θ^3)/y^2 := by field_simp; ring
    _ = 1 := by rw [← h]; field_simp

/-- A rational p/q within the one-sided distance 1/(qD) of alpha is the
largest rational below alpha with denominator at most D. -/
theorem last_exponent_ratio {alpha : ℝ} {p q D m n : ℕ} (hn : n ≤ D)
    (hp : 0 < q * alpha - p) (hgap : (D : ℝ) * (q * alpha - p) < 1)
    (hm : (m : ℝ) < n * alpha) : m * q ≤ p * n := by
  by_contra! h
  have hnat : p * n + 1 ≤ m * q := h
  have hcast : (p : ℝ) * n + 1 ≤ m * q := by exact_mod_cast hnat
  have ht := mul_le_mul_of_nonneg_right (by exact_mod_cast hn : (n : ℝ) ≤ D) hp.le
  nlinarith [mul_le_mul_of_nonneg_right hm.le (Nat.cast_nonneg q)]

/-- The logarithmic gap at a dominant summand can force its exact
exponent ratio when a rational comparison of the two bases is close. -/
theorem dominant_exponent_ratio {a c g : ℝ} {e u k n : ℕ} (ha : 0 ≤ a)
    (hpos : 0 ≤ u * c - e * a) (hmax : u * c - e * a ≤ g)
    (hnear : u * |n * c - k * a| + n * g < a) : n * e = k * u := by
  obtain ⟨hl, hh⟩ := abs_le.mp (le_refl |(n : ℝ) * c - k * a|)
  have h₁ := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg u)
  have h₂ := mul_le_mul_of_nonneg_left hh (Nat.cast_nonneg u)
  have h₃ := mul_nonneg (Nat.cast_nonneg n) hpos
  have h₄ := mul_le_mul_of_nonneg_left hmax (Nat.cast_nonneg n)
  by_contra h
  rcases lt_or_gt_of_ne h with hlt | hgt
  · have hd : (n : ℝ) * e + 1 ≤ (k : ℝ) * u := by
      exact_mod_cast (show n * e + 1 ≤ k * u from hlt)
    nlinarith [mul_le_mul_of_nonneg_right hd ha]
  · have hd : (k : ℝ) * u + 1 ≤ (n : ℝ) * e := by
      exact_mod_cast (show k * u + 1 ≤ n * e from hgt)
    nlinarith [mul_le_mul_of_nonneg_right hd ha]

private theorem exponent_ratio_transfers_gap {a c g other : ℝ} {e u k n : ℕ}
    (ha : 0 ≤ a) (hu : 0 < u) (hn : 0 < n) (hcop : n.Coprime k)
    (hdelta : 0 ≤ n * c - k * a)
    (hnear : u * |n * c - k * a| + n * g < a)
    (hfloor : Real.exp (-(n * c - k * a)) + Real.exp (-g) ≤ 1)
    (hsum : Real.exp (-(u * c - e * a)) + Real.exp (-other) = 1)
    (hmax : u * c - e * a ≤ g) : n * e = k * u ∧ n ∣ u ∧ other ≤ g := by
  have hnonneg : 0 ≤ (u : ℝ) * c - e * a := by
    have h : Real.exp (-(u * c - e * a)) ≤ Real.exp 0 := by
      rw [Real.exp_zero]
      linarith only [hsum, Real.exp_pos (-other)]
    linarith only [Real.exp_le_exp.mp h]
  have hr := dominant_exponent_ratio ha hnonneg hmax hnear
  have hd : n ∣ u := hcop.dvd_of_dvd_mul_left (hr ▸ Nat.dvd_mul_right n e)
  have hnu : (n : ℝ) ≤ u := by exact_mod_cast Nat.le_of_dvd hu hd
  have hreal : (n : ℝ) * e = (k : ℝ) * u := by exact_mod_cast hr
  have heq : n * (u * c - e * a) = u * (n * c - k * a) := by
    linear_combination -a * hreal
  have hgap : n * c - k * a ≤ u * c - e * a := by
    by_contra! h
    have h' := mul_lt_mul_of_pos_left h (by exact_mod_cast hn : (0 : ℝ) < n)
    linarith only [h', heq, mul_le_mul_of_nonneg_right hnu hdelta]
  have hx := Real.exp_le_exp.mpr (neg_le_neg hgap)
  have hy : Real.exp (-g) ≤ Real.exp (-other) := by linarith only [hsum, hfloor, hx]
  exact ⟨hr, hd, by linarith only [Real.exp_le_exp.mp hy]⟩

/-- The actual two shares sum to one. Matching the dominant share's
exponent ratio gives the other a lower bound, forcing both denominators
to divide the same right exponent. -/
theorem joint_exponent_denominators {a b c g : ℝ} {r s u k l n m : ℕ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hu : 0 < u) (hn : 0 < n) (hm : 0 < m)
    (hkn : n.Coprime k) (hlm : m.Coprime l) (hhalf : 2 * Real.exp (-g) ≤ 1)
    (hda : 0 ≤ n * c - k * a) (hdb : 0 ≤ m * c - l * b)
    (hna : u * |n * c - k * a| + n * g < a)
    (hnb : u * |m * c - l * b| + m * g < b)
    (hfa : Real.exp (-(n * c - k * a)) + Real.exp (-g) ≤ 1)
    (hfb : Real.exp (-(m * c - l * b)) + Real.exp (-g) ≤ 1)
    (hsum : Real.exp (-(u * c - r * a)) + Real.exp (-(u * c - s * b)) = 1) :
    n * r = k * u ∧ m * s = l * u ∧ n.lcm m ∣ u := by
  have sa := exponent_ratio_transfers_gap ha hu hn hkn hda hna hfa hsum
  have hsum' := (add_comm _ _).trans hsum
  have sb := exponent_ratio_transfers_gap hb hu hm hlm hdb hnb hfb hsum'
  by_cases h : (u : ℝ) * c - r * a ≤ g
  · obtain ⟨hr, hd, hother⟩ := sa h
    obtain ⟨hs, hd', _⟩ := sb hother
    exact ⟨hr, hs, Nat.lcm_dvd hd hd'⟩
  · have hb' : u * c - s * b ≤ g := by
      by_contra! h'
      have hx := Real.exp_lt_exp.mpr (neg_lt_neg (lt_of_not_ge h))
      have hy := Real.exp_lt_exp.mpr (neg_lt_neg h')
      linarith only [hx, hy, hsum, hhalf]
    obtain ⟨hs, hd', hother⟩ := sb hb'
    obtain ⟨hr, hd, _⟩ := sa hother
    exact ⟨hr, hs, Nat.lcm_dvd hd hd'⟩

/-- If C lies near the t-th power of A, a sufficiently small logarithmic
gap forces equality of the outer exponents after weighting by t. -/
theorem exponent_lock_near_power {a c : ℝ} {r u t : ℕ} (ha : 1 / 2 < a)
    (hsize : (u : ℝ) < 6464 * a) (hclose : |c - t * a| ≤ 1 / 13000)
    (hpos : 0 < u * c - r * a) (hgap : u * c - r * a < 1 / 4) : r = t * u := by
  obtain ⟨hl, hh⟩ := abs_le.mp hclose
  have h₁ := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg u)
  have h₂ := mul_le_mul_of_nonneg_left hh (Nat.cast_nonneg u)
  by_contra h
  rcases lt_or_gt_of_ne h with hlt | hgt
  · have hd : (r : ℝ) + 1 ≤ (t : ℝ) * u := by exact_mod_cast (show r + 1 ≤ t * u from hlt)
    nlinarith [mul_le_mul_of_nonneg_right hd (by linarith : 0 ≤ a)]
  · have hd : (t : ℝ) * u + 1 ≤ r := by exact_mod_cast (show t * u + 1 ≤ r from hgt)
    nlinarith [mul_le_mul_of_nonneg_right hd (by linarith : 0 ≤ a)]

/-- A positive difference of two u-th powers is at least C^(u-1). -/
theorem difference_at_least_previous_power {x c u : ℕ} (hxc : x < c) (hu : 0 < u) :
    x ^ u + c ^ (u - 1) ≤ c ^ u := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hu.ne'
  simp only [Nat.add_one_sub_one, pow_succ]
  calc
    x ^ n * x + c ^ n ≤ c ^ n * x + c ^ n := by
      gcongr
    _ = c ^ n * (x + 1) := by ring
    _ ≤ c ^ n * c := Nat.mul_le_mul_left _ hxc

/-- Homogenizing the two known square classes introduces a unit
coefficient in the S-integer superelliptic equation. -/
theorem two_support_quadratic_equation {E F x z V : ℚ} {m : ℕ} (hz : z ≠ 0)
    (h : E * z ^ 2 + F * x ^ 2 = V ^ m) :
    E + F * (x / z) ^ 2 = (1 / z ^ 2) * V ^ m := by
  field_simp
  linear_combination h

/-- Discriminant of every quadratic twist of the curve with j = 1728 X / (X+Y). -/
theorem adapted_frey_discriminant (X Y d : ℤ) :
    -16 * (4 * (3 * X * Y * d ^ 2) ^ 3 + 27 * (2 * X * Y ^ 2 * d ^ 3) ^ 2) =
      -1728 * X ^ 2 * Y ^ 3 * (X + Y) * d ^ 6 := by ring

/-- The two valuations of the minimal discriminant for the chosen twisting parities. -/
theorem adapted_frey_minimal_residues (a b : ℕ) :
    (2 * a + 6 * (a % 2)) % 12 = 4 * ((2 * a) % 3) ∧
    (3 * b + 6 * ((b / 2) % 2)) % 12 = 3 * (b % 2) := by
  constructor <;> omega

/-- A quadratic twist giving good reduction must meet the cube and square conditions. -/
theorem adapted_frey_good_valuations (a b k : ℕ) :
    (12 ∣ 2 * a + 6 * k → 3 ∣ a) ∧ (12 ∣ 3 * b + 6 * k → 2 ∣ b) := by
  constructor <;> omega

/-- Interchanging the other two signed powers negates the Dickson shift. -/
theorem conductor_signed_shift {X Y Z : ℤ} (hsum : X + Y + Z = 0) :
    2 * Z + 4 * X = 2 * (X - Y) ∧ 2 * Z + 4 * Y = -(2 * Z + 4 * X) := by
  constructor
  · linear_combination 2 * hsum
  · linear_combination 4 * hsum

/-- Reflection in the variable has the parity of the Dickson degree. -/
theorem conductor_dickson_reflection {R : Type*} [CommRing R] (a t : R) :
    ∀ n : ℕ, (Polynomial.dickson 1 a n).eval (-t) =
      (-1 : R) ^ n * (Polynomial.dickson 1 a n).eval t
  | 0 => by simp
  | 1 => by simp
  | n + 2 => by
    simp only [Polynomial.dickson_add_two, Polynomial.eval_sub, Polynomial.eval_mul,
      Polynomial.eval_X, Polynomial.eval_C]
    rw [conductor_dickson_reflection a t (n + 1), conductor_dickson_reflection a t n,
      pow_succ (-1 : R) (n + 1), pow_succ (-1 : R) n]
    ring

/-- A single rational Dickson root supplies both square factorizations,
using reflection at the very same root. -/
theorem dickson_root_both_factors {R : Type*} [CommRing R] {h : ℕ} (hh : Odd h)
    {z y X B U V : R} (hsum : X + y ^ h = B)
    (hroot : (Polynomial.dickson 1 (y ^ 2) h).eval z + 2 * y ^ h + 4 * X = 0)
    (hpos : (Polynomial.dickson 1 (y ^ 2) h).eval z - 2 * y ^ h = (z - 2 * y) * U ^ 2)
    (hneg : (Polynomial.dickson 1 (y ^ 2) h).eval (-z) - 2 * y ^ h =
      (-z - 2 * y) * V ^ 2) :
    (z - 2 * y) * U ^ 2 = -4 * B ∧ (z + 2 * y) * V ^ 2 = -4 * X := by
  rw [conductor_dickson_reflection, hh.neg_one_pow, neg_one_mul] at hneg
  constructor
  · linear_combination -hpos + hroot - 4 * hsum
  · linear_combination hneg + hroot

/-- Primitivity passes to the binary form at the reflected root. -/
theorem dickson_root_coprime {R : Type*} [CommRing R] {z y x V : R} {u : ℕ}
    (hx : IsCoprime x y) (hodd : IsCoprime (2 : R) y)
    (hfactor : (z + 2 * y) * V ^ 2 = -4 * x ^ u) : IsCoprime z y := by
  have hxpow (n : ℕ) : IsCoprime (x ^ n) y := by
    induction n with
    | zero => exact ⟨1, 0, by simp⟩
    | succ n ih => simpa only [pow_succ] using ih.mul_left hx
  have hfour : IsCoprime (-4 : R) y := by
    simpa only [show -(2 * 2 : R) = -4 by ring] using (hodd.mul_left hodd).neg_left
  obtain ⟨a, b, hab⟩ := hfour.mul_left (hxpow u)
  rw [← hfactor] at hab
  exact ⟨a * V ^ 2, b + 2 * a * V ^ 2, by linear_combination hab⟩

/-- A finite set of primitive companion-form pairs bounds the middle
exponent by their dyadic depths, without any other prime of the base. -/
theorem dickson_root_exponent_bound (pairs : Finset (ℤ × ℤ)) {z y B U : ℤ} {p : ℕ}
    (hmem : (z, y) ∈ pairs) (hB : 0 < padicValInt 2 B) (hodd : ¬(2 : ℤ) ∣ U)
    (hfactor : (z - 2 * y) * U ^ 2 = -4 * B ^ p) :
    p ≤ pairs.sup (fun t => padicValInt 2 (t.1 - 2 * t.2) - 2) := by
  have hB0 : B ≠ 0 := by rintro rfl; simp at hB
  have hprod : (z - 2 * y) * U ^ 2 ≠ 0 := by
    rw [hfactor]
    exact mul_ne_zero (by decide) (pow_ne_zero _ hB0)
  obtain ⟨hz, hU⟩ := mul_ne_zero_iff.mp hprod
  have vpow (a : ℤ) (k : ℕ) : padicValInt 2 (a ^ k) = k * padicValInt 2 a := by
    simp only [padicValInt, Int.natAbs_pow, Nat.multiplicity_pow]
  have vfour : padicValInt 2 (-4) = 2 := Nat.multiplicity_prime_pow (p := 2) 2
  have hdepth := congrArg (padicValInt 2) hfactor
  rw [padicValInt.mul hz hU, padicValInt.mul (by decide : (-4 : ℤ) ≠ 0) (pow_ne_zero p hB0),
    vpow, padicValInt.eq_zero_of_not_dvd hodd, Nat.mul_zero, Nat.add_zero, vfour, vpow] at hdepth
  calc
    p ≤ p * padicValInt 2 B := by simpa using Nat.mul_le_mul_left p hB
    _ = padicValInt 2 (z - 2 * y) - 2 := by omega
    _ ≤ _ := Finset.le_sup (f := fun t : ℤ × ℤ => padicValInt 2 (t.1 - 2 * t.2) - 2) hmem

/-- Riemann–Hurwitz on any orbit of lines of the smaller reference.
The three inertia generators have at most one, one, and two fixed lines. -/
theorem reference_line_orbit_genus {u h n g f₀ f₁ f₂ c₀ c₁ c₂ : ℕ}
    (hu : 7 ≤ u) (hh : 7 ≤ h) (hn : u ≤ n)
    (hf₀ : f₀ ≤ 1) (hf₁ : f₁ ≤ 1) (hf₂ : f₂ ≤ 2)
    (hc₀ : n = f₀ + u * c₀) (hc₁ : n = f₁ + u * c₁) (hc₂ : n = f₂ + h * c₂)
    (hurwitz : 2 * g + (f₀ + c₀) + (f₁ + c₁) + (f₂ + c₂) = n + 2) : 2 ≤ g := by
  have := Nat.mul_le_mul_right c₀ hu
  have := Nat.mul_le_mul_right c₁ hu
  have := Nat.mul_le_mul_right c₂ hh
  omega

/-- The exact middle power bounds its exponent on any finite set of
exceptional rational parameters. The outside denominator is a dyadic unit. -/
theorem reference_line_depth_bound (parameters : Finset ℚ) {t B y : ℚ} {p h : ℕ}
    (ht : t ∈ parameters) (hB : 0 < padicValRat 2 B) (hy : padicValRat 2 y = 0)
    (hB0 : B ≠ 0) (hy0 : y ≠ 0) (hcontact : 1 - t = B ^ p / y ^ h) :
    p ≤ parameters.sup (fun s => (padicValRat 2 (1 - s)).toNat) := by
  have hdepth : padicValRat 2 (1 - t) = (p : ℤ) * padicValRat 2 B := by
    rw [hcontact, div_eq_mul_inv,
      padicValRat.mul (pow_ne_zero p hB0) (inv_ne_zero (pow_ne_zero h hy0))]
    simp [padicValRat.pow, hy]
  have hp : (p : ℤ) ≤ padicValRat 2 (1 - t) := by
    rw [hdepth]
    exact le_mul_of_one_le_right (Int.natCast_nonneg _) (by omega)
  exact (show p ≤ (padicValRat 2 (1 - t)).toNat by omega).trans
    (Finset.le_sup (f := fun s : ℚ => (padicValRat 2 (1 - s)).toNat) ht)

/-- First-order power expansion for one digit modulo a prime square. -/
theorem conductor_power_digit {R : Type*} [CommRing R] (x t : R) (ht : t ^ 2 = 0) :
    ∀ n : ℕ, (x + t) ^ (n + 1) = x ^ (n + 1) + ((n : R) + 1) * x ^ n * t
  | 0 => by simp
  | n + 1 => by
    rw [pow_succ (x + t) (n + 1), conductor_power_digit x t ht n, Nat.cast_succ,
      pow_succ x (n + 1), pow_succ x n]
    linear_combination ((n : R) + 1) * x ^ n * ht

/-- The determinant and eigenvalue ratio give the same sign at the half-power. -/
theorem conductor_determinant_sign {G : Type*} [CommGroup G] (a b : G) (n : ℕ)
    (hb : b ^ (2 * n) = 1) : (a * b) ^ n = (a / b) ^ n := by
  have h : b ^ n * b ^ n = 1 := by simpa [two_mul, pow_add] using hb
  have hi : (b ^ n)⁻¹ = b ^ n := by
    calc
      (b ^ n)⁻¹ = (b ^ n)⁻¹ * (b ^ n * b ^ n) := by rw [h, mul_one]
      _ = b ^ n := by simp [← mul_assoc]
  rw [mul_pow, div_pow, div_eq_mul_inv, hi]

/-- Integral change giving a split node for the minus-one twist of Legendre near t = 1. -/
theorem conductor_dyadic_split_model (x y w : ℤ) :
    (8 * y + 4 * x) ^ 2 - (1 + 4 * x) * (4 * x) * (4 * x + w) =
      64 * (y ^ 2 + x * y - x ^ 3) - 16 * w * x ^ 2 - 4 * w * x := by ring

/-- The projective trace of a semisimple element determines the ratio up to inversion. -/
theorem frey_ratio_trace {F : Type*} [Field F] {x y : F} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : x + x⁻¹ = y + y⁻¹) : x = y ∨ x * y = 1 := by
  have hz : (x - y) * (x * y - 1) = 0 := by
    field_simp [hx, hy] at h
    linear_combination h
  exact (mul_eq_zero.mp hz).imp sub_eq_zero.mp sub_eq_zero.mp

/-- Digits zero and one at an unramified prime cannot give a quadratic inertia ratio. -/
theorem frey_tame_digit_gap {p s x y : ℤ} (hp : 3 < p) (hs : 0 < s)
    (hx : 0 ≤ x ∧ x ≤ s) (hy : 0 ≤ y ∧ y ≤ s) :
    2 * |x - y| < (p - 1) * s := by
  have hbound : 3 * s ≤ (p - 1) * s :=
    mul_le_mul_of_nonneg_right (by omega) hs.le
  rcases le_total x y with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    omega
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    omega

/-- The square of a weight-two cuspidal trace misses both multiplicative trace values. -/
theorem frey_hecke_gap {Q a : ℝ} (hQ : 1 < Q) (hweil : a ^ 2 ≤ 4 * Q) :
    (Q - 1) ^ 2 ≤ (Q + 1) ^ 2 - a ^ 2 ∧ 0 < (Q + 1) ^ 2 - a ^ 2 := by
  have hgap : (Q - 1) ^ 2 ≤ (Q + 1) ^ 2 - a ^ 2 := by nlinarith
  exact ⟨hgap, lt_of_lt_of_le (sq_pos_of_pos (sub_pos.mpr hQ)) hgap⟩

/-- Two commuting involutions on the space of intertwiners have a common sign vector. -/
theorem frey_biquadratic_sign_vector {V : Type*} [AddCommGroup V] (s t : V →+ V)
    (hs : Function.Involutive s) (ht : Function.Involutive t) (hst : Function.Commute s t)
    {v : V} (hv : v ≠ 0) :
    ∃ w : V, w ≠ 0 ∧ (s w = w ∨ s w = -w) ∧ (t w = w ∨ t w = -w) := by
  obtain ⟨u, hu, hsu⟩ : ∃ u : V, u ≠ 0 ∧ (s u = u ∨ s u = -u) := by
    by_cases h : s v + v = 0
    · exact ⟨v, hv, Or.inr (eq_neg_of_add_eq_zero_left h)⟩
    · exact ⟨s v + v, h, Or.inl (by rw [map_add, hs v, add_comm])⟩
  by_cases h : t u + u = 0
  · exact ⟨u, hu, hsu, Or.inr (eq_neg_of_add_eq_zero_left h)⟩
  · refine ⟨t u + u, h, ?_, Or.inl (by rw [map_add, ht u, add_comm])⟩
    rcases hsu with hpos | hneg
    · exact Or.inl (by rw [map_add, hst u, hpos])
    · exact Or.inr (by rw [map_add, hst u, hneg, map_neg, neg_add])

/-- A power of two in the middle gives one of finitely many superelliptic equations. -/
theorem frey_dyadic_power_normalization (A C a c z : ℚ) (d e j r : ℕ)
    (h : A * a ^ d + C * c ^ e = z * 2 ^ (d * e * j + r)) :
    A * (a / 2 ^ (e * j)) ^ d + C * (c / 2 ^ (d * j)) ^ e = z * 2 ^ r := by
  rw [div_pow, div_pow, ← pow_mul, ← pow_mul,
    show e * j * d = d * e * j by ring, show d * j * e = d * e * j by ring,
    ← mul_div_assoc, ← mul_div_assoc, ← add_div, h, pow_add]
  field_simp

/-- The cyclotomic rank bound leaves enough poles for the covering Runge test. -/
theorem runge_rank_place_bound {g s v places : ℕ} (hg : 1 ≤ g) (hs : 1 < s)
    (hv : v ≤ g + (g - 1) / 2)
    (hplaces : places * (s - 1) < s ^ (g / 2 + 1)) :
    places * (s - 1) * s ^ v < s ^ (2 * g) := by
  calc
    _ < s ^ (g / 2 + 1) * s ^ v :=
      Nat.mul_lt_mul_of_pos_right hplaces (by positivity)
    _ = s ^ (g / 2 + 1 + v) := (pow_add _ _ _).symm
    _ ≤ _ := Nat.pow_le_pow_right (by omega) (by omega)

private theorem one_add_pow_remainder (x : ℤ) (n : ℕ) :
    ∃ h : ℤ, (1 + x) ^ n = 1 + n * x + x ^ 2 * h := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨h, hh⟩ := ih
    exact ⟨n + (1 + x) * h, by rw [pow_succ, hh, Nat.cast_succ]; ring⟩

/-- In the balanced family, division by the visible power leaves the outside
exponent modulo the parameter. For odd r the difference is a sum of powers. -/
theorem balanced_power_cofactor (t : ℤ) {r s : ℕ} (hr : 0 < r) (hrs : r < s) :
    ∃ h : ℤ, (1 + t ^ r) ^ s - (1 - t ^ s) ^ r = t ^ r * (s + t * h) := by
  obtain ⟨u, hu⟩ := one_add_pow_remainder (t ^ r) s
  obtain ⟨v, hv⟩ := one_add_pow_remainder (-(t ^ s)) r
  have h₁ : t ^ r = t * t ^ (r - 1) := by
    conv_lhs => rw [show r = 1 + (r - 1) by omega, pow_add, pow_one]
  have h₂ : t ^ s = t ^ r * t * t ^ (s - (r + 1)) := by
    conv_lhs => rw [show s = r + 1 + (s - (r + 1)) by omega, pow_add, pow_succ]
  refine ⟨t ^ (r - 1) * u + t ^ (s - (r + 1)) * (r - t ^ s * v), ?_⟩
  rw [hu, sub_eq_add_neg (1 : ℤ) (t ^ s), hv]
  linear_combination (t ^ r * u) * h₁ + (r - t ^ s * v) * h₂

/-- A nontrivial coprime cofactor forces both a power parameter and a prime
of the middle base outside that parameter. -/
theorem power_parameter_and_extra_prime {t g b r p : ℕ} (hg : 1 < g)
    (htg : t.Coprime g) (hrp : r.Coprime p) (h : t ^ r * g = b ^ p) :
    (∃ z : ℕ, t = z ^ p) ∧ (∃ q : ℕ, q.Prime ∧ q ∣ b ∧ ¬q ∣ t) := by
  have hunit : IsUnit (gcd (t ^ r) g) := by
    change IsUnit (Nat.gcd (t ^ r) g)
    rw [(htg.pow_left r).gcd_eq_one]
    exact isUnit_one
  obtain ⟨d, hd⟩ := exists_eq_pow_of_mul_eq_pow hunit h
  obtain ⟨z, hz, _⟩ := Nat.exists_eq_pow_of_exponent_coprime_of_pow_eq_pow hrp hd
  obtain ⟨q, hq, hqg⟩ := Nat.exists_prime_and_dvd (by omega : g ≠ 1)
  refine ⟨⟨z, hz⟩, q, hq, hq.dvd_of_dvd_pow (h ▸ hqg.mul_left _), fun hqt => ?_⟩
  exact hq.not_dvd_one (htg.gcd_eq_one ▸ Nat.dvd_gcd hqt hqg)

/-- At a pole the cover supplies ratios of factors. In exponent coprime to
the number of factors, these recover the classes of the factors themselves. -/
theorem differences_span_zero_sum {ι K V : Type*} [Fintype ι] [Field K]
    [AddCommGroup V] [Module K V] (D : Submodule K V) (f : ι → V) (j : ι)
    (hcard : (Fintype.card ι : K) ≠ 0) (hsum : ∑ i, f i = 0)
    (hdiff : ∀ i, f i - f j ∈ D) : ∀ i, f i ∈ D := by
  have h : (∑ i, (f i - f j)) ∈ D := D.sum_mem (fun i _ => hdiff i)
  have hn : -(Fintype.card ι • f j) ∈ D := by
    simpa [Finset.sum_sub_distrib, hsum] using h
  have hc : (Fintype.card ι : K) • f j ∈ D := by
    simpa only [Nat.cast_smul_eq_nsmul, neg_neg] using D.neg_mem hn
  have hj : f j ∈ D := by
    simpa [smul_smul, hcard] using D.smul_mem (Fintype.card ι : K)⁻¹ hc
  exact fun i => by simpa using D.add_mem (hdiff i) hj

/-- The Catalan curve's parameter at infinity gains exactly the middle
exponent under the scaling from a primitive equality. -/
theorem infinity_parameter_scaling {G : Type*} [CommGroup G] (a c d : G)
    (p r s i j : ℤ) (h : s * i + r * j = -1) :
    (a / d ^ (p * s)) ^ i * (c / d ^ (p * r)) ^ j = a ^ i * c ^ j * d ^ p := by
  have hpow : p * s * i + p * r * j = -p := by linear_combination p * h
  rw [div_zpow, div_zpow, ← zpow_mul, ← zpow_mul, div_mul_div_comm,
    ← zpow_add, hpow, zpow_neg, div_inv_eq_mul]

/-- If multiplication is injective locally, a point locally divisible more
times than it is globally gives a nonzero class with trivial localization. -/
theorem strict_localization_from_division {A G : Type*} [AddCommGroup A] [AddCommGroup G]
    (loc : A →+ G) (l u : ℕ) (hinj : Function.Injective (fun z : G => l • z)) (P : A)
    (hglobal : ¬ ∃ Q : A, l ^ u • Q = P)
    (hlocal : ∃ z : G, l ^ u • z = loc P) :
    ∃ Q : A, (¬ ∃ R : A, l • R = Q) ∧ ∃ z : G, l • z = loc Q := by
  induction u generalizing P with
  | zero => exact (hglobal ⟨P, by simp⟩).elim
  | succ u ih =>
    obtain ⟨z, hz⟩ := hlocal
    by_cases h : ∃ Q : A, l • Q = P
    · obtain ⟨Q, rfl⟩ := h
      apply ih Q
      · rintro ⟨R, hR⟩
        exact hglobal ⟨R, by rw [pow_succ', mul_smul, hR]⟩
      · exact ⟨z, hinj (by simpa [pow_succ', mul_smul] using hz)⟩
    · exact ⟨P, h, l ^ u • z, by simpa [pow_succ', mul_smul] using hz⟩

/-- The division discrepancy at a prime of an outside base is torsion.
Once that torsion can be divided locally, so can the original point. -/
theorem division_from_torsion_lift {A : Type*} [AddCommGroup A] (l m : ℕ) (Q T : A)
    (h : l ^ m • Q = l ^ (m + 1) • T)
    (ht : ∀ R : A, l ^ m • R = 0 → ∃ S : A, l • S = R) :
    ∃ S : A, l • S = Q := by
  have h' : l ^ m • Q = l ^ m • (l • T) := by
    simpa only [pow_succ, mul_smul] using h
  obtain ⟨S, hS⟩ := ht (Q - l • T) (by rw [smul_sub, h', sub_self])
  exact ⟨S + T, by rw [smul_add, hS, sub_add_cancel]⟩

/-- The monomial chart at the cusps has an integral inverse, including when
the original two exponents have a common divisor. Here r and s are reduced. -/
theorem cusp_chart_inverse {G : Type*} [CommGroup G] (x y : G) (r s i j : ℤ)
    (h : s * i + r * j = -1) :
    let u := x ^ r / y ^ s
    let t := x ^ i * y ^ j
    u ^ (-j) * t ^ (-s) = x ∧ u ^ i * t ^ (-r) = y := by
  dsimp only
  have monomial (a b : ℤ) :
      (x ^ r / y ^ s) ^ a * (x ^ i * y ^ j) ^ b =
        x ^ (r * a + i * b) * y ^ (j * b - s * a) := by
    rw [div_zpow, mul_zpow, ← zpow_mul, ← zpow_mul, ← zpow_mul, ← zpow_mul,
      zpow_add, zpow_sub, div_eq_mul_inv]
    ac_rfl
  constructor
  · rw [monomial, show r * -j + i * -s = 1 by linear_combination -h,
      show j * -s - s * -j = 0 by ring, zpow_one, zpow_zero, mul_one]
  · rw [monomial, show r * i + i * -r = 0 by ring,
      show j * -r - s * i = 1 by linear_combination -h, zpow_zero, zpow_one, one_mul]

/-- At a cusp, the orders of the factors sum to zero. If every other factor
has pole order h, the ratio to any other factor has order card(ι) * h. -/
theorem cusp_factor_order_difference {ι : Type*} [Fintype ι] (h : ℤ)
    (v : ι → ℤ) (i j : ι) (hij : i ≠ j) (hsum : ∑ k, v k = 0)
    (hoff : ∀ k, k ≠ i → v k = -h) : v i - v j = (Fintype.card ι : ℤ) * h := by
  classical
  have htotal : ∑ k, (v k + h) = (Fintype.card ι : ℤ) * h := by
    simp [Finset.sum_add_distrib, hsum]
  have hsingle : ∑ k, (v k + h) = v i + h :=
    Finset.sum_eq_single i (fun k _ hk => by simp [hoff k hk]) (by simp)
  rw [hoff j hij.symm, sub_neg_eq_add, ← hsingle, htotal]

/-- A decomposition group fixing an ideal class kills its image in any
one-dimensional quotient on which that group acts nontrivially. -/
theorem character_kills_fixed_class {G K : Type*} [AddCommGroup G] [Field K]
    (f : G →+ K) (σ : G → G) (χ : K) (hχ : χ ≠ 1)
    (heq : ∀ z, f (σ z) = χ * f z) {z : G} (hz : σ z = z) : f z = 0 := by
  have h := heq z
  rw [hz] at h
  have hmul : (χ - 1) * f z = 0 := by rw [sub_mul, one_mul, ← h, sub_self]
  exact (mul_eq_zero.mp hmul).resolve_left (sub_ne_zero.mpr hχ)

/-- An adapted lattice in the kernel of the projection preserves membership
in the next depth layer when the rational span stays the same. -/
theorem depth_layer_map_iff {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (π : A →+ B) (U V : AddSubgroup A) (hVU : V ≤ U)
    (hker : ∀ z ∈ U, π z = 0 → z ∈ V) {x : A} (hx : x ∈ U) :
    π x ∈ V.map π ↔ x ∈ V := by
  constructor
  · rintro ⟨y, hy, hyx⟩
    have hxy : x - y ∈ V :=
      hker _ (U.sub_mem hx (hVU hy)) (by rw [map_sub, hyx, sub_self])
    simpa using V.add_mem hxy hy
  · exact fun h => ⟨x, h, rfl⟩

/-- Each occupied depth lowers either the rank or the size of the finite
image by a factor of at least q. The factors telescope across rank changes. -/
theorem occupied_depth_bound (q m : ℕ) (hq : 1 ≤ q) (rank size : ℕ → ℕ)
    (steps : ∀ j < m,
      (rank (j + 1) < rank j ∧ size (j + 1) ≤ size j) ∨
      (rank (j + 1) ≤ rank j ∧ q * size (j + 1) ≤ size j)) :
    q ^ m * (q ^ rank m * size m) ≤ q ^ rank 0 * size 0 := by
  have bound (j : ℕ) : j ≤ m → q ^ j * (q ^ rank j * size j) ≤ q ^ rank 0 * size 0 := by
    induction j with
    | zero => simp
    | succ j ih =>
      intro hj
      have hstep : q * (q ^ rank (j + 1) * size (j + 1)) ≤ q ^ rank j * size j := by
        rcases steps j hj with ⟨hr, hs⟩ | ⟨hr, hs⟩
        · calc
            _ = q ^ (rank (j + 1) + 1) * size (j + 1) := by rw [pow_succ]; ac_rfl
            _ ≤ _ := Nat.mul_le_mul (Nat.pow_le_pow_right hq hr) hs
        · calc
            _ = q ^ rank (j + 1) * (q * size (j + 1)) := by ac_rfl
            _ ≤ _ := Nat.mul_le_mul (Nat.pow_le_pow_right hq hr) hs
      calc
        _ = q ^ j * (q * (q ^ rank (j + 1) * size (j + 1))) := by rw [pow_succ, Nat.mul_assoc]
        _ ≤ q ^ j * (q ^ rank j * size j) := Nat.mul_le_mul_left _ hstep
        _ ≤ _ := ih (by omega)
  exact bound m le_rfl

/-- The radical that interchanges the two Dickson parameters uses the signed numerator. -/
theorem plus_rotation_discriminant {X Y W : ℤ} (h : X + Y = W) :
    (2 * Y + 4 * X) ^ 2 - 4 * Y ^ 2 = 16 * X * W := by
  rw [← h]
  ring

/-- The Dickson parameter can be any product, including a square divisible by a base prime. -/
theorem dickson_eval_sum {R : Type*} [CommRing R] (a b : R) :
    ∀ n : ℕ, (Polynomial.dickson 1 (a * b) n).eval (a + b) = a ^ n + b ^ n
  | 0 => by simp; norm_num
  | 1 => by simp
  | n + 2 => by
    simp only [Polynomial.dickson_add_two, Polynomial.eval_sub, Polynomial.eval_mul,
      Polynomial.eval_X, Polynomial.eval_C, dickson_eval_sum a b (n + 1), dickson_eval_sum a b n]
    simp only [pow_succ]
    ring

/-- The square cofactor of the Dickson value on the parametrization
Z = a² + b², Y = ab, including when a = b. -/
theorem dickson_thue_square {R : Type*} [CommRing R] (a b : R) (n : ℕ) :
    (Polynomial.dickson 1 ((a * b) ^ 2) n).eval (a ^ 2 + b ^ 2) - 2 * (a * b) ^ n =
      (a ^ 2 + b ^ 2 - 2 * (a * b)) *
        (∑ i ∈ Finset.range n, a ^ i * b ^ (n - 1 - i)) ^ 2 := by
  rw [mul_pow a b 2, dickson_eval_sum, mul_pow, pow_right_comm a 2 n,
    pow_right_comm b 2 n]
  have hs := geom_sum₂_mul a b n
  calc
    _ = (a ^ n - b ^ n) ^ 2 := by ring
    _ = _ := by rw [← hs]; ring

/-- Primes absent from the whole middle base cannot occur in its square cofactor. -/
theorem thue_cofactor_unit {H B p : ℕ} (hs : H ^ 2 ∣ 4 * B ^ p)
    (havoid : ∀ q : ℕ, q.Prime → q ∣ 2 * B → ¬ q ∣ H) : H = 1 := by
  by_contra h
  obtain ⟨q, hq, hqH⟩ := Nat.exists_prime_and_dvd h
  have hqW := (dvd_trans (dvd_trans hqH (show H ∣ H ^ 2 by simp [sq])) hs)
  apply havoid q hq _ hqH
  rcases hq.dvd_mul.mp hqW with h4 | hB
  · have h2 : q ∣ 2 := hq.dvd_of_dvd_pow (show q ∣ 2 ^ 2 from h4)
    exact dvd_mul_of_dvd_left h2 _
  · exact dvd_mul_of_dvd_right (hq.dvd_of_dvd_pow hB) _

/-- At an odd valuation a product of a linear factor and a square has positive
valuation on the linear factor. -/
theorem thue_odd_valuation {L H B p q : ℕ} (hL : L ≠ 0) (hH : H ≠ 0) (hB : B ≠ 0)
    (hq : q.Prime) (hq2 : q ≠ 2) (hp : Odd p) (hv : Odd (B.factorization q))
    (heq : L * H ^ 2 = 4 * B ^ p) : q ∣ L := by
  have he := congrArg (fun t : ℕ => t.factorization q) heq
  have h4 : (4 : ℕ).factorization q = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    have h2 : q ∣ 2 := hq.dvd_of_dvd_pow (show q ∣ 2 ^ 2 from hd)
    exact hq2 ((Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).mp h2)
  simp only [Nat.factorization_mul hL (pow_ne_zero _ hH),
    Nat.factorization_mul (by decide : 4 ≠ 0) (pow_ne_zero _ hB),
    Nat.factorization_pow, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, h4,
    zero_add] at he
  by_contra hn
  rw [Nat.factorization_eq_zero_of_not_dvd hn, zero_add] at he
  obtain ⟨m, hm⟩ := hp.mul hv
  omega

/-- Frobenius can fix a primitive cyclotomic trace only in the two split residues. -/
theorem thue_fixed_trace {F : Type*} [Field F] {z : F} {h q : ℕ}
    (hz : z ≠ 0) (hq : 0 < q) (ho : ∀ j : ℕ, z ^ j = 1 → h ∣ j)
    (hf : z ^ q + (z ^ q)⁻¹ = z + z⁻¹) : h ∣ q - 1 ∨ h ∣ q + 1 := by
  rcases frey_ratio_trace (pow_ne_zero _ hz) hz hf with he | he
  · left
    apply ho
    apply mul_right_cancel₀ hz
    simpa [← pow_succ, Nat.sub_add_cancel hq] using he
  · exact Or.inr (ho _ (by rwa [pow_succ]))

/-- Every affine permutation of an orbit fixes its average if the orbit size
is invertible in the field of indices. -/
theorem dickson_affine_orbit_average {F ι : Type*} [Field F] [Fintype ι]
    (z : ι → F) (s : ι ≃ ι) (a b : F) (hs : ∀ i, z (s i) = a * z i + b)
    (hn : (Fintype.card ι : F) ≠ 0) :
    a * ((∑ i, z i) / Fintype.card ι) + b = (∑ i, z i) / Fintype.card ι := by
  have hsum : (∑ i, (a * z i + b)) = ∑ i, z i := by
    simp_rw [← hs]
    exact Equiv.sum_comp s z
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul] at hsum
  field_simp [hn]
  linear_combination hsum

/-- No Cartier-Manin coefficient has the required degree modulo h when
the residue characteristic is -1 modulo 2h and the genus is (h-1)/2. -/
theorem plus_cartier_exponents {h n i j : ℤ} (hi : 1 ≤ i) (hj : 1 ≤ j)
    (hij : i + j < h) :
    ¬ h ∣ (2 * h * n - 1) * i - j - (h * n - 1) := by
  rintro ⟨w, hw⟩
  have hd : h ∣ i + j - 1 := ⟨2 * n * i - n - w, by linear_combination -hw⟩
  have hle := Int.le_of_dvd (by omega : 0 < i + j - 1) hd
  omega

/-- Opposite odd units select one ramified quadratic square class at 2. -/
theorem plus_dyadic_orientation {a c v : ℤ} (hac : (a + c) % 4 = 0)
    (ha : a % 2 = 1) (hv : v % 2 = 1) : (a * v) % 4 = 3 ∨ (c * v) % 4 = 3 := by
  have hc : c % 4 = (4 - a % 4) % 4 := by omega
  rcases (show a % 4 = 1 ∨ a % 4 = 3 by omega) with h | h <;>
    rcases (show v % 4 = 1 ∨ v % 4 = 3 by omega) with j | j <;>
    simp [Int.mul_emod, hc, h, j]

/-- A cusp width dividing both the inertia order and a coprime contact order is one. -/
theorem joint_cusp_unramified {w r n : ℕ} (hr : w ∣ r) (hn : w ∣ n)
    (hcop : r.Coprime n) : w = 1 := by
  have hw := Nat.dvd_gcd hr hn
  rwa [hcop.gcd_eq_one, Nat.dvd_one] at hw

/-- Surjective geometric projections with no common nontrivial quotient give the full product. -/
theorem joint_cusp_subdirect {G H : Type*} [Group G] [Group H] (I : Subgroup (G × H))
    (hfst : Function.Surjective (Prod.fst ∘ I.subtype))
    (hsnd : Function.Surjective (Prod.snd ∘ I.subtype))
    (hquot : ∀ (M : Subgroup G) (N : Subgroup H) [M.Normal] [N.Normal],
      (G ⧸ M ≃* H ⧸ N) → M = ⊤ ∧ N = ⊤) : I = ⊤ := by
  let _ := Subgroup.normal_goursatFst hfst
  let _ := Subgroup.normal_goursatSnd hsnd
  obtain ⟨e, _⟩ := Subgroup.goursat_surjective hfst hsnd
  obtain ⟨hM, hN⟩ := hquot _ _ e
  apply top_unique
  simpa [hM, hN] using I.goursatFst_prod_goursatSnd_le

/-- Periods on the four pairs of fixed and moving sheets of independent covers. -/
theorem joint_cusp_periods {α β : Type*} (f : α → α) (g : β → β)
    {x₀ x₁ : α} {y₀ y₁ : β} {r s : ℕ} (hcop : r.Coprime s)
    (hx₀ : Function.minimalPeriod f x₀ = 1) (hx₁ : Function.minimalPeriod f x₁ = r)
    (hy₀ : Function.minimalPeriod g y₀ = 1) (hy₁ : Function.minimalPeriod g y₁ = s) :
    ({Function.minimalPeriod (Prod.map f g) (x₀, y₀),
      Function.minimalPeriod (Prod.map f g) (x₁, y₀),
      Function.minimalPeriod (Prod.map f g) (x₀, y₁),
      Function.minimalPeriod (Prod.map f g) (x₁, y₁)} : Finset ℕ) = {1, r, s, r * s} := by
  simp [Function.minimalPeriod_prodMap, hx₀, hx₁, hy₀, hy₁, hcop.lcm_eq_mul]

/-- Four distinct pole orders exceed the three places allowed by a two-prime denominator. -/
theorem joint_cusp_width_count {r s : ℕ} (hr : 1 < r) (hs : 1 < s) (hne : r ≠ s) :
    ({1, r, s, r * s} : Finset ℕ).card = 4 := by
  have hrr : r < r * s := by nlinarith only [hr, hs, Nat.mul_le_mul_left r hs]
  have hss : s < r * s := by nlinarith only [hr, hs, Nat.mul_le_mul_right s hr]
  simp [Finset.card_insert_of_notMem, hne, hr.ne, hs.ne, hrr.ne, hss.ne, (hr.trans hrr).ne]

/-- Primitivity retains the entire middle power in the denominator of 1/(1-t). -/
theorem joint_cusp_denominator {y B : ℤ} (hB : 0 < B) (hcop : y.natAbs.Coprime B.natAbs)
    (h p : ℕ) : (((y : ℚ) ^ h / (B : ℚ) ^ p).den : ℤ) = B ^ p := by
  have hpow : (y ^ h).natAbs.Coprime (B ^ p).natAbs := by
    simpa using (hcop.pow_left h).pow_right p
  simpa using Rat.den_div_eq_of_coprime (pow_pos hB p) hpow

/-- A pair of inertia cycles of coprime widths has just one cycle over it. -/
theorem runge_pair_cycle {α β : Type*} {f : α → α} {g : β → β}
    {x : α} {y : β} {r s : ℕ} (hx : Function.IsPeriodicPt f r x)
    (hy : Function.IsPeriodicPt g s y) (hcop : r.Coprime s) (i j : ℕ) :
    ∃ n : ℕ, f^[n] x = f^[i] x ∧ g^[n] y = g^[j] y := by
  obtain ⟨n, hn, hm⟩ := Nat.chineseRemainder hcop i j
  refine ⟨n, (hx.iterate_mod_apply n).symm.trans ?_, (hy.iterate_mod_apply n).symm.trans ?_⟩
  · rw [show n % r = i % r from hn, hx.iterate_mod_apply]
  · rw [show n % s = j % s from hm, hy.iterate_mod_apply]

/-- An arithmetic orbit surjecting onto two orbits of coprime sizes fills their product. -/
theorem runge_coprime_orbit_size {m n size : ℕ} (hcop : m.Coprime n)
    (hm : m ∣ size) (hn : n ∣ size) (hpos : 0 < size) (hmax : size ≤ m * n) :
    size = m * n := by
  apply Nat.le_antisymm hmax
  apply Nat.le_of_dvd hpos
  rw [← hcop.lcm_eq_mul]
  exact Nat.lcm_dvd hm hn

/-- A rational pole orbit can be avoided at both the real and the dyadic place. -/
theorem runge_two_places {ι : Type*} [DecidableEq ι] (poles realLarge dyadicLarge : Finset ι)
    (hp : 2 < poles.card) (hr : realLarge.card ≤ 1) (hd : dyadicLarge.card ≤ 1) :
    ∃ i ∈ poles, i ∉ realLarge ∧ i ∉ dyadicLarge := by
  have h : ¬poles ⊆ realLarge ∪ dyadicLarge := by
    intro hsub
    have hcard := (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
    omega
  obtain ⟨i, hi, havoid⟩ := Finset.not_subset.mp h
  exact ⟨i, hi, by simpa using havoid⟩

/-- The common contact order cancels from the bound on the moving radical. -/
theorem runge_support_height {contact logRad height C D : ℝ} (hn : 1 ≤ contact)
    (hC : 0 ≤ C) (hden : contact * logRad ≤ height)
    (hbound : height ≤ C + contact * D) : logRad ≤ C + D := by
  have hscale := mul_nonneg (sub_nonneg.mpr hn) hC
  exact le_of_mul_le_mul_left (by nlinarith : contact * logRad ≤ contact * (C + D))
    (by linarith : 0 < contact)

/-- At a ramified Dickson prime, a root mod q gives exactly one factor of q
when the value at the center is q times a unit and the derivative vanishes mod q. -/
theorem runge_thue_valuation (F : Polynomial ℤ) {q center step unitValue : ℤ}
    (hq : q ≠ 0) (hu : ¬q ∣ unitValue) (hval : F.eval center = q * unitValue)
    (hder : q ∣ F.derivative.eval center) (hstep : q ∣ step) :
    q ∣ F.eval (center + step) ∧ ¬q ^ 2 ∣ F.eval (center + step) := by
  obtain ⟨k, rfl⟩ := hstep
  obtain ⟨v, hv⟩ := hder
  obtain ⟨c, hc⟩ := F.exists_mul_sq_add_linear_part_eq_eval_add center (q * k)
  rw [hval, hv] at hc
  let z := c * k ^ 2 + v * k
  have hfact : F.eval (center + q * k) = q * (unitValue + q * z) := by
    rw [← hc]
    dsimp [z]
    ring
  refine ⟨⟨_, hfact⟩, ?_⟩
  rintro ⟨w, hw⟩
  rw [hfact, pow_two, mul_assoc] at hw
  have heq := mul_left_cancel₀ hq hw
  exact hu ⟨w - z, by linear_combination heq⟩

/-- Joint sign changes preserve the oriented primitive edge vector; changing
one sign reverses it. The two indices record the signs at the outside primes. -/
theorem plus_cusp_edge_character {A : Type*} [AddCommGroup A]
    (v : Bool → Bool → A) (i j : Bool) :
    v i j + v (!i) (!j) - v i (!j) - v (!i) j =
      (if i = j then id else Neg.neg)
        (v false false + v true true - v false true - v true false) := by
  cases i <;> cases j <;> simp <;> abel

/-- The bounded ray character must select the torus sign at a fixed
multiplicative prime once its norm cannot have the indicated order. -/
theorem eisenstein_unit_root {F : Type*} [Field F] {a ε q : F} {h : ℕ}
    (hε : ε ^ 2 = 1) (ha : a ^ h = 1) (hlocal : a = ε ∨ a = ε * q)
    (hq : q ^ (2 * h) ≠ 1) : a = ε := by
  rcases hlocal with h₁ | rfl
  · exact h₁
  · exfalso
    apply hq
    have hpow : (ε * q) ^ (2 * h) = 1 := by rw [Nat.mul_comm, pow_mul, ha, one_pow]
    rwa [mul_pow, pow_mul ε 2 h, hε, one_pow, one_mul] at hpow

/-- The tame Frobenius relation for a ramified inverse-cyclotomic cocycle. -/
theorem eisenstein_tame_norm {F : Type*} [Field F] {q z : F} (hq : q ≠ 0)
    (hz : z ≠ 0) (htame : q⁻¹ * z = q * z) : q ^ 2 = 1 := by
  have he := congrArg (fun t : F => q * t) (mul_right_cancel₀ hz htame)
  simpa [pow_two, hq] using he.symm

/-- At a torus with trivial splitting character, the ramified unipotent fixes
only the toric line. A fixed vector of the reverse extension forces norm one. -/
theorem eisenstein_toric_norm {F : Type*} [Field F] {q u b x y : F}
    (hu : u ≠ 0) (hv : x ≠ 0 ∨ y ≠ 0) (hinertia : x + u * y = x)
    (hfrob : q * x + b * y = x) : q = 1 := by
  have hy : y = 0 := (mul_eq_zero.mp (add_eq_left.mp hinertia)).resolve_left hu
  subst y
  have hx : x ≠ 0 := hv.resolve_right (by simp)
  exact mul_right_cancel₀ hx (by simpa using hfrob : q * x = 1 * x)

/-- A character-equivariant functional on the residue generators over split
places has one free scalar per place. The group translates label the primes. -/
theorem eisenstein_split_places {G I F : Type*} [Group G] [Field F]
    (χ : G →* Fˣ) (v : I → G → F) :
    (∀ i g a, v i (g * a) = (χ g : F) * v i a) ↔
      ∃! c : I → F, ∀ i g, v i g = (χ g : F) * c i := by
  constructor
  · intro h
    refine ⟨fun i => v i 1, ?_, ?_⟩
    · intro i g
      simpa using h i g 1
    · intro c hc
      funext i
      simpa using (hc i 1).symm
  · rintro ⟨c, hc, _⟩ i g a
    simp [hc, mul_assoc]

/-- The weighted square identity before reducing the Bernoulli congruence
modulo p. Multiplication by c permutes the unit representatives with weight w. -/
theorem eisenstein_bernoulli_squares {R I : Type*} [CommRing R]
    (s : Finset I) (a b k w : I → R) (c M : R)
    (h : ∀ i ∈ s, c * a i = b i + M * k i)
    (hperm : ∑ i ∈ s, w i * b i ^ 2 = ∑ i ∈ s, w i * a i ^ 2) :
    (c ^ 2 - 1) * ∑ i ∈ s, w i * a i ^ 2 =
      M * (2 * c * (∑ i ∈ s, w i * a i * k i) - M * ∑ i ∈ s, w i * k i ^ 2) := by
  calc
    _ = (∑ i ∈ s, w i * (c * a i) ^ 2) - ∑ i ∈ s, w i * b i ^ 2 := by
      rw [hperm, sub_mul, one_mul, Finset.mul_sum]
      congr 1
      exact Finset.sum_congr rfl (fun i _ => by ring)
    _ = _ := by
      rw [mul_sub]
      simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i hi
      have hb : b i = c * a i - M * k i := by rw [h i hi]; ring
      rw [hb]
      ring

/-- The diagonal inertia level at every tame divisor and the sharper
inequalities at a place ramifying after the lattice change. -/
theorem period_endpoint_depth {i a h depth : ℕ} (ha : depth ≤ a) (hi : i ≤ a + 2 * h) :
    (i + depth + 1) / 2 ≤ a + h ∧
      (i = a + 2 * h → depth + h ≤ (i + depth + 1) / 2 ∧
        (i + depth + 1) / 2 ≤ i - h) := by
  omega

/-- The trace and the second row of the toric Frobenius eigenvector
equation relate the lower-left and upper-left entries in any toric direction. -/
theorem period_toric_trace {R : Type*} [CommRing R] {A D Q c x y : R}
    (htrace : A + D = Q + 1) (heigen : c * x + D * y = Q * y) :
    c * x = (A - 1) * y := by
  linear_combination heigen - y * htrace

/-- A trace-zero correction over a square-zero ideal preserves the determinant of the lift. -/
theorem period_lift_determinant {R : Type*} [CommRing R] {ε : R} (hε : ε ^ 2 = 0)
    (C A : Matrix (Fin 2) (Fin 2) R) (hC : C.trace = 0) :
    ((1 + ε • C) * A).det = A.det := by
  have hdet : (1 + ε • C).det = 1 := by
    rw [Matrix.det_fin_two]
    simp [Matrix.trace, Fin.sum_univ_two] at hC
    simp [smul_eq_mul]
    linear_combination ε * hC + (C 0 0 * C 1 1 - C 0 1 * C 1 0) * hε
  rw [Matrix.det_mul, hdet, one_mul]

/-- Inside a cluster with zero total flow the off-diagonal pairing is
the negative of the diagonal pairing. -/
theorem period_cluster_pair {ι R : Type*} [DecidableEq ι] [CommRing R]
    (C : Finset ι) (m n : ι → R) (hn : ∑ j ∈ C, n j = 0) :
    (∑ i ∈ C, ∑ j ∈ C.erase i, m i * n j) = - ∑ i ∈ C, m i * n i := by
  rw [← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  have h := Finset.add_sum_erase C n hi
  rw [hn] at h
  rw [← Finset.mul_sum, show ∑ j ∈ C.erase i, n j = -n i by
    linear_combination h, mul_neg]

/-- The Frobenius difference polynomial detects values outside the prime
field on the primitive Fourier modes. -/
theorem period_fourier_frobenius {R : Type*} [CommRing R] (σ : R →+* R)
    (S : Finset ℕ) (a : ℕ → R) {z : R} {p : ℕ}
    (ha : ∀ i ∈ S, σ (a i) = a i) (hz : σ z = z ^ p) :
    σ (∑ i ∈ S, a i * z ^ i) - (∑ i ∈ S, a i * z ^ i) =
      ∑ i ∈ S, a i * (z ^ (p * i) - z ^ i) := by
  rw [map_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [map_mul, map_pow, ha i hi, hz, ← pow_mul, mul_sub]

/-- Riemann–Roch and the Clifford inequality give the tangent rank
at the marked cusp divisor. -/
theorem marked_cusp_tangent_rank {cusps genus sections kernel : ℕ}
    (hrr : genus + sections = cusps + 1 + kernel)
    (hcliff : 2 * sections ≤ cusps + 2) : cusps ≤ 2 * (genus - kernel) := by
  omega

/-- A Frobenius swapping the distinct inertia eigenlines squares to a scalar. -/
theorem marked_frobenius_square {R : Type*} [CommRing R] (b c : R) (v : R × R) :
    (b * (c * v.1), c * (b * v.2)) = ((b * c) * v.1, (b * c) * v.2) := by
  apply Prod.ext <;> dsimp <;> ring

/-- The rational outer cusps on the scalar twist exceed what a function
with at most one simple pole at each marked middle cusp could accommodate. -/
theorem marked_twist_point_count {q bound : ℤ} (hq : 1 < q) (hb : bound < q + 1) :
    (q - 1) * bound < q ^ 2 - 1 := by
  nlinarith [mul_pos (sub_pos.mpr hq) (sub_pos.mpr hb)]

/-- In the nonsplit torus, the two conjugate eigenvalues are both fixed
if they come from the two rational residual characters. -/
theorem outside_nonsplit_torus {F : Type*} [Field F] (σ : F →+* F) {u Q : F}
    (hQ : Q ≠ 0) (hfix : σ Q = Q) (hpoly : (u - 1) * (u - Q) = 0)
    (hnorm : u * σ u = Q) : Q = 1 := by
  rcases mul_eq_zero.mp hpoly with h | h
  · rw [sub_eq_zero.mp h, map_one, one_mul] at hnorm
    exact hnorm.symm
  · rw [sub_eq_zero.mp h, hfix] at hnorm
    have hz : Q * (Q - 1) = 0 := by linear_combination hnorm
    exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hQ)

/-- Combining the two universal order bounds leaves only the signs. -/
theorem outside_residue_square {G : Type*} [Group G] (x : G) {M n : ℕ}
    (hM : x ^ (2 * M) = 1) (hn : x ^ n = 1) (hg : (2 * M).gcd n = 2) :
    x ^ 2 = 1 := by
  have h := Nat.dvd_gcd (orderOf_dvd_of_pow_eq_one hM) (orderOf_dvd_of_pow_eq_one hn)
  rw [hg] at h
  obtain ⟨k, hk⟩ := h
  rw [hk, pow_mul, pow_orderOf_eq_one, one_pow]

/-- If the two signed power residues have nonzero sum then the Euler
parameter is the same fixed interior specialization. -/
theorem outside_sign_parameter {F : Type*} [Field F] {x y : F}
    (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1) (h : x + y ≠ 0) :
    -x / y = -1 := by
  rcases hx with h₁ | h₁ <;> rcases hy with h₂ | h₂ <;> simp_all

/-- In residue degree two a homothety scales both the trace of squared
Frobenius and the correction from the rational prime. -/
theorem outside_scaled_trace {R : Type*} [CommRing R] {s t z c : R} :
    s * t = 1 + z * (s * c) ↔ s * (t - z * c) = 1 := by
  constructor <;> intro h <;> linear_combination h

/-- On a uniformizing torus, the power map into the quotient by the
powered period lattice has kernel generated by torsion and periods. -/
theorem toric_powered_period_kernel {G : Type*} [CommGroup G]
    (periods : Subgroup G) (p : ℕ) (x : G) :
    (∃ y ∈ periods, x ^ p = y ^ p) ↔
      ∃ z : G, z ^ p = 1 ∧ ∃ y ∈ periods, x = z * y := by
  constructor
  · rintro ⟨y, hy, h⟩
    exact ⟨x / y, by simp [div_pow, h], y, hy, by simp⟩
  · rintro ⟨z, hz, y, hy, rfl⟩
    exact ⟨y, hy, by rw [mul_pow, hz, one_mul]⟩

/-- Distinct eigenvalues paired with equal multiplicity each occupy at most
half of the characteristic polynomial. -/
theorem paired_eigenvalue_multiplicity {α : Type*} [DecidableEq α]
    {a b : α} (hab : a ≠ b) (roots : Multiset α) {g : ℕ}
    (hcard : roots.card = 2 * g) (hpair : roots.count a = roots.count b) :
    roots.count a ≤ g := by
  have hcounts (s : Multiset α) : s.count a + s.count b ≤ s.card := by
    induction s using Multiset.induction_on with
    | empty => simp
    | cons x s ih =>
      rw [Multiset.count_cons, Multiset.count_cons, Multiset.card_cons]
      by_cases ha : a = x
      · have hb : b ≠ x := fun h => hab (ha.trans h.symm)
        simp only [ite_eq_left ha, ite_eq_right hb]
        omega
      · simp only [ite_eq_right ha]
        split <;> omega
  have := hcounts roots
  omega

/-- A subgroup of maximal rational torsion rank fills the allowed rank in
every quotient with connected kernel, once the two half-rank bounds hold. -/
theorem torsion_quotient_image_rank {k D W : Type*} [Field k]
    [AddCommGroup D] [Module k D] [FiniteDimensional k D]
    [AddCommGroup W] [Module k W] (f : D →ₗ[k] W) {h m : ℕ}
    (hD : Module.finrank k D = h + m) (hker : Module.finrank k f.ker ≤ h)
    (himage : Module.finrank k f.range ≤ m) : Module.finrank k f.range = m := by
  have := f.finrank_range_add_finrank_ker
  omega

/-- The local height bounds can absorb the real cancellation term
when the isogeny prime is large. Here D is at least one. -/
theorem toric_height_absorption {p T W C D : ℝ} (hp : 0 < p)
    (hC : 0 ≤ C) (hW : 0 ≤ W) (hD : 1 ≤ D) (hcut : 2 * C ≤ p)
    (h : p ^ 2 * T + p * W ≤ C * (p * D + W + p)) :
    p * T + W / 2 ≤ 2 * C * D := by
  have h₁ := mul_nonneg (sub_nonneg.mpr hcut) hW
  have h₂ := mul_nonneg (mul_nonneg hC hp.le) (sub_nonneg.mpr hD)
  apply le_of_mul_le_mul_left (a := p) _ hp
  nlinarith only [h, h₁, h₂]

/-- A fixed positive share of the base at forced toric places
turns the weighted inequality into a bound for the prime. -/
theorem toric_height_share {p T D C δ : ℝ} (hp : 0 ≤ p)
    (hD : 0 < D) (hshare : δ * D ≤ T) (h : p * T ≤ C * D) :
    p * δ ≤ C := by
  apply le_of_mul_le_mul_right (a := D) _ hD
  nlinarith only [mul_le_mul_of_nonneg_left hshare hp, h]

/-- A Weil trace in this open interval gives an algebraic integer
whose conjugates would all lie strictly between minus one and zero. -/
theorem toric_weil_interval {p R b x : ℝ} (hp : 0 < p)
    (h₁ : R < b) (h₂ : b < p - R) (hx₁ : -R ≤ x) (hx₂ : x ≤ R) :
    -1 < (x - b) / p ∧ (x - b) / p < 0 := by
  constructor
  · apply (lt_div_iff₀ hp).2
    linarith
  · exact div_neg_of_neg_of_pos (by linarith) hp

/-- The product of all the real conjugates cannot be an integer when
every conjugate lies strictly between minus one and zero. -/
theorem toric_integer_norm_gap {I : Type*} [Fintype I] [Nonempty I]
    (x : I → ℝ) (z : ℤ) (hx : ∀ i, -1 < x i ∧ x i < 0)
    (hz : (z : ℝ) = ∏ i, x i) : False := by
  classical
  have small (i : I) : |x i| < 1 := abs_lt.mpr ⟨(hx i).1, (hx i).2.trans zero_lt_one⟩
  have bound (s : Finset I) :
      (∏ i ∈ s, |x i|) ≤ 1 ∧ (s.Nonempty → (∏ i ∈ s, |x i|) < 1) := by
    induction s using Finset.induction_on with
    | empty => simp
    | insert i s hi ih =>
      rw [Finset.prod_insert hi]
      have h : |x i| * (∏ j ∈ s, |x j|) < 1 := calc
        _ ≤ |x i| * 1 := mul_le_mul_of_nonneg_left ih.1 (abs_nonneg _)
        _ = |x i| := mul_one _
        _ < 1 := small i
      exact ⟨h.le, fun _ => h⟩
  have ha : |(z : ℝ)| = ∏ i, |x i| := by rw [hz, Finset.abs_prod]
  have hlt : |(z : ℝ)| < 1 := ha.trans_lt ((bound Finset.univ).2 Finset.univ_nonempty)
  have hpos : 0 < |(z : ℝ)| := by
    rw [ha]
    exact Finset.prod_pos fun i _ => abs_pos.mpr (hx i).2.ne
  have h₁ : (0 : ℤ) < |z| := by exact_mod_cast hpos
  have h₂ : |z| < (1 : ℤ) := by exact_mod_cast hlt
  omega

/-- A positive share of the exact denominator, together with the real
place, bounds the whole logarithmic height on the marked curve. -/
theorem concentrated_place_height {T A S δ η C : ℝ} (hA : 0 ≤ A)
    (hδ : δ ≤ 1) (hgap : η < δ) (hshare : δ * T ≤ S)
    (hlocal : S + A ≤ η * (T + A) + C) :
    T + A ≤ C / (δ - η) := by
  apply (le_div_iff₀ (sub_pos.mpr hgap)).2
  nlinarith only [hshare, hlocal, mul_le_mul_of_nonneg_right hδ hA]

/-- Simultaneous first principal-unit coefficients in a product of
powers. This works in any quotient in which the uniformizer squares to zero. -/
theorem kummer_first_unit_product {R I : Type*} [CommRing R] {t : R}
    (ht : t ^ 2 = 0) (s : Finset I) (a : I → R) (m : I → ℕ) :
    (∏ i ∈ s, (1 + t * a i) ^ m i) = 1 + t * ∑ i ∈ s, (m i : R) * a i := by
  classical
  have digit (x : R) (k : ℕ) : (1 + t * x) ^ k = 1 + t * ((k : R) * x) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, ih, Nat.cast_succ]
      linear_combination ((k : R) * x ^ 2) * ht
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.prod_insert hi, Finset.sum_insert hi, digit, ih]
    linear_combination ((m i : R) * a i * ∑ j ∈ s, (m j : R) * a j) * ht

/-- Coprime exponents transport a local power through either outside
coordinate, including after passage to the radical field. -/
theorem kummer_bezout_root {G : Type*} [CommGroup G] (x y : G)
    {d e i j : ℤ} (h : d * i + e * j = 1) (hpow : x ^ d = y ^ e) :
    (y ^ i * x ^ j) ^ e = x := by
  calc
    (y ^ i * x ^ j) ^ e = (y ^ e) ^ i * x ^ (e * j) := by
      rw [mul_zpow, ← zpow_mul, ← zpow_mul, ← zpow_mul, mul_comm i e, mul_comm j e]
    _ = x ^ (d * i + e * j) := by rw [← hpow, ← zpow_mul, zpow_add]
    _ = x := by simp [h]

/-- On all the nontrivial p-th roots a relation polynomial vanishes.
Its value at zero fixes the scalar multiplying the cyclotomic polynomial. -/
theorem kummer_relation_interpolation {F : Type*} [Field F] (roots : Finset F)
    (P Q : Polynomial F) (hzero : (0 : F) ∉ roots) (hmon : Q.eval 0 = 1)
    (hP : P.natDegree ≤ roots.card) (hQ : Q.natDegree ≤ roots.card)
    (heval : ∀ r ∈ roots, P.eval r = 0 ∧ Q.eval r = 0) :
    P = Polynomial.C (P.eval 0) * Q := by
  classical
  apply Polynomial.eq_of_natDegree_lt_card_of_eval_eq' _ _ (insert 0 roots)
  · intro r hr
    rcases Finset.mem_insert.mp hr with rfl | hr
    · simp [hmon]
    · obtain ⟨hp, hq⟩ := heval r hr
      simp [hp, hq]
  · rw [Finset.card_insert_of_notMem hzero]
    exact Nat.lt_succ_of_le (max_le hP ((Polynomial.natDegree_C_mul_le _ _).trans hQ))

#print axioms concentrated_place_height
#print axioms kummer_first_unit_product
#print axioms kummer_bezout_root
#print axioms kummer_relation_interpolation

/-- With half the denominator at good places, a fixed pole order of three
forces a large archimedean section norm. -/
theorem runge_dominant_sup_bound {T A S M : ℝ}
    (half : T ≤ 2 * S) (cancel : 4 * A ≤ T)
    (product_formula : 3 * S ≤ T + A + M) : T ≤ 4 * M := by
  linarith

/-- The norm of a difference of conjugate roots and the toric height
estimate bound the exponent if the middle-field factor is a global power. -/
theorem pure_root_height_cutoff {s p T G W C err : ℝ}
    (hs : 1 ≤ s) (hW : 0 ≤ W) (toric : p * G + W ≤ C * T)
    (norm : s * p * (T - G) ≤ p * T + W + err) :
    (s - 1) * p * T ≤ s * C * T + err := by
  have scaled := mul_le_mul_of_nonneg_left toric (zero_le_one.trans hs)
  nlinarith only [scaled, norm, mul_nonneg (sub_nonneg.mpr hs) hW]

/-- One half of the weight suffices for positive summands, without
the pair-dependent modular cutoff, when the logarithmic base is at least log 16. -/
theorem pure_dominant_positive {r s p T u : ℝ} (hr : 0 < r) (hs : 5 < s)
    (hp : r ≤ p) (hu : 0 < u) (lower : 4 * u ≤ T) :
    r * (s + 1) * u < (s / 2 - 1) * p * T := by
  have factor : 0 ≤ s / 2 - 1 := by linarith
  calc
    _ < (s / 2 - 1) * r * (4 * u) := by
      nlinarith only [mul_pos (mul_pos hr (sub_pos.mpr hs)) hu]
    _ ≤ (s / 2 - 1) * p * (4 * u) := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left hp factor) (by positivity)
    _ ≤ _ := mul_le_mul_of_nonneg_left lower (mul_nonneg factor (hr.le.trans hp))

/-- Two coprime power conditions identify the single residue root
at a divisor of the opposite outside base. -/
theorem pure_power_residue_root {G : Type*} [CommGroup G] (z a b : G)
    {p r i j : ℤ} (h : p * i + r * j = 1) (hp : z ^ p = a) (hr : z ^ r = b) :
    z = a ^ i * b ^ j := by
  rw [← hp, ← hr, ← zpow_mul, ← zpow_mul, ← zpow_add, h, zpow_one]

/-- The cofactor of a difference of powers at the common residue root. -/
theorem pure_diagonal_cofactor {A : Type*} [CommRing A] (x : A) (n : ℕ) :
    (∑ i ∈ Finset.range (n + 1), x ^ i * x ^ (n - i)) = ((n + 1 : ℕ) : A) * x ^ n := by
  calc
    _ = ∑ _i ∈ Finset.range (n + 1), x ^ n := by
      apply Finset.sum_congr rfl
      intro i hi
      have hi' := Finset.mem_range.mp hi
      rw [← pow_add, show i + (n - i) = n by omega]
    _ = _ := by simp [nsmul_eq_mul]

/-- At an outside divisor, local powers for the coordinate and the
cofactor force the degree of the binomial to be a residue power. -/
theorem pure_cofactor_power {G : Type*} [CommGroup G] {d s : ℕ} (cop : d.Coprime s)
    {a b h r : G} (source : a ^ d = b ^ s) (factor : h ^ s = r * a ^ (d - 1)) :
    ∃ z : G, z ^ s = r := by
  obtain ⟨t, ht, _⟩ := common_unit_parameter cop source
  refine ⟨h / t ^ (d - 1), ?_⟩
  rw [div_pow, pow_right_comm t (d - 1) s, ht, factor, mul_div_cancel_right]

/-- At the specified degree-one prime the coordinate can be removed from
the cofactor's power class using the common root and the exponent residue. -/
theorem pure_specified_ideal_twist {G : Type*} [CommGroup G] (z x b : G)
    {p r s h k : ℤ} (hx : z ^ p = x) (hb : z ^ r = b)
    (idx : r * h = p * (r - 1) + s * k) :
    x ^ (r - 1) / b ^ h = (z ^ (-k)) ^ s := by
  rw [← hx, ← hb, ← zpow_mul, ← zpow_mul, div_eq_mul_inv, ← zpow_sub, ← zpow_mul]
  congr 1
  rw [idx]
  ring

/-- In the first nonzero ray layer the normalized binomial has this coefficient. -/
theorem pure_ray_first_digit {A : Type*} [CommRing A] {u : A}
    (square : u ^ 2 = 0) (r : ℕ) : (1 - u) ^ r = 1 - (r : A) * u := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ, ih, Nat.cast_succ]
    linear_combination (r : A) * square

/-- An Artin product fixed by an involution acting by inversion is trivial at odd order. -/
theorem odd_inverted_artin_product {G : Type*} [Group G] {z : G} (k : ℕ)
    (fixed : z = z⁻¹) (order : z ^ (2 * k + 1) = 1) : z = 1 := by
  have square : z ^ 2 = 1 := by
    rw [pow_two]
    calc
      z * z = z⁻¹ * z := congrArg (fun t => t * z) fixed
      _ = 1 := inv_mul_cancel _
  rwa [pow_succ, pow_mul, square, one_pow, one_mul] at order

/-- Comparing a quadratic height with the shared denominator depths, after normalizing
the height of a nontorsion division point to be at least one. -/
theorem marked_division_bound {m y C : ℝ} (hm : 1 ≤ m) (hy : 1 ≤ y) (hC : 0 ≤ C)
    (compare : m ^ 2 * y ≤ C * (y + m + 1)) : m ≤ 3 * C := by
  have hm' : 0 ≤ m := zero_le_one.trans hm
  have hy' : 0 ≤ y := zero_le_one.trans hy
  have hmy : m ≤ m * y := by simpa using mul_le_mul_of_nonneg_left hy hm'
  have hym : y ≤ m * y := by simpa using mul_le_mul_of_nonneg_right hm hy'
  have h1 : 1 ≤ m * y := hm.trans hmy
  have sum : y + m + 1 ≤ 3 * (m * y) := by linarith
  have bound := compare.trans (mul_le_mul_of_nonneg_left sum hC)
  by_contra! contra
  nlinarith only [bound, mul_pos (sub_pos.mpr contra) (lt_of_lt_of_le zero_lt_one h1)]

/-- Localization at prime classes fixed by decomposition groups whose target
invariants vanish leaves the whole image of an equivariant map available. -/
theorem localized_prime_classes_in_kernel {C V : Type*} [AddCommGroup C] [AddCommGroup V]
    (f : C →+ V) (primes : Set C) {D : C → Type*}
    (σ : (x : C) → D x → C → C) (τ : (x : C) → D x → V → V)
    (fixed : ∀ x ∈ primes, ∀ g, σ x g x = x)
    (equivariant : ∀ x ∈ primes, ∀ g z, f (σ x g z) = τ x g (f z))
    (invariants : ∀ x ∈ primes, ∀ v, (∀ g, τ x g v = v) → v = 0) :
    AddSubgroup.closure primes ≤ f.ker := by
  apply (AddSubgroup.closure_le f.ker).mpr
  intro x hx
  apply invariants x hx (f x)
  intro g
  rw [← equivariant x hx g x, fixed x hx g]

/-- Both integral factors in the Dickson root identity are bounded for
arbitrary signs and prime multiplicities of the middle base. -/
theorem dickson_factor_sizes {w y H B : ℤ} {p : ℕ} (hB : B ≠ 0)
    (root : (w - 2 * y) * H ^ 2 = -4 * B ^ p) :
    max (w - 2 * y).natAbs (H.natAbs ^ 2) ≤ 4 * B.natAbs ^ p := by
  have pos : 0 < 4 * B.natAbs ^ p := Nat.mul_pos (by decide) (pow_pos (Int.natAbs_pos.mpr hB) _)
  have h := congrArg Int.natAbs root
  simp only [Int.natAbs_mul, Int.natAbs_pow] at h
  change (w - 2 * y).natAbs * H.natAbs ^ 2 = 4 * B.natAbs ^ p at h
  exact max_le (Nat.le_of_dvd pos ⟨_, h.symm⟩)
    (Nat.le_of_dvd pos ⟨_, h.symm.trans (Nat.mul_comm _ _)⟩)

/-- Scaling the primitive seed at exponent one gives a global point on
both norm covers, with the indicated scalar roots of their binomials. -/
theorem scaled_pure_seed_point {A : Type*} [CommRing A] {r : ℕ} (s : ℕ) (hr : Odd r)
    (m t n α β : A) :
    (-(m ^ s)) ^ r + (t * m ^ r) ^ s = (t ^ s - 1) * m ^ (r * s) ∧
    (n * m) ^ s * α - (-(m ^ s)) = (1 + n ^ s * α) * m ^ s ∧
    (n * m) ^ r * β - t * m ^ r = (t - n ^ r * β) * (-m) ^ r := by
  constructor
  · rw [hr.neg_pow, mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm s r]
    ring
  constructor
  · rw [mul_pow]
    ring
  · rw [mul_pow, hr.neg_pow]
    ring

/-- A module without fixed vectors has no trivial quotient when the finite
group's order is invertible in the coefficient field. -/
theorem ray_trivial_quotient {G k V W : Type*} [Group G] [Fintype G] [Field k]
    [AddCommGroup V] [Module k V] [DistribMulAction G V] [AddCommGroup W] [Module k W]
    (hcard : (Fintype.card G : k) ≠ 0)
    (fixed : ∀ v : V, (∀ g : G, g • v = v) → v = 0)
    (π : V →ₗ[k] W) (invariant : ∀ (g : G) (v : V), π (g • v) = π v)
    (v : V) : π v = 0 := by
  classical
  have trace_zero : ∑ h : G, h • v = 0 := by
    apply fixed
    intro g
    rw [Finset.smul_sum]
    simp only [smul_smul]
    exact Equiv.sum_comp (Equiv.mulLeft g) (fun h : G => h • v)
  have image_zero : (Fintype.card G : k) • π v = 0 := by
    simpa [Nat.cast_smul_eq_nsmul, map_sum, invariant] using congrArg π trace_zero
  exact (smul_eq_zero.mp image_zero).resolve_left hcard

/-- A Frobenius class of order dividing f has a lift with trivial relative
Frobenius through a kernel of exponent q when the two orders are coprime. -/
theorem ray_frobenius_lift {G H : Type*} [Group G] [Group H] (π : G →* H) (g : G)
    {q f : ℕ} (coprime : q.Coprime f) (base : (π g) ^ f = 1)
    (kernel : (g ^ f) ^ q = 1) : ∃ x : G, π x = π g ∧ x ^ f = 1 := by
  obtain ⟨a, ha, hb⟩ := Nat.chineseRemainder coprime 0 1
  refine ⟨g ^ a, ?_, ?_⟩
  · rw [map_pow]
    simpa using pow_eq_pow_of_modEq hb base
  · calc
      (g ^ a) ^ f = (g ^ f) ^ a := by rw [← pow_mul, ← pow_mul, Nat.mul_comm a f]
      _ = 1 := by simpa using pow_eq_pow_of_modEq ha kernel

/-- Two conjugate binomial values that are powers force their cyclotomic ratio. -/
theorem outside_conjugate_ratio {K : Type*} [Field K] {u z v w : K} (s : ℕ)
    (hu : u ≠ 0) (hz : z ≠ 1) (first : u * (z - 1) = v ^ s)
    (second : u * (z ^ 2 - 1) = w ^ s) : 1 + z = (w / v) ^ s := by
  rw [div_pow, ← first, ← second]
  apply (eq_div_iff (mul_ne_zero hu (sub_ne_zero.mpr hz))).2
  ring

/-- A ratio of two conjugates of the real cyclotomic unit. -/
theorem outside_cyclotomic_unit_ratio {K : Type*} [Field K] (z : K)
    (hz : z ≠ 0) (hs : 1 + z ≠ 0) :
    (1 + z ^ 3) / (z * (1 + z)) = z + z⁻¹ - 1 := by
  field_simp
  ring

/-- Enlarging the cocharacter lattice and the period lattice gives the two
index factors in the component group of a toric isogeny quotient. -/
theorem marked_component_indices {G : Type*} [AddGroup G]
    (periods cochars periods' cochars' : AddSubgroup G)
    (h₁ : periods ≤ cochars) (h₂ : cochars ≤ cochars')
    (h₃ : periods ≤ periods') (h₄ : periods' ≤ cochars') :
    periods.relIndex periods' * periods'.relIndex cochars' =
      periods.relIndex cochars * cochars.relIndex cochars' := by
  rw [AddSubgroup.relIndex_mul_relIndex periods periods' cochars' h₃ h₄,
    AddSubgroup.relIndex_mul_relIndex periods cochars cochars' h₁ h₂]

/-- A fixed positive share at toric marked lines bounds the isogeny degree. -/
theorem marked_component_cutoff {s T D C δ : ℝ} {q : ℝ} (n : ℕ)
    (hs : 0 ≤ s) (hdegree : s ^ n = q) (hD : 0 < D) (hδ : 0 < δ)
    (hshare : δ * D ≤ T) (hheight : s * T ≤ C * D) :
    q ≤ (C / δ) ^ n := by
  have h := toric_height_share hs hD hshare hheight
  rw [← hdegree]
  exact pow_le_pow_left₀ hs ((le_div_iff₀ hδ).2 h) n

/-- The two Euler node differences have the same power class as a difference
of real cyclotomic traces once the root of unity is removed. -/
theorem marked_euler_trace_difference {F : Type*} [Field F] (x y : F)
    (hx : x ≠ 0) (hy : y ≠ 0) :
    (1 - x * y) * (1 - x⁻¹ * y) = y * ((y + y⁻¹) - (x + x⁻¹)) := by
  field_simp <;> ring

/-- Four ordered real traces give a positive unit strictly smaller than one. -/
theorem marked_unit_interval {x₁ x₂ y t : ℝ} (hy : y < x₂) (hx : x₂ < x₁)
    (ht : x₁ < t) :
    let u := (t - x₁) * (x₂ - y) / ((t - x₂) * (x₁ - y))
    0 < u ∧ u < 1 := by
  dsimp
  have den := mul_pos (sub_pos.mpr (hx.trans ht)) (sub_pos.mpr (hy.trans hx))
  refine ⟨div_pos (mul_pos (sub_pos.mpr ht) (sub_pos.mpr hy)) den,
    (div_lt_one den).2 ?_⟩
  nlinarith only [mul_pos (sub_pos.mpr hx) (sub_pos.mpr (hy.trans (hx.trans ht)))]

/-- Integral tuples with common residue are generated by constants and
the coordinate vectors multiplied by the modulus. -/
theorem marked_cusp_common_residue {R ι : Type*} [CommRing R]
    (p : R) (v : ι → R) (i₀ : ι) :
    (∀ i, p ∣ v i - v i₀) ↔ ∃ c : R, ∃ w : ι → R, ∀ i, v i = c + p * w i := by
  constructor
  · intro h
    choose w hw using h
    exact ⟨v i₀, w, fun i => by linear_combination hw i⟩
  · rintro ⟨c, w, hw⟩ i
    refine ⟨w i - w i₀, ?_⟩
    rw [hw i, hw i₀]
    ring

/-- After the selected jets and the two sets of cusp values have been
prescribed, the remaining degree exceeds the cover degree. -/
theorem marked_cusp_interpolation_margin {N m p : ℝ} (hN : 0 < N)
    (hm : 0 ≤ m) (hp : 0 < p) (hsize : 4 * m ≤ N) :
    N * (p + 1)^2 <
      4 * N * (p + 1)^2 - 12 * m * p^2 - (N - m) * p - N := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hsize) (sq_nonneg p),
    mul_pos hN hp, mul_nonneg hm hp.le, hN]

/-- Flat ninth-order values at every mixed cusp exceed the total
ramification allowed by the three branch points. -/
theorem marked_cusp_flat_jet_gap {p σ : ℝ} (hp : 0 < p) (hs : 0 ≤ σ)
    (hg : 20 ≤ σ * p) : (9 - σ) * (p + 1)^2 < p * (9 * p - 1) := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hg) hp.le, hp, hs, hg]

/-- Wronskian degree bound for a section with two scalar characters. -/
theorem marked_cusp_two_character_gap {p : ℝ} (hp : 7 ≤ p) :
    9 * (p + 1)^2 < p * (12 * p - 1) := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ 3*p+2 by linarith)]

/-- Testing the trace dual with b/x detects a denominator, including when
the residue field of the base valuation is imperfect. -/
theorem marked_codifferent_scalar_test {K L : Type*} [Field K] [Field L] [Algebra K L]
    (T : L →ₗ[K] K) {R : Set K} {S : Set L} {x : L} (hx : x ≠ 0)
    (h : ∀ y ∈ S, T (x * y) ∈ R) {b : K} (hb : b * T 1 ∉ R) :
    algebraMap K L b / x ∉ S := by
  intro hy
  have heq : x * (algebraMap K L b / x) = b • (1 : L) := by
    rw [div_eq_mul_inv, mul_left_comm, mul_inv_cancel₀ hx, mul_one, Algebra.smul_def, mul_one]
  apply hb
  simpa only [heq, map_smul, smul_eq_mul] using h _ hy

/-- The dimension available to Minkowski is at least half the covering degree. -/
theorem marked_section_rank_bound {D v g r : ℝ} (hjets : 12 * v ≤ 3 * D)
    (hgenus : 2 * g - 2 ≤ D) (hRR : r = 4 * D - 12 * v + 1 - g) :
    D ≤ 2 * r := by
  linarith

/-- The weighted geometric sum controls the first principal-unit coefficient
of the Heisenberg radical at the prime dividing its exponent. -/
theorem heisenberg_weighted_geom {R : Type*} [CommRing R] (z : R) (n : ℕ) :
    (1 - z) * (∑ i ∈ Finset.range n, (i : R) * z^i) =
      (∑ i ∈ Finset.range n, z^(i+1)) - (n : R) * z^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [Finset.sum_range_succ, Nat.cast_succ]
    rw [pow_succ z n]
    linear_combination ih

/-- The two Heisenberg product laws cancel the cross terms in the
inhomogeneous differential of the secondary reciprocity cochain. -/
theorem heisenberg_secondary_cocycle {G R : Type*} [Group G] [CommRing R]
    (C A L f g : G → R) (hC : ∀ x y, C (x*y) = C x + C y)
    (hL : ∀ x y, L (x*y) = L x + L y)
    (hf : ∀ x y, f (x*y) = f x + f y + A x * L y)
    (hg : ∀ x y, g (x*y) = g x + g y + C x * A y) (x y z : G) :
    (C y * f z + g y * L z) - (C (x*y) * f z + g (x*y) * L z) +
      (C x * f (y*z) + g x * L (y*z)) - (C x * f y + g x * L y) = 0 := by
  rw [hC, hg, hf, hL]
  ring

/-- When the original central layer splits over the local abelian field,
the proportional correction leaves an explicit coboundary. -/
theorem heisenberg_local_coboundary {G F : Type*} [Group G] [Field F]
    (A L f : G → F) (s u : F)
    (hf : ∀ x y, f (x*y) = f x + f y + A x * L y) (x y : G) :
    s * A x * f y + (s * (A x)^2 / 2 + u * A x) * L y -
      s * (A x * f y + (A x)^2 / 2 * L y) = u * (f (x*y) - f x - f y) := by
  rw [hf]
  ring

/-- Frobenius permutes the conjugate norm factors. Their weighted sum in
the local Kummer module transforms with inverse weight. -/
theorem heisenberg_norm_weight {F V : Type*} [Field F] [Fintype Fˣ]
    [AddCommGroup V] [Module F V] (t : Fˣ) (T : V →ₗ[F] V) (x : Fˣ → V)
    (hT : ∀ i, T (x i) = x (t * i)) :
    (t : F) • T (∑ i : Fˣ, (i : F) • x i) = ∑ i : Fˣ, (i : F) • x i := by
  simp only [map_sum, map_smul, hT, Finset.smul_sum, smul_smul]
  exact Equiv.sum_comp (Equiv.mulLeft t) (fun i : Fˣ => (i : F) • x i)

/-- In the tame local Kummer module Frobenius fixes a uniformizer and
acts by t on the residue units. Neither coordinate has inverse weight
when t has order greater than two. -/
theorem heisenberg_tame_weight_zero {F : Type*} [Field F] {t v w : F}
    (ht : t ≠ 1) (ht₂ : t^2 ≠ 1) (hv : t * v = v) (hw : t * (t * w) = w) :
    v = 0 ∧ w = 0 := by
  constructor
  · exact (mul_eq_zero.mp (show (t - 1) * v = 0 by linear_combination hv)).resolve_left
      (sub_ne_zero.mpr ht)
  · exact (mul_eq_zero.mp (show (t^2 - 1) * w = 0 by linear_combination hw)).resolve_left
      (sub_ne_zero.mpr ht₂)

/-- Interchanging the horizontal characters preserves the Heisenberg
field and changes the central coordinate to their product minus g. -/
theorem heisenberg_transpose {G R : Type*} [Group G] [CommRing R]
    (A C g : G → R) (hA : ∀ x y, A (x*y) = A x + A y)
    (hC : ∀ x y, C (x*y) = C x + C y)
    (hg : ∀ x y, g (x*y) = g x + g y + C x * A y) (x y : G) :
    A (x*y) * C (x*y) - g (x*y) =
      (A x * C x - g x) + (A y * C y - g y) + A x * C y := by
  rw [hA, hC, hg]
  ring

/-- One of two successive Padé fractions separates from the comparison
fraction, even if either representation has a common integer factor. -/
theorem pade_adjacent_separation {a b p q p' q' : ℤ} (hb : b ≠ 0)
    (hdet : p * q' ≠ p' * q) : a*q ≠ b*p ∨ a*q' ≠ b*p' := by
  by_cases h : a*q = b*p
  · right
    intro h'
    apply hdet
    apply mul_left_cancel₀ hb
    linear_combination q * h' - q' * h
  · exact Or.inl h

/-- A nonzero integer determinant and a small linear-form remainder
bound the distance from the scaled real root to an integer. -/
theorem pade_gap_determinant {a b p q : ℤ} {y : ℝ} (hq : 0 ≤ q)
    (hne : a*q ≠ b*p) (herr : |(b : ℝ) * ((q : ℝ)*y - p)| ≤ 1/2) :
    1/2 ≤ (q : ℝ) * |(b : ℝ)*y - a| := by
  have hpos : 0 < |a*q - b*p| := abs_pos.mpr (sub_ne_zero.mpr hne)
  have hz : (1 : ℤ) ≤ |a*q - b*p| := by omega
  have hr : (1 : ℝ) ≤ |(a : ℝ)*q - (b : ℝ)*p| := by exact_mod_cast hz
  have hid : (a : ℝ)*q - (b : ℝ)*p =
      (b : ℝ)*((q : ℝ)*y - p) + (-((q : ℝ)*((b : ℝ)*y-a))) := by ring
  rw [hid] at hr
  have ht := abs_add_le ((b : ℝ)*((q : ℝ)*y - p)) (-((q : ℝ)*((b : ℝ)*y-a)))
  rw [abs_neg, abs_mul (q : ℝ), abs_of_nonneg (show 0 ≤ (q : ℝ) by exact_mod_cast hq)] at ht
  linarith

/-- Transfer a root separation to the gap below the actual power. -/
theorem pade_root_to_power_gap {a x : ℝ} (ha : 0 ≤ a) (hx : a ≤ x) (n : ℕ) :
    x^n * (x-a) ≤ x^(n+1) - a^(n+1) := by
  rw [pow_succ, pow_succ]
  nlinarith [mul_nonneg ha (sub_nonneg.mpr (pow_le_pow_left₀ ha hx n))]

/-- Both exponential margins used for every reduced exponent at least 11. -/
theorem pade_large_exponent_cutoff (r : ℕ) (hr : 11 ≤ r) :
    3*r^3 ≤ 2*2^r ∧ 1152*r^2 < 4^(r+1) := by
  obtain ⟨w, rfl⟩ := Nat.exists_eq_add_of_le hr
  clear hr
  induction w with
  | zero => norm_num
  | succ w ih =>
    rcases ih with ⟨hc, hs⟩
    change 3*(11+w+1)^3 ≤ 2*2^(11+w+1) ∧ 1152*(11+w+1)^2 < 4^((11+w+1)+1)
    rw [pow_succ (2 : ℕ) (11+w), pow_succ (4 : ℕ) (11+w+1)]
    constructor
    · nlinarith [Nat.zero_le (w^2), Nat.zero_le (w^3)]
    · calc
        1152*(11+w+1)^2 ≤ 1152*((11+w)*2)^2 := by
          gcongr
          omega
        _ = (1152*(11+w)^2)*4 := by ring
        _ < 4^(11+w+1)*4 := Nat.mul_lt_mul_of_pos_right hs (by decide)

/-- The strong Padé bound gives a strictly larger than square-root gap
when the squared constant is absorbed by the remaining power of x. -/
theorem pade_square_gap_transfer {x g K : ℝ} (hx : 0 < x) (n : ℕ)
    (hgap : x^(n+3) < K*g) (hmargin : K^2 ≤ x^n) : x^(n+6) < g^2 := by
  have hs : (x^(n+3))^2 < (K*g)^2 := by
    have hsum : 0 < K*g + x^(n+3) := by linarith [pow_pos hx (n+3)]
    nlinarith [mul_pos (sub_pos.mpr hgap) hsum]
  have hid : (x^(n+3))^2 = x^n * x^(n+6) := by rw [pow_add, pow_add]; ring
  rw [hid, mul_pow] at hs
  have hfinish := hs.trans_le (mul_le_mul_of_nonneg_right hmargin (sq_nonneg g))
  by_contra! h
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left h (pow_nonneg hx.le n))) hfinish

/-- Convert the small gap below an r-th power (r = n+1) to the
archimedean inequality in the quantitative Ridout theorem. -/
theorem ridout_gap_approximation {q ξ a η : ℝ} (hq : 0 < q) (hξ : 1 ≤ ξ)
    (hη : 0 ≤ η) (ha : 0 ≤ a) (hx : a ≤ q*ξ) (n : ℕ)
    (hgap : (q*ξ)^(n+1) - a^(n+1) ≤ (q*ξ)^n / (q*ξ)^η) :
    q*ξ - a ≤ 1 / (q*ξ)^η ∧ ξ - a/q ≤ 1 / (q^η*q) := by
  have hxp : 0 < q*ξ := mul_pos hq (lt_of_lt_of_le zero_lt_one hξ)
  have hform := (pade_root_to_power_gap ha hx n).trans hgap
  have hbase : q*ξ - a ≤ 1 / (q*ξ)^η := by
    by_contra! h
    have hlt := mul_lt_mul_of_pos_left h (pow_pos hxp n)
    apply not_lt_of_ge hform
    simpa only [div_eq_mul_inv, one_mul] using hlt
  refine ⟨hbase, ?_⟩
  have hqle : q ≤ q*ξ := by nlinarith [mul_nonneg hq.le (sub_nonneg.mpr hξ)]
  have hrec := one_div_le_one_div_of_le (Real.rpow_pos_of_pos hq η)
    (Real.rpow_le_rpow hq.le hqle hη)
  rw [← div_div]
  apply (le_div_iff₀ hq).mpr
  simpa [sub_mul, div_mul_cancel₀ _ hq.ne', mul_comm ξ q] using hbase.trans hrec

/-- Each prime's exact weight for a denominator c^k is fixed as k varies. -/
theorem ridout_local_weight {c p : ℝ} (hc : 1 < c) (hp : 0 < p) (k v : ℕ) :
    (c^k)^(-((v : ℝ)*Real.log p / Real.log c)) = (p^(k*v))⁻¹ := by
  calc
    _ = Real.exp (-(((k*v : ℕ) : ℝ)*Real.log p)) := by
      rw [Real.rpow_def_of_pos (pow_pos (lt_trans zero_lt_one hc) k), Real.log_pow]
      congr 1
      push_cast
      field_simp [ne_of_gt (Real.log_pos hc)]
    _ = _ := by rw [← Real.log_pow, Real.exp_neg, Real.exp_log (pow_pos hp _)]

/-- From the second denominator onward the coefficient-height cutoff holds. -/
theorem ridout_coefficient_cutoff {c ξ : ℝ} (hc : 2 ≤ c) (hξ : ξ < c)
    {k : ℕ} (hk : 2 ≤ k) : 2*ξ < c^k := by
  calc
    2*ξ < 2*c := by linarith
    _ ≤ c^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hc) (show 0 ≤ c by linarith)]
    _ ≤ c^k := pow_le_pow_right₀ (by linarith) hk

/-- One rational line cannot contain points at distinct powers of C
when the numerator at the larger denominator is not divisible by C. -/
theorem ridout_distinct_denominators {C a b k l : ℕ} (hC : 0 < C)
    (hb : ¬ C ∣ b) (hkl : k < l) : a * C^l ≠ b * C^k := by
  intro h
  obtain ⟨t, ht⟩ := Nat.exists_eq_add_of_le (show k+1 ≤ l by omega)
  have hcoef : a*(C*C^t) = b := by
    apply mul_right_cancel₀ (pow_ne_zero k hC.ne')
    calc
      a*(C*C^t)*C^k = a*C^l := by rw [ht, pow_add, pow_succ]; ring
      _ = b*C^k := h
  exact hb ⟨a*C^t, by rw [← hcoef]; ring⟩

/-- Count the exponents k in one residue class, given up to N lines
covering the denominators with k ≥ K. A label selects one covering line. -/
theorem ridout_count_from_line_cover {C K N : ℕ} (hC : 0 < C)
    (E : Finset ℕ) (A label : ℕ → ℕ) (ha : ∀ k ∈ E, ¬ C ∣ A k)
    (hlabel : ∀ k ∈ E, K ≤ k → label k < N)
    (hline : ∀ k ∈ E, ∀ l ∈ E, K ≤ k → K ≤ l → label k = label l →
      A k * C^l = A l * C^k) : E.card ≤ K+N := by
  let slot (k : ℕ) := if k < K then k else K + label k
  have hinj : Set.InjOn slot (E : Set ℕ) := by
    intro k hk l hl he
    by_cases hk' : k < K <;> by_cases hl' : l < K
    · simpa [slot, hk', hl'] using he
    · simp only [slot, ite_eq_left hk', ite_eq_right hl'] at he
      omega
    · simp only [slot, ite_eq_right hk', ite_eq_left hl'] at he
      omega
    · have he' : label k = label l := by simpa [slot, hk', hl'] using he
      have hs := hline k hk l hl (by omega) (by omega) he'
      rcases lt_trichotomy k l with h | h | h
      · exact (ridout_distinct_denominators hC (ha l hl) h hs).elim
      · exact h
      · exact (ridout_distinct_denominators hC (ha k hk) h hs.symm).elim
  have hsub : E.image slot ⊆ Finset.range (K+N) := by
    intro i hi
    obtain ⟨k, hk, rfl⟩ := Finset.mem_image.mp hi
    apply Finset.mem_range.mpr
    by_cases h : k < K
    · simp only [slot, ite_eq_left h]
      omega
    · simpa [slot, h] using hlabel k hk (by omega)
  calc
    E.card = (E.image slot).card := (Finset.card_image_of_injOn hinj).symm
    _ ≤ (Finset.range (K+N)).card := Finset.card_le_card hsub
    _ = K+N := Finset.card_range _

/-- Integral spacing at two nested denominators converts a root error
of at most 1/T into a strict lower bound on the denominator multiplier. -/
theorem ridout_nested_spacing {a b m : ℕ} {x T : ℝ} (hm : 0 < m) (hT : 0 < T)
    (hne : b ≠ m*a) (ha : (a : ℝ) < x) (hb : 0 < (m : ℝ)*x - b)
    (hb1 : (m : ℝ)*x - b < 1) (herr : x - a ≤ 1/T) : T < m := by
  have hmpos : 0 < (m : ℝ) := by exact_mod_cast hm
  have hinc : m*a < b := by
    by_contra! h
    have hi : (b : ℝ) + 1 ≤ (m : ℝ)*a := by
      exact_mod_cast (show b+1 ≤ m*a from lt_of_le_of_ne h hne)
    linarith [mul_lt_mul_of_pos_left ha hmpos]
  have hi : (m : ℝ)*a + 1 ≤ b := by exact_mod_cast hinc
  have hdiff : 1 < (m : ℝ)*(x-a) := by nlinarith
  have hdiv : 1 < (m : ℝ)/T := by
    simpa [div_eq_mul_inv] using hdiff.trans_le (mul_le_mul_of_nonneg_left herr hmpos.le)
  simpa using (lt_div_iff₀ hT).mp hdiv

/-- Removing multiples of r from the valuations of H leaves a coefficient
bounded by the (r-1)-st power of its radical. -/
theorem power_gap_support_split (S : Finset ℕ) (v : ℕ → ℕ) {r : ℕ}
    (hr : 0 < r) (hp : ∀ p ∈ S, 1 ≤ p) :
    (∏ p ∈ S, p ^ v p) =
      (∏ p ∈ S, p ^ (v p % r)) * (∏ p ∈ S, p ^ (v p / r)) ^ r ∧
    (∏ p ∈ S, p ^ (v p % r)) ≤ (∏ p ∈ S, p) ^ (r-1) := by
  constructor
  · rw [← Finset.prod_pow, ← Finset.prod_mul_distrib]
    apply Finset.prod_congr rfl
    intro p _
    rw [← pow_mul, ← pow_add, Nat.mul_comm (v p / r) r, Nat.mod_add_div]
  · rw [← Finset.prod_pow]
    apply Finset.prod_le_prod
    intro p h
    exact pow_le_pow_right' (hp p h) (by have := Nat.mod_lt (v p) hr; omega)

/-- The moving denominator enters the superelliptic equation as an S-unit. -/
theorem power_gap_normalized_equation {A B D W : ℚ} {r s : ℕ} (hD : D ≠ 0)
    (h : A^r + B^s = W*D^r) : W - (A/D)^r = B^s/D^r := by
  rw [div_pow, sub_div' (pow_ne_zero r hD)]
  congr 1
  linarith

/-- Recover the height of the right side from the bounded coefficient and
the denominator height of the reduced S-integral point. -/
theorem power_gap_height_transfer {W D R T : ℝ} {r : ℕ}
    (hW : 0 < W) (hD : 0 < D) (hcoef : W ≤ R^(r-1))
    (hden : Real.log D ≤ T) :
    Real.log (W*D^r) ≤ ((r-1 : ℕ) : ℝ)*Real.log R + r*T := by
  have hc := Real.log_le_log hW hcoef
  rw [Real.log_pow] at hc
  rw [Real.log_mul hW.ne' (pow_ne_zero r hD.ne'), Real.log_pow]
  exact add_le_add hc (mul_le_mul_of_nonneg_left hden (Nat.cast_nonneg r))

/-- Signed normalization when any one of the three terms supplies the denominator. -/
theorem power_gap_signed_normalization {V Y D W ε η : ℚ} {k m : ℕ} (hD : D ≠ 0)
    (h : ε * (W * D^k) + η * V^k = Y^m) :
    ε * W + η * (V/D)^k = Y^m / D^k := by
  rw [div_pow]
  apply (eq_div_iff (pow_ne_zero k hD)).2
  calc
    _ = ε * (W * D^k) + η * ((V^k / D^k) * D^k) := by ring
    _ = _ := by rw [div_mul_cancel₀ _ (pow_ne_zero k hD), h]

/-- The reduced numerator and denominator bound the largest term in every placement. -/
theorem power_gap_signed_height_recovery {H W D V k : ℕ}
    (h : H = W * D^k ∨ H = V^k ∨ H = W * D^k + V^k) :
    H ≤ (W + 1) * (max V D)^k := by
  have hd := Nat.pow_le_pow_left (le_max_right V D) k
  have hv := Nat.pow_le_pow_left (le_max_left V D) k
  calc
    H ≤ W * D^k + V^k := by rcases h with h | h | h <;> omega
    _ ≤ W * (max V D)^k + (max V D)^k := Nat.add_le_add (Nat.mul_le_mul_left W hd) hv
    _ = _ := by ring

/-- On a radical exception, companion powers with labels at least 3 and 4
bound the height by the thirteenth power of the chosen base radical. -/
theorem power_gap_radical_exception_cutoff {H R ρ V Y : ℕ} (hH : 0 < H) (hρ : 0 < ρ)
    (hR : R ≤ ρ * (V * Y)) (hfail : H^103 ≤ R^156)
    (hcomp : (V^3 < H ∧ Y^4 ≤ H) ∨ (V^3 ≤ H ∧ Y^4 < H)) : H < ρ^13 := by
  have hroot : (V * Y)^12 < H^7 := calc
    (V * Y)^12 = (V^3)^4 * (Y^4)^3 := by ring
    _ < H^4 * H^3 := by
      rcases hcomp with ⟨hV, hY⟩ | ⟨hV, hY⟩
      · exact (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hY 3)).trans_lt
          (Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_left hV (by decide)) (by positivity))
      · exact (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hV 4)).trans_lt
          (Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left hY (by decide)) (by positivity))
    _ = H^7 := by ring
  by_contra! hle
  have hf : H^103 < H^103 := calc
    H^103 ≤ R^156 := hfail
    _ ≤ (ρ * (V * Y))^156 := Nat.pow_le_pow_left hR _
    _ = ρ^156 * ((V * Y)^12)^13 := by ring
    _ < ρ^156 * (H^7)^13 :=
      Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left hroot (by decide)) (by positivity)
    _ = (ρ^13)^12 * H^91 := by ring
    _ ≤ H^12 * H^91 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hle _)
    _ = H^103 := by ring
  exact (Nat.lt_irrefl _) hf

/-- The binary cubic splits into three linear factors at a root of Φ₃. -/
theorem prime_growth_cube_form_split {K : Type*} [CommRing K] (x y z : K)
    (hz : z^2 + z + 1 = 0) :
    (x + y) * (x + z*y) * (x + z^2*y) = x^3 + y^3 := by
  linear_combination (x^2*y + z*x*y^2 + (z-1)*y^3) * hz

/-- In both placements the represented value N satisfies H² ≤ N³. -/
theorem prime_growth_cube_value_height {H N x y : ℕ} (hH : 1 ≤ H)
    (h : N = H ∨ (H = x^3 ∧ y < x ∧ y^3 + N = H)) : H^2 ≤ N^3 := by
  rcases h with h | ⟨rfl, hxy, hs⟩
  · rw [h, pow_succ H 2]
    simpa using (Nat.mul_le_mul_left (H^2) hH)
  · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le (Nat.succ_le_of_lt hxy)
    have hdiff : x^3 = y^3 + (d+1)*(x^2 + x*y + y^2) := by
      rw [hd, Nat.succ_eq_add_one]
      ring
    have hN := Nat.add_left_cancel (hs.trans hdiff)
    have hx2 : x^2 ≤ N := calc
      x^2 ≤ x^2 + x*y + y^2 := by omega
      _ ≤ (d+1)*(x^2 + x*y + y^2) := by
        simpa using (Nat.mul_le_mul_right (x^2 + x*y + y^2) (show 1 ≤ d+1 by omega))
      _ = N := hN.symm
    calc
      (x^3)^2 = (x^2)^3 := by ring
      _ ≤ N^3 := Nat.pow_le_pow_left hx2 3

/-- Replace the log of P in the product bound by the log of L = log H
to obtain an explicit lower bound at a given number w of prime divisors. -/
theorem prime_growth_few_factors {L P D : ℝ} {w : ℕ} (hL : 1 ≤ L) (hP : 1 ≤ P)
    (hD : 0 ≤ D) (hDL : 1 ≤ D * Real.log L)
    (h : L ≤ (P * (D * Real.log P)^w)^2) :
    Real.sqrt L ≤ P * (D * Real.log L)^w := by
  have hP₀ : 0 < P := lt_of_lt_of_le zero_lt_one hP
  have hDP : 0 ≤ D * Real.log P := mul_nonneg hD (Real.log_nonneg hP)
  by_cases hpL : P ≤ L
  · calc
      Real.sqrt L ≤ P * (D * Real.log P)^w :=
        Real.sqrt_le_iff.mpr ⟨mul_nonneg hP₀.le (pow_nonneg hDP _), h⟩
      _ ≤ P * (D * Real.log L)^w := by
        apply mul_le_mul_of_nonneg_left _ hP₀.le
        exact pow_le_pow_left₀ hDP (mul_le_mul_of_nonneg_left (Real.log_le_log hP₀ hpL) hD) w
  · have hL₀ : 0 ≤ L := zero_le_one.trans hL
    calc
      Real.sqrt L ≤ L := Real.sqrt_le_iff.mpr
        ⟨hL₀, by simpa [pow_two] using le_mul_of_one_le_right hL₀ hL⟩
      _ ≤ P := le_of_lt (lt_of_not_ge hpL)
      _ ≤ P * (D * Real.log L)^w := le_mul_of_one_le_right hP₀.le (one_le_pow₀ hDL)

/-- Solve the weighted logarithmic inequality with a cutoff independent of
the valuations of H and of both outside exponents. -/
theorem power_gap_log_cutoff {X K δ : ℝ} (hX : 0 < X) (hK : 0 < K) (hδ : 0 < δ)
    (h : δ*X < 1 + K*(1 + Real.log X)) :
    X < (2 + 2*K*(1 + Real.log (K/δ)))/δ := by
  have hscale : 0 < K/δ := div_pos hK hδ
  have hz : 0 < X/(K/δ) := div_pos hX hscale
  have hhalf := Real.log_le_sub_one_of_pos (half_pos hz)
  rw [Real.log_div hz.ne' (by norm_num)] at hhalf
  have hzlog : Real.log (X/(K/δ)) ≤ X/(K/δ)/2 := by
    linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)]
  have hmajor := mul_le_mul_of_nonneg_left hzlog hK.le
  have he : K*(X/(K/δ)/2) = δ*X/2 := by field_simp
  rw [he, Real.log_div hX.ne' hscale.ne'] at hmajor
  apply (lt_div_iff₀ hδ).mpr
  nlinarith

/-- The unit polynomials controlling the two dyadic fourth-root cases. -/
theorem power_gap_dyadic_units (z : ℤ) :
    (1+4*z)^4 - 1 = 16*z*(1+2*(3*z+8*z^2+8*z^3)) ∧
    (1+4*z)^2 - 1 = 8*z*(1+2*z) := by
  constructor <;> ring

/-- At a prime outside the right base the original equality determines
the exact valuation of the logarithmic form used in the prime sum. -/
theorem balanced_outside_valuation {q A B H r s : ℕ} [Fact q.Prime]
    (ha : A ≠ 0) (hb : B ≠ 0) (hunit : ¬ q ∣ B) (h : A^r + B^s = H) :
    padicValRat q ((H : ℚ)/(B : ℚ)^s-1) = r * (multiplicity q A : ℤ) := by
  have hA : (A : ℚ) ≠ 0 := by exact_mod_cast ha
  have hB : (B : ℚ) ≠ 0 := by exact_mod_cast hb
  have he : (H : ℚ)/(B : ℚ)^s-1 = (A : ℚ)^r/(B : ℚ)^s := by
    have hh : (A : ℚ)^r + (B : ℚ)^s = H := by exact_mod_cast h
    field_simp
    linarith
  rw [he, div_eq_mul_inv, padicValRat.mul (pow_ne_zero r hA) (inv_ne_zero (pow_ne_zero s hB))]
  simp [padicValRat.of_nat, multiplicity_eq_zero_of_not_dvd hunit]

/-- Both branches of the refined local estimate lose the same factor s
when the last base has height at most L/s and its coefficient is s. -/
theorem balanced_yu_height_cancel {V h b L s W K : ℝ} (hs : 0 < s)
    (hK : 0 ≤ K) (hL : 0 ≤ L) (hW : 1 ≤ W) (hh : s*h ≤ L) (hb : b ≤ L)
    (hV : V ≤ K * max (h*W) (b/s)) : s*V ≤ K*L*W := by
  have hw : 0 ≤ W := by linarith
  have hmax : max (h*W) (b/s) ≤ L*W/s := by
    apply max_le
    · apply (le_div_iff₀ hs).mpr
      simpa [mul_comm, mul_left_comm, mul_assoc] using mul_le_mul_of_nonneg_right hh hw
    · exact (div_le_div_iff_of_pos_right hs).mpr (hb.trans (by nlinarith))
  have hm := mul_le_mul_of_nonneg_right (hV.trans (mul_le_mul_of_nonneg_left hmax hK)) hs.le
  simpa [div_eq_mul_inv, mul_assoc, inv_mul_cancel₀ hs.ne', mul_comm V s] using hm

/-- Sum local logarithmic weights using a prime-count bound and the
maximum weight of a prime at most Y. Here t denotes log Y. -/
theorem balanced_small_prime_sum {ι : Type*} (P : Finset ι) (mass : ι → ℝ)
    {Y t s w K : ℝ} (hY : 0 ≤ Y) (ht : 0 < t) (hs : 0 < s)
    (hw : 0 ≤ w) (hK : 0 ≤ K) (hc : (P.card : ℝ) ≤ 2*Y/t)
    (hp : ∀ p ∈ P, mass p ≤ K/s*(Y/t*w+Y)) :
    ∑ p ∈ P, mass p ≤ 2*K*Y^2/(s*t)*(1+w/t) := by
  calc
    _ ≤ ∑ _p ∈ P, K/s*(Y/t*w+Y) := Finset.sum_le_sum hp
    _ = P.card * (K/s*(Y/t*w+Y)) := by simp
    _ ≤ (2*Y/t) * (K/s*(Y/t*w+Y)) := mul_le_mul_of_nonneg_right hc (by positivity)
    _ = _ := by ring

/-- Specialize the prime sum to Y = sqrt s and retain the saving in log s. -/
theorem balanced_sqrt_prime_share {s mass K : ℝ} (hs : 0 < s)
    (hlog : 2 ≤ Real.log s) (hK : 0 ≤ K)
    (h : mass ≤ K*(Real.sqrt s)^2/(s*Real.log (Real.sqrt s))*
      (1+(1+Real.log s)/Real.log (Real.sqrt s))) : mass*Real.log s ≤ 8*K := by
  rw [Real.sq_sqrt hs.le, Real.log_sqrt hs.le] at h
  have hl : 0 < Real.log s := by linarith
  have hf : (1+Real.log s)/(Real.log s/2) ≤ 3 :=
    (div_le_iff₀ (half_pos hl)).mpr (by linarith)
  have hcoef : K*s/(s*(Real.log s/2)) = 2*K/Real.log s := by field_simp
  rw [hcoef] at h
  have hm : mass ≤ (2*K/Real.log s)*4 :=
    h.trans (mul_le_mul_of_nonneg_left (by linarith) (by positivity))
  calc
    _ ≤ (2*K/Real.log s)*4*Real.log s := mul_le_mul_of_nonneg_right hm hl.le
    _ = _ := by field_simp; ring

/-- The balanced ratio and a cap on s force a uniform separation
of the logarithms of the two outside bases when r and s differ. -/
theorem balanced_base_separation {r s a b K w : ℝ} (ha : 0 < a)
    (hs : 0 ≤ s) (hshare : |r*a-s*b| ≤ w) (hcap : s ≤ K*a) :
    |r-s| ≤ K*|b-a| + w/a := by
  apply (mul_le_mul_iff_of_pos_right ha).mp
  calc
    |r-s| * a = |(r*a-s*b) + s*(b-a)| := by
      rw [show (r*a-s*b) + s*(b-a) = (r-s)*a by ring, abs_mul, abs_of_pos ha]
    _ ≤ |r*a-s*b| + |s*(b-a)| := abs_add_le _ _
    _ ≤ w + (K*a)*|b-a| := by
      rw [abs_mul, abs_of_nonneg hs]
      exact add_le_add hshare (mul_le_mul_of_nonneg_right hcap (abs_nonneg _))
    _ = (K*|b-a| + w/a)*a := by field_simp; ring

/-- Tangent coefficients at the two collisions of the outside root distances.
Reflecting all three roots introduces the common quadratic twist by -1. -/
theorem joint_frey_collisions {R : Type*} [CommRing R] (x X H : R) :
    x * (x - 0) * (x - H) = x^2 * (x - H) ∧
    (x + H) * (x + H - H) * (x + H - H) = x^2 * (x + H) ∧
    (-x) * (-x + X) * (-x + H) = -(x * (x-X) * (x-H)) := by
  constructor
  · ring
  constructor <;> ring

/-- Over a finite field with an odd quadratic character, the character sum
for y² = x³ - x vanishes at the good prime of the opposite comparison. -/
theorem joint_frey_trace_zero {K : Type*} [Field K] [Fintype K]
    (χ : K → ℤ) (hχ : ∀ x, χ (-x) = -χ x) :
    ∑ x : K, χ (x^3 - x) = 0 := by
  have h := Equiv.sum_comp (Equiv.neg K) (fun x : K => χ (x^3 - x))
  change (∑ x : K, χ ((-x)^3 - -x)) = ∑ x : K, χ (x^3 - x) at h
  simp_rw [show ∀ x : K, (-x)^3 - -x = -(x^3 - x) by intro x; ring, hχ] at h
  rw [Finset.sum_neg_distrib] at h
  omega

/-- The four possible good or multiplicative traces at 5 stay distinct
in every residual characteristic p ≥ 7. -/
theorem joint_frey_five_injective {p : ℕ} [Fact p.Prime] (hp : 7 ≤ p)
    (i j : Fin 4)
    (h : (-6 : ZMod p) + 4*(i.val : ZMod p) = -6 + 4*(j.val : ZMod p)) :
    i = j := by
  have h4 : (4 : ZMod p) ≠ 0 := by
    intro he
    have hv := congrArg ZMod.val he
    change ((4 : ℕ) : ZMod p).val = (0 : ZMod p).val at hv
    rw [ZMod.val_natCast_of_lt (by omega), ZMod.val_zero] at hv
    contradiction
  have he : (i.val : ZMod p) = (j.val : ZMod p) :=
    (mul_left_cancel₀ h4) (add_left_cancel h)
  apply Fin.ext
  have hv := congrArg ZMod.val he
  simpa only [ZMod.val_natCast_of_lt (show i.val < p by omega),
    ZMod.val_natCast_of_lt (show j.val < p by omega)] using hv

/-- The two good traces at 5 occur on curves with a fixed unit root distance. -/
theorem joint_frey_five_fibres :
    (Finset.univ.filter (fun P : ZMod 5 × ZMod 5 =>
      P.2^2 = P.1*(P.1-1)*(P.1-2))).card = 7 ∧
    (Finset.univ.filter (fun P : ZMod 5 × ZMod 5 =>
      P.2^2 = P.1*(P.1-1)*(P.1-3))).card = 3 := by decide

/-- The Weil lower bound beats all three boundary fibres of a degree-D cover. -/
theorem joint_frey_boundary_bound {D t : ℝ} (hD : 0 ≤ D) (ht : D+6 < t) :
    3*D < t^2 + 1 - (D+2)*t := by
  nlinarith [mul_pos (show 0 < t by linarith) (show 0 < t-(D+6) by linarith)]

/-- Determinant pairs for the forbidden sign and trace combinations at the
31 and 127 levels of WholeFreySpaces.md. The zero denotes an unused test. -/
def freySpaceForbiddenDeterminants : List (ℕ × ℕ) :=
  [(55,4), (0,4), (0,2), (153,19), (153,109), (153,3), (217161,16),
   (0,1152), (0,384), (0,32)]

/-- None of the determinant pairs can vanish in one characteristic at least five. -/
theorem frey_space_forbidden_residue {p a b : ℕ} (hp : p.Prime) (h5 : 5 ≤ p)
    (hab : (a,b) ∈ freySpaceForbiddenDeterminants) (ha : p ∣ a) (hb : p ∣ b) :
    False := by
  have cert : freySpaceForbiddenDeterminants.all
      (fun row => decide (Nat.gcd row.1 row.2 ∣ 1152)) = true := by decide
  have hd : Nat.gcd a b ∣ 1152 := of_decide_eq_true (List.all_eq_true.mp cert _ hab)
  have hdiv := (Nat.dvd_gcd ha hb).trans hd
  rw [show 1152 = 2^7 * 3^2 by decide] at hdiv
  rcases hp.dvd_mul.mp hdiv with h | h
  · have := Nat.le_of_dvd (by decide : 0 < 2) (hp.dvd_of_dvd_pow h)
    omega
  · have := Nat.le_of_dvd (by decide : 0 < 3) (hp.dvd_of_dvd_pow h)
    omega

/-- Euler's criterion inputs for the two generators of a signed dyadic square class. -/
theorem frey_space_dyadic_symbols :
    (2 : ZMod 23)^11 = 1 ∧ (-1 : ZMod 23)^11 = -1 ∧
    (2 : ZMod 31)^15 = 1 ∧ (2 : ZMod 127)^63 = 1 ∧
    (-1 : ZMod 31)^15 = -1 ∧ (-1 : ZMod 127)^63 = -1 := by decide

/-- At 5 the differences from 4 and -1 for the four possible common
traces force equal residual primes, once both are at least five. -/
theorem frey_space_five_collision {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hp5 : 5 ≤ p) (hq5 : 5 ≤ q) (i : Fin 4)
    (ha : p ∣ (![10,6,2,2] : Fin 4 → ℕ) i)
    (hb : q ∣ (![5,1,3,7] : Fin 4 → ℕ) i) : p = q := by
  have bounds : ∀ j : Fin 4,
      0 < (![10,6,2,2] : Fin 4 → ℕ) j ∧ (![10,6,2,2] : Fin 4 → ℕ) j ≤ 10 ∧
      0 < (![5,1,3,7] : Fin 4 → ℕ) j ∧ (![5,1,3,7] : Fin 4 → ℕ) j ≤ 7 := by decide
  have pm := (Nat.le_of_dvd (bounds i).1 ha).trans (bounds i).2.1
  have qm := (Nat.le_of_dvd (bounds i).2.2.1 hb).trans (bounds i).2.2.2
  have hp' : p = 5 ∨ p = 7 := by interval_cases p <;> norm_num at hp <;> decide
  have hq' : q = 5 ∨ q = 7 := by interval_cases q <;> norm_num at hq <;> decide
  rcases hp' with rfl | rfl <;> rcases hq' with rfl | rfl <;> try rfl
  all_goals fin_cases i <;> norm_num at ha <;> norm_num at hb

/-- The local dimension factor at q ≥ 16, with z = q^(1/4). -/
theorem frey_space_prime_factor {z : ℝ} (hz : 2 ≤ z) :
    z*(z^2 + 2) ≤ z^4 - 1 := by
  have h2 : 4 ≤ z^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hz) (show 0 ≤ z+2 by linarith)]
  have h3 : 4*z ≤ z^3 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h2) (show 0 ≤ z by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hz) (show 0 ≤ z^3 by positivity)]

/-- Each row gives q, an upper bound for its fourth root, and a lower
bound for (q-1)/(q^(1/4)*(sqrt q+2)). -/
theorem frey_space_small_factors :
    ([(2,5/4,1/5), (3,4/3,3/8), (5,3/2,3/5), (7,5/3,3/4),
      (11,11/6,1), (13,2,1)] : List (ℚ × ℚ × ℚ)).all
      (fun (q,z,c) => decide (q ≤ z^4 ∧ c*z*(z^2+2) ≤ q-1)) = true ∧
    (1/32 : ℚ) ≤ 1/5 * (3/8) * (3/5) * (3/4) := by norm_num [List.all]

/-- The uniform weight-two dimension cutoff, in z = N^(1/4). -/
theorem frey_space_log_cutoff {z : ℝ} (hz : 65536 ≤ z) :
    2304*(1 + Real.log 2 + 2*Real.log z) < z := by
  have hz0 : 0 < z := by linarith
  have h := Real.log_le_sub_one_of_pos (div_pos hz0 (by norm_num : (0:ℝ) < 65536))
  have h16 : Real.log (65536:ℝ) = 16*Real.log 2 := by
    rw [show (65536:ℝ) = 2^16 by norm_num, Real.log_pow]
    norm_num
  rw [Real.log_div hz0.ne' (by norm_num), h16] at h
  linarith [Real.log_two_lt_d9]

/-- The cyclotomic cofactor reduces to the derivative when its two arguments coincide. -/
theorem single_prime_cofactor_residue {R : Type*} [CommSemiring R] (p : ℕ)
    {z b : R} (hb : b = z) :
    (∑ i ∈ Finset.range p, z^(p-1-i)*b^i) = (p:R)*z^(p-1) := by
  subst b
  calc
    _ = ∑ _i ∈ Finset.range p, z^(p-1) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [← pow_add]
      have := Finset.mem_range.mp hi
      rw [show p-1-i+i = p-1 by omega]
    _ = _ := by simp

/-- The single factor of p in the cyclotomic cofactor fixes the depth in the linear factor. -/
theorem single_prime_factor_depth {p q d v a r h : ℕ} (hpq : ¬p ∣ q)
    (hd : d ≠ 0) (hv : v ≠ 0) (ha : a ≠ 0) (hq : q ≠ 0)
    (he : d*v = q^h*a^(r*p)) (hone : v.factorization p = 1) :
    d.factorization p + 1 = r*p*a.factorization p := by
  have eq := congrArg (fun n : ℕ => n.factorization p) he
  simpa only [Nat.factorization_mul hd hv, Nat.factorization_mul (pow_ne_zero _ hq)
    (pow_ne_zero _ ha), Nat.factorization_pow, Finsupp.add_apply, Finsupp.smul_apply,
    smul_eq_mul, Nat.factorization_eq_zero_of_not_dvd hpq, hone, mul_zero, zero_add] using eq

/-- A list shorter than a finite field that contains zero omits a nonzero value. -/
theorem single_prime_missing_character {I K : Type*} [Fintype I] [Fintype K] [Zero K]
    (f : I → K) (hc : Fintype.card I < Fintype.card K) (hit : ∃ j, f j = 0) :
    ∃ b : K, b ≠ 0 ∧ ∀ j, f j ≠ b := by
  classical
  by_contra! h
  have hs : Function.Surjective f := by
    intro b
    by_cases hb : b = 0
    · simpa only [hb] using hit
    · exact h b hb
  exact (Nat.not_le_of_lt hc) (Fintype.card_le_of_surjective f hs)

/-- The conjugate estimate giving a strict norm bound for a putative real pth root. -/
theorem single_prime_real_unit_bound {x : ℝ} {p : ℕ} (hx : 0 < x)
    (hp : 3 ≤ p) (hpow : x^p ≤ 2) : |x^2-1| < 1 := by
  have hu : x^2 < 2 := by
    by_contra! h
    have h1 : 1 < x := by
      by_contra! h1
      nlinarith [mul_nonneg (sub_nonneg.mpr h1) hx.le]
    have h3 := pow_le_pow_right₀ h1.le hp
    nlinarith [mul_pos (sub_pos.mpr h1) (sq_pos_of_pos hx)]
  rw [abs_lt]
  constructor <;> linarith [sq_pos_of_pos hx]

/-- The two powers of 2 separated by 2 account for the exceptional odd square 9. -/
theorem single_prime_adjacent_twos {u v : ℕ} (hu : 0 < u)
    (he : 2^u + 2 = 2^v) : 2^u = 2 ∧ 2^v = 4 := by
  have huv : u ≤ v := by
    by_contra! h
    have := Nat.pow_le_pow_right (by decide : 0 < 2) h.le
    omega
  have hd : 2^u ∣ 2^u + 2 := he ▸ pow_dvd_pow 2 huv
  have ht : 2^u ∣ 2 := by
    simpa using Nat.dvd_sub hd (dvd_refl (2^u))
  have hle := Nat.le_of_dvd (by decide : 0 < 2) ht
  have hge := Nat.pow_le_pow_right (by decide : 0 < 2) hu
  simp only [pow_one] at hge
  omega

/-- Reciprocity rows annihilating the allocation vector cannot span a row
    which has a nonzero value on that vector. -/
theorem retained_prime_span_obstruction {K I J : Type*} [Field K] [Fintype I] [Fintype J]
    (y d : I → K) (rows : J → I → K) (c : J → K) (F g : K)
    (hrows : ∀ j, ∑ i, rows j i * y i = 0)
    (hspan : ∀ i, d i = ∑ j, c j * rows j i)
    (hdyadic : ∑ i, d i * y i = F * g) (hF : F ≠ 0) (hg : g ≠ 0) : False := by
  have hv : ∑ i, d i * y i = 0 := by
    calc
      _ = ∑ i, ∑ j, c j * (rows j i * y i) := by
        simp only [hspan, Finset.sum_mul, mul_assoc]
      _ = ∑ j, c j * ∑ i, rows j i * y i := by
        rw [Finset.sum_comm]
        simp only [Finset.mul_sum]
      _ = 0 := by simp [hrows]
  exact mul_ne_zero hF hg (hdyadic.symm.trans hv)

/-- With one cofactor prime, its actual root cancels between the dyadic
    and the linear-factor row, leaving the first digit of B/z. -/
theorem retained_prime_common_digit {K : Type*} [Field K] {w d e F f g x : K}
    (hd : w*d = F*g) (he : 2*(w*e) = (2*g-1)*f) (hx : g*(1-x) = 1) :
    2*F*e = (1+x)*f*d := by
  have hc : 2*(F*g)*e = (2*g-1)*f*d := by
    rw [← hd, ← he]
    ring
  calc
    _ = (2*(F*g)*e)*(1-x) := by linear_combination -(2*F*e)*hx
    _ = _ := by
      rw [hc]
      linear_combination (2*f*d)*hx

/-- Propagation around a single cycle forces every cofactor prime to occur
    together. Disjoint conditions on their common exponent rule out that case. -/
theorem retained_prime_cycle {I K : Type*} (s : I → I) (S : Set I) (H : I → Set K)
    (hcycle : ∀ i j, ∃ n : ℕ, s^[n] i = j)
    (hnext : ∀ i ∈ S, s i ∈ S)
    (hfull : (∀ i, i ∈ S) → ∃ k, ∀ i, k ∈ H i)
    (hdisjoint : ¬∃ k, ∀ i, k ∈ H i) : S = ∅ := by
  ext i
  constructor
  · intro hi
    exfalso
    apply hdisjoint
    apply hfull
    intro j
    obtain ⟨n, rfl⟩ := hcycle i j
    induction n with
    | zero => exact hi
    | succ n ih => simpa only [Function.iterate_succ_apply'] using hnext _ ih
  · simp

/-- Exact two-prime character certificate. The ranges of root differences
    give exponents {1,4} and {2,3} with respect to the two residues of 2. -/
theorem retained_prime_pair_certificate :
    let g := (2 : ZMod 601)^120
    let h := (2 : ZMod 3701)^740
    Nat.Prime 601 ∧ Nat.Prime 3701 ∧ g ≠ 1 ∧ h ≠ 1 ∧
    (5 : ZMod 601)^120 = 1 ∧ (5 : ZMod 3701)^740 = 1 ∧
    (3701 : ZMod 601)^120 = g^3 ∧ (601 : ZMod 3701)^740 = h^3 ∧
    (∀ j : Fin 4, (1-g^(j.val+1))^120 = g ∨ (1-g^(j.val+1))^120 = g^4) ∧
    (∀ j : Fin 4, (1-h^(j.val+1))^740 = h^2 ∨ (1-h^(j.val+1))^740 = h^3) := by
  dsimp only
  refine ⟨by norm_num, by norm_num, ?_⟩
  decide +kernel

/-- An odd power root of the square gives a root of the original element. -/
theorem shared_cofactor_odd_root {G : Type*} [CommGroup G] {x v : G}
    (j : ℕ) (h : x^2 = v^(2*j+1)) : (x/v^j)^(2*j+1) = x := by
  have he : (v^j)^(2*j+1) = (v^(2*j+1))^j := by
    rw [← pow_mul, ← pow_mul, Nat.mul_comm j (2*j+1)]
  rw [div_pow, he, ← h, ← pow_mul, pow_succ]
  simp

/-- If all residue orders die, the tame height inequality fails for z ≥ 3.
    Here H is the base-two logarithm of z, and N is the remaining root degree. -/
theorem shared_cofactor_tame_height {H N : ℝ} (hH : 3/2 ≤ H) (hN : 5 ≤ N) :
    N + H + 1 ≤ N*H := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hH) (sub_nonneg.mpr hN)]

/-- For N = n+5 the lower bound z ≥ tN at the wild place contradicts
    the product-formula upper bound, already at the least prime t = 5. -/
theorem shared_cofactor_wild_growth (n : ℕ) : 2^(n+6)*(n+5) ≤ 5^(n+4) := by
  induction n with
  | zero => decide
  | succ n ih =>
    calc
      2^(n+1+6)*(n+1+5) = 2^(n+6)*(2*(n+1+5)) := by
        rw [show n+1+6 = (n+6)+1 by omega, pow_succ]; ring
      _ ≤ 2^(n+6)*(5*(n+5)) := Nat.mul_le_mul_left _ (by omega)
      _ = (2^(n+6)*(n+5))*5 := by ring
      _ ≤ 5^(n+4)*5 := Nat.mul_le_mul_right _ ih
      _ = 5^(n+1+4) := (pow_succ 5 (n+4)).symm

/-- If the dyadic places cannot be distributed proportionally to the
    cyclotomic degrees, one factor gets a strictly larger share. -/
theorem shared_cofactor_order_excess {I : Type*} [Fintype I]
    (counts deg : I → ℕ) (i₀ : I) {L d : ℕ} (hC : ∑ i, counts i = d)
    (hD : ∑ i, deg i = L) (h₀ : deg i₀ = 1) (h : ¬ L ∣ d) :
    ∃ i, d * deg i < L * counts i := by
  by_contra! hall
  have hne : L * counts i₀ ≠ d * deg i₀ := by
    intro he
    exact h ⟨counts i₀, by simpa [h₀] using he.symm⟩
  have hs : (∑ i, L * counts i) < ∑ i, d * deg i :=
    Finset.sum_lt_sum (fun i _ => hall i)
      ⟨i₀, Finset.mem_univ _, lt_of_le_of_ne (hall i₀) hne⟩
  rw [← Finset.mul_sum, ← Finset.mul_sum, hC, hD, Nat.mul_comm] at hs
  exact (lt_irrefl _) hs

/-- At 2 the relative splitting implication fails even for two primes above
    three. The second pair records the orders used in the Wieferich test. -/
theorem shared_cofactor_order_certificate :
    (2 : ZMod 17)^8 = 1 ∧ (2 : ZMod 17)^4 = -1 ∧
    (2 : ZMod 5)^4 = 1 ∧ (2 : ZMod 5)^2 = -1 ∧
    (2 : ZMod (1093^2))^1092 = 1 ∧ (2 : ZMod 1093)^182 = -1 ∧
    (2 : ZMod 1093)^52 ≠ 1 ∧ (2 : ZMod 1093)^28 ≠ 1 ∧
    (2 : ZMod 7)^182+1 = 5 := by decide +kernel

/-- A power of two that is a fifth power modulo 25 has exponent divisible by 5. -/
theorem shifted_fifth_digit (n : ℕ) (x : ZMod 25) (h : (2 : ZMod 25)^n = x^5) :
    5 ∣ n := by
  have h20 : (2 : ZMod 25)^20 = 1 := by decide +kernel
  have he : (2 : ZMod 25)^n = 2^(n%20) := by
    calc
      (2 : ZMod 25)^n = (2 : ZMod 25)^(n%20+20*(n/20)) :=
        congrArg (fun a : ℕ => (2 : ZMod 25)^a) (Nat.mod_add_div n 20).symm
      _ = _ := by rw [pow_add, pow_mul, h20, one_pow, mul_one]
  have digits : ∀ i : Fin 20, ∀ a : ZMod 25, (2 : ZMod 25)^i.val = a^5 → 5 ∣ i.val :=
    by decide +kernel
  have hi := digits ⟨n%20, Nat.mod_lt _ (by decide)⟩ x (he.symm.trans h)
  rw [← Nat.mod_add_div n 20]
  exact dvd_add hi (dvd_mul_of_dvd_left (by decide : 5 ∣ 20) _)

/-- The smaller share in the middle third still requires a large coordinate
    quotient in any odd root of the quadratic generator. -/
theorem shifted_middle_share {S V c H E b : ℕ}
    (hS : S ≤ 4*c) (hV : V^2 ≤ b*E) (hbal : H ≤ 3*(S*V^2)) :
    H ≤ 12*c*b*E := by
  calc
    H ≤ 3*(S*V^2) := hbal
    _ ≤ 3*((4*c)*(b*E)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul hS hV)
    _ = _ := by ring

/-- The exponential in the order of an extracted root eventually exceeds
    the quartic uniform error arising from the two coordinates. -/
theorem shifted_order_growth (j : ℕ) : 36*(j+32)^4 < 2^(j+30) := by
  induction j with
  | zero => decide
  | succ j ih =>
    calc
      36*(j+1+32)^4 ≤ 2*(36*(j+32)^4) := by ring_nf; omega
      _ < 2*2^(j+30) := Nat.mul_lt_mul_of_pos_left ih (by decide)
      _ = 2^(j+1+30) := by rw [Nat.mul_comm]; exact (pow_succ 2 (j+30)).symm

/-- Absolute cutoff for a balanced coordinate whose exceptional prime powers
    account for at most half its logarithm. -/
theorem shifted_height_cutoff {c t : ℕ} (hc : 2 ≤ c) (ht : 5 ≤ t)
    (h : c^(t-2) ≤ 36*t^4) : 4*c^t < 2^46 := by
  have ht32 : t < 32 := by
    by_contra! h32
    have hg := shifted_order_growth (t-32)
    rw [show t-32+32=t by omega, show t-32+30=t-2 by omega] at hg
    exact (not_lt_of_ge (le_trans (Nat.pow_le_pow_left hc _) h)) hg
  have hsmall : c^(t-2) < 2^26 := by
    calc
      _ ≤ 36*t^4 := h
      _ ≤ 36*32^4 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ht32.le _)
      _ < _ := by decide
  have hcube : (c^t)^3 ≤ (c^(t-2))^5 := by
    rw [← pow_mul, ← pow_mul]
    exact Nat.pow_le_pow_right (by omega) (by omega)
  have hlt := lt_of_le_of_lt hcube (Nat.pow_lt_pow_left hsmall (by decide : 5 ≠ 0))
  by_contra! hlarge
  have hbase : 2^44 ≤ c^t := by omega
  have hbad := Nat.pow_le_pow_left hbase 3
  exact (not_lt_of_ge (le_trans (by decide : (2^26)^5 ≤ (2^44)^3) hbad)) hlt

/-- A known representation u+v is a rational norm giving an upper bound on
    the order of the dyadic class, independent of the candidate partition. -/
theorem shifted_seed_norm (u v : ℤ) :
    (u-v)^2 + 4*(u*v) = (u+v)^2 := by ring

/-- At a ramified seed prime the two coordinate recurrences specialize to
    the double root k = ±c, so the index itself is the surviving factor. -/
theorem shifted_coordinate_mod {R : Type*} [CommRing R] (k : R) (v : ℕ → R)
    (h0 : v 0 = 1) (h1 : v 1 = 3*k)
    (hs : ∀ i, v (i+2) = 2*k*v (i+1) - k^2*v i) (j : ℕ) :
    v j = (2*(j : R)+1)*k^j := by
  have pair (i : ℕ) :
      v i = (2*(i : R)+1)*k^i ∧
      v (i+1) = (2*((i : R)+1)+1)*k^(i+1) := by
    induction i with
    | zero =>
      constructor
      · simp [h0]
      · simp only [Nat.cast_zero, zero_add, pow_one, h1]
        ring
    | succ i ih =>
      constructor
      · simpa only [Nat.cast_succ] using ih.2
      · rw [show i.succ+1=i+2 by omega, hs, ih.2, ih.1]
        simp only [Nat.cast_succ, pow_succ]
        ring
  exact (pair j).1

/-- For a prime field and unit root, a zero coordinate forces that prime
    to divide the odd index. -/
theorem shifted_seed_prime_divides {q : ℕ} [Fact q.Prime] {k : ZMod q}
    (hk : k ≠ 0) (v : ℕ → ZMod q) (h0 : v 0 = 1) (h1 : v 1 = 3*k)
    (hs : ∀ i, v (i+2) = 2*k*v (i+1)-k^2*v i) {j : ℕ} (hz : v j = 0) :
    q ∣ 2*j+1 := by
  rw [shifted_coordinate_mod k v h0 h1 hs] at hz
  have hcast : ((2*j+1 : ℕ) : ZMod q) = 0 := by
    push_cast
    exact (mul_eq_zero.mp hz).resolve_right (pow_ne_zero j hk)
  exact (ZMod.natCast_eq_zero_iff _ _).mp hcast

/-- An odd root of a unit modulo a positive power of two is unique.
    This selects the Taylor branch of the extracted coordinate. -/
theorem coordinate_dyadic_root {q d : ℕ} (hq : Nat.Coprime 2 q)
    {x y : (ZMod (2^(d+1)))ˣ} (h : x^q = y^q) : x = y := by
  have card : Nat.card (ZMod (2^(d+1)))ˣ = 2^d := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow_succ Nat.prime_two]
    simp
  have hc : (Nat.card (ZMod (2^(d+1)))ˣ).Coprime q := by
    rw [card]
    exact hq.pow_left d
  exact (powCoprime hc).injective h

/-- A surviving unit coefficient modulo the outside prime prevents the
    cleared Taylor relation from vanishing and bounds its dyadic modulus. -/
theorem coordinate_truncation_bound {E : ℤ} {q c k M : ℕ}
    (hc : 0 < c) (hunit : (E : ZMod q) ≠ 0)
    (hdiv : c^(k+1) ∣ E.natAbs) (hsize : E.natAbs ≤ M*c^k) : c ≤ M := by
  have hn : E ≠ 0 := by
    intro hz
    exact hunit (by simp [hz])
  have he := (Nat.le_of_dvd (Int.natAbs_pos.mpr hn) hdiv).trans hsize
  rw [pow_succ, Nat.mul_comm M] at he
  exact Nat.le_of_mul_le_mul_left he (pow_pos hc _)

/-- If each prime divisor must exceed the cofactor of the shifted
    exponent, the index consists of a single prime. -/
theorem coordinate_single_prime {w d : ℕ} (hw : 1 < w) (hd : 0 < d)
    (h : ∀ t, t.Prime → t ∣ w → d*(w/t) < t) : w.Prime := by
  have ht := Nat.minFac_prime (by omega : w ≠ 1)
  have hdvd := Nat.minFac_dvd w
  have ha := h w.minFac ht hdvd
  have hquot : w/w.minFac < w.minFac := lt_of_le_of_lt
    (by simpa using Nat.mul_le_mul_right (w/w.minFac) hd) ha
  by_contra hn
  have hs := Nat.minFac_sq_le_self (by omega : 0 < w) hn
  have hprod := Nat.mul_lt_mul_of_pos_right hquot ht.pos
  rw [Nat.div_mul_cancel hdvd] at hprod
  simp [sq] at hs
  omega

/-- Finite remainder of the cubic-denominator estimate when k ≤ 4. -/
theorem coordinate_cubic_range : ∀ t : Fin 26, t.val.Prime → 5 ≤ t.val →
    (let k := (t.val/2+2)/3
     (k+2)*8^k*3^(k+k/3) < 2^t.val) ∨
    t.val = 5 ∨ t.val = 11 ∨ t.val = 17 := by decide +kernel

/-- Cleared coefficient bounds for the three short Taylor polynomials. -/
theorem coordinate_cubic_short :
    3*(4+4)+5 < 2^5 ∧
    9*(16+16)+33*4+11 < 2^11 ∧
    81*(64+64)+459*16+612*4+85 < 2^17 := by decide

/-- Reduction at the outside exponent sees exactly the terminal
    Taylor coefficient after its denominator is cleared. -/
theorem coordinate_terminal_unit {q k : ℕ} [Fact q.Prime]
    {D c W y : ZMod q} {a : ℕ → ZMod q}
    (hD : D = 0) (hc : c ≠ 0) (htop : a k ≠ 0)
    (hlower : ∀ j < k, a j = 0) :
    D*y - ∑ j ∈ Finset.range (k+1), a j*c^j*W^(k-j) ≠ 0 := by
  have hz : ∑ j ∈ Finset.range k, a j*c^j*W^(k-j) = 0 := by
    apply Finset.sum_eq_zero
    intro j hj
    simp [hlower j (Finset.mem_range.mp hj)]
  simp [hD, Finset.sum_range_succ, hz, htop, hc]

/-- The squared geometric bound in the cubic case, valid for every k ≥ 5. -/
theorem coordinate_cubic_growth (j : ℕ) :
    4*(j+7)^2*27^(j+5) < 3*64^(j+5) := by
  induction j with
  | zero => decide
  | succ j ih =>
    have hstep : 4*(j+1+7)^2*27 ≤ (4*(j+7)^2)*64 := by ring_nf; omega
    calc
      4*(j+1+7)^2*27^(j+1+5) = (4*(j+1+7)^2*27)*27^(j+5) := by
        rw [show j+1+5=j+5+1 by omega, pow_succ]
        ring
      _ ≤ ((4*(j+7)^2)*64)*27^(j+5) := Nat.mul_le_mul_right _ hstep
      _ = (4*(j+7)^2*27^(j+5))*64 := by ring
      _ < (3*64^(j+5))*64 := Nat.mul_lt_mul_of_pos_right ih (by decide)
      _ = 3*64^(j+1+5) := by
        rw [show j+1+5=j+5+1 by omega, pow_succ]
        ring

/-- The two real quadratic factors have a common square class after their
    product is multiplied by two in the compositum. -/
theorem real_trace_shared_square {K : Type*} [CommRing K] {T x y : K}
    (h : x^2 + y^2 = T^2) : 2*(T+x)*(T+y) = (T+x+y)^2 := by
  linear_combination -h

/-- Multiplication by W^h clears the ramified part of the norm for a
    right side W Z² and opposite exponent 2h+1. -/
theorem real_trace_norm {K : Type*} [CommRing K] {W Z x B : K} (h : ℕ)
    (hx : x^2 = W*(W*Z^2-B^(2*h+1))) :
    (W^h*(W*Z+x))*(W^h*(W*Z-x)) = (W*B)^(2*h+1) := by
  calc
    _ = W^(2*h)*((W*Z)^2-x^2) := by ring
    _ = _ := by rw [hx]; ring

/-- Ordered positive conjugates give a lower bound for the odd trace
    quotient using its norm. -/
theorem real_trace_norm_lower {a b : ℝ} (hb : 0 ≤ b) (hab : b ≤ a) (h : ℕ) :
    (a*b)^h*(a+b) ≤ a^(2*h+1)+b^(2*h+1) := by
  have hprod := mul_nonneg (sub_nonneg.mpr (pow_le_pow_left₀ hb hab h))
    (sub_nonneg.mpr (pow_le_pow_left₀ hb hab (h+1)))
  calc
    _ ≤ (a*b)^h*(a+b)+(a^h-b^h)*(a^(h+1)-b^(h+1)) := le_add_of_nonneg_right hprod
    _ = _ := by ring

/-- The two-point power mean bounds the same quotient by the full height. -/
theorem real_trace_power_mean {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (k : ℕ) :
    2*((a+b)/2)^k ≤ a^k+b^k := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    have hs : 0 ≤ (a-b)*(a^k-b^k) := by
      rcases le_total b a with h | h
      · exact mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (pow_le_pow_left₀ hb h k))
      · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h)
          (sub_nonpos.mpr (pow_le_pow_left₀ ha h k))
    have hstep := mul_le_mul_of_nonneg_right ih (by positivity : 0 ≤ (a+b)/2)
    simp only [pow_succ]
    nlinarith only [hs, hstep]

/-- Overlap of the two integer trace factors supported on the right base. -/
theorem real_trace_overlap {a b Z : ℕ} (hz : 0 < Z) (ha : a ∣ Z) (hb : b ∣ Z) :
    a*b ≤ Z*Nat.gcd a b := by
  have hl := Nat.le_of_dvd hz (Nat.lcm_dvd ha hb)
  calc
    _ = Nat.lcm a b * Nat.gcd a b := by rw [Nat.mul_comm (Nat.lcm a b), Nat.gcd_mul_lcm]
    _ ≤ _ := Nat.mul_le_mul_right _ hl

/-- A nontrivial divisor of a power of two is even. -/
theorem real_trace_dyadic_divisor {L k : ℕ} (hL : 1 < L) (h : L ∣ 2^k) : 2 ∣ L := by
  have hp := Nat.minFac_prime (by omega : L ≠ 1)
  have hd := hp.dvd_of_dvd_pow ((Nat.minFac_dvd L).trans h)
  have he := (Nat.dvd_prime Nat.prime_two).mp hd
  rcases he with he | he
  · exact (hp.ne_one he).elim
  · simpa [← he] using Nat.minFac_dvd L

/-- One split prime detects the unit direction in both real fields of
    the fifth square class, for opposite exponent seven. -/
theorem real_trace_split_witness : Nat.Prime 631 ∧
    (219 : ZMod 631)^2 = 5 ∧ (237 : ZMod 631)^2 = 10 ∧
    (2 : ZMod 631)^90 = 1 ∧ (110 : ZMod 631)^90 = 427 ∧
    (240 : ZMod 631)^90 = 21 := by
  constructor
  · norm_num
  · decide

/-- Switching the isolated positive terms rescales the first embedding
    of the normalized real factor by a power of the same exponent. -/
theorem least_height_reverse_factor {K : Type*} [Field K] {w : K} (hw : w ≠ 0)
    (v Z x : K) (p : ℕ) :
    (v/w)^p*(w^p*(w*Z+v*x)) = v^p*(v*x+w*Z) := by
  rw [div_pow]
  field_simp
  ring

/-- In the signed comparison all terms of the difference quotient are
    positive. Pairing them gives the factor 2h+1 in its lower bound. -/
theorem least_height_difference_lower {a b : ℝ} (hb : 0 ≤ b) (hab : b ≤ a) (h : ℕ) :
    ((2*(h : ℝ)+1)*(a*b)^h)*(a-b) ≤ a^(2*h+1)-b^(2*h+1) := by
  induction h with
  | zero => simp
  | succ h ih =>
    have ha := hb.trans hab
    have hp := mul_le_mul_of_nonneg_left ih (mul_nonneg ha hb)
    have hs := mul_nonneg (sub_nonneg.mpr hab) (sq_nonneg (a^(h+1)-b^(h+1)))
    push_cast
    calc
      _ ≤ (a*b)*(a^(2*h+1)-b^(2*h+1))+
          (a-b)*(a^(2*(h+1))+b^(2*(h+1))) := by
        ring_nf at hp hs ⊢
        linarith only [hp, hs]
      _ = _ := by ring

/-- The two smaller squares differ by the omitted base. -/
theorem least_height_root_difference (a b : ℝ) :
    ((a-b)/2)^2+a*b = ((a+b)/2)^2 := by ring

/-- The unweighted smaller equality contradicts least height exactly
    when the third term has an admissible power representation as well. -/
theorem least_height_root_descent {H D a b c V k r u : ℕ}
    (hc : 0 < c) (hV : 1 < V) (hheight : H = D*V^2)
    (hD : D = c^u) (heq : a^r+b^k = D) :
    a^r+b^k = c^u ∧ c^u < H := by
  subst D
  have hp := pow_pos hc u
  have hv : 1 < V^2 := one_lt_pow₀ hV (by decide)
  exact ⟨heq, by simpa [hheight] using Nat.mul_lt_mul_of_pos_left hv hp⟩

/-- Three trace ratios on the same conic, before adjoining the roots
    of all three coordinates. The identities are cleared of denominators. -/
theorem least_height_conic_ratios {K : Type*} [CommRing K] (v t i : K) (hi : i^2 = -1) :
    let x := v*(t^2-1)
    let y := 2*v*t
    let z := v*(t^2+1)
    x^2+y^2=z^2 ∧ z+x=t*y ∧ (t-1)*(z+y)=(t+1)*x ∧
      (t-i)*(x+i*y)=(t+i)*z := by
  dsimp
  refine ⟨by ring, by ring, by ring, ?_⟩
  linear_combination (-2*v*t)*hi

/-- The six divisor rows on the generic conic, with coefficients in any
    residue ring. The two possible defects are killed by 2. -/
theorem least_height_divisor_relations {R : Type*} [CommRing R] {x y z a b c : R}
    (hv : x+y+z=0) (ht : y=b) (h1 : x= -a) (hm1 : x=a)
    (hi : z= -c) (hmi : z=c) : 2*a=0 ∧ 2*c=0 ∧ a+b+c=0 := by
  refine ⟨?_, ?_, ?_⟩
  · linear_combination h1-hm1
  · linear_combination hi-hmi
  · linear_combination hv-hm1-ht-hmi

/-- At least three source marks must absorb a total deficit of two when
    each exceptional preimage contributes strictly less than one. -/
theorem least_height_three_marks {ι : Type*} (E : Finset ι) (mass : ι → ℚ)
    (hpos : ∀ i ∈ E, 0 < mass i) (hd : 2 ≤ ∑ i ∈ E, (1-mass i)) : 3 ≤ E.card := by
  by_cases hE : E.Nonempty
  · have hs := Finset.sum_pos hpos hE
    rw [Finset.sum_sub_distrib] at hd
    simp only [Finset.sum_const, nsmul_eq_mul, mul_one] at hd
    have hh : (2 : ℚ) < E.card := by linarith
    exact_mod_cast hh
  · norm_num [Finset.not_nonempty_iff_eq_empty.mp hE] at hd

/-- Once two distinct reciprocal orders match, any remaining source
    order matches one of the three target slots. Riemann--Hurwitz
    then forces degree one after ruling out degree two. -/
theorem least_height_mixed_degree {x y z v : ℚ} {d : ℕ} (hd : 0 < d) (h2 : d ≠ 2)
    (hx : x ≤ 1/3) (hy : y ≤ 1/3) (hv : v ≤ 1/3)
    (hpos : 0 < 1-x-y-v) (hm : z=v ∨ z=x ∨ z=y)
    (hbound : d*(1-x-y-v) ≤ 1-x-y-z) : d=1 := by
  by_contra hn
  have hd' : (2 : ℚ) < d := by exact_mod_cast (by omega : 2 < d)
  have ht := (mul_lt_mul_of_pos_right hd' hpos).trans_le hbound
  rcases hm with h | h | h <;> rw [h] at ht <;> linarith

/-- The primitive triangle height of a parameter is invariant under the
    two generators of its six marked permutations. -/
theorem least_height_permutations (a b : ℤ) :
    max |b| (max |a| |b-a|) = max |a| (max |b| |a-b|) ∧
    max |b-a| (max |b| |(b-a)-b|) = max |a| (max |b| |a-b|) := by
  rw [abs_sub_comm b a, show (b-a)-b = -a by ring, abs_neg]
  constructor <;> simp only [max_comm, max_left_comm]

/-- Two assigned eigenvalue traces determine the diagonal entries of
    the second determinant-one matrix in the triangle cover. -/
theorem lifted_triangle_traces {F : Type*} [Field F] (a b S T : F) (hab : a ≠ b) :
    let x := (T-b*S)/(a-b)
    let y := S-x
    x*y-(x*y-1)=1 ∧ x+y=S ∧ a*x+b*y=T := by
  dsimp
  refine ⟨by ring, by ring, ?_⟩
  field_simp [sub_ne_zero.mpr hab]
  ring

/-- Change of lattice in a trace pairing contributes the square of the index. -/
theorem lifted_trace_determinant {F ι : Type*} [CommRing F] [Fintype ι] [DecidableEq ι]
    (basis gram : Matrix ι ι F) :
    (basis.transpose * gram * basis).det = basis.det^2 * gram.det := by
  simp only [Matrix.det_mul, Matrix.det_transpose]
  ring

/-- Doubling the length of the tame contact lattice with basis
    1, π^k y, ..., π^((n-1)k) y^(n-1) gives k n (n-1). -/
theorem lifted_tame_index (k n : ℕ) :
    2 * (∑ j ∈ Finset.range n, k*j) = k*n*(n-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih, Nat.succ_sub_one]
    cases n with
    | zero => simp
    | succ n =>
      rw [Nat.succ_sub_one]
      ring

/-- The divisor of the pulled back pluricanonical differential at infinity. -/
theorem lifted_infinity_order (a b m : ℚ) {u : ℚ} (hu : u ≠ 0) :
    -2*m*u + m*(u-1) + m*u*(1-a) + m*u*(1-b)
      = m*u*(1-a-b-1/u) := by
  field_simp
  ring

/-- The three weighted finite contacts carry at least four thirds
    of the logarithmic height, up to an absolute additive constant. -/
theorem lifted_index_height {X Y a b c : ℝ} (hx : 1 ≤ X) (hy : 1 ≤ Y)
    (ha : 2/3 ≤ a) (hb : 2/3 ≤ b) (hc : 2/3 ≤ c) :
    4/3 * Real.log (X+Y) - 2/3 * Real.log 2 ≤
    a*Real.log X + b*Real.log Y + c*Real.log (X+Y) := by
  have Xpos : 0 < X := by linarith
  have Ypos : 0 < Y := by linarith
  have XYpos : 0 < X*Y := mul_pos Xpos Ypos
  have Hpos : 0 < X+Y := by linarith
  have hprod : X+Y ≤ 2*(X*Y) := by
    nlinarith [mul_nonneg Xpos.le (sub_nonneg.mpr hy),
      mul_nonneg Ypos.le (sub_nonneg.mpr hx)]
  have hlog := Real.log_le_log Hpos hprod
  rw [Real.log_mul (by norm_num) XYpos.ne',
    Real.log_mul Xpos.ne' Ypos.ne'] at hlog
  have hX := mul_le_mul_of_nonneg_right ha (Real.log_nonneg hx)
  have hY := mul_le_mul_of_nonneg_right hb (Real.log_nonneg hy)
  have hH := mul_le_mul_of_nonneg_right hc
    (Real.log_nonneg (show 1 ≤ X+Y by linarith))
  linarith

/-- Absorb an independent upper bound on the order index using the
    radical slope of a Beal counterexample. -/
theorem lifted_index_cutoff {h R J E K b : ℝ} (hb : 0 ≤ b) (hslope : b < 140/71)
    (hr : R ≤ 71/105*h) (hindex : 4/3*h ≤ J+E) (hbound : J ≤ b*R+K) :
    h ≤ (K+E)/(4/3-71/105*b) := by
  have hpos : 0 < 4/3-71/105*b := by linarith
  apply (le_div_iff₀ hpos).mpr
  nlinarith only [mul_le_mul_of_nonneg_left hr hb, hindex, hbound]

/-- A generator's pole strata, all of equal degree, leave degree d for a
    base-point-free Riemann–Roch space for any selected set of labels. -/
theorem deck_orbit_bundle_degree (u b n s f d : ℤ) (hd : u*b*f = d) :
    (u*b*n)*(s*f) - (n*s-1)*d = d := by
  rw [← hd]
  ring

/-- Reduction of the thickened-fibre idempotents singles out one pole label. -/
theorem deck_orbit_unique_label {ι F : Type*} [Fintype ι] [Field F] (a : ι → F)
    (hid : ∀ i, a i * a i = a i) (hpair : ∀ i j, i ≠ j → a i * a j = 0)
    (hsum : ∑ i, a i = 1) : ∃! i, a i = 1 := by
  classical
  have hsome : ∃ i, a i ≠ 0 := by
    by_contra! h
    simp [h] at hsum
  obtain ⟨i, hi⟩ := hsome
  have hprod : a i * (a i - 1) = 0 := by rw [mul_sub, hid, mul_one, sub_self]
  have hi1 := sub_eq_zero.mp ((mul_eq_zero.mp hprod).resolve_left hi)
  refine ⟨i, hi1, ?_⟩
  intro j hj
  by_contra hji
  simpa [hi1, hj] using hpair j i hji

/-- Product-formula bounds for a set of poles and its complement control
    the deviation of their weighted local contributions from their degrees. -/
theorem deck_orbit_product_bounds {b n s h w E : ℝ}
    (hsel : (n*s-1)*h ≤ b*n*w+E)
    (hrest : (n*(b-s)-1)*h ≤ b*n*(h-w)+E) :
    |b*n*w-n*s*h| ≤ h+E := by
  rw [abs_le]
  constructor <;> nlinarith only [hsel, hrest]

/-- If the denominator is a prime power, all the local weights have common
    denominator k. At n = 2k, exceeding the metric error forces exact equality. -/
theorem deck_orbit_prime_power {b k m s : ℤ} (hk : 0 < k) {h E : ℝ}
    (hh : 0 ≤ h) (hE : E < h)
    (hbound : |(b:ℝ)*(2*k)*((m:ℝ)/k*h) - (2*(k:ℝ))*s*h| ≤ h+E) :
    b*m = k*s := by
  have hk' : (k:ℝ) ≠ 0 := by exact_mod_cast ne_of_gt hk
  have hid : (b:ℝ)*(2*k)*((m:ℝ)/k*h) - (2*(k:ℝ))*s*h =
      ((b*m-k*s:ℤ):ℝ)*(2*h) := by
    push_cast
    field_simp [hk']
  rw [hid, abs_mul, abs_of_nonneg (show 0 ≤ 2*h by positivity)] at hbound
  by_contra hne
  have hgap : (1:ℤ) ≤ |b*m-k*s| := by
    rcases le_total (k*s) (b*m) with h | h
    · rw [abs_of_nonneg (sub_nonneg.mpr h)]
      omega
    · rw [abs_of_nonpos (sub_nonpos.mpr h)]
      omega
  have hgap' : (1:ℝ) ≤ |((b*m-k*s:ℤ):ℝ)| := by exact_mod_cast hgap
  nlinarith only [hbound, hE, mul_nonneg (sub_nonneg.mpr hgap') hh]

/-- A split determinant-one trace recovers its eigenvalue up to inversion. -/
theorem common_frob_trace {F : Type*} [Field F] {x y : F} (hx : x ≠ 0) (hy : y ≠ 0) :
    x+x⁻¹ = y+y⁻¹ ↔ x = y ∨ x = y⁻¹ := by
  constructor
  · intro he
    have hprod : (x-y)*(x*y-1) = 0 := by
      field_simp [hx, hy] at he
      linear_combination he
    rcases mul_eq_zero.mp hprod with heq | hi
    · exact Or.inl (sub_eq_zero.mp heq)
    · right
      calc
        x = (x*y)*y⁻¹ := by simp [hy]
        _ = y⁻¹ := by rw [sub_eq_zero.mp hi, one_mul]
  · rintro (rfl | rfl) <;> simp [add_comm]

/-- With trivial centre, two actions having the same outer action give a cocycle. -/
theorem common_frob_cocycle {Γ G : Type*} [Group Γ] [Group G]
    (hinj : Function.Injective (MulAut.conj : G →* MulAut G))
    (a b : Γ →* MulAut G) (c : Γ → G)
    (h : ∀ x, b x = MulAut.conj (c x) * a x) (x y : Γ) :
    c (x*y) = c x * (a x) (c y) := by
  have htransport (e : MulAut G) (v : G) :
      MulAut.conj (e v) = e * MulAut.conj v * e⁻¹ := by
    ext t
    simp [MulAut.mul_apply, MulAut.conj_apply]
  apply hinj
  calc
    MulAut.conj (c (x*y)) = b (x*y) * (a (x*y))⁻¹ := by rw [h]; simp [mul_assoc]
    _ = MulAut.conj (c x * (a x) (c y)) := by
      rw [b.map_mul, a.map_mul, h x, h y, MulAut.conj.map_mul, htransport]
      simp [mul_assoc]

/-- Full image over the marked field fills the fibre product of the two
    actions over their prescribed common outer quotient. -/
theorem common_frob_pair_image {Γ D Q : Type*} [Group Γ] [Group D] [Group Q]
    (a b : Γ →* D) (π : D →* Q) (houter : ∀ x, π (b x) = π (a x))
    (hfull : ∀ d, π d = 1 → ∃ x, a x = 1 ∧ b x = d)
    {d e : D} (he : e ∈ a.range) :
    (∃ x, b x = d ∧ a x = e) ↔ π d = π e := by
  constructor
  · rintro ⟨x, rfl, rfl⟩
    exact houter x
  · intro hd
    obtain ⟨y, hy⟩ := he
    have hker : π (d*(b y)⁻¹) = 1 := by
      rw [map_mul, map_inv, houter, hy, hd, mul_inv_cancel]
    obtain ⟨x, hax, hbx⟩ := hfull _ hker
    exact ⟨x*y, by rw [map_mul, hbx]; simp [mul_assoc], by rw [map_mul, hax, one_mul, hy]⟩

/-- A residue-degree cycle reads the ordered product of transported Frobenius entries. -/
theorem common_frob_cycle {Γ G : Type*} [Group Γ] [Group G]
    (act : Γ →* MulAut G) (c : Γ → G) (hc1 : c 1 = 1)
    (hc : ∀ x y, c (x*y) = c x * (act x) (c y)) (x : Γ) (n : ℕ) :
    c (x^n) = ((List.range n).map (fun j => (act (x^j)) (c x))).prod := by
  induction n with
  | zero => simp [hc1]
  | succ n ih =>
    rw [pow_succ, hc, ih, List.range_succ]
    simp

/-- An explicit Hasse–Weil threshold leaves a point off all three marked fibres. -/
theorem common_frob_off_branch {p g B N : ℝ} (hp : 0 ≤ p) (hB : 0 ≤ B)
    (hg : 0 ≤ g) (hsize : 2*g+B+1 ≤ Real.sqrt p)
    (hweil : p+1-2*g*Real.sqrt p ≤ N) : B < N := by
  have hr : 1 ≤ Real.sqrt p := by linarith
  nlinarith only [Real.sq_sqrt hp, hweil,
    mul_nonneg (sub_nonneg.mpr hsize) (Real.sqrt_nonneg p),
    mul_nonneg (sub_nonneg.mpr hr) hB, hr]

/-- Powering a primitive eighth root by three reverses its trace sign. -/
theorem common_frob_eighth_trace {F : Type*} [Field F] {x : F} (hx : x ≠ 0)
    (h4 : x^4 = -1) : x^3+(x^3)⁻¹ = -(x+x⁻¹) := by
  have he : x^3 = -x⁻¹ := by
    apply mul_right_cancel₀ hx
    rw [← pow_succ, neg_mul, inv_mul_cancel₀ hx, h4]
  rw [he]
  simp [add_comm]

/-- For a determinant-one matrix intertwining U(1) and U(v), its upper-right
    and lower-right equations force v to be the square of its first entry. -/
theorem common_frob_unipotent {F : Type*} [Field F] {a b c d v : F}
    (hdet : a*d-b*c = 1) (htop : a+b = b+v*d) (hbot : c+d = d) : v = a^2 := by
  have hc : c = 0 := by linear_combination hbot
  rw [hc, mul_zero, sub_zero] at hdet
  have ha : a = v*d := by linear_combination htop
  calc
    v = v*(a*d) := by rw [hdet, mul_one]
    _ = a*(v*d) := by ring
    _ = a^2 := by rw [← ha, pow_two]

/-- The cyclic norm differs from the group order by a multiple of 1 - t. -/
theorem picard_cyclic_norm {R : Type*} [CommRing R] (t : R) (n : ℕ) :
    (1-t) * (∑ i ∈ Finset.range n, ∑ j ∈ Finset.range i, t^j) =
      (n:R) - ∑ i ∈ Finset.range n, t^i := by
  have hgeom (i : ℕ) : (1-t) * (∑ j ∈ Finset.range i, t^j) = 1-t^i := by
    induction i with
    | zero => simp
    | succ i ih => rw [Finset.sum_range_succ, mul_add, ih, pow_succ]; ring
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih, hgeom, Finset.sum_range_succ, Nat.cast_succ]
    ring

/-- Reduction modulo q times a torsion bound detects norm-zero coboundaries. -/
theorem picard_period_reduction {M : Type*} [AddCommGroup M] (D N : M →+ M) (q t : ℕ)
    (hND : ∀ x, N (D x) = 0) (hker : ∀ y, N y = 0 → q • y ∈ D.range)
    (htors : ∀ v : M, (q*t) • v = 0 → t • v = 0)
    {a x y : M} (ha : N a = 0) (he : a = D x + (q*t) • y) : a ∈ D.range := by
  have hn : (q*t) • N y = 0 := by simpa [he, hND] using ha
  have hnt : N (t • y) = 0 := by simpa using htors _ hn
  rw [he, Nat.mul_comm q t, mul_nsmul]
  exact D.range.add_mem ⟨x, rfl⟩ (hker _ hnt)

/-- Fixed q-torsion makes the arithmetic displacement of a q-division point additive. -/
theorem picard_arithmetic_increment {G M : Type*} [Group G] [AddCommGroup M]
    (act : G → M →+ M) (hact : ∀ b c y, act (b*c) y = act b (act c y))
    (q : ℕ) (x : M) (hqx : ∀ b, (act b) (q • x) = q • x)
    (hfix : ∀ b y, q • y = 0 → (act b) y = y) (b c : G) :
    (act (b*c)) x - x = ((act b) x - x) + ((act c) x - x) := by
  have hy : q • ((act c) x - x) = 0 := by rw [nsmul_sub, ← map_nsmul, hqx, sub_self]
  have hz := hfix b _ hy
  rw [map_sub] at hz
  rw [hact, add_comm]
  rw [← hz, sub_add_sub_cancel]

/-- In a quotient with trivial deck action, the projected difference of marks is additive. -/
theorem picard_deck_projection {G M V : Type*} [Group G] [AddCommGroup M] [AddCommGroup V]
    (act : G → M →+ M) (b : G → M)
    (hc : ∀ g h, b (g*h) = b g + (act g) (b h))
    (f : M →+ V) (htriv : ∀ g y, f ((act g) y) = f y) (g h : G) :
    f (b (g*h)) = f (b g) + f (b h) := by rw [hc, map_add, htriv]

/-- Two disjoint rectangles of simultaneous cyclic characters contribute their full sizes. -/
theorem picard_character_pairs {α β : Type*} [DecidableEq α] [DecidableEq β]
    (u v : Finset α) (w z : Finset β) (pairs : Finset (α × β))
    (hd : Disjoint u v) (hfirst : u ×ˢ w ⊆ pairs) (hsecond : v ×ˢ z ⊆ pairs) :
    u.card*w.card + v.card*z.card ≤ pairs.card := by
  have hp : Disjoint (u ×ˢ w) (v ×ˢ z) := by
    apply Finset.disjoint_left.mpr
    intro a ha hb
    exact Finset.disjoint_left.mp hd (Finset.mem_product.mp ha).1 (Finset.mem_product.mp hb).1
  simpa [Finset.card_union_of_disjoint hp] using
    Finset.card_le_card (Finset.union_subset hfirst hsecond)

/-- Every split character block has positive multiplicity in the mixed signature range. -/
theorem picard_character_margin {q σ : ℝ} (hq : 43 ≤ q) (hs : σ ≤ 17/21) :
    0 < (1-σ)*(q-1) - 2*(3-σ) := by
  have h : 0 ≤ 1-σ := by linarith
  nlinarith only [mul_nonneg h (sub_nonneg.mpr hq), hs]

/-- A projective relabelling fixing the chosen line preserves its stabilizer. -/
theorem line_stabilizer_relabelling {G Ω : Type*} [Group G] [MulAction G Ω]
    (a h : G) (x : Ω) (hfix : a • x = x) :
    (a*h*a⁻¹) • x = x ↔ h • x = x := by
  have hfix' : a⁻¹ • x = x := by
    calc
      a⁻¹ • x = a⁻¹ • (a • x) := by rw [hfix]
      _ = x := inv_smul_smul _ _
  rw [mul_smul, hfix', mul_smul]
  constructor
  · intro he
    simpa [hfix'] using congrArg (fun y : Ω => a⁻¹ • y) he
  · intro he
    rw [he, hfix]

/-- The split inertia cycle counts give positive genus on the projective-line quotient. -/
theorem line_quotient_genus {q η g : ℚ} (hq : 43 ≤ q) (hη : η ≤ 17/21)
    (hrh : 2*g-2 = -2*(q+1)+(q-1)*(3-η)) :
    2*(g+1) = (q-1)*(1-η) ∧ 3 ≤ g := by
  constructor
  · linear_combination hrh
  · have h : 0 ≤ 1-η := by linarith
    nlinarith only [mul_nonneg (sub_nonneg.mpr hq) h, hrh, hη]

/-- Subtracting the inherited trace from a degree times the point gives trace zero. -/
theorem line_trace_difference {M N : Type*} [AddCommGroup M] [AddCommGroup N]
    (tr : M →+ N) (res : N →+ M) (n : ℕ) (h : ∀ y, tr (res y) = n • y) (x : M) :
    tr (n • x - res (tr x)) = 0 := by simp [h]

/-- The full local condition adds precisely the intersection to the strict kernel. -/
theorem line_localization_dimension {k R V : Type*} [Field k]
    [AddCommGroup R] [Module k R] [FiniteDimensional k R]
    [AddCommGroup V] [Module k V] (loc : R →ₗ[k] V) (W : Submodule k V) :
    Module.finrank k (W.comap loc) =
      Module.finrank k loc.ker + Module.finrank k (loc.range ⊓ W : Submodule k V) := by
  have hk : loc.ker ≤ W.comap loc := by
    intro x hx
    change loc x ∈ W
    rw [LinearMap.mem_ker.mp hx]
    exact W.zero_mem
  have hr : (loc.domRestrict (W.comap loc)).range = loc.range ⊓ W := by
    ext y
    constructor
    · rintro ⟨x, rfl⟩
      exact ⟨⟨x.val, rfl⟩, x.property⟩
    · rintro ⟨⟨x, rfl⟩, hx⟩
      exact ⟨⟨x, hx⟩, rfl⟩
  have h := (loc.domRestrict (W.comap loc)).finrank_range_add_finrank_ker
  rw [hr, LinearMap.ker_domRestrict, (Submodule.comapSubtypeEquivOfLe hk).finrank_eq] at h
  simpa [add_comm] using h.symm

/-- The two coordinate halves are disjoint, while a repeated half survives in full. -/
theorem line_hyperbolic_controls {k V : Type*} [Field k] [AddCommGroup V] [Module k V] :
    Disjoint ((⊤ : Submodule k V).prod (⊥ : Submodule k V))
      ((⊥ : Submodule k V).prod (⊤ : Submodule k V)) ∧
    ((⊤ : Submodule k V).prod (⊥ : Submodule k V) ⊓
      (⊤ : Submodule k V).prod (⊥ : Submodule k V)) =
      (⊤ : Submodule k V).prod (⊥ : Submodule k V) := by
  refine ⟨?_, inf_idem _⟩
  rw [disjoint_iff]
  apply le_antisymm _ bot_le
  rintro ⟨x, y⟩ ⟨hxy, hyx⟩
  have hx : x = 0 := hyx.1
  have hy : y = 0 := hxy.2
  simp [hx, hy]

/-- A scalar action on all differences of point masses fixes each projective line. -/
theorem line_scalar_permutation {Ω k : Type*} [DecidableEq Ω] [Field k]
    (p : Equiv.Perm Ω) (c : k) (hthird : ∀ i j : Ω, ∃ a, a ≠ i ∧ a ≠ j)
    (he : ∀ i j t : Ω,
      (if t = p i then (1:k) else 0) - (if t = p j then 1 else 0) =
        c * ((if t = i then 1 else 0) - (if t = j then 1 else 0))) (i : Ω) :
    p i = i := by
  by_contra h
  obtain ⟨j, hji, hjp⟩ := hthird i (p i)
  have hp : p i ≠ p j := fun e => hji (p.injective e).symm
  simpa [h, hp, Ne.symm hjp] using he i j (p i)

/-- A nonidentity central scalar turns every degree-one cocycle into a coboundary. -/
theorem line_central_cocycle {G k M : Type*} [Group G] [Field k] [AddCommGroup M]
    [Module k M] (act : G → M →ₗ[k] M) (f : G → M)
    (hf : ∀ a b, f (a*b) = f a + act a (f b)) (z : G) (c : k)
    (hz : ∀ g, z*g = g*z) (hc : ∀ x, act z x = c • x) (g : G) :
    (c-1) • f g = act g (f z) - f z := by
  have he : f z + c • f g = f g + act g (f z) := by
    calc
      f z + c • f g = f (z*g) := by rw [hf, hc]
      _ = f (g*z) := by rw [hz]
      _ = f g + act g (f z) := hf _ _
  rw [sub_smul, one_smul, sub_eq_sub_iff_add_eq_add]
  simpa [add_comm] using he

/-- The two rational functions whose q-th and r-th powers multiply to the plus Euler radicand. -/
def plusEulerFactors {k : Type*} [Field k] (t x : k) : k × k :=
  (x * (1 - t*x) / (1-x), (1 - t*x) / (t*x*(1-x)))

/-- The chart X = t*x at the zero cusp, keeping both scalar factors. -/
theorem plus_euler_scaled_chart {k : Type*} [Field k] {t x : k}
    (ht : t ≠ 0) (hx : x ≠ 0) (htx : t-x ≠ 0) :
    plusEulerFactors t (x/t) = (x*(1-x)/(t-x), t*(1-x)/(x*(t-x))) := by
  have hu : 1-x/t ≠ 0 := by simpa [sub_div, ht] using div_ne_zero htx ht
  apply Prod.ext <;> dsimp [plusEulerFactors] <;> field_simp [ht, hx, htx, hu]

/-- Parameter inversion at infinity, before taking the boundary fibre. -/
theorem plus_euler_infinity_chart {k : Type*} [Field k] {u x : k}
    (hu : u ≠ 0) (hx : x ≠ 0) (hux : 1-u*x ≠ 0) :
    plusEulerFactors u⁻¹ (u*x) = (u*x*(1-x)/(1-u*x), (1-x)/(x*(1-u*x))) := by
  apply Prod.ext <;> dsimp [plusEulerFactors] <;> field_simp [hu, hx, hux]

/-- Both factors on the annulus joining the two components at t = 1. -/
theorem plus_euler_toric_chart {k : Type*} [Field k] {h s : k}
    (ht : 1+h ≠ 0) (hs : s ≠ 0) (hx : 1+s ≠ 0) :
    plusEulerFactors (1+h)⁻¹ (1+s) = ((1+s)*(1-h/s)/(1+h), (1-h/s)/(1+s)) := by
  have hden : 1-(1+s) ≠ 0 := by simpa using hs
  apply Prod.ext <;> dsimp [plusEulerFactors] <;> field_simp [ht, hs, hx, hden] <;> ring

/-- A unit whose n-th power is an s-th power modulo s² has trivial
Fermat quotient when n is prime to s. -/
theorem unit_power_mod_prime_square {s n : ℕ} (hs : s.Prime) (hc : s.Coprime n)
    (x y : (ZMod (s^2))ˣ) (he : y^n = x^s) : y^(s-1) = 1 := by
  let : NeZero s := ⟨hs.ne_zero⟩
  have hcard : Nat.card (ZMod (s^2))ˣ = s * (s-1) := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow_succ hs 1, pow_one]
  have hpow (z : (ZMod (s^2))ˣ) : z ^ (s * (s-1)) = 1 := by
    rw [← hcard]
    exact pow_card_eq_one'
  have hs' : (y^(s-1))^s = 1 := by rw [← pow_mul, Nat.mul_comm, hpow]
  have hn' : (y^(s-1))^n = 1 := by
    rw [← pow_mul, Nat.mul_comm (s-1) n, pow_mul, he, ← pow_mul, hpow]
  have h := Nat.dvd_gcd (orderOf_dvd_of_pow_eq_one hs') (orderOf_dvd_of_pow_eq_one hn')
  rw [hc.gcd_eq_one] at h
  exact orderOf_eq_one_iff.mp (Nat.dvd_one.mp h)

/-- A multiplier permuting the residues from 1 to g in characteristic 2g+1 is 1. -/
theorem half_residue_multiplier {F : Type*} [Field F] (g : ℕ)
    (hchar : 2 * (g : F) + 1 = 0) (u : F) (π : Equiv.Perm (Fin g))
    (hperm : ∀ i : Fin g, u * ((i.val : F) + 1) = ((π i).val : F) + 1) :
    u = 1 := by
  let S : F := ∑ i : Fin g, ((i.val : F) + 1)
  have hfix : u * S = S := by
    dsimp [S]
    rw [Finset.mul_sum]
    exact (Finset.sum_congr rfl (fun i _ => hperm i)).trans
      (Equiv.sum_comp π (fun i : Fin g => (i.val : F) + 1))
  have tri (n : ℕ) : 2 * (∑ i : Fin n, ((i.val : F) + 1)) = (n : F) * ((n : F) + 1) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.val_castSucc, Fin.val_last, Nat.cast_succ]
      linear_combination ih
  have hsum : 8 * S = -1 := by
    dsimp [S]
    linear_combination 4 * tri g + (2 * (g : F) + 1) * hchar
  linear_combination -8 * hfix + (u - 1) * hsum

/-- Each pair-sum angle used in the four-point cover lies in [1/4,1/2). -/
theorem cyclic_cover_numerator {m : ℕ} (hm : 3 ≤ m) :
    m ≤ 4 * ((m - 1) / 2) ∧ 2 * ((m - 1) / 2) < m := by omega

/-- Positive branch weights summing to one, with all three prescribed pair sums. -/
theorem cyclic_cover_weights {x y z : ℚ}
    (hx : 1/4 ≤ x ∧ x < 1/2) (hy : 1/4 ≤ y ∧ y < 1/2)
    (hz : 1/4 ≤ z ∧ z < 1/2) :
    let a := (x-y+z)/2
    let b := (-x+y+z)/2
    let c := (x+y-z)/2
    let d := 1-(x+y+z)/2
    0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧ a+b+c+d = 1 ∧
      a+c = x ∧ b+c = y ∧ a+b = z := by
  rcases hx with ⟨hx, hx'⟩
  rcases hy with ⟨hy, hy'⟩
  rcases hz with ⟨hz, hz'⟩
  dsimp
  exact ⟨by linarith, by linarith, by linarith, by linarith,
    by ring, by ring, by ring, by ring⟩

/-- The reciprocal chart of the denominator-cleared cover at the third collision. -/
theorem cyclic_cover_reciprocal {K : Type*} [Field K] (H U z : K) (hz : z ≠ 0)
    (a b c d : ℕ) :
    z^(a+b+c+d) * ((1/z)^a * (1/z-1)^b * (H/z-U)^c) =
      z^d * (1-z)^b * (H-U*z)^c := by
  have h₁ : z*(1/z) = 1 := by field_simp
  have h₂ : z*(1/z-1) = 1-z := by field_simp
  have h₃ : z*(H/z-U) = H-U*z := by field_simp
  calc
    _ = z^d * (z*(1/z))^a * (z*(1/z-1))^b * (z*(H/z-U))^c := by
      simp only [pow_add, mul_pow]
      ring
    _ = _ := by simp only [h₁, h₂, h₃, one_pow, mul_one]

/-- On an invariant line, the product of one eigenvalue from each cusp would be one. -/
theorem cyclic_cover_no_line {R : Type*} [CommRing R] {a b c i j k : R}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hs : a+b+c ≠ 0)
    (hi : i = 0 ∨ i = a+c) (hj : j = 0 ∨ j = b+c)
    (hk : k = -c ∨ k = -(a+b+c)) : i+j+k ≠ 0 := by
  rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
    rcases hk with rfl | rfl <;> intro h <;> first
    | exact ha (by linear_combination h)
    | exact hb (by linear_combination h)
    | exact hc (by linear_combination -h)
    | exact hs (by linear_combination -h)
    | exact ha (by linear_combination -h)
    | exact hb (by linear_combination -h)
    | exact hc (by linear_combination h)
    | exact hs (by linear_combination h)

/-- The three collision characters determine the four weights up to common 2-torsion. -/
theorem cyclic_cover_two_lifts {R : Type*} [CommRing R]
    {a b c d a' b' c' d' : R} (h : a+b+c+d = 0) (h' : a'+b'+c'+d' = 0)
    (hx : a'+c' = a+c) (hy : b'+c' = b+c) (hz : a'+b' = a+b) :
    ∃ k, k+k = 0 ∧ a' = a+k ∧ b' = b+k ∧ c' = c+k ∧ d' = d+k := by
  refine ⟨c'-c, ?_, ?_, ?_, by ring, ?_⟩
  · linear_combination hx + hy - hz
  · linear_combination hz - hy
  · linear_combination hz - hx
  · linear_combination h' - h - hx - hy

#print axioms plus_euler_scaled_chart
#print axioms plus_euler_infinity_chart
#print axioms plus_euler_toric_chart
#print axioms unit_power_mod_prime_square
#print axioms half_residue_multiplier
#print axioms cyclic_cover_numerator
#print axioms cyclic_cover_weights
#print axioms cyclic_cover_reciprocal
#print axioms cyclic_cover_no_line
#print axioms cyclic_cover_two_lifts
#print axioms line_scalar_permutation
#print axioms line_central_cocycle
#print axioms line_stabilizer_relabelling
#print axioms line_quotient_genus
#print axioms line_trace_difference
#print axioms line_localization_dimension
#print axioms line_hyperbolic_controls

#print axioms picard_cyclic_norm
#print axioms picard_period_reduction
#print axioms picard_arithmetic_increment
#print axioms picard_deck_projection
#print axioms picard_character_pairs
#print axioms picard_character_margin

#print axioms common_frob_eighth_trace
#print axioms common_frob_unipotent

#print axioms common_frob_trace
#print axioms common_frob_cocycle
#print axioms common_frob_pair_image
#print axioms common_frob_cycle
#print axioms common_frob_off_branch

#print axioms deck_orbit_bundle_degree
#print axioms deck_orbit_unique_label
#print axioms deck_orbit_product_bounds
#print axioms deck_orbit_prime_power

#print axioms lifted_triangle_traces
#print axioms lifted_trace_determinant
#print axioms lifted_tame_index
#print axioms lifted_infinity_order
#print axioms lifted_index_height
#print axioms lifted_index_cutoff

#print axioms least_height_reverse_factor
#print axioms least_height_difference_lower
#print axioms least_height_root_difference
#print axioms least_height_root_descent
#print axioms least_height_conic_ratios
#print axioms least_height_divisor_relations
#print axioms least_height_three_marks
#print axioms least_height_mixed_degree
#print axioms least_height_permutations

#print axioms real_trace_shared_square
#print axioms real_trace_norm
#print axioms real_trace_norm_lower
#print axioms real_trace_power_mean
#print axioms real_trace_overlap
#print axioms real_trace_dyadic_divisor
#print axioms real_trace_split_witness

#print axioms coordinate_dyadic_root
#print axioms coordinate_truncation_bound
#print axioms coordinate_single_prime
#print axioms coordinate_cubic_range
#print axioms coordinate_cubic_short
#print axioms coordinate_terminal_unit
#print axioms coordinate_cubic_growth

#print axioms shifted_coordinate_mod
#print axioms shifted_seed_prime_divides
#print axioms shifted_fifth_digit
#print axioms shifted_middle_share
#print axioms shifted_order_growth
#print axioms shifted_height_cutoff
#print axioms shifted_seed_norm
#print axioms shared_cofactor_odd_root
#print axioms shared_cofactor_tame_height
#print axioms shared_cofactor_wild_growth
#print axioms shared_cofactor_order_excess
#print axioms shared_cofactor_order_certificate
#print axioms retained_prime_cycle
#print axioms retained_prime_pair_certificate
#print axioms retained_prime_span_obstruction
#print axioms retained_prime_common_digit
#print axioms single_prime_cofactor_residue
#print axioms single_prime_factor_depth
#print axioms single_prime_missing_character
#print axioms single_prime_real_unit_bound
#print axioms single_prime_adjacent_twos
#print axioms frey_space_forbidden_residue
#print axioms frey_space_dyadic_symbols
#print axioms frey_space_five_collision
#print axioms frey_space_prime_factor
#print axioms frey_space_small_factors
#print axioms frey_space_log_cutoff
#print axioms joint_frey_collisions
#print axioms joint_frey_trace_zero
#print axioms joint_frey_five_injective
#print axioms joint_frey_five_fibres
#print axioms joint_frey_boundary_bound
#print axioms balanced_outside_valuation
#print axioms balanced_yu_height_cancel
#print axioms balanced_small_prime_sum
#print axioms balanced_sqrt_prime_share
#print axioms balanced_base_separation
#print axioms power_gap_support_split
#print axioms power_gap_normalized_equation
#print axioms power_gap_height_transfer
#print axioms power_gap_signed_normalization
#print axioms power_gap_signed_height_recovery
#print axioms power_gap_radical_exception_cutoff
#print axioms prime_growth_cube_form_split
#print axioms prime_growth_cube_value_height
#print axioms prime_growth_few_factors
#print axioms power_gap_log_cutoff
#print axioms power_gap_dyadic_units
#print axioms ridout_gap_approximation
#print axioms ridout_local_weight
#print axioms ridout_coefficient_cutoff
#print axioms ridout_distinct_denominators
#print axioms ridout_count_from_line_cover
#print axioms ridout_nested_spacing
#print axioms pade_adjacent_separation
#print axioms pade_gap_determinant
#print axioms pade_root_to_power_gap
#print axioms pade_large_exponent_cutoff
#print axioms pade_square_gap_transfer
#print axioms heisenberg_norm_weight
#print axioms heisenberg_tame_weight_zero
#print axioms heisenberg_transpose
#print axioms heisenberg_weighted_geom
#print axioms heisenberg_secondary_cocycle
#print axioms heisenberg_local_coboundary
#print axioms marked_codifferent_scalar_test
#print axioms marked_section_rank_bound
#print axioms marked_cusp_common_residue
#print axioms marked_cusp_interpolation_margin
#print axioms marked_cusp_flat_jet_gap
#print axioms marked_cusp_two_character_gap
#print axioms marked_euler_trace_difference
#print axioms marked_unit_interval
#print axioms marked_component_indices
#print axioms marked_component_cutoff
#print axioms ray_trivial_quotient
#print axioms ray_frobenius_lift
#print axioms outside_conjugate_ratio
#print axioms outside_cyclotomic_unit_ratio
#print axioms scaled_pure_seed_point
#print axioms localized_prime_classes_in_kernel
#print axioms dickson_factor_sizes
#print axioms pure_ray_first_digit
#print axioms odd_inverted_artin_product
#print axioms marked_division_bound
#print axioms pure_specified_ideal_twist
#print axioms pure_diagonal_cofactor
#print axioms pure_cofactor_power
#print axioms runge_dominant_sup_bound
#print axioms pure_root_height_cutoff
#print axioms pure_dominant_positive
#print axioms pure_power_residue_root
#print axioms toric_powered_period_kernel
#print axioms paired_eigenvalue_multiplicity
#print axioms torsion_quotient_image_rank
#print axioms toric_height_absorption
#print axioms toric_height_share
#print axioms toric_weil_interval
#print axioms toric_integer_norm_gap
#print axioms marked_frobenius_square
#print axioms marked_twist_point_count
#print axioms outside_nonsplit_torus
#print axioms outside_residue_square
#print axioms outside_sign_parameter
#print axioms outside_scaled_trace
#print axioms period_endpoint_depth
#print axioms period_toric_trace
#print axioms period_lift_determinant
#print axioms period_cluster_pair
#print axioms period_fourier_frobenius
#print axioms marked_cusp_tangent_rank
#print axioms eisenstein_split_places
#print axioms eisenstein_bernoulli_squares
#print axioms plus_cusp_edge_character
#print axioms eisenstein_unit_root
#print axioms eisenstein_tame_norm
#print axioms eisenstein_toric_norm
#print axioms runge_pair_cycle
#print axioms runge_coprime_orbit_size
#print axioms runge_two_places
#print axioms runge_support_height
#print axioms runge_thue_valuation
#print axioms joint_cusp_unramified
#print axioms joint_cusp_subdirect
#print axioms joint_cusp_periods
#print axioms joint_cusp_width_count
#print axioms joint_cusp_denominator
#print axioms plus_rotation_discriminant
#print axioms dickson_eval_sum
#print axioms dickson_thue_square
#print axioms thue_cofactor_unit
#print axioms thue_odd_valuation
#print axioms thue_fixed_trace
#print axioms dickson_affine_orbit_average
#print axioms plus_cartier_exponents
#print axioms plus_dyadic_orientation

#print axioms cusp_chart_inverse
#print axioms cusp_factor_order_difference
#print axioms character_kills_fixed_class
#print axioms depth_layer_map_iff
#print axioms occupied_depth_bound
#print axioms differences_span_zero_sum
#print axioms infinity_parameter_scaling
#print axioms strict_localization_from_division
#print axioms division_from_torsion_lift
#print axioms runge_rank_place_bound
#print axioms balanced_power_cofactor
#print axioms power_parameter_and_extra_prime
#print axioms frey_dyadic_power_normalization
#print axioms frey_biquadratic_sign_vector
#print axioms frey_ratio_trace
#print axioms frey_tame_digit_gap
#print axioms frey_hecke_gap
#print axioms conductor_dyadic_split_model
#print axioms conductor_signed_shift
#print axioms conductor_dickson_reflection
#print axioms dickson_root_both_factors
#print axioms dickson_root_coprime
#print axioms dickson_root_exponent_bound
#print axioms reference_line_orbit_genus
#print axioms reference_line_depth_bound
#print axioms conductor_power_digit
#print axioms conductor_determinant_sign
#print axioms adapted_frey_discriminant
#print axioms adapted_frey_minimal_residues
#print axioms adapted_frey_good_valuations
#print axioms cubic_translate_coordinates
#print axioms cubic_duplication_resultant
#print axioms cubic_fixed_duplication
#print axioms cohn_marked_doubling
#print axioms cohn_even_coordinates
#print axioms cohn_forced_primes
#print axioms cohn_coprime_factors
#print axioms cohn_finite_progressions
#print axioms cohn_cubefree_base_form
#print axioms cohn_local_unit_power
#print axioms cohn_shared_gap_coefficient
#print axioms cohn_fourth_power_gap
#print axioms cohn_fourth_gap_fermat
#print axioms cohn_odd_gap_cofactor
#print axioms cubic_multiple_height_bound
#print axioms cubic_multiple_constants
#print axioms cubic_local_square_class
#print axioms last_exponent_ratio
#print axioms base_character_row
#print axioms three_base_character_kernel
#print axioms three_base_character_divisibility
#print axioms base_order_determinant
#print axioms unequal_digit_excludes_equality
#print axioms small_monomials_injective
#print axioms balanced_band_margin
#print axioms balanced_four_band_ceiling
#print axioms dominant_exponent_ratio
#print axioms joint_exponent_denominators
#print axioms exponent_lock_near_power
#print axioms difference_at_least_previous_power
#print axioms two_support_quadratic_equation
#print axioms tame_inertia_determinant
#print axioms common_tame_multiplier
#print axioms septic_incompatible_multipliers
#print axioms septic_local_coverage
#print axioms septic_local_units
#print axioms odd_cofactor_trace_example
#print axioms paired_factor_bound
#print axioms paired_factor_size
#print axioms exact_order_from_prime_divisors
#print axioms quadratic_form_counts
#print axioms quadratic_control_at_683
#print axioms quadratic_norm_witnesses
#print axioms ramified_power_linear_zero
#print axioms ramified_correction_not_power
#print axioms quartic_outside_factor
#print axioms reflected_cubic_discriminant
#print axioms moving_dyadic_norm
#print axioms generator_prime_witnesses
#print axioms reflection_certificates
#print axioms common_orientation_root
#print axioms orientation_cyclic_source
#print axioms joint_orientation_control
#print axioms orientation_lock_at_73
#print axioms all_exponent_orientation_control
#print axioms height_cutoff_even_base
#print axioms height_cutoff_all_bases
#print axioms even_distance_mod_four
#print axioms prescribed_power_divisibility
#print axioms power_sum_iff_short_residues
#print axioms equal_power_sum_iff_short_residues

/-- The two orders of a component comparison give the same cokernel valuation. -/
theorem shimura_cokernel_at_witness {ι : Type*} (c j : ι → ℤ) (r : ι)
    (hr : j r = 0)
    (switch : ∀ q, q ≠ r → c q + c r - 2 * j r = c r + c q - 2 * j q) :
    ∀ q, j q = 0 := by
  intro q
  by_cases h : q = r
  · simpa [h] using hr
  · linarith [switch q h]

/-- Order a nonempty even support with its unit witness first. Every
intermediate comparison then retains the witness, including the first pair. -/
theorem shimura_degree_with_witness {ι : Type*} (c : ι → ℤ) (r : ι) (v : List ι → ℤ)
    (first : ∀ q, r ≠ q → v [] = v [r, q] + c r + c q)
    (step : ∀ q t L, (r :: q :: t :: L).Nodup → Odd L.length →
      v (r :: L) = v (r :: q :: t :: L) + c q + c t) :
    ∀ (L : List ι), (r :: L).Nodup → Odd L.length →
      v [] = v (r :: L) + c r + (L.map c).sum
  | [], _, ⟨k, hk⟩ => by simp only [List.length_nil] at hk; omega
  | [q], hn, _ => by
    have hrq : r ≠ q := by simpa using (List.nodup_cons.mp hn).1
    simpa using first q hrq
  | q :: t :: L, hn, ⟨k, hk⟩ => by
    have hL : Odd L.length := ⟨k - 1, by simp only [List.length_cons] at hk; omega⟩
    have hsub : (r :: L).Nodup := by
      simp only [List.nodup_cons, List.mem_cons, not_or] at hn ⊢
      exact ⟨hn.1.2.2, hn.2.2.2⟩
    have prev := shimura_degree_with_witness c r v first step L hsub hL
    have curr := step q t L hn hL
    simp only [List.map_cons, List.sum_cons]
    omega

/-- Each distinct odd base prime contributes one copy of the exponent,
in addition to its valuation in the actual multiplicity. -/
theorem frey_component_product {ι : Type*} (S : Finset ι) (k : ι → ℕ) {p : ℕ}
    (hp : p.Prime) (hodd : p ≠ 2) (hk : ∀ q ∈ S, k q ≠ 0) :
    (∏ q ∈ S, 2 * p * k q).factorization p = S.card + ∑ q ∈ S, (k q).factorization p := by
  have htwo : ¬ p ∣ 2 := fun h => hodd ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h)
  have hprod : 2 * p ≠ 0 := mul_ne_zero (by decide) hp.ne_zero
  rw [Nat.factorization_prod_apply (fun q hq => mul_ne_zero hprod (hk q hq))]
  calc
    _ = ∑ q ∈ S, (1 + (k q).factorization p) := by
      apply Finset.sum_congr rfl
      intro q hq
      simp [Nat.factorization_mul hprod (hk q hq), Nat.factorization_mul (by decide : 2 ≠ 0)
        hp.ne_zero, Nat.factorization_eq_zero_of_not_dvd htwo, hp.factorization_self]
    _ = _ := by simp [Finset.sum_add_distrib]

#print axioms shimura_cokernel_at_witness
#print axioms shimura_degree_with_witness
#print axioms frey_component_product

/-- On geometric component groups, the quotient by the image kills the
composite of an optimal quotient and its dual. -/
theorem shimura_component_cokernel_order {J A Q : Type*}
    [AddCommGroup J] [AddCommGroup A] [AddCommGroup Q]
    (f : J →+ A) (g : A →+ J) (π : A →+ Q) (d : ℕ)
    (hcomp : ∀ a, f (g a) = d • a) (hkill : ∀ j, π (f j) = 0) (a : A) :
    addOrderOf (π a) ∣ d := by
  apply addOrderOf_dvd_of_nsmul_eq_zero
  rw [← map_nsmul, ← hcomp a, hkill]

/-- A single zero-valuation witness suffices for either parity. When the
positive support is even, the degree at the intermediate level carries
the contribution of the one omitted prime. -/
theorem shimura_degree_all_contributions {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (w : ι) (hw : w ∉ S) (c : ι → ℕ) (hc : c w = 0)
    (v : Finset ι → ℕ)
    (switch : ∀ F : Finset ι, w ∈ F → F.card % 2 = 0 →
      v ∅ = v F + ∑ q ∈ F, c q)
    (onLevel : ∀ (F : Finset ι) (q : ι), F.card % 2 = 0 → q ∈ S → q ∉ F →
      c q ≤ v F) : ∑ q ∈ S, c q ≤ v ∅ := by
  by_cases he : S.card % 2 = 0
  · rcases S.eq_empty_or_nonempty with hS | ⟨q, hq⟩
    · simp [hS]
    have hw' : w ∉ S.erase q := fun h => hw (Finset.mem_of_mem_erase h)
    have hlen : (insert w (S.erase q)).card % 2 = 0 := by
      rw [Finset.card_insert_of_notMem hw', Finset.card_erase_of_mem hq]
      have hpos := Finset.card_pos.mpr ⟨q, hq⟩
      omega
    have hswitch := switch _ (Finset.mem_insert_self _ _) hlen
    rw [Finset.sum_insert hw', hc, zero_add] at hswitch
    have hqw : q ≠ w := fun h => hw (h ▸ hq)
    have hlast := onLevel _ q hlen hq (by simp [hqw])
    have hsum := Finset.sum_erase_add S c hq
    omega
  · have hlen : (insert w S).card % 2 = 0 := by
      rw [Finset.card_insert_of_notMem hw]
      omega
    have hswitch := switch _ (Finset.mem_insert_self _ _) hlen
    rw [Finset.sum_insert hw, hc, zero_add] at hswitch
    omega

#print axioms shimura_component_cokernel_order
#print axioms shimura_degree_all_contributions

/-- Agreement of traces after multiplying by one global matrix detects
Tate inertia even over a nonreduced coefficient ring. -/
theorem single_form_inertia_trace {R : Type*} [CommRing R] (G : Matrix (Fin 2) (Fin 2) R)
    (t : R) (hunit : IsUnit (G 1 0))
    (htrace : ((!![1, t; 0, 1]) * G).trace = G.trace) : t = 0 := by
  have hzero : t * G 1 0 = 0 := by
    simp [Matrix.trace, Matrix.vecMul_apply_eq_sum, Fin.sum_univ_two] at htrace
    linear_combination htrace
  obtain ⟨u, hu⟩ := hunit
  calc
    t = (t * (u : R)) * (↑(u⁻¹) : R) := by simp [mul_assoc]
    _ = 0 := by rw [hu, hzero, zero_mul]

/-- Weil bounds for all signed conjugates bound a divisor of the trace norm. -/
theorem removed_trace_norm_bound {ι : Type*} [Fintype ι] (a : ι → ℝ)
    {t : ℝ} (ht : 1 < t) {d N : ℕ} (hdiv : d ∣ N)
    (hnorm : (N : ℝ) = ∏ i, (t + 1 - a i)) (hweil : ∀ i, |a i| ≤ 2 * Real.sqrt t) :
    (d : ℝ) ≤ (t + 1 + 2 * Real.sqrt t) ^ Fintype.card ι := by
  have hsq := Real.sq_sqrt (show 0 ≤ t by linarith)
  have hs : Real.sqrt t ≠ 1 := by
    intro heq
    rw [heq] at hsq
    linarith
  have hgap : 2 * Real.sqrt t < t + 1 := by
    nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hs)]
  have hpos (i : ι) : 0 < t + 1 - a i := by linarith [(abs_le.mp (hweil i)).2]
  have hNreal : (0 : ℝ) < N := by
    rw [hnorm]
    exact Finset.prod_pos (fun i _ => hpos i)
  have hN : 0 < N := by exact_mod_cast hNreal
  calc
    (d : ℝ) ≤ N := by exact_mod_cast Nat.le_of_dvd hN hdiv
    _ = ∏ i, (t + 1 - a i) := hnorm
    _ ≤ ∏ _i : ι, (t + 1 + 2 * Real.sqrt t) :=
      Finset.prod_le_prod₀ (fun i _ => (hpos i).le)
        (fun i _ => by linarith [(abs_le.mp (hweil i)).1])
    _ = _ := by simp

/-- A prime power dividing the norm at the removed prime three gives a
degree bound using all conjugates of the signed Hecke eigenvalue. -/
theorem removed_three_trace_degree {ι : Type*} [Fintype ι] (a : ι → ℝ)
    {p m N : ℕ} (hp : 0 < p) (hdiv : p ^ m ∣ N)
    (hnorm : (N : ℝ) = ∏ i, (4 - a i)) (hweil : ∀ i, |a i| ≤ 2 * Real.sqrt 3) :
    (m : ℝ) * Real.log p ≤ (Fintype.card ι : ℝ) * Real.log (4 + 2 * Real.sqrt 3) := by
  have hfour : (3 : ℝ) + 1 = 4 := by norm_num
  have hbound := removed_trace_norm_bound a (t := 3) (by norm_num) hdiv
    (by simpa only [hfour] using hnorm) hweil
  have hlog := Real.log_le_log (pow_pos (by exact_mod_cast hp : (0 : ℝ) < p) m)
    (by simpa only [Nat.cast_pow, hfour] using hbound)
  simpa only [Real.log_pow] using hlog

#print axioms single_form_inertia_trace
#print axioms removed_trace_norm_bound
#print axioms removed_three_trace_degree

open Polynomial in
/-- On the ramified boundary curve, both coordinates can approach (0,1)
with the first nonzero, including at primes dividing the exponent. -/
theorem brauer_boundary_contact {q : ℕ} [Fact q.Prime] {u m : ℕ}
    (hu : 0 < u) (hm : 0 < m) (h : ℕ) :
    ∃ t z : ℤ_[q], t ≠ 0 ∧ (q : ℤ_[q]) ^ h ∣ t ∧ (q : ℤ_[q]) ^ h ∣ z - 1 ∧
      z ^ u = 1 + t ^ m := by
  let d := (q : ℤ_[q]) ^ h
  let a := (u : ℤ_[q]) * d
  let t := d * (q : ℤ_[q]) * a ^ 2
  have hq : (q : ℤ_[q]) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : q.Prime).ne_zero
  have hd : d ≠ 0 := pow_ne_zero _ hq
  have ha : a ≠ 0 := mul_ne_zero (Nat.cast_ne_zero.mpr hu.ne') hd
  have hsmall : ‖d * (q : ℤ_[q])‖ < 1 := calc
    _ = ‖d‖ * ‖(q : ℤ_[q])‖ := norm_mul _ _
    _ ≤ 1 * ‖(q : ℤ_[q])‖ := mul_le_mul_of_nonneg_right (PadicInt.norm_le_one d) (norm_nonneg _)
    _ < 1 := by simpa using (PadicInt.norm_natCast_lt_one_iff.mpr (dvd_refl q))
  have ht : ‖t‖ < ‖a‖ ^ 2 := calc
    _ = ‖d * (q : ℤ_[q])‖ * ‖a‖ ^ 2 := by simp [t, norm_mul, norm_pow]
    _ < 1 * ‖a‖ ^ 2 := mul_lt_mul_of_pos_right hsmall (pow_pos (norm_pos_iff.mpr ha) _)
    _ = _ := one_mul _
  have htm : ‖t ^ m‖ ≤ ‖t‖ := by
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
    rw [pow_succ, norm_mul]
    exact mul_le_of_le_one_left (norm_nonneg _) (PadicInt.norm_le_one _)
  let F : Polynomial ℤ_[q] := (1 + C d * X) ^ u - C (1 + t ^ m)
  have hF : ‖F.aeval (0 : ℤ_[q])‖ < ‖F.derivative.aeval (0 : ℤ_[q])‖ ^ 2 := by
    simpa [F, derivative_pow, derivative_mul, a] using htm.trans_lt ht
  obtain ⟨w, hw, _⟩ := hensels_lemma hF
  refine ⟨t, 1 + d * w, mul_ne_zero (mul_ne_zero hd hq) (pow_ne_zero _ ha),
    ⟨(q : ℤ_[q]) * a ^ 2, mul_assoc _ _ _⟩, ⟨w, by simp [d]⟩, ?_⟩
  exact sub_eq_zero.mp (by simpa [F] using hw)

#print axioms brauer_boundary_contact

/-- The FNS curve 54a1 has two affine points over F₅ and one point at infinity. -/
theorem cube_square_five_fibre :
    (Finset.univ.filter (fun P : ZMod 5 × ZMod 5 =>
      P.2 ^ 2 + P.1 * P.2 = P.1 ^ 3 - P.1 ^ 2 + 12 * P.1 + 8)).card = 2 := by
  decide

/-- The prime exponent five occurs with primitive square and cube and right base ten. -/
theorem cube_square_five_endpoint :
    (411 : ℤ) ^ 2 + (-41 : ℤ) ^ 3 = 10 ^ 5 ∧
      Nat.Coprime 411 41 ∧ Nat.Coprime (411 * 41) 10 := by
  decide

#print axioms cube_square_five_fibre
#print axioms cube_square_five_endpoint

/-- Every prime in the squarefree coefficient of a nontrivial power divides its coordinate. -/
theorem conic_power_coefficient_dvd {S w a k : ℕ} (hS : Squarefree S) (hk : 2 ≤ k)
    (h : S * w ^ 2 = a ^ k) : S ∣ w := by
  have ha : S ∣ a := hS.isRadical k a ⟨w ^ 2, h.symm⟩
  have hs : S ^ 2 ∣ S * w ^ 2 := by
    rw [h]
    exact (pow_dvd_pow_of_dvd ha 2).trans (pow_dvd_pow a hk)
  rw [sq S] at hs
  exact hS.isRadical 2 w ((Nat.mul_dvd_mul_iff_left (Nat.pos_of_ne_zero hS.ne_zero)).mp hs)

/-- Below the cube of the squarefree coefficient, a positive term cannot be a power. -/
theorem conic_no_power_below_cube {S w : ℕ} (hS : Squarefree S) (hw : 0 < w)
    (hsmall : S * w ^ 2 < S ^ 3) {a k : ℕ} (hk : 2 ≤ k) : S * w ^ 2 ≠ a ^ k := by
  intro h
  have hle := Nat.le_of_dvd hw (conic_power_coefficient_dvd hS hk h)
  have h3 := Nat.mul_le_mul_left S (Nat.mul_le_mul hle hle)
  exact hsmall.not_ge (by simpa [pow_succ, mul_comm] using h3)

/-- Parametrization with leading term equal to the given conic point. -/
theorem conic_parametrization {R : Type*} [CommRing R] (F G K x y z U V : R)
    (h : F * x ^ 2 + G * y ^ 2 = K * z ^ 2) :
    F * (x * (U ^ 2 - F * G * V ^ 2) - 2 * G * y * U * V) ^ 2 +
      G * (y * (U ^ 2 - F * G * V ^ 2) + 2 * F * x * U * V) ^ 2 =
      K * (z * (U ^ 2 + F * G * V ^ 2)) ^ 2 := by
  linear_combination (U ^ 2 + F * G * V ^ 2) ^ 2 * h

/-- Only primes of this determinant can divide all parametrized coordinates at coprime inputs. -/
theorem conic_parametrization_det {R : Type*} [CommRing R] (F G K x y z : R)
    (h : F * x ^ 2 + G * y ^ 2 = K * z ^ 2) :
    (!![x, -(2 * G * y), -(F * G * x);
        y, 2 * F * x, -(F * G * y);
        z, 0, F * G * z]).det = 4 * F * G * K * z ^ 3 := by
  simp [Matrix.det_fin_three]
  linear_combination 4 * F * G * z * h

#print axioms conic_power_coefficient_dvd
#print axioms conic_no_power_below_cube
#print axioms conic_parametrization
#print axioms conic_parametrization_det

/-- Completing the square in the Legendre parameter at a rational 3-division root. -/
theorem frey_three_legendre_square (x l : ℚ)
    (h : 3*x^4 - 4*(1+l)*x^3 + 6*l*x^2 - l^2 = 0) :
    (l + 2*x^3 - 3*x^2)^2 = 4*(x*(x-1))^3 := by
  linear_combination -h

/-- The converse supplies the x-coordinate of the cyclic order-three subgroup. -/
theorem frey_three_legendre_root (u v : ℚ) (hu : u ≠ 0) (hd : u + 2*v ≠ 0) :
    let l := v*(2*u+v)^3 / (u*(u+2*v)^3)
    let x := (2*u+v)^2 / (3*u*(u+2*v))
    3*x^4 - 4*(1+l)*x^3 + 6*l*x^2 - l^2 = 0 := by
  dsimp
  field_simp [hu, hd]
  ring

/-- The three signed root differences before primitive normalization. -/
theorem frey_three_differences (u v : ℤ) :
    u*(u+2*v)^3 - v*(2*u+v)^3 = (u+v)*(u-v)^3 := by ring

/-- The two oblique linear forms have common divisor at most the single factor three. -/
theorem frey_three_companion_gcd (u v : ℕ) (hc : u.Coprime v) :
    Nat.gcd (u+2*v) (2*u+v) ∣ 3 := by
  have ha := Nat.gcd_dvd_left (u+2*v) (2*u+v)
  have hb := Nat.gcd_dvd_right (u+2*v) (2*u+v)
  have hu := Nat.dvd_sub (hb.trans (dvd_mul_left _ 2)) ha
  have hv := Nat.dvd_sub (ha.trans (dvd_mul_left _ 2)) hb
  rw [show 2*(2*u+v)-(u+2*v) = 3*u by omega] at hu
  rw [show 2*(u+2*v)-(2*u+v) = 3*v by omega] at hv
  simpa [Nat.gcd_mul_left, hc.gcd_eq_one] using Nat.dvd_gcd hu hv

/-- An odd coprime factor retains its exponent. At exponent three coprimality is unnecessary. -/
theorem frey_three_linear_power {a l b k : ℕ} (hl : 0 < l) (h : a*l^3 = b^k)
    (hc : a.Coprime l ∨ k = 3) : ∃ c : ℕ, a = c^k := by
  rcases hc with hc | rfl
  · exact exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr (hc.pow_right 3).gcd_eq_one) h
  · have hd : l^3 ∣ b^3 := ⟨a, h.symm.trans (Nat.mul_comm _ _)⟩
    obtain ⟨c, rfl⟩ := (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd (by decide : 3 ≠ 0)).mp hd
    rw [mul_pow, Nat.mul_comm (l^3)] at h
    exact ⟨c, Nat.eq_of_mul_eq_mul_right (pow_pos hl _) h⟩

/-- In the positive ordering this bounds the sums of either pair of odd factors. -/
theorem frey_three_smaller_height {u v l : ℕ} (hv : v < u) (hl : 2 ≤ l) :
    3*(u+v) < u*l^3 := by
  have hh : 8 ≤ l^3 := Nat.pow_le_pow_left hl 3
  have := Nat.mul_le_mul_left u hh
  omega

#print axioms frey_three_legendre_square
#print axioms frey_three_legendre_root
#print axioms frey_three_differences
#print axioms frey_three_companion_gcd
#print axioms frey_three_linear_power
#print axioms frey_three_smaller_height

/-- The quotient at the root 0, in coordinates where the other two roots solve a quadratic. -/
theorem frey_two_quotient_map (A B x y : ℚ) (hx : x ≠ 0) (h : y^2 = x*(x^2+A*x+B)) :
    let X := x + A + B/x
    let Y := y*(1-B/x^2)
    Y^2 = X*(X^2-2*A*X+(A^2-4*B)) := by
  dsimp
  rw [mul_pow, h]
  field_simp [hx]
  ring

/-- A second rational root on the quotient is equivalent to the square condition on B. -/
theorem frey_two_split_criterion (A B : ℚ) :
    (∃ z : ℚ, z^2-2*A*z+(A^2-4*B) = 0) ↔ ∃ w : ℚ, B = w^2 := by
  constructor
  · rintro ⟨z, hz⟩
    exact ⟨(z-A)/2, by linear_combination -hz/4⟩
  · rintro ⟨w, rfl⟩
    exact ⟨A+2*w, by ring⟩

/-- The gcd removed from the sum and difference of primitive square roots divides two. -/
theorem frey_two_sum_difference_gcd {a c : ℕ} (hle : a ≤ c) (hc : a.Coprime c) :
    Nat.gcd (c-a) (c+a) ∣ 2 := by
  have hm := Nat.gcd_dvd_left (c-a) (c+a)
  have hn := Nat.gcd_dvd_right (c-a) (c+a)
  have ha := Nat.dvd_sub hn hm
  have hz := dvd_add hm hn
  rw [show c+a-(c-a) = 2*a by omega] at ha
  rw [show (c-a)+(c+a) = 2*c by omega] at hz
  simpa [Nat.gcd_mul_left, hc.gcd_eq_one] using Nat.dvd_gcd ha hz

/-- The complementary difference and the inverse operation after primitive normalization. -/
theorem frey_two_normalized_differences {R : Type*} [CommRing R] (a c d m n : R)
    (hm : d*m = c-a) (hn : d*n = c+a) :
    d^2*(n^2-m^2) = 4*a*c ∧ d*(n-m) = 2*a ∧ d*(n+m) = 2*c := by
  have hd : d*(n-m) = 2*a := by linear_combination hn-hm
  have hs : d*(n+m) = 2*c := by linear_combination hn+hm
  refine ⟨?_, hd, hs⟩
  calc
    _ = (d*(n-m))*(d*(n+m)) := by ring
    _ = _ := by rw [hd, hs]; ring

/-- When the two odd roots share an exponent and the remaining term divided by four
is a power, their coprime half-sum and half-difference give a smaller power equality. -/
theorem frey_two_half_descent {m n z A C k q : ℕ} (hm : 0 < m) (hc : m.Coprime n)
    (hprod : m*n = z^k) (hd : n = m+A^q) (hs : n+m = C^q) :
    ∃ U V : ℕ, m = U^k ∧ n = V^k ∧
      U^(k*2) + (A*C)^q = V^(k*2) ∧ V^(k*2) < (C^q)^2 := by
  obtain ⟨U, hU⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hc.gcd_eq_one) hprod
  obtain ⟨V, hV⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hc.symm.gcd_eq_one)
    (by simpa only [Nat.mul_comm n m] using hprod : n*m = z^k)
  refine ⟨U,V,hU,hV,?_,?_⟩
  · rw [pow_mul, pow_mul, ← hU, ← hV, mul_pow, ← hs, hd]
    ring
  · rw [pow_mul, ← hV, ← hs]
    exact Nat.pow_lt_pow_left (by omega) (by decide)

#print axioms frey_two_quotient_map
#print axioms frey_two_split_criterion
#print axioms frey_two_sum_difference_gcd
#print axioms frey_two_normalized_differences
#print axioms frey_two_half_descent

/-- Differences of Vélu's images at the three roots. The same translation
by twice the kernel x-coordinate has been added to each image. -/
theorem frey_three_quotient_roots {u v : ℚ} (hv : 0 < v) (hu : v < u) :
    let L := u+2*v
    let M := 2*u+v
    let P := u*L^3
    let Q := v*M^3
    let T := (L*M)^2/3
    let z₀ := 2*(P*Q)/T
    let zQ := 3*Q + 2*(Q*(Q-P))/(T-Q)
    let zP := 3*P + 2*(P*(P-Q))/(T-P)
    zQ-z₀ = 9*v^3*M ∧ zP-z₀ = 9*u^3*L ∧ zP-zQ = 9*(u+v)^3*(u-v) := by
  dsimp only
  have hL : u+2*v ≠ 0 := by linarith
  have hM : 2*u+v ≠ 0 := by linarith
  have hD : u-v ≠ 0 := by linarith
  have hP : ((u+2*v)*(2*u+v))^2/3 - u*(u+2*v)^3 =
      ((u+2*v)*(u-v))^2/3 := by ring
  have hQ : ((u+2*v)*(2*u+v))^2/3 - v*(2*u+v)^3 =
      ((2*u+v)*(u-v))^2/3 := by ring
  rw [hP, hQ]
  refine ⟨?_, ?_, ?_⟩ <;> field_simp [hL, hM, hD] <;> ring

/-- The normalized heights change order with the content at three. -/
theorem frey_three_quotient_height (u v g b : ℤ) (hb : g*b = u+2*v) :
    g*(u*b^3-u^3*b) = u*b*(u+b)*(2*v-(g-1)*u) := by
  linear_combination u*b*(u+b)*hb

/-- At the even prime the original multiplicity determines exactly when
the swapped multiplicity is divisible by the same exponent. -/
theorem frey_three_quotient_multiplicity {t h k : ℤ} (hold : k ∣ t+3*h) :
    k ∣ 3*t+h ↔ k ∣ 8*h := by
  obtain ⟨x, hx⟩ := hold
  constructor <;> rintro ⟨y, hy⟩ <;> refine ⟨3*x-y, ?_⟩ <;> linear_combination 3*hx-hy

/-- Fourth powers survive the exchange even when the two factors have common primes. -/
theorem frey_three_quotient_fourth {a b w : ℕ} (hb : 0 < b) (h : a*b^3 = w^4) :
    ∃ z : ℕ, a^3*b = z^4 := by
  have he : (b^2)^4*(a^3*b) = (w^3)^4 := calc
    _ = (a*b^3)^3 := by ring
    _ = _ := by rw [h]; ring
  have hd : (b^2)^4 ∣ (w^3)^4 := ⟨a^3*b, he.symm⟩
  obtain ⟨z, hz⟩ := (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd (by decide : 4 ≠ 0)).mp hd
  rw [hz, mul_pow] at he
  exact ⟨z, Nat.eq_of_mul_eq_mul_left (pow_pos (pow_pos hb _) _) he⟩

#print axioms frey_three_quotient_roots
#print axioms frey_three_quotient_height
#print axioms frey_three_quotient_multiplicity
#print axioms frey_three_quotient_fourth

/-- For a primitive integral row, the values of a second row on its integer
kernel and the two-row minors have exactly the same common divisors. -/
theorem wronskian_kernel_minors {ι : Type*} [Fintype ι] (a b v : ι → ℤ)
    (hv : ∑ i, a i * v i = 1) (d : ℤ) :
    (∀ x : ι → ℤ, ∑ i, a i * x i = 0 → d ∣ ∑ i, b i * x i) ↔
    ∀ i j, d ∣ a i * b j - a j * b i := by
  classical
  have column (c : ι → ℤ) (i j : ι) :
      ∑ k, c k * ((if k = j then a i else 0) - (if k = i then a j else 0)) =
        c j * a i - c i * a j := by
    simp [mul_sub, Finset.sum_sub_distrib, mul_ite]
  constructor
  · intro h i j
    have hz := h (fun k => (if k = j then a i else 0) - (if k = i then a j else 0))
      (by rw [column]; ring)
    rw [column] at hz
    simpa only [mul_comm] using hz
  · intro h x hx
    have hd : d ∣ ∑ i, ∑ j, (a i * b j - a j * b i) * (v i * x j) :=
      Finset.dvd_sum fun i _ => Finset.dvd_sum fun j _ => dvd_mul_of_dvd_left (h i j) _
    have he : ∑ i, ∑ j, (a i * b j - a j * b i) * (v i * x j) =
        (∑ i, a i * v i) * (∑ j, b j * x j) - (∑ i, b i * v i) * (∑ j, a j * x j) := calc
      _ = ∑ i, ((∑ j, (a i * v i) * (b j * x j)) - (∑ j, (b i * v i) * (a j * x j))) := by
        apply Finset.sum_congr rfl
        intro i _
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      _ = _ := by simp only [← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.sum_mul]
    simpa only [he, hv, hx, one_mul, mul_zero, sub_zero] using hd

/-- Gram determinant of the additivity and Wronskian rows for three disjoint
prime supports, with A, B and C the squared norms of the relative rows. -/
theorem wronskian_gram {R : Type*} [CommRing R] (X Y H A B C : R) (h : X+Y = H) :
    (X^2*A + Y^2*B + H^2*C) * ((X*Y)^2*(A+B)) - (X*Y*(-X*A+Y*B))^2 =
      (X*Y*H)^2*(A*B+A*C+B*C) := by
  rw [← h]
  ring

/-- The central-section upper bound and the two cones lower bound translate
to a dimension-explicit ratio of the two Minkowski product bounds. -/
theorem wronskian_section_ratio {h b V U m : ℝ} (hh : 0 < h) (hb : 0 < b) (hV : 0 < V)
    (hsec : V ≤ 2*b*U) (hcones : 2*b*U ≤ m*V) :
    h/b ≤ 2*h*U/V ∧ 2*h*U/V ≤ m*(h/b) := by
  constructor
  · apply (div_le_div_iff₀ hb hV).2
    nlinarith [mul_nonneg hh.le (sub_nonneg.mpr hsec)]
  · rw [← mul_div_assoc m h b]
    apply (div_le_div_iff₀ hV hb).2
    nlinarith [mul_nonneg hh.le (sub_nonneg.mpr hcones)]

#print axioms wronskian_kernel_minors
#print axioms wronskian_gram
#print axioms wronskian_section_ratio

/-- The Frey 3-division equation, with D = XY and c = X-Y. -/
def freyLineQuartic {R : Type*} [CommRing R] (D c x : R) : R :=
  3*x^4 - 4*c*x^3 - 6*D*x^2 - D^2

/-- The half-tangent slope equation in the coordinate scaled by t/2. -/
def markedSlopeQuartic {R : Type*} [CommRing R] (D c z : R) : R :=
  z^4 + 6*D*z^2 - 4*D*c*z - 3*D^2

/-- The intersection with a line of slope m through the negative marked point.
When the last quartic vanishes the residual intersection is a double point. -/
theorem marked_half_tangent_factor {R : Type*} [CommRing R] (a b k m x : R)
    (hp : b^2 = a^3+k) :
    4*(x^3+k-(m*(x-a)-b)^2) =
      (x-a)*((2*x+a-m^2)^2 - (m^4-6*a*m^2-8*b*m-3*a^2)) := by
  linear_combination -4*hp

theorem marked_half_slope_scale {K : Type*} [Field K] (D c z t : K) (ht : t ≠ 0) :
    let a := -4*D/t^2
    let b := 4*D*c/t^3
    let m := 2*z/t
    t^4*(m^4-6*a*m^2-8*b*m-3*a^2) = 16*markedSlopeQuartic D c z := by
  dsimp [markedSlopeQuartic]
  field_simp [ht]
  ring

theorem frey_line_half_root_iff {K : Type*} [Field K] (D c x : K) (hD : D ≠ 0) (hx : x ≠ 0) :
    freyLineQuartic D c x = 0 ↔ markedSlopeQuartic D c (-D/x) = 0 := by
  have he : x^4*markedSlopeQuartic D c (-D/x) = -(D^2)*freyLineQuartic D c x := by
    dsimp [markedSlopeQuartic, freyLineQuartic]
    field_simp [hx]
    ring
  constructor
  · intro h
    rw [h, mul_zero] at he
    exact (mul_eq_zero.mp he).resolve_left (pow_ne_zero _ hx)
  · intro h
    rw [h, mul_zero] at he
    exact (mul_eq_zero.mp he.symm).resolve_left (neg_ne_zero.mpr (pow_ne_zero _ hD))

/-- The reciprocal gives a bijection on the two root sets over each
characteristic-zero field, including every field of definition of a line. -/
def freyLineHalfRootsEquiv {K : Type*} [Field K] [CharZero K] (D c : K) (hD : D ≠ 0) :
    {x : K // freyLineQuartic D c x = 0} ≃ {z : K // markedSlopeQuartic D c z = 0} := by
  have line_ne {x : K} (h : freyLineQuartic D c x = 0) : x ≠ 0 := by
    rintro rfl
    simp [freyLineQuartic, hD] at h
  have slope_ne {z : K} (h : markedSlopeQuartic D c z = 0) : z ≠ 0 := by
    rintro rfl
    simp [markedSlopeQuartic, hD, show (3 : K) ≠ 0 by norm_num] at h
  have twice (x : K) (hx : x ≠ 0) : -D/(-D/x) = x := by field_simp [hD, hx]
  refine
    { toFun := fun x => ⟨-D/x.1, (frey_line_half_root_iff D c x.1 hD (line_ne x.2)).mp x.2⟩
      invFun := fun z => ⟨-D/z.1, ?_⟩
      left_inv := fun x => Subtype.ext (twice x.1 (line_ne x.2))
      right_inv := fun z => Subtype.ext (twice z.1 (slope_ne z.2)) }
  apply (frey_line_half_root_iff D c _ hD (div_ne_zero (neg_ne_zero.mpr hD) (slope_ne z.2))).mpr
  simpa only [twice z.1 (slope_ne z.2)] using z.2

/-- Clearing the slope comparison for the signed cycle (X,Y,-H) ↦ (Y,-H,X)
and translation of the half by the negative marked three-torsion point. -/
theorem frey_half_signed_cycle {R : Type*} [CommRing R] (X Y z : R) :
    let D := X*Y
    z*(z^2+D)*(z^3+3*D*z+2*D*(X+2*Y)) + 6*D*(z-X)*(z^3+3*D*z+2*D*Y) =
      (z^2+4*D)*markedSlopeQuartic D (X-Y) z := by
  dsimp [markedSlopeQuartic]
  ring

#print axioms marked_half_tangent_factor
#print axioms marked_half_slope_scale
#print axioms frey_line_half_root_iff
#print axioms freyLineHalfRootsEquiv
#print axioms frey_half_signed_cycle

/-- Evaluating the tangent of a half at a two-torsion abscissa gives a
square root of the marked descent class after clearing its denominator. -/
theorem marked_half_edge_square {R : Type*} [CommRing R] (a b k m θ : R)
    (hp : b^2 = a^3+k) (hθ : θ^3+k = 0)
    (hm : m^4-6*a*m^2-8*b*m-3*a^2 = 0) :
    (2*(m*(θ-a)-b))^2 = (a-θ)*(2*θ+a-m^2)^2 := by
  have h := marked_half_tangent_factor a b k m θ hp
  rw [hθ, hm] at h
  linear_combination -h

/-- At dyadic valuation three, removing a square leaves a unit at
uniformizer depth five. The second identity gives its integral generator. -/
theorem marked_dyadic_eisenstein {R : Type*} [CommRing R] (π h v z : R) (hπ : π^3 = 2) :
    (let b := π^4*(1+2*h)
     1+b+b^2-(1+π^2)^2 = π^5*(-1+π^2*h+π^3*(1+2*h)^2)) ∧
    (1+π^2*z)^2-(1+π^5*v) = π^4*(z^2+π*z-π*v) := by
  constructor
  · dsimp
    linear_combination (π^2-π^4*h)*hπ
  · linear_combination -(π^2*z)*hπ

/-- The two identities selecting the cubic completions and the rational
square class when the three terms are units at three. -/
theorem marked_three_local_norm {R : Type*} [CommRing R] (X Y θ h : R) :
    4*X*Y*(X+Y)+Y^3 = Y*(2*X+Y)^2 ∧
    (θ+3*h)^2+(θ+3*h)*θ+θ^2 = 3*(θ^2+3*θ*h+3*h^2) := by
  constructor <;> ring

#print axioms marked_half_edge_square
#print axioms marked_dyadic_eisenstein
#print axioms marked_three_local_norm

/-- The two isogeny ordinates and the coprime cube factors of the signed
additive triple for three times the marked point. -/
theorem marked_tripling_factors {R : Type*} [CommRing R] (X Y : R) :
    let H := X+Y
    let M := X*Y*H
    let G := X^2+X*Y+Y^2
    let N := (X-Y)*(2*X+Y)*(X+2*Y)
    let U := X^3+6*X^2*Y+3*X*Y^2-Y^3
    let V := U-9*M
    H*((X-Y)^2-H^2)*N = M*(X-Y)*((X-Y)^2-9*H^2) ∧
    N^2+27*M^2 = 4*G^3 ∧ 2*U = N+9*M ∧ 2*V = N-9*M ∧
    U^2+U*V+V^2 = 3*G^3 ∧ U^3-V^3 = 27*M*G^3 := by
  dsimp
  repeat' apply And.intro
  all_goals ring

/-- Subtracting one from the normalized ordinate of the dual isogeny. -/
theorem marked_tripling_dual_ordinate {R : Type*} [CommRing R] (s : R) :
    s*(s^2+243)-27*(s^2+27) = (s-9)^3 := by ring

#print axioms marked_tripling_factors
#print axioms marked_tripling_dual_ordinate

open Polynomial in
/-- The numerator of a sum of simple fractions with a nonzero residue
has fewer distinct zeros than there are poles. -/
theorem radical_partial_fraction_bound {K : Type*} [Field K] [DecidableEq K]
    (poles zeros : Finset K) (weight : K → K) {a : K}
    (ha : a ∈ poles) (hw : weight a ≠ 0)
    (hz : ∀ x ∈ zeros, ∑ b ∈ poles, weight b * ∏ c ∈ poles.erase b, (x-c) = 0) :
    zeros.card < poles.card := by
  let P : Polynomial K :=
    ∑ b ∈ poles, C (weight b) * ∏ c ∈ poles.erase b, (X-C c)
  have heval (x : K) : P.eval x =
      ∑ b ∈ poles, weight b * ∏ c ∈ poles.erase b, (x-c) := by
    simp [P, eval_finsetSum, eval_prod]
  have hdeg : P.natDegree ≤ poles.card - 1 := by
    apply natDegree_sum_le_of_forall_le
    intro b hb
    apply (natDegree_C_mul_le _ _).trans
    apply (natDegree_prod_le _ _).trans
    simp [Finset.card_erase_of_mem hb]
  have hnonzero : P.eval a ≠ 0 := by
    rw [heval, Finset.sum_eq_single a]
    · exact mul_ne_zero hw (Finset.prod_ne_zero_iff.mpr fun c hc =>
          sub_ne_zero.mpr (Finset.ne_of_mem_erase hc).symm)
    · intro b _ hba
      have hmem : a ∈ poles.erase b := Finset.mem_erase.mpr ⟨hba.symm, ha⟩
      rw [Finset.prod_eq_zero hmem (sub_self a), mul_zero]
    · exact fun h => (h ha).elim
  by_contra! hcard
  have hc := Finset.card_pos.mpr ⟨a, ha⟩
  have hzero := eq_zero_of_natDegree_lt_card_of_eval_eq_zero' P zeros
    (fun x hx => (heval x).trans (hz x hx)) (by omega)
  exact hnonzero (by simp [hzero])

/-- The numerical separation used when the p-part supplies half the
logarithmic size of the larger outside term. -/
theorem radical_wild_height_constant (p : ℕ) (hp : 7 ≤ p) :
    2 ^ (p+1) < p ^ (p-4) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hp
  calc
    2 ^ (7+k+1) = 256 * 2^k := by
      rw [show 7+k+1 = 8+k by omega, pow_add]
      norm_num
    _ < 343 * 2^k := Nat.mul_lt_mul_of_pos_right (by decide) (by positivity)
    _ ≤ 343 * 7^k := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by decide) _)
    _ = 7 ^ (7+k-4) := by
      rw [show 7+k-4 = 3+k by omega, pow_add]
      norm_num
    _ ≤ (7+k) ^ (7+k-4) := Nat.pow_le_pow_left (by omega) _

#print axioms radical_partial_fraction_bound
#print axioms radical_wild_height_constant

/-- In the concentrated case the remaining exponential inequality bounds
the largest exponent using only the other root degree. -/
theorem radical_exponent_cutoff {p r : ℕ} (hp : 5 ≤ p) (hr : 1 ≤ r)
    (hsize : 2^(p-1) < p^(8*r)) : p < 256*r^2 := by
  by_contra! hlarge
  have hlargeR : (256 : ℝ) * (r : ℝ)^2 ≤ p := by exact_mod_cast hlarge
  have hpR : (5 : ℝ) ≤ p := by exact_mod_cast hp
  have hrR : (1 : ℝ) ≤ r := by exact_mod_cast hr
  have hs : 16 * (r : ℝ) ≤ Real.sqrt p :=
    (Real.le_sqrt (by positivity) (by positivity)).2 (by nlinarith)
  have htwo : 1/2 < Real.log 2 := by linarith [Real.log_two_gt_d9]
  have hlog : Real.log p ≤ Real.sqrt p * Real.log 2 := by
    have h := Real.log_le_sub_one_of_pos
      (show 0 < Real.sqrt p / 4 by positivity)
    rw [Real.log_div (by positivity) (by norm_num), Real.log_sqrt (by positivity),
        show (4 : ℝ) = 2^2 by norm_num, Real.log_pow] at h
    norm_num at h
    nlinarith [mul_nonneg (by linarith : 0 ≤ Real.sqrt p - 4)
        (by linarith : 0 ≤ Real.log 2 - 1/2)]
  have hcoef : (8 * (r : ℝ)) * Real.sqrt p ≤ p / 2 := by
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ p by positivity),
      mul_nonneg (sub_nonneg.mpr hs) (Real.sqrt_nonneg (p : ℝ))]
  have hsizeR : (2 : ℝ)^(p-1) < (p : ℝ)^(8*r) := by exact_mod_cast hsize
  have hsmall := Real.log_lt_log (by positivity) hsizeR
  rw [Real.log_pow, Real.log_pow, Nat.cast_sub (by omega : 1 ≤ p)] at hsmall
  push_cast at hsmall
  have hb := mul_le_mul_of_nonneg_left hlog (show 0 ≤ 8 * (r : ℝ) by positivity)
  have hc := mul_le_mul_of_nonneg_right hcoef (show 0 ≤ Real.log 2 by linarith)
  nlinarith [mul_pos (by linarith : 0 < (p : ℝ)/2-1)
      (by linarith : 0 < Real.log 2)]

#print axioms radical_exponent_cutoff

/-- A cyclic shift of the weighted product divides out precisely the
unweighted norm. Taking this norm to be a p-th power gives the descent
identity for the tied radicals. -/
theorem radical_weighted_cycle {M : Type*} [CommMonoid M]
    (g : ℕ → M) (n : ℕ) (h : g n = g 0) :
    (∏ i ∈ Finset.range n, g (i+1)^i) * (∏ i ∈ Finset.range n, g i) =
      g 0^n * (∏ i ∈ Finset.range n, g i^i) := by
  have aux (m : ℕ) :
      (∏ i ∈ Finset.range m, g (i+1)^i) * (∏ i ∈ Finset.range m, g (i+1)) =
        g m^m * (∏ i ∈ Finset.range m, g i^i) := by
    induction m with
    | zero => simp
    | succ m ih =>
      simp only [Finset.prod_range_succ, pow_succ]
      calc
        _ = ((∏ i ∈ Finset.range m, g (i+1)^i) * (∏ i ∈ Finset.range m, g (i+1))) *
            (g (m+1)^m * g (m+1)) := by ac_rfl
        _ = _ := by rw [ih]; ac_rfl
  have rot : (∏ i ∈ Finset.range n, g (i+1)) = ∏ i ∈ Finset.range n, g i := by
    cases n with
    | zero => simp
    | succ n =>
      rw [Finset.prod_range_succ, Finset.prod_range_succ' g, h]
  simpa only [rot, h] using aux n

/-- Exchanging the two signed p-th powers inverts the finite
dilogarithm argument. At -1 this forces vanishing in odd characteristic. -/
theorem radical_dilog_inversion {K : Type*} [Field K] (p : ℕ) (hp : (p : K) = 0)
    (z : K) (hz : z ≠ 0) :
    (∑ i ∈ Finset.Ico 1 p, z^i/(i : K)^2) =
      z^p * ∑ i ∈ Finset.Ico 1 p, (z⁻¹)^i/(i : K)^2 := by
  have h := Finset.sum_Ico_reflect (fun i : ℕ => z^i/(i : K)^2)
    1 (m := p) (n := p) (by omega)
  rw [show p+1-p = 1 by omega, show p+1-1 = p by omega] at h
  rw [← h, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have hle := (Finset.mem_Ico.mp hi).2.le
  have hpow : z^p * (z⁻¹)^i = z^(p-i) := by
    rw [inv_pow, ← div_eq_mul_inv]
    nth_rw 1 [← Nat.sub_add_cancel hle]
    rw [pow_add, mul_div_cancel_right₀ _ (pow_ne_zero i hz)]
  rw [Nat.cast_sub hle, hp, zero_sub, neg_sq, ← mul_div_assoc, hpow]

#print axioms radical_weighted_cycle
#print axioms radical_dilog_inversion

/-- On the line of simultaneous first-order lifts, each of the two
trace tests can forbid at most one value of the free coordinate. -/
theorem radical_trace_lift_count {K : Type*} [Field K] [Fintype K] [DecidableEq K]
    (a b rhs u₀ v₀ : K) (ha : a ≠ 0) (hb : b ≠ 0) :
    Fintype.card K - 2 ≤
      (Finset.univ.filter fun u : K => u ≠ u₀ ∧ (rhs - a*u)/b ≠ v₀).card := by
  let bad : Finset K := {u₀, (rhs - b*v₀)/a}
  have hbad : bad.card ≤ 2 := by
    dsimp [bad]
    exact (Finset.card_insert_le _ _).trans (by simp)
  have hsub : Finset.univ \ bad ⊆
      Finset.univ.filter (fun u : K => u ≠ u₀ ∧ (rhs - a*u)/b ≠ v₀) := by
    intro u hu
    have hn := (Finset.mem_sdiff.mp hu).2
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_univ _, fun h => hn (by simp [bad, h]), ?_⟩
    intro h
    have he : u = (rhs - b*v₀)/a := by
      apply (eq_div_iff ha).2
      linear_combination -(div_eq_iff hb).1 h
    exact hn (by simp [bad, he])
  have hc := Finset.card_le_card hsub
  rw [Finset.card_sdiff_of_subset (Finset.subset_univ bad), Finset.card_univ] at hc
  omega

/-- Rescaling an additive triple with two exact powers repairs all
three integer exponents while preserving its summand ratio. -/
theorem radical_scaled_power_sum {R : Type*} [CommSemiring R]
    (a b u v : R) (d e f h k : ℕ) (hH : a^d + b^e = u^f*v)
    (hk : f*k = d*e*h+1) :
    (a*v^(e*h))^d + (b*v^(d*h))^e = (u*v^k)^f := by
  simp only [mul_pow, ← pow_mul]
  rw [show e*h*d = d*e*h by ac_rfl, show d*h*e = d*e*h by ac_rfl,
      ← add_mul, hH, Nat.mul_comm k f, hk, pow_succ]
  ac_rfl

#print axioms radical_trace_lift_count
#print axioms radical_scaled_power_sum

/-- Normalizing the dyadic coefficient in Ribet's equation preserves an even
middle base in the exceptional residue one when the even valuation is at least three. -/
theorem frey_dyadic_coefficient {n p : ℕ} (hn : 3 ≤ n) (u : ℕ) :
    2^n * u^p = 2^(n%p) * (2^(n/p) * u)^p ∧
    (n%p = 1 → 2 ∣ 2^(n/p) * u) := by
  constructor
  · calc
      _ = 2^(n%p + (n/p)*p) * u^p := by rw [Nat.mul_comm (n/p) p, Nat.mod_add_div]
      _ = _ := by rw [pow_add, pow_mul, mul_pow, mul_assoc]
  · intro hk
    have hd : n/p ≠ 0 := by
      intro he
      have hn' := Nat.mod_add_div n p
      rw [hk, he, mul_zero, add_zero] at hn'
      omega
    exact dvd_mul_of_dvd_left (dvd_pow_self 2 hd) _

/-- The determinant-one part of the largest residual image dies in every
finite quotient of order prime to the characteristic. -/
theorem frey_sl2_prime_to_quotient (p : ℕ) [Fact p.Prime] {G : Type*} [Group G]
    [Finite G] (hG : ¬p ∣ Nat.card G)
    (f : Matrix.SpecialLinearGroup (Fin 2) (ZMod p) →* G)
    (A : Matrix.SpecialLinearGroup (Fin 2) (ZMod p)) : f A = 1 := by
  refine Matrix.SL2.transvection_induction (fun B => f B = 1) ?_ ?_ A
  · intro i j hij c
    let T (x : ZMod p) := Matrix.SpecialLinearGroup.transvection hij x
    have hpow (k : ℕ) : (T c)^k = T ((k : ZMod p)*c) := by
      induction k with
      | zero => simp [T]
      | succ k ih =>
        rw [pow_succ, ih, Nat.cast_succ, add_mul, one_mul]
        exact (Matrix.SpecialLinearGroup.transvection_add hij _ _).symm
    have hfp : (f (T c))^p = 1 := by rw [← map_pow, hpow]; simp [T]
    rcases (Nat.dvd_prime (Fact.out : p.Prime)).mp (orderOf_dvd_of_pow_eq_one hfp) with h | h
    · exact orderOf_eq_one_iff.mp h
    · exact (hG (h ▸ orderOf_dvd_natCard (f (T c)))).elim
  · intro B C hB hC
    simp [hB, hC]

/-- The four halves of a marked root use the square roots of its two differences. -/
theorem frey_four_division_chord {F : Type*} [CommRing F] (s t z : F) :
    z*(z+s^2)*(z+t^2) - ((s+t)*z)^2 = z*(z-s*t)^2 := by ring

/-- Once squarefree parts are pairwise coprime, a selected factor carrying
p in a product equal to p or p*q must have one of these two values. -/
theorem frey_squareclass_carrier {p q k : ℕ} (hp : p.Prime)
    (hq : q = 1 ∨ q.Prime) (hpk : p ∣ k) (hk : k ∣ p*q) :
    k = p ∨ k = p*q := by
  obtain ⟨v, rfl⟩ := hpk
  have hv : v ∣ q := Nat.dvd_of_mul_dvd_mul_left hp.pos hk
  have hv' : v = 1 ∨ v = q := by
    rcases hq with rfl | hq
    · exact Or.inl (Nat.dvd_one.mp hv)
    · exact (Nat.dvd_prime hq).mp hv
  rcases hv' with rfl | rfl <;> simp

#print axioms frey_dyadic_coefficient
#print axioms frey_sl2_prime_to_quotient
#print axioms frey_four_division_chord
#print axioms frey_squareclass_carrier

/-- Away from the two coefficient primes, the cyclotomic cofactor inherits
the full product of the original exponents wherever the linear factor is a unit. -/
theorem diagonal_prime_cofactor_multiplicity {l p d c z n a k : ℕ}
    (hl : l.Prime) (hp : p.Prime) (hl₂ : l ≠ 2) (hlp : l ≠ p)
    (hd : d ≠ 0) (hc : c ≠ 0) (hz : z ≠ 0) (hld : ¬ l ∣ d)
    (he : d*c = 2^n*p^a*z^k) : c.factorization l = k*z.factorization l := by
  have h₂ : ¬ l ∣ 2 := fun h => hl₂ ((Nat.prime_dvd_prime_iff_eq hl Nat.prime_two).mp h)
  have hₚ : ¬ l ∣ p := fun h => hlp ((Nat.prime_dvd_prime_iff_eq hl hp).mp h)
  have h₂n : 2^n ≠ 0 := pow_ne_zero _ (by decide : (2:ℕ) ≠ 0)
  have hpa : p^a ≠ 0 := pow_ne_zero _ hp.ne_zero
  have hv := congrArg (fun t : ℕ => t.factorization l) he
  simpa [Nat.factorization_mul hd hc,
    Nat.factorization_mul (mul_ne_zero h₂n hpa) (pow_ne_zero _ hz),
    Nat.factorization_mul h₂n hpa, Nat.factorization_pow,
    Nat.factorization_eq_zero_of_not_dvd hld, Nat.factorization_eq_zero_of_not_dvd h₂,
    Nat.factorization_eq_zero_of_not_dvd hₚ] using hv

/-- With only 2 besides p in the coefficient, its order f ≥ 3 gives
the reciprocal-order inequality of Bennett–Győry–Mignotte–Pintér for p ≥ 7. -/
theorem diagonal_prime_order_bound {p f : ℕ} (hp : 7 ≤ p) (hf : 3 ≤ f) :
    2*(p-1) ≤ (p-3)*f := by
  have h := Nat.mul_le_mul_left (p-3) hf
  omega

set_option maxRecDepth 4096 in
/-- The base-two Fermat quotient throughout the published joint
class-number and Bernoulli verification range. -/
theorem diagonal_prime_nonwieferich_below_350 :
    ∀ p : Fin 350, p.val.Prime → 5 ≤ p.val → 2^(p.val-1) % p.val^2 ≠ 1 := by decide +kernel

#print axioms diagonal_prime_cofactor_multiplicity
#print axioms diagonal_prime_order_bound
#print axioms diagonal_prime_nonwieferich_below_350

/-- At a removed prime the unit of the inverse Frey j-invariant depends
on one surviving summand and the unit of the vanishing term. -/
theorem frey_removed_prime_unit {F : Type*} [Field F] {x y : F} (w : F)
    (h₂ : (2 : F) ≠ 0) (hx : x ≠ 0) (hy : y = -x) :
    (x*y*w)^2 / (2^8*(x^2+x*y+y^2)^3) = (w/(16*x))^2 := by
  subst y
  have h₁₆ : (16:F) ≠ 0 := by
    rw [show (16:F) = 2^4 by norm_num]
    exact pow_ne_zero _ h₂
  rw [show x^2+x*(-x)+(-x)^2=x^2 by ring]
  field_simp [hx, h₂, h₁₆]
  ring

/-- Valuation at an actual odd witness detects exactly when the removed
prime's Kummer digit is already fixed by the equality of the two units. -/
theorem frey_removed_prime_span {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
    (w a b : V) (v : V →ₗ[F] F) (hw : v w = 0) (ha : v a ≠ 0) (hb : v b = 0) :
    (∃ t : F, w+a=t • (a-b)) ↔ w+b=0 := by
  constructor
  · rintro ⟨t, ht⟩
    have he : v a = t * v a := by simpa [hw, hb] using congrArg v ht
    have hz : (1-t)*v a = 0 := by linear_combination he
    have h₁ := sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right ha)
    rw [← h₁, one_smul] at ht
    calc
      w+b = (w+a)-(a-b) := by abel
      _ = 0 := sub_eq_zero.mpr ht
  · intro h
    refine ⟨1, ?_⟩
    have he : w = -b := eq_neg_of_add_eq_zero_left h
    simp [he, sub_eq_add_neg, add_comm]

#print axioms frey_removed_prime_unit
#print axioms frey_removed_prime_span

/-- The two binomials have a unique common root in the unit group of
any coefficient ring satisfying the primitive power relation. -/
theorem companion_common_root_iff {G : Type*} [CommGroup G] {r s : ℕ}
    (hrs : r.Coprime s) (x y : G) :
    (∃! z : G, z ^ s = x ∧ z ^ r = y) ↔ x ^ r = y ^ s := by
  constructor
  · rintro ⟨z, ⟨hx, hy⟩, _⟩
    rw [← hx, ← hy, ← pow_mul, ← pow_mul, Nat.mul_comm]
  · intro h
    obtain ⟨z, hx, hy⟩ := common_unit_parameter hrs h
    refine ⟨z, ⟨hx, hy⟩, ?_⟩
    rintro t ⟨hts, htr⟩
    have hr : (t / z) ^ r = 1 := by simp [div_pow, htr, hy]
    have hs : (t / z) ^ s = 1 := by simp [div_pow, hts, hx]
    have hd := Nat.dvd_gcd (orderOf_dvd_of_pow_eq_one hr) (orderOf_dvd_of_pow_eq_one hs)
    rw [hrs.gcd_eq_one] at hd
    exact div_eq_one.mp (orderOf_eq_one_iff.mp (Nat.dvd_one.mp hd))

/-- Additive exponents of Hilbert symbols on a full orbit sum to zero
if some permutation acts on their values by a nonidentity scalar. -/
theorem companion_symbol_orbit {F I : Type*} [Field F] [Fintype I]
    (a : I → F) (σ : Equiv.Perm I) {c : F} (hc : c ≠ 1)
    (h : ∀ i, a (σ i) = c * a i) : ∑ i, a i = 0 := by
  have he : (∑ i, a i) = c * ∑ i, a i := by
    calc
      _ = ∑ i, a (σ i) := (Equiv.sum_comp σ a).symm
      _ = _ := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl (fun i _ => h i)
  have hz : (1 - c) * (∑ i, a i) = 0 := by linear_combination he
  exact (mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr hc.symm)

#print axioms companion_common_root_iff
#print axioms companion_symbol_orbit

/-- Complex conjugation inverts cusp inertia and fixes every coefficient scalar.
Consequently a scalar power of a linear cusp matrix has square one. -/
theorem rational_cusp_scalar_square {G : Type*} [Group G] (c : G ≃* G) (T : G)
    (m : ℕ) (hinv : c T = T⁻¹) (hscalar : c (T ^ m) = T ^ m) :
    (T ^ m) ^ 2 = 1 := by
  rw [map_pow, hinv, inv_pow] at hscalar
  calc
    (T ^ m) ^ 2 = (T ^ m)⁻¹ * T ^ m := by
      rw [pow_two]
      exact congrArg (fun a => a * T ^ m) hscalar.symm
    _ = 1 := inv_mul_cancel _

/-- A nonreal eigenvalue of a rational quadratic with inverse roots
and integral trace strictly between −2 and 2 has the indicated projective order bound. -/
theorem rational_cusp_quadratic_ratio {F : Type*} [Field F] (z : F) (a : ℤ)
    (ha : -2 < a ∧ a < 2) (h : z ^ 2 - (a : F) * z + 1 = 0) :
    (z ^ 2) ^ 2 = 1 ∨ (z ^ 2) ^ 3 = 1 := by
  rcases (show a = -1 ∨ a = 0 ∨ a = 1 by omega) with rfl | rfl | rfl
  · right
    push_cast at h
    linear_combination (z - 1) * (z ^ 3 + 1) * h
  · left
    push_cast at h
    linear_combination (z ^ 2 - 1) * h
  · right
    push_cast at h
    linear_combination (z + 1) * (z ^ 3 - 1) * h

/-- After sorting three projective cusp orders in 1,2,3, one elliptic
cover has a ramification index divisible by the order at every cusp. -/
theorem rational_cusp_cover_indices : ∀ a b c : Fin 4, 0 < a → a ≤ b → b ≤ c →
    ((a : ℕ) ∣ 2 ∧ (b : ℕ) ∣ 4 ∧ (c : ℕ) ∣ 4) ∨
    ((a : ℕ) ∣ 3 ∧ (b : ℕ) ∣ 3 ∧ (c : ℕ) ∣ 3) ∨
    ((a : ℕ) ∣ 2 ∧ (b : ℕ) ∣ 6 ∧ (c : ℕ) ∣ 3) ∨
    ((a : ℕ) ∣ 2 ∧ (b : ℕ) ∣ 3 ∧ (c : ℕ) ∣ 6) := by decide

#print axioms rational_cusp_scalar_square
#print axioms rational_cusp_quadratic_ratio
#print axioms rational_cusp_cover_indices

/-- At a prime of any one term, the squared ratio of the two units detects
at least the valuation of that term. These are the three integer divisibilities. -/
theorem support_squared_differences (x y : ℤ) :
    x ∣ (x+y)^2-y^2 ∧ y ∣ (x+y)^2-x^2 ∧ x+y ∣ x^2-y^2 :=
  ⟨⟨x+2*y, by ring⟩, ⟨2*x+y, by ring⟩, ⟨x-y, by ring⟩⟩

/-- The prime multiplicities of an exact power contribute their common lower
bound at all but one prime, while retaining the full weighted mean. -/
theorem support_weighted_divisor_product {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (v w : ι → ℝ) {b : ℝ} (hb : 0 ≤ b)
    (hv : ∀ i ∈ S, b ≤ v i) (hw : ∀ i ∈ S, 0 ≤ w i) :
    b ^ (S.card - 1) * (∑ i ∈ S, v i * w i) ≤
      (∏ i ∈ S, v i) * ∑ i ∈ S, w i := by
  rw [Finset.mul_sum, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hp : b ^ (S.card - 1) ≤ ∏ j ∈ S.erase i, v j := calc
    _ = ∏ _j ∈ S.erase i, b := by simp [Finset.card_erase_of_mem hi]
    _ ≤ _ := Finset.prod_le_prod₀ (fun _ _ => hb)
      (fun j hj => hv j (Finset.mem_of_mem_erase hj))
  have h := mul_le_mul_of_nonneg_right hp (hb.trans (hv i hi))
  rw [Finset.prod_erase_mul S v hi] at h
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right h (hw i hi)

/-- Multiplying the local estimates retains the sum of their individual
numbers of generators, even when the prime support varies. -/
theorem support_local_divisor_product {ι : Type*} (S : Finset ι)
    (v q : ι → ℝ) (n : ι → ℕ) (t : ℝ) (hv : ∀ i ∈ S, 0 ≤ v i)
    (h : ∀ i ∈ S, v i ≤ q i * t ^ (n i + 1)) :
    (∏ i ∈ S, v i) ≤ (∏ i ∈ S, q i) * t ^ (∑ i ∈ S, (n i + 1)) := calc
  _ ≤ ∏ i ∈ S, (q i * t ^ (n i + 1)) := Finset.prod_le_prod₀ hv h
  _ = _ := by rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum]

/-- The uniform cutoff after cancellation of the positive support count. -/
theorem support_weight_height_cutoff {R T K η V : ℝ} {n : ℕ}
    (hR : 0 < R) (hT : 0 < T) (hK : 0 ≤ K) (hn : n ≠ 0)
    (hlo : R * (T ^ (1+η)) ^ n ≤ V) (hhi : V ≤ R * (K*T) ^ n) :
    T ^ η ≤ K := by
  rw [Real.rpow_add hT, Real.rpow_one] at hlo
  by_contra! h
  have hmul : K*T < T*T^η := by simpa [mul_comm K T] using mul_lt_mul_of_pos_left h hT
  have hp := pow_lt_pow_left₀ hmul (mul_nonneg hK hT.le) hn
  exact (not_lt_of_ge (hlo.trans hhi)) (mul_lt_mul_of_pos_left hp hR)

#print axioms support_squared_differences
#print axioms support_weighted_divisor_product
#print axioms support_local_divisor_product
#print axioms support_weight_height_cutoff

/-- Independent rational scalings of the two odd coordinates preserve the
superelliptic equation, with the displayed coefficient and multiplier. -/
theorem even_base_binomial_rescale {a c B α β : ℚ} {d e p : ℕ}
    (hα : α ≠ 0) (hβ : β ≠ 0) (h : a^d + c^e = B^p) :
    (a/α)^d - B^p/α^d = -(β^e/α^d) * (c/β)^e := by
  rw [div_pow, div_pow, ← h]
  field_simp [hα, hβ]
  ring

/-- Keeping the scaled point integral at a prime of the even base forces
its full original multiplicity into the constant coefficient there. -/
theorem even_base_binomial_valuation {q d p : ℕ} [Fact q.Prime] {a B α : ℚ}
    (ha : a ≠ 0) (hB : B ≠ 0) (hα : α ≠ 0)
    (hu : padicValRat q a = 0) (hx : 0 ≤ padicValRat q (a/α)) :
    (p : ℤ) * padicValRat q B ≤ padicValRat q (B^p/α^d) := by
  rw [padicValRat.div ha hα, hu, zero_sub] at hx
  rw [padicValRat.div (pow_ne_zero p hB) (pow_ne_zero d hα),
    padicValRat.pow, padicValRat.pow]
  have hsign := mul_nonpos_of_nonneg_of_nonpos (Int.natCast_nonneg d) (neg_nonneg.mp hx)
  omega

#print axioms even_base_binomial_rescale
#print axioms even_base_binomial_valuation

/-- The remaining prime logarithms in the power S-unit regulator absorb
the growing support count once each is at least 5/4. -/
theorem power_sunit_product_card {ι : Type*} (S : Finset ι) (f : ι → ℝ)
    (h : ∀ i ∈ S, 5/4 ≤ f i) :
    1 + (S.card : ℝ)/4 ≤ ∏ i ∈ S, f i := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    have hfi := h i (Finset.mem_insert_self i T)
    have ht := ih (fun j hj => h j (Finset.mem_insert_of_mem hj))
    have hmul := mul_le_mul hfi ht (by positivity : 0 ≤ 1 + (T.card : ℝ)/4)
      (by linarith : 0 ≤ f i)
    rw [Finset.prod_insert hi, Finset.card_insert_of_notMem hi, Nat.cast_add, Nat.cast_one]
    linarith [show 0 ≤ (T.card : ℝ) by positivity]

#print axioms power_sunit_product_card

/-- Removing a common m-th power from the isolated term gives the signed
diagonal curve for the two remaining labels. -/
theorem primitive_count_scaled_equation {a b w D σ τ : ℚ} {r s i j m : ℕ}
    (hw : w ≠ 0) (hi : i*r = m) (hj : j*s = m)
    (h : σ*a^r + τ*b^s = D*w^m) :
    σ*(a/w^i)^r + τ*(b/w^j)^s = D := by
  calc
    _ = (σ*a^r + τ*b^s) / w^m := by
      simp only [div_pow, ← pow_mul, hi, hj, add_div, mul_div_assoc]
    _ = D := by rw [h, mul_div_cancel_right₀ _ (pow_ne_zero _ hw)]

/-- Equality of the scaled rational coordinates, after cross multiplication,
recovers the common denominator root and the original numerator. -/
theorem primitive_count_coordinate_injective {a b w v i : ℕ}
    (hw : 0 < w) (hi : i ≠ 0) (ha : a.Coprime w) (hb : b.Coprime v)
    (h : a*v^i = b*w^i) : w = v ∧ a = b := by
  have hdiv {c d k l : ℕ} (hc : c.Coprime k) (he : c*l^i = d*k^i) :
      k^i ∣ l^i := by
    apply (hc.pow_right i).symm.dvd_of_dvd_mul_left
    rw [he]
    exact dvd_mul_left _ _
  have hroot : w = v := Nat.pow_left_injective hi
    (Nat.dvd_antisymm (hdiv ha h) (hdiv hb h.symm))
  subst v
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right (pow_pos hw _) h⟩

/-- A polynomial count in a base is absorbed by the threshold on its
exponent.  The integer k specifies the target slope 1/k. -/
theorem primitive_count_exponent_cutoff {z H E k p : ℕ}
    (hz : 0 < z) (hp : k*(E+1) ≤ p) (hH : z^p ≤ H) :
    (z^(E+1))^k ≤ H := by
  rw [← pow_mul, Nat.mul_comm (E+1) k]
  exact (Nat.pow_le_pow_right hz hp).trans hH

#print axioms primitive_count_scaled_equation
#print axioms primitive_count_coordinate_injective
#print axioms primitive_count_exponent_cutoff

/-- Two exceptional points on a scaling orbit cannot pay the ramification
cost of a nonconstant map.  Here c is 1 - 1/v. -/
theorem amplification_scaling_orbit {d c j : ℚ} (hj : 0 < j) (hc : c < 1)
    (hd : 2 ≤ d * c) (hrh : c * (d * j - 2) ≤ 2 * j - 2) : False := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) hj.le]

/-- Allowing d exceptional points instead forces the binary map to be linear
when the ramification cost per degree exceeds two. -/
theorem amplification_binary_degree {d c j : ℚ} (hj : 1 ≤ j) (hd : 2 < d * c)
    (hrh : c * (d * j - d) ≤ 2 * j - 2) : j = 1 := by
  by_contra hne
  have hpos : 0 < j - 1 := sub_pos.mpr (lt_of_le_of_ne hj (Ne.symm hne))
  nlinarith [mul_pos (sub_pos.mpr hd) hpos]

/-- On the cyclic curve for a tied input exponent, the weight of a
substitution is strictly less than two as soon as d exceeds six. -/
theorem amplification_tied_weight {d c h : ℚ} (hd : 6 < d) (hc : 2 / 3 ≤ c)
    (hrh : h * (d * c - 2) ≤ d - 2) : h < 2 := by
  by_contra! hh
  have hdc : (2 / 3 : ℚ) * d ≤ d * c := by
    nlinarith [mul_nonneg (show 0 ≤ d by linarith) (sub_nonneg.mpr hc)]
  have hpos : 0 ≤ d * c - 2 := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hh) hpos]

#print axioms amplification_scaling_orbit
#print axioms amplification_binary_degree
#print axioms amplification_tied_weight

/-- Modulo q the rational eigencharacter factors through the quotient by I
exactly when every value it takes on I is divisible by q. -/
theorem full_level_kernel_factors {T : Type*} [CommRing T] (I : Ideal T)
    (f : T →+* ℤ) (q : ℕ) :
    (∀ t ∈ I, (q : ℤ) ∣ f t) ↔
    ∃ φ : (T ⧸ I) →+* ZMod q, ∀ t, φ (Ideal.Quotient.mk I t) = (f t : ZMod q) := by
  constructor
  · intro h
    refine ⟨Ideal.Quotient.lift I ((Int.castRingHom (ZMod q)).comp f) ?_, fun _ => rfl⟩
    intro t ht
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd (f t) q).2 (h t ht)
  · rintro ⟨φ, hφ⟩ t ht
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd (f t) q).1
    rw [← hφ, Ideal.Quotient.eq_zero_iff_mem.mpr ht, map_zero]

#print axioms full_level_kernel_factors

/-- With even term b^w and odd-term product O, the valuation exceptional at w
puts w in O. The two reciprocity hypotheses then apply to the actual primes
w on the odd side and 2,p in the even root. -/
theorem singleton_even_prime_switch {p w b O : ℕ} (hp : p.Prime) (hw : w.Prime)
    (hb : b ≠ 0) (hO : O ≠ 0) (hex : ¬ w ∣ (b^w * O).factorization w)
    (h2 : 2 ∣ b^w) (hpe : p ∣ b^w)
    (hpr : ∀ q : ℕ, q.Prime → q ∣ O → q^(p-1) ≡ 1 [MOD p^2])
    (hwr : ∀ q : ℕ, q.Prime → q ∣ b → q^(w-1) ≡ 1 [MOD w^2]) :
    w ∣ O ∧ 2^(w-1) ≡ 1 [MOD w^2] ∧
    w^(p-1) ≡ 1 [MOD p^2] ∧ p^(w-1) ≡ 1 [MOD w^2] := by
  have hwO : w ∣ O := by
    by_contra h
    apply hex
    simp [Nat.factorization_mul (pow_ne_zero _ hb) hO, Nat.factorization_pow,
      Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, Nat.factorization_eq_zero_of_not_dvd h]
  exact ⟨hwO, hwr 2 Nat.prime_two (Nat.prime_two.dvd_of_dvd_pow h2),
    hpr w hw hwO, hwr p hp (hp.dvd_of_dvd_pow hpe)⟩

set_option maxRecDepth 8192 in
/-- Up to the first base-two Wieferich prime, the reverse reciprocity
condition fails for every smaller eligible prime. -/
theorem singleton_wieferich_through_1093 :
    Nat.Prime 1093 ∧ 2^1092 % 1093^2 = 1 ∧
    ∀ p : Fin 1093, p.val.Prime → 5 ≤ p.val →
      2^(p.val-1) % p.val^2 ≠ 1 ∧ p.val^1092 % 1093^2 ≠ 1 := by decide +kernel

#print axioms singleton_even_prime_switch
#print axioms singleton_wieferich_through_1093

/-- The two rational factors of the Euler equation interchange and invert
under (t,x) ↦ (1/t,tx). -/
theorem exact_trace_euler_swap {F : Type*} [Field F] {t x : F}
    (ht : t ≠ 0) (hx : x ≠ 0) (h₁ : 1 - x ≠ 0) (h₂ : 1 - t*x ≠ 0) :
    (t*x*(1-t⁻¹*(t*x))/(1-t*x)) * ((1-t*x)/(t*x*(1-x))) = 1 ∧
    ((1-t⁻¹*(t*x))/(t⁻¹*(t*x)*(1-t*x))) * (x*(1-t*x)/(1-x)) = 1 := by
  have h : t⁻¹*(t*x) = x := by simp [ht]
  have h₂' : 1 - x*t ≠ 0 := by simpa only [mul_comm x t] using h₂
  rw [h]
  constructor <;> field_simp [h₂']

/-- At exact trace two the determinant fixes the product of the two
off-diagonal digits, including its sign. -/
theorem exact_trace_adjacent_digits {R : Type*} [CommRing R] [IsDomain R]
    {a b c k s : R} (hk : k ≠ 0)
    (h : (1+k*a)*(1-k*a)-b*(k*c) = 1+k*s) :
    b*c + k*a^2 = -s := by
  have hz : k*(b*c + k*a^2 + s) = 0 := by linear_combination -h
  have hzero := (mul_eq_zero.mp hz).resolve_left hk
  linear_combination hzero

#print axioms exact_trace_euler_swap
#print axioms exact_trace_adjacent_digits

/-- On a rank-two lattice, identity modulo p upgrades the trace congruence
to a congruence modulo p². -/
theorem joint_frobenius_trace_square {R : Type*} [CommRing R] (p : R)
    (C : Matrix (Fin 2) (Fin 2) R) :
    1 + (1 + p • C).det - (1 + p • C).trace = p^2 * C.det := by
  simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two, smul_eq_mul]
  ring

/-- For p = 2n+1 ≥ 5, the optimal residue q=1+pk (mod p²) has k=n. -/
theorem joint_frobenius_largest_digit {n k : ℤ} (hn : 2 ≤ n) :
    min (2+(2*n+1)*k) ((2*n+1)^2-(2+(2*n+1)*k)) ≤ 2+(2*n+1)*n ∧
    min (2+(2*n+1)*n) ((2*n+1)^2-(2+(2*n+1)*n)) = 2+(2*n+1)*n := by
  have hp : 0 ≤ 2*n+1 := by omega
  constructor
  · by_cases hk : k ≤ n
    · exact (min_le_left _ _).trans (by nlinarith [mul_nonneg hp (sub_nonneg.mpr hk)])
    · have hk' : n+1 ≤ k := by omega
      exact (min_le_right _ _).trans (by nlinarith [mul_nonneg hp (sub_nonneg.mpr hk')])
  · apply min_eq_left
    nlinarith

#print axioms joint_frobenius_trace_square
#print axioms joint_frobenius_largest_digit

/-- In plane Fermat coordinates the dual isogeny is
(-4uv, 4(u³-v³)). These identities clear the two Weierstrass denominators. -/
theorem fermat_dual_plane_coordinates {R : Type*} [CommRing R] (u v : R) :
    let n := u^3 + v^3
    let k := u^2 - u*v + v^2
    let x := 12*k
    let y := 36*k*(u-v)
    y^2 = x^3 - 432*n^2 ∧
    x^3 - 1728*n^2 = 9*x^2*(-4*u*v) ∧
    y*(x^3 + 3456*n^2) = 27*x^3*(4*(u^3-v^3)) := by
  dsimp
  repeat' apply And.intro
  all_goals ring

/-- When neither summand nor their sum is divisible by three, write X=Y+3k.
These factorizations determine the exact common content at three. -/
theorem fermat_denominator_at_three {R : Type*} [CommRing R] (Y k : R) :
    let X := Y + 3*k
    X^2 + X*Y + Y^2 = 3*(Y^2 + 3*k*Y + 3*k^2) ∧
    (X-Y)*(2*X+Y)*(X+2*Y) = 27*k*(Y+2*k)*(Y+k) := by
  dsimp
  constructor <;> ring

#print axioms fermat_dual_plane_coordinates
#print axioms fermat_denominator_at_three

/-- Even p times the sixth power of a nonunit root lies below the full
cubic denominator when the p-th power is at most the height. -/
theorem cubic_denominator_scaled_sixth {X Y b p : ℕ} (hx : 0 < X)
    (hb : 2 ≤ b) (hp : 5 ≤ p) (h : b ^ p ≤ X + Y) :
    p * b ^ 6 < X ^ 2 + X * Y + Y ^ 2 := by
  have two_bound (k : ℕ) : 2 * (5 + k) ≤ 2 ^ (4 + k) := by
    induction k with
    | zero => decide
    | succ k ih =>
      rw [Nat.add_succ 4 k, pow_succ]
      omega
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hp
  have hpow : 2 * (5 + k) ≤ b ^ (4 + 2*k) := calc
    _ ≤ 2 ^ (4 + k) := two_bound k
    _ ≤ b ^ (4 + k) := Nat.pow_le_pow_left hb _
    _ ≤ b ^ (4 + 2*k) := Nat.pow_le_pow_right (by omega) (by omega)
  have hsize : 2 * ((5 + k) * b ^ 6) ≤ (X + Y) ^ 2 := calc
    _ = (2 * (5 + k)) * b ^ 6 := by ring
    _ ≤ b ^ (4 + 2*k) * b ^ 6 := Nat.mul_le_mul_right _ hpow
    _ = (b ^ (5 + k)) ^ 2 := by rw [← pow_add, ← pow_mul, show 4 + 2*k + 6 = (5+k)*2 by omega]
    _ ≤ _ := Nat.pow_le_pow_left h 2
  have hgap : (X + Y) ^ 2 < 2 * (X ^ 2 + X * Y + Y ^ 2) := by
    nlinarith [show 0 < X^2 from Nat.pow_pos hx, Nat.zero_le (Y^2)]
  omega

/-- At a transferred label, a compatible integral representative whose
power is below G would identify two distinct original terms. -/
theorem cubic_denominator_no_short_root {X Y U Z c m p : ℕ}
    (hx : 0 < X) (hy : 0 < Y) (hp : 5 ≤ p)
    (hu : U ^ p ≤ X + Y) (hz : Z ≤ X + Y) (hne : U ^ p ≠ Z)
    (η : ZMod (X^2 + X*Y + Y^2)) (hη : η ^ 6 = 1)
    (hroot : ((c ^ m : ℕ) : ZMod (X^2 + X*Y + Y^2)) = η * (U : ZMod _))
    (htarget : c ^ (m*p) ≡ Z [MOD X^2 + X*Y + Y^2]) :
    X^2 + X*Y + Y^2 ≤ c ^ (m*p) := by
  have hG : X+Y < X^2 + X*Y + Y^2 := by
    have hxx : X ≤ X^2 := by simpa [sq] using Nat.mul_le_mul_left X hx
    have hyy : Y ≤ Y^2 := by simpa [sq] using Nat.mul_le_mul_left Y hy
    have hxy := Nat.mul_pos hx hy
    omega
  have small (b : ℕ) (h : b^p ≤ X+Y) : b^6 < X^2 + X*Y + Y^2 := by
    by_cases hb : 2 ≤ b
    · exact lt_of_le_of_lt (Nat.le_mul_of_pos_left _ (by omega : 0 < p))
        (cubic_denominator_scaled_sixth hx hb hp h)
    · interval_cases b <;> norm_num <;> omega
  apply Nat.le_of_not_gt
  intro hshort
  have hcz : (c^m)^p = Z := by
    rw [← pow_mul]
    exact htarget.eq_of_lt_of_lt hshort (lt_of_le_of_lt hz hG)
  have hcong : (c^m)^6 ≡ U^6 [MOD X^2 + X*Y + Y^2] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_pow (c^m), Nat.cast_pow U, hroot, mul_pow, hη, one_mul]
  have hsame : c^m = U := Nat.pow_left_injective (by decide : 6 ≠ 0)
    (hcong.eq_of_lt_of_lt (small _ (hcz.le.trans hz)) (small _ hu))
  exact hne (hsame ▸ hcz)

#print axioms cubic_denominator_scaled_sixth
#print axioms cubic_denominator_no_short_root

/-- With equal companion cubic characters, the Tate digit is the negative
of the character on the cube root of 4ab. -/
theorem cube_frobenius_digit :
    ∀ t x y : ZMod 3, x = y → -2 * (4*t + x) = -(2*t + x + y) := by
  decide +kernel

/-- For a determinant-one, trace-two matrix M, the left side tests whether
M U(-h) is in Q₈. The right side gives the conjugates of U(h) by a
determinant-one matrix with first column (v,w), including h = 0. -/
theorem cube_frobenius_quaternion_coset :
    ∀ a b c d h : ZMod 3, a*d - b*c = 1 → a+d = 2 →
      (((a = 1 ∧ b = h ∧ c = 0 ∧ d = 1) ∨ a+d-h*c = 0) ↔
        ∃ v w : ZMod 3, (v ≠ 0 ∨ w ≠ 0) ∧
          a = 1-h*v*w ∧ b = h*v^2 ∧ c = -h*w^2 ∧ d = 1+h*v*w) := by
  decide +kernel

#print axioms cube_frobenius_digit
#print axioms cube_frobenius_quaternion_coset

/-- Combine the norm divisibilities from every denominator valuation of
both Catalan roots into the exact divisor of the field degree. -/
theorem catalan_joint_norm_degree {ι : Type*} (S : Finset ι) (v : ι → ℕ)
    {k m D : ℕ} (hn : 0 < k.lcm m) :
    k.lcm m / Nat.gcd (k.lcm m) (S.gcd v) ∣ D ↔
      ∀ ℓ ∈ S, k ∣ v ℓ * D ∧ m ∣ v ℓ * D := by
  rw [Nat.div_dvd_iff_dvd_mul (Nat.gcd_dvd_left _ _) (Nat.gcd_pos_of_pos_left _ hn),
    Nat.dvd_gcd_mul_iff_dvd_mul]
  have hg : (S.gcd fun ℓ => v ℓ * D) = S.gcd v * D := by
    simp [Finset.gcd_mul_right]
  rw [← hg, Finset.dvd_gcd_iff]
  simp only [Nat.lcm_dvd_iff]

/-- A prime label missing from the gcd of the multiplicities remains in
the degree of the joint root field. -/
theorem catalan_unabsorbed_prime {p n b : ℕ} (hp : p.Prime) (hn : p ∣ n)
    (hb : ¬p ∣ b) : p ∣ n / n.gcd b := by
  have h : p ∣ (n / n.gcd b) * n.gcd b := by
    rwa [Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)]
  exact (hp.dvd_mul.mp h).resolve_right fun hd => hb (hd.trans (Nat.gcd_dvd_right _ _))

#print axioms catalan_joint_norm_degree
#print axioms catalan_unabsorbed_prime

/-- Combine the real loss and all small-prime contributions at their actual weights. -/
theorem moving_prime_log_loss {ι : Type*} (S : Finset ι) (mass weight : ι → ℝ)
    {arch cost totalWeight : ℝ} (hc : 0 ≤ cost) (ha : arch ≤ cost)
    (hp : ∀ i ∈ S, mass i ≤ cost * weight i) (hw : ∑ i ∈ S, weight i ≤ totalWeight) :
    arch + ∑ i ∈ S, mass i ≤ cost * (1 + totalWeight) := by
  calc
    _ ≤ cost + ∑ i ∈ S, cost * weight i := add_le_add ha (Finset.sum_le_sum hp)
    _ = cost + cost * ∑ i ∈ S, weight i := by rw [Finset.mul_sum]
    _ ≤ cost * (1 + totalWeight) := by
      rw [mul_add, mul_one]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hw hc)

/-- For t = w⁸ and y⁴ ≤ t, the combined error is at most 500/y
after dividing by t. -/
theorem moving_prime_fourth_root_bound {y w : ℝ} (hy : 1 ≤ y) (hw : 1 ≤ w)
    (hyw : y ≤ w^2) : y * (1 + 4*y^2) * (10 + Real.log (w^8))^2 ≤ 500*w^8 := by
  have hy0 : 0 ≤ y := by linarith
  have hw0 : 0 < w := by linarith
  have hpow : 1 ≤ w^8 := one_le_pow₀ hw
  have hl : 0 ≤ 10 + Real.log (w^8) := by
    linarith [Real.log_nonneg hpow]
  have hlog : 10 + Real.log (w^8) ≤ 10*w := by
    rw [Real.log_pow]
    norm_num only [Nat.cast_ofNat]
    linarith [Real.log_le_sub_one_of_pos hw0]
  have hmass : y * (1 + 4*y^2) ≤ 5*y^3 := calc
    _ ≤ y * (5*y^2) := mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg (y-1)]) hy0
    _ = _ := by ring
  calc
    _ ≤ (5*y^3) * (10*w)^2 :=
      mul_le_mul hmass (pow_le_pow_left₀ hl hlog 2) (sq_nonneg _) (by positivity)
    _ ≤ (5*(w^2)^3) * (10*w)^2 := by
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hy0 hyw 3) (by norm_num)) (sq_nonneg _)
    _ = _ := by ring

/-- The individual lower bounds at larger cutoffs add at a common smaller cutoff. -/
theorem moving_prime_common_cutoff {ι γ : Type*} (I : Finset ι) (primes : ι → Finset γ)
    (size : γ → ℝ) (mass : ι → γ → ℝ) (cutoff : ι → ℝ) {y lower : ℝ}
    (hy : ∀ i ∈ I, y ≤ cutoff i) (hm : ∀ i ∈ I, ∀ q ∈ primes i, 0 ≤ mass i q)
    (h : ∀ i ∈ I, lower ≤ ∑ q ∈ (primes i).filter (fun q => cutoff i < size q), mass i q) :
    (I.card : ℝ) * lower ≤ ∑ i ∈ I, ∑ q ∈ (primes i).filter (fun q => y < size q), mass i q := by
  calc
    _ = ∑ _i ∈ I, lower := by simp
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i hi
      apply (h i hi).trans (Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_)
      · intro q hq
        obtain ⟨hqmem, hqcut⟩ := Finset.mem_filter.mp hq
        exact Finset.mem_filter.mpr ⟨hqmem, lt_of_le_of_lt (hy i hi) hqcut⟩
      · intro q hq _
        exact hm i hi q (Finset.mem_filter.mp hq).1

#print axioms moving_prime_log_loss
#print axioms moving_prime_fourth_root_bound
#print axioms moving_prime_common_cutoff

/-- The size ceiling on a base multiplicity prevents cancellation modulo p
for any companion label prime to p. Here D is the logarithm of the divisor. -/
theorem retained_prime_valuation_ceiling {p a v : ℕ} (hp : p.Prime) (ha : ¬p ∣ a)
    (hv : 0 < v) {h L D : ℝ} (hh : h ≤ (a : ℝ)) (hD : 0 ≤ D)
    (hsize : (a : ℝ) * v * D ≤ L) (hcut : L < (p : ℝ) * h * D) :
    v < p ∧ ¬p ∣ a*v := by
  have hlt : v < p := by
    by_contra! hge
    have hprod := mul_le_mul hh (show (p : ℝ) ≤ v by exact_mod_cast hge)
      (Nat.cast_nonneg p) (Nat.cast_nonneg a)
    have := mul_le_mul_of_nonneg_right hprod hD
    nlinarith only [hsize, hcut, this]
  exact ⟨hlt, fun hd => hlt.not_ge (Nat.le_of_dvd hv ((hp.dvd_mul.mp hd).resolve_left ha))⟩

/-- A pure dyadic even term bounds p times the smaller different label when
the odd terms have exponents p and a. The quantities x and y are their base logs. -/
theorem retained_prime_dyadic_threshold {L p a h x y : ℝ}
    (hL : 0 < L) (hp : 0 < p) (ha : 0 < a) (hy : 0 ≤ y) (hh : h ≤ a)
    (hxL : p*x ≤ L) (hyL : a*y ≤ L) (hdyadic : L < 10000*x*y) :
    p*h < 10000*L := by
  by_contra! hbad
  have hpa := hbad.trans (mul_le_mul_of_nonneg_left hh hp.le)
  have hprod := mul_le_mul hxL hyL (mul_nonneg ha.le hy) hL.le
  nlinarith only [mul_le_mul_of_nonneg_right hpa hL.le, hprod,
    mul_lt_mul_of_pos_right hdyadic (mul_pos hp ha)]

/-- For either sign of z, the p-th cyclotomic cofactor loses exactly one
factor of p when p divides the linear factor, and zero otherwise. -/
theorem retained_prime_signed_cofactor {p : ℕ} (hp : p.Prime) (ho : Odd p)
    {x z : ℤ} (hunit : (p : ℤ) ∣ x-z → ¬(p : ℤ) ∣ x) :
    emultiplicity (p : ℤ) (∑ i ∈ Finset.range p, x^i * z^(p-1-i)) =
      if (p : ℤ) ∣ x-z then 1 else 0 := by
  split_ifs with h
  · exact emultiplicity_geom_sum₂_eq_one (Nat.prime_iff_prime_int.mp hp) ho h (hunit h)
  · apply emultiplicity_eq_zero.mpr
    intro hQ
    have hpow : (p : ℤ) ∣ x^p-z^p := by
      rw [← geom_sum₂_mul]
      exact dvd_mul_of_dvd_left hQ _
    let : Fact p.Prime := ⟨hp⟩
    apply h
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd (x-z) p).mp
    simpa only [Int.cast_sub, Int.cast_pow, ZMod.pow_card] using
      (ZMod.intCast_zmod_eq_zero_iff_dvd (x^p-z^p) p).mpr hpow

/-- In the repeated-label case write p = w². Removing the linear factor
and the possible factor p costs at most 4/w of the logarithmic height. -/
theorem retained_prime_cofactor_log_loss {w L : ℝ} (hw : 1 ≤ w)
    (hL : w^2 * Real.log 2 ≤ L) : 1/w^2 + Real.log (2*w^2)/L ≤ 4/w := by
  have hw0 : 0 < w := by linarith
  have htwo : (1:ℝ)/2 < Real.log 2 := by linarith [Real.log_two_gt_d9]
  have hpos : 0 < Real.log 2 := by linarith
  have hden : 0 < w^2 * Real.log 2 := mul_pos (sq_pos_of_pos hw0) hpos
  have hl : 0 ≤ Real.log (2*w^2) := Real.log_nonneg (by nlinarith [sq_nonneg (w-1)])
  have hcoef : 2*Real.log 2 + 2*Real.log w ≤ 4*w*Real.log 2 := by
    nlinarith only [Real.log_le_sub_one_of_pos hw0, hpos,
      mul_nonneg (sub_nonneg.mpr hw) (sub_nonneg.mpr htwo.le)]
  calc
    _ ≤ 1/w^2 + Real.log (2*w^2)/(w^2*Real.log 2) :=
      add_le_add le_rfl (div_le_div_of_nonneg_left hl hden hL)
    _ = (2*Real.log 2 + 2*Real.log w)/(w^2*Real.log 2) := by
      rw [Real.log_mul (by norm_num) (pow_ne_zero 2 hw0.ne'), Real.log_pow]
      field_simp [hw0.ne', hpos.ne']
      ring
    _ ≤ (4*w*Real.log 2)/(w^2*Real.log 2) := (div_le_div_iff_of_pos_right hden).mpr hcoef
    _ = 4/w := by field_simp [hw0.ne', hpos.ne']

#print axioms retained_prime_valuation_ceiling
#print axioms retained_prime_dyadic_threshold
#print axioms retained_prime_signed_cofactor
#print axioms retained_prime_cofactor_log_loss

/-- The same signed relative difference controls both shifts by 2 and
the ratio of the summands. Here t = (X-Y)/(X+Y). -/
theorem close_summand_logs {t : ℝ} (ht : |t| ≤ 1/2) :
    |Real.log (1+t)| ≤ 2*|t| ∧ |Real.log (1-t)| ≤ 2*|t| ∧
      |Real.log ((1+t)/(1-t))| ≤ 4*|t| := by
  have one (v : ℝ) (hv : |v| ≤ 1/2) : |Real.log (1+v)| ≤ 2*|v| := by
    have hhalf : 1/2 ≤ 1+v := by linarith [(abs_le.mp hv).1]
    have hz : 0 < 1+v := by linarith
    have hlow := Real.log_le_sub_one_of_pos (inv_pos.mpr hz)
    rw [Real.log_inv] at hlow
    have hfrac : (1+v)⁻¹-1 ≤ 2*|v| := by
      rw [sub_le_iff_le_add, inv_eq_one_div, div_le_iff₀ hz]
      nlinarith [mul_nonneg (abs_nonneg v) (show 0 ≤ 2*(1+v)-1 by linarith),
        neg_abs_le v]
    apply abs_le.mpr
    constructor
    · linarith
    · linarith [Real.log_le_sub_one_of_pos hz, le_abs_self v, abs_nonneg v]
  have hplus := one t ht
  have hminus : |Real.log (1-t)| ≤ 2*|t| := by
    simpa [sub_eq_add_neg] using one (-t) (by simpa using ht)
  refine ⟨hplus, hminus, ?_⟩
  rw [Real.log_div (by linarith [(abs_le.mp ht).1]) (by linarith [(abs_le.mp ht).2])]
  have htriangle := abs_add_le (Real.log (1+t)) (-Real.log (1-t))
  rw [← sub_eq_add_neg, abs_neg] at htriangle
  linarith

/-- The reduced coefficient d replaces n in the three-logarithm bound.
P and Q are the original modified heights, g the height of Q_base/P_base^j. -/
theorem shifted_exponent_parameter {P Q g L n m d : ℝ}
    (hp : 1 ≤ P) (hq : 1 ≤ Q) (hg : Q ≤ g) (hd : 0 ≤ d) (hdn : d ≤ n)
    (hn : n*P ≤ 2*L) (hm : m*Q ≤ 2*L) :
    max 3 (max (d+1/P) (d/g+m/P)) ≤ max (3+d) (4*(L/(P*Q))) := by
  have hp' : 0 < P := by linarith
  have hq' : 0 < Q := by linarith
  refine max_le ((by linarith : 3 ≤ 3+d).trans (le_max_left _ _)) (max_le ?_ ?_)
  · apply le_trans _ (le_max_left _ _)
    linarith [(div_le_one hp').mpr hp]
  · apply le_trans _ (le_max_right _ _)
    calc
      d/g+m/P ≤ d/Q+m/P := add_le_add (div_le_div_of_nonneg_left hd hq' hg) le_rfl
      _ = (d*P+m*Q)/(P*Q) := by field_simp
      _ ≤ (4*L)/(P*Q) := by
        apply div_le_div_of_nonneg_right _ (le_of_lt (mul_pos hp' hq'))
        linarith [mul_le_mul_of_nonneg_right hdn hp'.le]
      _ = _ := by ring

/-- Absorb the height-dependent alternative in the sharpened coefficient
parameter, keeping the dependence on the absolute exponent remainder. -/
theorem exponent_remainder_log_cutoff {x a d : ℝ} (hx : 0 < x) (ha : 1 ≤ a)
    (hd : 0 ≤ d) (h : x ≤ a*Real.log (max (3+d) (4*x))) :
    x ≤ 16*a^2*(1+Real.log (3+d)) := by
  have ha0 : 0 ≤ a := by linarith
  have hlog := Real.log_nonneg (by linarith : 1 ≤ 3+d)
  rcases le_total (4*x) (3+d) with hb | hb
  · rw [max_eq_left hb] at h
    nlinarith [mul_nonneg hlog (show 0 ≤ 16*a^2-a by nlinarith [sq_nonneg (a-1)])]
  · rw [max_eq_right hb] at h
    have hs := Real.sq_sqrt hx.le
    have hroot := Real.sqrt_pos.mpr hx
    have hlogx : Real.log (4*x) ≤ 4*Real.sqrt x := by
      rw [show 4*x = (2*Real.sqrt x)^2 by nlinarith only [hs], Real.log_pow]
      norm_num
      linarith [Real.log_le_sub_one_of_pos (by positivity : 0 < 2*Real.sqrt x)]
    have hbound := h.trans (mul_le_mul_of_nonneg_left hlogx ha0)
    have hs' : Real.sqrt x ≤ 4*a := by
      by_contra! hbad
      nlinarith only [mul_pos hroot (sub_pos.mpr hbad), hs, hbound]
    nlinarith only [mul_self_le_mul_self hroot.le hs', hs, mul_nonneg (sq_nonneg a) hlog]

#print axioms close_summand_logs
#print axioms shifted_exponent_parameter
#print axioms exponent_remainder_log_cutoff

/-- One signed inverse and exact addition determine the other two differences. -/
theorem inverse_unit_differences {q a X Y H δ : ℤ}
    (hsum : X + Y = H) (hinv : q * X - a * H = δ) :
    q * Y - (q - a) * H = -δ ∧ (q - a) * X - a * Y = δ := by
  constructor
  · linear_combination q * hsum - hinv
  · linear_combination hinv - a * hsum

/-- Recover the full height from either summand in a unit difference. -/
theorem inverse_unit_height {q a T H δ : ℤ} (ha : 1 ≤ a) (hH : 0 ≤ H)
    (hδ : -1 ≤ δ) (h : q * T - a * H = δ) : H ≤ q * T + 1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) hH]

/-- The binomial used in the superelliptic bound has nonzero derivative
at each of its roots, over any field of characteristic zero. -/
theorem inverse_binomial_root_simple {K : Type*} [Field K] [CharZero K]
    {c δ z : K} {k : ℕ} (hk : 0 < k) (hδ : δ ≠ 0) (hr : c * z ^ k = δ) :
    (k : K) * c * z ^ (k - 1) ≠ 0 := by
  have hc : c ≠ 0 := by
    intro hz
    exact hδ (by simpa [hz] using hr.symm)
  have hz : z ≠ 0 := by
    intro h
    exact hδ (by simpa [h, zero_pow hk.ne'] using hr.symm)
  exact mul_ne_zero (mul_ne_zero (Nat.cast_ne_zero.mpr hk.ne') hc) (pow_ne_zero _ hz)

/-- The height of the two integer roots has cancelled from the common-exponent bound. -/
theorem inverse_shared_exponent_cutoff {k U : ℝ} (hk : 2 ≤ k)
    (h : k - 1 ≤ 2520 * U * Real.sqrt k) : k ≤ (5040 * U)^2 := by
  have hpos : 0 < Real.sqrt k := Real.sqrt_pos.mpr (by linarith)
  have hs := Real.sq_sqrt (show 0 ≤ k by linarith)
  have hmid : k ≤ 5040 * U * Real.sqrt k := by linarith
  have hroot : Real.sqrt k ≤ 5040 * U := by
    by_contra! hbad
    nlinarith only [mul_pos hpos (sub_pos.mpr hbad), hs, hmid]
  nlinarith only [mul_self_le_mul_self hpos.le hroot, hs]

#print axioms inverse_unit_differences
#print axioms inverse_unit_height
#print axioms inverse_binomial_root_simple
#print axioms inverse_shared_exponent_cutoff

/-- Recover a coordinate radical from two powers with a Bézout identity. -/
theorem cubic_radical_bezout {G : Type*} [Group G] (g : G) {n h : ℕ} {i j : ℤ}
    (hbez : (n : ℤ) * i + (h : ℤ) * j = 1) : (g ^ n) ^ i * (g ^ h) ^ j = g := by
  calc
    _ = g ^ ((n : ℤ) * i + (h : ℤ) * j) := by
      simp only [zpow_add, zpow_mul, zpow_natCast]
    _ = g := by rw [hbez, zpow_one]

/-- The three coordinate subgroups generate the whole product, even with shared orders. -/
theorem cubic_coordinate_inertia_generates {A B C : Type*} [Group A] [Group B] [Group C]
    (S : Subgroup (A × B × C)) (hx : ∀ a : A, (a, 1, 1) ∈ S)
    (hy : ∀ b : B, (1, b, 1) ∈ S) (hz : ∀ c : C, (1, 1, c) ∈ S) : S = ⊤ := by
  apply top_unique
  rintro ⟨a, b, c⟩ _
  have h := S.mul_mem (S.mul_mem (hx a) (hy b)) (hz c)
  change (a * 1 * 1, 1 * b * 1, 1 * 1 * c) ∈ S at h
  simpa only [mul_one, one_mul] using h

#print axioms cubic_radical_bezout
#print axioms cubic_coordinate_inertia_generates

/-- For odd fourth powers, reduction at two eliminates their sum and
leaves just the coefficients one and nine in their difference. -/
theorem fourth_remainder_odd_terms :
    (∀ a : ZMod 16, (2*a+1)^4 = 1) ∧
    (∀ j : Fin 4, 1 + (3 : ZMod 8)^j.val ≠ 0 ∧
      ((3 : ZMod 8)^j.val = 1 ↔ j.val = 0 ∨ j.val = 2)) := by decide

/-- For coefficient nine either difference has residue eight modulo sixteen.
The sign putting the pure fourth power on the right fails modulo three. -/
theorem fourth_remainder_nine_signs :
    (∀ i : Fin 4, ∀ y : ZMod 16,
      ((2 : ZMod 16)^i.val * y^4 = 9-1 ∨ (2 : ZMod 16)^i.val * y^4 = 1-9) →
      i.val = 3 ∧ y^4 = 1) ∧
    (∀ x y z : ZMod 3, y ≠ 0 → x^4 ≠ 9*z^4 + 8*y^4) := by decide

/-- Nine cannot carry any of the permitted Beal exponents. -/
theorem nine_not_higher_power (a d : ℕ) (hd : 3 ≤ d) : a^d ≠ 9 := by
  intro h
  have he := congrArg (fun n : ℕ => n.factorization 3) h
  have h9 : (9 : ℕ).factorization 3 = 2 := by
    rw [show (9 : ℕ) = 3^2 by decide, Nat.factorization_pow, Finsupp.smul_apply,
      smul_eq_mul, Nat.prime_three.factorization_self, mul_one]
  simp only [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, h9] at he
  have hdiv : d ∣ 2 := ⟨a.factorization 3, he.symm⟩
  have := Nat.le_of_dvd (by decide : 0 < 2) hdiv
  omega

#print axioms fourth_remainder_odd_terms
#print axioms fourth_remainder_nine_signs
#print axioms nine_not_higher_power

/-- Divide a signed binary quartic by the fourth power of the supported denominator. -/
theorem quartic_outside_normalize {K : Type*} [Field K] (a b c x y v w : K)
    (hv : v ≠ 0) (h : a*x^4 + b*y^4 = c*(v*w)^4) :
    a*(x/v)^4 + b*(y/v)^4 = c*w^4 := by
  field_simp [hv]
  linear_combination h

/-- Bound the original height from the two numerators, including a difference chart. -/
theorem quartic_outside_height_recovery {a b x y M H : ℕ}
    (ha : a ≤ M) (hb : b ≤ M) (hH : H ≤ a*x^4 + b*y^4) :
    H ≤ 2*M*(max x y)^4 := by
  calc
    H ≤ a*x^4 + b*y^4 := hH
    _ ≤ M*(max x y)^4 + M*(max x y)^4 :=
      Nat.add_le_add (Nat.mul_le_mul ha (Nat.pow_le_pow_left (le_max_left x y) 4))
        (Nat.mul_le_mul hb (Nat.pow_le_pow_left (le_max_right x y) 4))
    _ = 2*M*(max x y)^4 := by ring

/-- At an outside prime an odd label and the extracted fourth root have linked valuations. -/
theorem quartic_outside_multiplicities {d a b : ℕ} (hc : Nat.Coprime 4 d)
    (h : d*a = 4*b) : ∃ k, a = 4*k ∧ b = d*k := by
  have h4 : 4 ∣ a := hc.dvd_of_dvd_mul_left ⟨b, h⟩
  obtain ⟨k, hk⟩ := h4
  refine ⟨k, hk, Nat.eq_of_mul_eq_mul_left (by decide : 0 < 4) ?_⟩
  rw [← h, hk]
  ring

#print axioms quartic_outside_normalize
#print axioms quartic_outside_height_recovery
#print axioms quartic_outside_multiplicities

/-- The signed cube equation from the two coprime factors at coefficient nine. -/
theorem odd_term_witness_cube_descent {a b t : ℤ} (ha : 0 < a) (hb : 0 < b)
    (ht : 0 < t) (hs : a^6 + 3*t^2 = 4*b^6) : a = b ∧ t = a^3 := by
  have he : (a^3+t)^3 + (a^3-t)^3 = (2*a*b^2)^3 := by
    linear_combination 2*a^3 * hs
  have hz : a^3-t = 0 := by
    by_contra hn
    exact (fermatLastTheoremFor_iff_int.mp fermatLastTheoremThree) _ _ _
      (by positivity) hn (by positivity) he
  have ht' : t = a^3 := by omega
  rw [ht'] at hs
  have heq : a^6 = b^6 := by linarith only [show 4*a^6 = 4*b^6 by linear_combination hs]
  refine ⟨?_, ht'⟩
  rcases lt_trichotomy a b with h | h | h
  · exact (ne_of_lt (pow_lt_pow_left₀ h ha.le (by decide : 6 ≠ 0)) heq).elim
  · exact h
  · exact (ne_of_lt (pow_lt_pow_left₀ h hb.le (by decide : 6 ≠ 0)) heq.symm).elim

/-- The coprime positive factors of the even cube must both equal one. -/
theorem odd_term_witness_coprime_factors {F G t y : ℕ} (hF : 0 < F) (hG : 0 < G)
    (ht : 0 < t) (hc : F.Coprime G) (hcube : F*G = y^3)
    (hs : F^2 + 3*t^2 = 4*G^2) : F = 1 ∧ G = 1 := by
  obtain ⟨a, ha⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hc.gcd_eq_one) hcube
  obtain ⟨b, hb⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hc.symm.gcd_eq_one)
    (mul_comm F G ▸ hcube)
  have ha0 : 0 < a := Nat.pos_of_ne_zero (fun h => by simp [ha, h] at hF)
  have hb0 : 0 < b := Nat.pos_of_ne_zero (fun h => by simp [hb, h] at hG)
  have hh : a^6 + 3*t^2 = 4*b^6 := by simpa [ha, hb, ← pow_mul] using hs
  have he := odd_term_witness_cube_descent (a := (a : ℤ)) (b := (b : ℤ)) (t := (t : ℤ))
    (by exact_mod_cast ha0) (by exact_mod_cast hb0) (by exact_mod_cast ht) (by exact_mod_cast hh)
  have hab : a = b := by exact_mod_cast he.1
  have hFG : F = G := by rw [ha, hb, hab]
  have h1 : F = 1 := by simpa [← hFG] using hc.gcd_eq_one
  exact ⟨h1, hFG.symm.trans h1⟩

/-- In the coordinate based at a rational two-torsion point, the duplication
numerator is a square after multiplying by the squared tangent denominator. -/
theorem frey_quadratic_witness_duplication {R : Type*} [CommRing R] (x a b : R) :
    (3*x^2+2*a*x+b)^2 - 4*(a+2*x)*(x*(x^2+a*x+b)) = (x^2-b)^2 := by ring

/-- The rational point above the root with square differences has the claimed
ordinate and vanishing duplication numerator. -/
theorem frey_quadratic_witness_four_point {R : Type*} [CommRing R] (u v : R) :
    (u*v*(u+v))^2 = (u*v)*(u*v+u^2)*(u*v+v^2) ∧
    (u*v)^2 - u^2*v^2 = 0 := by constructor <;> ring

#print axioms odd_term_witness_cube_descent
#print axioms odd_term_witness_coprime_factors
#print axioms frey_quadratic_witness_duplication
#print axioms frey_quadratic_witness_four_point

/-- A simple prime of the reduced odd base has the exact original multiplicity. -/
theorem ramified_retained_simple_prime {t l a p d : ℕ}
    (ht : t.factorization l = 1) (ha : a.Prime) (hp : p.Prime)
    (hne : p ≠ a) (h5 : 5 ≤ p) (hd : d = 1 ∨ d = 2) :
    ((t^d)^a).factorization l = d*a ∧ ¬ p ∣ d*a := by
  constructor
  · simp [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, ht, Nat.mul_comm]
  · intro h
    rcases hp.dvd_mul.mp h with h | h
    · have hd0 : 0 < d := by omega
      have := Nat.le_of_dvd hd0 h
      omega
    · exact hne ((Nat.prime_dvd_prime_iff_eq hp ha).mp h)

/-- Neither possible ramified multiplicity can come from an odd fourth power. -/
theorem ramified_retained_fourth_mask {v d j p : ℕ} (hd : d = 1 ∨ d = 2)
    (hv : v = d*(2*j+1)) (ht : 4 ∣ v ∨ p ∣ v) : p ∣ v := by
  rcases ht with ⟨k, hk⟩ | h
  · rcases hd with rfl | rfl <;> omega
  · exact h

/-- The two radical margins when the even term is the cube in (3,5,7). -/
theorem ramified_retained_radical_margins :
    (103/78 - (1/5 + 2/3 + 2/7) = (153/910 : ℚ)) ∧
    (103/78 - (1/7 + 2/3 + 2/5) = (101/910 : ℚ)) ∧
    5 < (80*153/910 : ℚ) ∧ 4 < (80*101/910 : ℚ) ∧
    21 < (2:ℕ)^5 ∧ 15 < (2:ℕ)^4 := by norm_num

#print axioms ramified_retained_simple_prime
#print axioms ramified_retained_fourth_mask
#print axioms ramified_retained_radical_margins

/-- The signed diagonal-cubic identity underlying the covariant discriminant. -/
theorem fixed_cube_product_covariant {R : Type*} [CommRing R] (a b x y : R) :
    4*(3*a*b*x*y)^3 + 27*(a*b*(a*x^3-b*y^3))^2 =
      27*(a*b)^2*(a*x^3+b*y^3)^2 := by ring

/-- The coordinates before the integral change to the tabulated Mordell model. -/
theorem fixed_cube_product_marked_point {a b c x y w : ℚ} (hw : w ≠ 0)
    (hs : a*x^3 + b*y^3 = c*w^3) :
    (a*b*(a*x^3-b*y^3)/w^3)^2 = 4*(-(a*b*x*y)/w^2)^3 + (a*b*c)^2 := by
  have hc : c = (a*x^3+b*y^3)/w^3 := (eq_div_iff (pow_ne_zero 3 hw)).2 hs.symm
  rw [hc]
  field_simp
  ring

/-- An occupied cube-free coefficient forces depth three at large exponent. -/
theorem fixed_cube_product_forced_depth {e h j k : ℕ} (he : 9 ≤ e)
    (hj : 0 < j) (hh : h ≤ 2) (hv : e*j = h+3*k) : 3 ≤ k := by
  have hle : e ≤ e*j := by simpa using Nat.mul_le_mul_left e hj
  omega

#print axioms fixed_cube_product_covariant
#print axioms fixed_cube_product_marked_point
#print axioms fixed_cube_product_forced_depth

/-- A signed primitive split cubic with coefficient two or four has 3-adic
valuation exactly one on its term with coefficient three. -/
theorem split_cube_product_three_unit {d u v w : ℤ} (hd : d = 2 ∨ d = 4)
    (hu : ¬ 3 ∣ u) (hs : d*u^3 + 3*v^3 + w^3 = 0) : ¬ 3 ∣ v := by
  rintro ⟨t, rfl⟩
  have hunit : 3 * (u : ZMod 9) ≠ 0 := by
    intro h
    have h9 : (9 : ℤ) ∣ 3*u := (ZMod.intCast_zmod_eq_zero_iff_dvd (3*u) 9).mp
      (by push_cast; exact h)
    omega
  have hc := congrArg (fun z : ℤ => (z : ZMod 9)) hs
  push_cast at hc
  have hz : ∀ b : ZMod 9, 3*(3*b)^3 = 0 := by decide
  rw [hz, add_zero] at hc
  have hres : ∀ a b : ZMod 9, 3*a ≠ 0 →
      (2*a^3+b^3 ≠ 0 ∧ 4*a^3+b^3 ≠ 0) := by decide
  rcases hd with rfl | rfl
  · exact (hres _ _ hunit).1 (by simpa using hc)
  · exact (hres _ _ hunit).2 (by simpa using hc)

/-- The chord through the first signed chart and (0,abc/2) gives the next
chart on the same Mordell model. -/
theorem split_cube_product_chart_chord {a b c u v w : ℚ} (hu : u ≠ 0) (hv : v ≠ 0)
    (hs : a*u^3 + b*v^3 + c*w^3 = 0) :
    let x₀ := -b*c*v*w/u^2
    let y₀ := -b*c*(b*v^3-c*w^3)/(2*u^3)
    let x₁ := -c*a*w*u/v^2
    let y₁ := -c*a*(c*w^3-a*u^3)/(2*v^3)
    let m := -c*w^2/(u*v)
    y₀-a*b*c/2 = m*x₀ ∧ m^2-x₀ = x₁ ∧ -(a*b*c/2)-m*x₁ = y₁ := by
  have ha : a = -(b*v^3+c*w^3)/u^3 := (eq_div_iff (pow_ne_zero 3 hu)).2 (by linarith)
  dsimp
  rw [ha]
  refine ⟨?_, ?_, ?_⟩ <;> field_simp <;> ring

#print axioms split_cube_product_three_unit
#print axioms split_cube_product_chart_chord

/-- The companion cube retains its prescribed original power at every prime. -/
theorem fixed_companion_power_parameter {R : Type*} [CommMonoid R] (a u : R)
    {i r m : ℕ} (hi : i*3+1 = m*r) : a*(a^i*u^r)^3 = (a^m*u^3)^r := by
  calc
    a*(a^i*u^r)^3 = a^(i*3+1)*u^(r*3) := by
      rw [mul_pow, ← pow_mul, ← pow_mul, pow_succ]
      ac_rfl
    _ = (a^m*u^3)^r := by rw [mul_pow, ← pow_mul, ← pow_mul, hi, Nat.mul_comm r 3]

/-- Integral change of variables over a cube root of two at the dyadic place. -/
theorem fixed_companion_dyadic_model {R : Type*} [CommRing R] (π d A X Y : R)
    (hπ : π^3 = 2) :
    (π^3*Y+d)^2-((π^2*X)^3+(π^4*A)*(π^2*X)+d^2) =
      π^6*(Y^2+d*Y-X^3-A*X) := by
  linear_combination -(π^3*d*Y)*hπ

/-- Translation by a root of the reference cubic and rescaling at three. -/
theorem fixed_companion_triadic_model {R : Type*} [CommRing R] (π α A D X Y : R) :
    (π^3*Y)^2-((π^2*X+α)^3+A*(π^2*X+α)+D) =
    π^6*(Y^2-X^3)-3*α*π^4*X^2-(3*α^2+A)*π^2*X-(α^3+A*α+D) := by ring

#print axioms fixed_companion_power_parameter
#print axioms fixed_companion_dyadic_model
#print axioms fixed_companion_triadic_model

/-- The depth of the normalized binomial is read on its actual two coordinates. -/
theorem norm_one_binomial_difference {K : Type*} [Field K] (u v : K)
    (h : u^3 + v^3 ≠ 0) :
    ((u+v)^3/(u^3+v^3)-1)*(u^2-u*v+v^2) = 3*u*v := by
  field_simp
  ring

/-- When the two units cancel modulo three, their quadratic cofactor has
exactly one rational factor three. The second factor reduces to v². -/
theorem norm_one_triadic_cofactor {R : Type*} [CommRing R] (v w : R) :
    (3*w-v)^2-(3*w-v)*v+v^2 = 3*(v^2-3*v*w+3*w^2) := by ring

/-- Bézout recovers a common scalar when the normalized cube is a power. -/
theorem norm_one_bezout_scalar {G : Type*} [CommGroup G] (u v d : G)
    (p i j : ℤ) (hbez : 3*i+p*j = 1) (h : u^(3:ℤ) = d*v^p) :
    u = d^i*(v^i*u^j)^p := by
  calc
    u = u^(3*i+p*j) := by rw [hbez, zpow_one]
    _ = (u^(3:ℤ))^i*(u^p)^j := by simp only [zpow_add, zpow_mul]
    _ = d^i*(v^i*u^j)^p := by
      rw [h, mul_zpow, mul_zpow]
      simp only [← zpow_mul]
      rw [Int.mul_comm p i, Int.mul_comm p j]
      ac_rfl

#print axioms norm_one_binomial_difference
#print axioms norm_one_triadic_cofactor
#print axioms norm_one_bezout_scalar

/-- The two j-invariants from the same signed sum satisfy this relation. -/
theorem cubic_target_classical_j {K : Type*} [Field K] (x y : K)
    (hx : x ≠ 0) (hy : y ≠ 0) (hs : x + y ≠ 0) :
    27 * (256 * (x^2+x*y+y^2)^3 / (x^2*y^2*(x+y)^2)) *
        (6912*x*y/(x+y)^2)^2 = (6912 - 6912*x*y/(x+y)^2)^3 := by
  field_simp [hx, hy, hs]
  ring

/-- An integral congruence between two good traces at their own prime
is an equality once the two Hasse intervals have combined width below p. -/
theorem cubic_target_equal_hasse_traces {p a b : ℤ} (hp : 16 < p)
    (ha : a^2 ≤ 4*p) (hb : b^2 ≤ 4*p) (hd : p ∣ a-b) : a = b := by
  obtain ⟨k, hk⟩ := hd
  by_contra hab
  have hk0 : k ≠ 0 := by
    intro heq
    rw [heq, mul_zero] at hk
    omega
  have hk1 : 1 ≤ k^2 := by
    have := sq_pos_of_ne_zero hk0
    omega
  have hlarge : p^2 ≤ (a-b)^2 := by
    rw [hk, mul_pow]
    nlinarith only [mul_nonneg (sq_nonneg p) (show 0 ≤ k^2-1 by omega)]
  nlinarith only [hlarge, ha, hb, sq_nonneg (a+b),
    mul_pos (show 0 < p by omega) (show 0 < p-16 by omega)]

/-- Trace discriminant of an Eisenstein integer u + v ζ₃. -/
theorem cubic_target_eisenstein_discriminant (u v : ℤ) :
    (2*u-v)^2 - 4*(u^2-u*v+v^2) = -3*v^2 := by ring

#print axioms cubic_target_classical_j
#print axioms cubic_target_equal_hasse_traces
#print axioms cubic_target_eisenstein_discriminant

/-- A simple prime of a base with prime label at least five survives both power removals. -/
theorem common_power_free_simple {U q p : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p)
    (hq : U.factorization q = 1) :
    (U^p).factorization q = p ∧ ¬ 3 ∣ p ∧ ¬ 4 ∣ p := by
  refine ⟨by simp [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, hq], ?_, ?_⟩
  · intro h
    have := (Nat.prime_dvd_prime_iff_eq (by decide : Nat.Prime 3) hp).mp h
    omega
  · intro h
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp
      (dvd_trans (by decide : 2 ∣ 4) h)
    omega

/-- The gap at the eleven-labelled base uses the support outside 66 twice. -/
theorem common_power_free_eleven {d s U H : ℕ} (hd : d ≤ 66) (hs : 5 ≤ s)
    (hU : d*s^2 ≤ U) (hH : U^11 ≤ H) : (d*s)^13 ≤ H := by
  have hds : d^2 ≤ s^9 := calc
    d^2 ≤ 66^2 := Nat.pow_le_pow_left hd _
    _ ≤ 5^9 := by decide
    _ ≤ s^9 := Nat.pow_le_pow_left hs _
  calc
    (d*s)^13 = d^11*s^13*d^2 := by ring
    _ ≤ d^11*s^13*s^9 := Nat.mul_le_mul_left _ hds
    _ = (d*s^2)^11 := by ring
    _ ≤ U^11 := Nat.pow_le_pow_left hU _
    _ ≤ H := hH

/-- Numerical margins for a simple prime, including the unbounded two-cube row. -/
theorem common_power_free_margins :
    8 < (80*101/910 : ℚ) ∧ 210 < (2:ℕ)^8 ∧
    (103/156 - (1/3+1/4) : ℚ) = 1/13 ∧ (66:ℕ)^13 < 2^80 ∧
    (103/78 - (1/11+2/3+2/4) : ℚ) = 9/143 ∧
    (3/2 * (103/78 - 2/3) : ℚ) = 51/52 ∧
    (51/52 - 49/50 : ℚ) = 1/1300 := by norm_num

/-- The coprime cofactor pair when the quadratic cofactor is three times a square. -/
theorem common_power_free_cube_pair (x y v : ℤ) :
    3*((2*v-(x-y))*(2*v+(x-y))) =
      (x+y)^2 + 4*(3*v^2-(x^2-x*y+y^2)) := by ring

#print axioms common_power_free_simple
#print axioms common_power_free_eleven
#print axioms common_power_free_margins
#print axioms common_power_free_cube_pair

/-- Number of affine points on y² = x³ + 3 b x − 2 a over F₇. -/
def mixedFreyAffineSeven (a b : Fin 7) : ℕ :=
  ((List.range 7).map fun x =>
    ((List.range 7).filter fun y =>
      y^2 % 7 == (x^3 + 3*b.val*x + 5*a.val) % 7).length).sum

set_option maxRecDepth 8192 in
/-- For a square parameter at good reduction, the trace at seven cannot be minus one. -/
theorem mixed_fourth_trace_seven : ∀ u b : Fin 7,
    u^4 + b^3 ≠ 0 → mixedFreyAffineSeven (u^2) b ≠ 8 := by decide

/-- The signed factors of a difference with quartic coefficient four. -/
theorem mixed_fourth_difference (z x : ℤ) :
    (z^2 + 2*x^2)*(z^2 - 2*x^2) = z^4 - 4*x^4 ∧
    (z^2 + 2*x^2) - (z^2 - 2*x^2) = (2*x)^2 := by
  constructor <;> ring

#print axioms mixed_fourth_trace_seven
#print axioms mixed_fourth_difference

/-- The second coordinate of (d + √(d²−1))(x + y√(d²−1))². -/
theorem odd_neighbors_pell_factor (d x y : ℤ) :
    x^2 + (d^2-1)*y^2 + 2*d*x*y = (x + d*y - y)*(x + d*y + y) := by ring

/-- Two coprime nonunit factors cannot be supported on one prime. -/
theorem odd_neighbors_two_factors {a b t j : ℕ}
    (ha : 1 < a) (hb : 1 < b) (hab : a.Coprime b) (ht : t.Prime) :
    ¬ a*b ∣ t^j := by
  intro h
  have forced : ∀ n : ℕ, 1 < n → n ∣ a*b → t ∣ n := by
    intro n hn hd
    obtain ⟨l, hl, hln⟩ := Nat.exists_prime_and_dvd (by omega : n ≠ 1)
    have hlt := hl.dvd_of_dvd_pow (hln.trans (hd.trans h))
    exact (Nat.prime_dvd_prime_iff_eq hl ht).mp hlt ▸ hln
  exact ht.not_dvd_one (hab.gcd_eq_one ▸ Nat.dvd_gcd
    (forced a ha (dvd_mul_right a b)) (forced b hb (dvd_mul_left b a)))

/-- If both cube bases are units at three, one signed odd root has valuation one. -/
theorem odd_neighbors_cube_units : ∀ u v : Fin 9, u.val % 3 ≠ 0 → v.val % 3 ≠ 0 →
    let plus := (v.val^3 + 2*u.val^3) % 9
    let minus := (v.val^3 + 7*u.val^3) % 9
    plus = 3 ∨ plus = 6 ∨ minus = 3 ∨ minus = 6 := by decide

/-- At the even half four, neither odd root can be a square. -/
theorem odd_neighbors_four : ∀ v x : Fin 16, v.val % 2 = 1 →
    (v.val^4 + 4) % 16 ≠ x.val^2 % 16 ∧ (v.val^4 + 12) % 16 ≠ x.val^2 % 16 := by
  decide

/-- Both additive orderings of the doubled even half have smaller height. -/
theorem odd_neighbors_double_descent {D O : ℕ} (hO : 0 < O) (hc : 2 < O+D) :
    let a := max O D - min O D
    (a + 2*D = O+D ∨ a + (O+D) = 2*D) ∧ max (O+D) (2*D) < (O+D)^2 := by
  dsimp
  constructor
  · rcases le_total O D with h | h
    · right
      rw [max_eq_right h, min_eq_left h]
      omega
    · left
      rw [max_eq_left h, min_eq_right h]
      omega
  · have h := Nat.mul_lt_mul_of_pos_right hc (by omega : 0 < O+D)
    rw [pow_two]
    omega

#print axioms odd_neighbors_pell_factor
#print axioms odd_neighbors_two_factors
#print axioms odd_neighbors_cube_units
#print axioms odd_neighbors_four
#print axioms odd_neighbors_double_descent

/-- A signed cubic character row is the difference of the two companion sums. -/
theorem cube_partition_signed_row {ι : Type*} (s : Finset ι) (w f : ι → ZMod 3)
    (i : ZMod 3) :
    (∑ t ∈ s, w t * (f t - i)) =
      (∑ t ∈ s, if f t = i+1 then w t else 0) -
      (∑ t ∈ s, if f t = i-1 then w t else 0) := by
  have colors : ∀ a b : ZMod 3, a-b =
      (if a = b+1 then 1 else 0) - (if a = b-1 then 1 else 0) := by decide
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro t _
  rw [colors (f t) i]
  split_ifs <;> ring

/-- A row with one nonzero off-diagonal weight forces the two primes onto one term. -/
theorem cube_partition_one_weight {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (w f : ι → ZMod 3) {q t : ι} (ht : t ∈ s) (hw : w t ≠ 0)
    (hzero : ∀ j ∈ s, j ≠ t → w j = 0)
    (hr : (∑ j ∈ s, w j * (f j - f q)) = 0) : f t = f q := by
  rw [Finset.sum_eq_single_of_mem t ht (fun j hj h => by rw [hzero j hj h, zero_mul])] at hr
  exact sub_eq_zero.mp ((mul_eq_zero.mp hr).resolve_left hw)

/-- Integral scaling of a marked abscissa removes the coefficient in its denominator. -/
theorem cube_partition_dilation {A d z : ℚ} (e : ℕ) (hd : d ≠ 0) (hz : z ≠ 0) :
    d^2 * (A / (d*z^e)^2) = A / (z^e)^2 := by
  field_simp

#print axioms cube_partition_signed_row
#print axioms cube_partition_one_weight
#print axioms cube_partition_dilation

/-- The three signed linear factors read from a pair of complex cubic conjugates. -/
theorem cubic_unit_three_forms (u v z : ℂ) (hz : z^2 + z + 1 = 0) :
    (u + z*v) - (u + z^2*v) = (z-z^2)*v ∧
    (u + z^2*v) - z*(u + z*v) = (1-z)*u ∧
    (u+v) + z*(u + z*v) + z^2*(u + z^2*v) = 0 := by
  refine ⟨by ring, by ring, ?_⟩
  linear_combination (u + v*(z^2-z+1)) * hz

/-- Centering the unit exponent controls the moving logarithmic height. -/
theorem cubic_unit_centered_height {p U h w g k : ℝ} (hp : 0 < p) (hg : 0 ≤ g)
    (hk : |k| ≤ p/2) (hw : p*w ≤ 3*h + |k| * g) (hh : 3*h ≤ 2*p*U) :
    w ≤ 2*U + g/2 := by
  by_contra! hbad
  nlinarith only [hw, hh, mul_le_mul_of_nonneg_right hk hg, mul_pos hp (sub_pos.mpr hbad)]

/-- An exponent cutoff when one term loses a fixed share of the logarithmic height. -/
theorem cubic_unit_deficit_cutoff {p δ C : ℝ} (hp : 0 < p) (hd : 0 < δ)
    (hC : 0 ≤ C) (h : δ*p ≤ C*Real.log (2*p)) : p ≤ 8*(C/δ)^2 := by
  have ht : 0 < 2*p := by positivity
  have hlog := Real.log_le_sub_one_of_pos (Real.sqrt_pos.2 ht)
  rw [Real.log_sqrt ht.le] at hlog
  have h' : δ*p ≤ C*(2*Real.sqrt (2*p)) :=
    h.trans (mul_le_mul_of_nonneg_left (by linarith) hC)
  have hsq : p*δ^2 ≤ 8*C^2 := by
    apply le_of_mul_le_mul_left (a := p) _ hp
    calc p*(p*δ^2) = (δ*p)*(δ*p) := by ring
         _ ≤ (C*(2*Real.sqrt (2*p)))*(C*(2*Real.sqrt (2*p))) :=
           mul_self_le_mul_self (mul_nonneg hd.le hp.le) h'
         _ = (4*C^2)*(Real.sqrt (2*p))^2 := by ring
         _ = p*(8*C^2) := by rw [Real.sq_sqrt ht.le]; ring
  rw [div_pow, ← mul_div_assoc]
  exact (le_div_iff₀ (sq_pos_of_pos hd)).mpr hsq

#print axioms cubic_unit_three_forms
#print axioms cubic_unit_centered_height
#print axioms cubic_unit_deficit_cutoff

end Beal
