import Mathlib.NumberTheory.FLT.Three
import Mathlib.NumberTheory.FLT.Four
import Mathlib.NumberTheory.Multiplicity
import Mathlib.FieldTheory.Finite.Basic

/-!
# Partial results on Beal's conjecture

The unrestricted statement is the proposition `Beal.Conjecture`.
For a shared odd prime exponent q, write the summands as u^q and v^q. In a
primitive solution the cofactor (u^q + v^q)/(u + v) exceeds the right base c.
A prime shared by the cofactor and u + v can only be q and occurs just once in
the cofactor. A different prime r must therefore divide the cofactor. The
residue -u/v modulo r has order q, forcing r to be 1 modulo 2q.

A separate modular argument covers all positive bases at most six for every
choice of exponents greater than two. Local witnesses describe the limits of fixed
moduli and of sieving the Frey parameter over a residue field.
The last section checks the ramification count for rational changes of parameter
and the height implication used in the reduction to large radical quality.

Check on len with Lean 4.36.0 and mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842.

    ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < Beal.lean
-/

namespace Beal

def CommonPrime (a b c : ℕ) : Prop :=
  ∃ p : ℕ, p.Prime ∧ p ∣ a ∧ p ∣ b ∧ p ∣ c

def Conjecture : Prop :=
  ∀ a b c x y z : ℕ, 0 < a → 0 < b → 0 < c → 2 < x → 2 < y → 2 < z →
    a ^ x + b ^ y = c ^ z → CommonPrime a b c

/-- A prime shared by the summands' bases must also divide the right-hand base. -/
theorem commonPrime_iff {a b c x y z : ℕ} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : a ^ x + b ^ y = c ^ z) : CommonPrime a b c ↔ ¬a.Coprime b := by
  constructor
  · rintro ⟨p, hp, ha, hb, _⟩
    exact Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, ha, hb⟩
  · intro hab
    obtain ⟨p, hp, ha, hb⟩ := Nat.Prime.not_coprime_iff_dvd.mp hab
    refine ⟨p, hp, ha, hb, hp.dvd_of_dvd_pow (n := z) ?_⟩
    rw [← h]
    exact dvd_add (ha.trans (dvd_pow_self a hx)) (hb.trans (dvd_pow_self b hy))

def ReducedExponent (n : ℕ) : Prop := n = 4 ∨ n.Prime ∧ Odd n

private theorem ReducedExponent.gt_two {n : ℕ} (hn : ReducedExponent n) : 2 < n := by
  rcases hn with rfl | ⟨hp, k, hk⟩
  · decide
  · have := hp.two_le
    omega

private theorem reduced_divisor {n : ℕ} (hn : 2 < n) : ∃ d, ReducedExponent d ∧ d ∣ n := by
  obtain h | ⟨p, hp, hd, ho⟩ := Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt hn
  · exact ⟨4, Or.inl rfl, h⟩
  · exact ⟨p, Or.inr ⟨hp, ho⟩, hd⟩

/-- The order of the three exponents and the possibility of a unit base are preserved. -/
theorem conjecture_iff_reduced : Conjecture ↔
    ∀ a b c p q r : ℕ, 0 < a → 0 < b → 0 < c →
      ReducedExponent p → ReducedExponent q → ReducedExponent r →
      a.Coprime b → a ^ p + b ^ q ≠ c ^ r := by
  constructor
  · intro h a b c p q r ha hb hc hp hq hr hab eqn
    have hcommon := h a b c p q r ha hb hc hp.gt_two hq.gt_two hr.gt_two eqn
    exact ((commonPrime_iff (by have := hp.gt_two; omega)
      (by have := hq.gt_two; omega) eqn).mp hcommon) hab
  · intro h a b c x y z ha hb hc hx hy hz eqn
    apply (commonPrime_iff (by omega) (by omega) eqn).mpr
    intro hab
    obtain ⟨p, hp, i, rfl⟩ := reduced_divisor hx
    obtain ⟨q, hq, j, rfl⟩ := reduced_divisor hy
    obtain ⟨r, hr, k, rfl⟩ := reduced_divisor hz
    exact h _ _ _ p q r (pow_pos ha i) (pow_pos hb j) (pow_pos hc k) hp hq hr
      (hab.pow i j) (by simpa only [pow_mul'] using eqn)

theorem no_solution_three_dvd {a b c x y z : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hx : 3 ∣ x) (hy : 3 ∣ y) (hz : 3 ∣ z) : a ^ x + b ^ y ≠ c ^ z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, rfl⟩ := hz
  simpa only [pow_mul'] using fermatLastTheoremThree (a ^ i) (b ^ j) (c ^ k)
    (pow_pos ha _).ne' (pow_pos hb _).ne' (pow_pos hc _).ne'

theorem no_solution_four_four_even {a b c x y z : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hx : 4 ∣ x) (hy : 4 ∣ y) (hz : 2 ∣ z) : a ^ x + b ^ y ≠ c ^ z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, rfl⟩ := hz
  intro h
  have h' : ((a ^ i : ℕ) : ℤ) ^ 4 + ((b ^ j : ℕ) : ℤ) ^ 4 = ((c ^ k : ℕ) : ℤ) ^ 2 := by
    exact_mod_cast (by simpa only [pow_mul'] using h : (a ^ i) ^ 4 + (b ^ j) ^ 4 = (c ^ k) ^ 2)
  exact not_fermat_42 (by exact_mod_cast (pow_pos ha i).ne') (by exact_mod_cast (pow_pos hb j).ne') h'

/- For primes dividing u+v, the quotient (u^q+v^q)/(u+v) has only one
   possible prime divisor, q itself, and its multiplicity there is one. -/
private theorem cofactor_multiplicity {u v p q n : ℕ} (hu : 0 < u) (hn : 0 < n)
    (hab : u.Coprime v) (hp : p.Prime) (hq : q.Prime) (ho : Odd q)
    (hs : p ∣ u + v) (hf : u ^ q + v ^ q = (u + v) * n) :
    multiplicity p n = if p = q then 1 else 0 := by
  let : Fact p.Prime := ⟨hp⟩
  have hpu : ¬p ∣ u := fun h => (Nat.Prime.not_coprime_iff_dvd.mpr
    ⟨p, hp, h, (Nat.dvd_add_iff_right h).mpr hs⟩) hab
  have hmul := multiplicity_mul hp.prime
    (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, mul_pos (by omega : 0 < u + v) hn⟩)
  by_cases hpq : p = q
  · subst q
    have hm := Nat.multiplicity_pow_add_pow ho hs hpu ho
    rw [hf, hmul, multiplicity_self (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, hp.pos⟩)] at hm
    simpa using Nat.add_left_cancel hm
  · have hz := Nat.prime_iff_prime_int.mp hp
    have hd : ¬p ∣ q := fun h => ((Nat.dvd_prime hq).mp h).elim hp.ne_one hpq
    have hs' : (p : ℤ) ∣ (u : ℤ) - -(v : ℤ) := by
      rw [sub_neg_eq_add]
      exact_mod_cast hs
    have hm := emultiplicity_pow_sub_pow_of_prime hz hs' (by exact_mod_cast hpu)
      (n := q) (by exact_mod_cast hd)
    have hval : emultiplicity p (u ^ q + v ^ q) = emultiplicity p (u + v) := by
      simpa only [ho.neg_pow, sub_neg_eq_add, ← Nat.cast_pow, ← Nat.cast_add,
        Int.natCast_emultiplicity] using hm
    rw [← multiplicity_eq_emultiplicity (by positivity : u ^ q + v ^ q ≠ 0),
      ← multiplicity_eq_emultiplicity (by omega : u + v ≠ 0)] at hval
    have he : multiplicity p (u ^ q + v ^ q) = multiplicity p (u + v) := by exact_mod_cast hval
    rw [hf, hmul] at he
    have : multiplicity p n = 0 := by omega
    simpa [hpq] using this

private theorem mul_sum_lt_sum_pow {u v p q : ℕ} (hu : 0 < u) (hv : 0 < v)
    (hp : 2 ≤ p) (hq : 3 ≤ q) (hs : p ^ 2 ≤ u + v) :
    p * (u + v) < u ^ q + v ^ q := by
  wlog huv : u ≤ v generalizing u v
  · simpa only [add_comm v u, add_comm (v ^ q) (u ^ q)] using
      this hv hu (by omega : p ^ 2 ≤ v + u) (by omega : v ≤ u)
  have hpp : 2 * p ≤ p * p := Nat.mul_le_mul_right p hp
  have hpv : p ≤ v := by nlinarith
  have hsq : 2 * p ≤ v * v := hpp.trans (Nat.mul_le_mul hpv hpv)
  calc
    p * (u + v) ≤ (2 * p) * v := by nlinarith [Nat.mul_le_mul_left p huv]
    _ ≤ v ^ 3 := by simpa [pow_succ] using Nat.mul_le_mul_right v hsq
    _ ≤ v ^ q := Nat.pow_le_pow_right hv hq
    _ < u ^ q + v ^ q := by have := pow_pos hu q; omega

private theorem new_prime_in_cofactor {u v q n : ℕ} (hu : 0 < u) (hab : u.Coprime v)
    (hq : q.Prime) (ho : Odd q) (hn : 1 < n) (hnq : n ≠ q)
    (hf : u ^ q + v ^ q = (u + v) * n) :
    ∃ p, p.Prime ∧ p ∣ n ∧ ¬p ∣ u + v := by
  by_contra! hall
  have only_q (p : ℕ) (hp : p.Prime) (hpn : p ∣ n) : p = q := by
    by_contra hne
    have hm := cofactor_multiplicity hu (by omega) hab hp hq ho (hall p hp hpn) hf
    have hfin : FiniteMultiplicity p n := Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, by omega⟩
    exact ((multiplicity_eq_zero hfin).mp (by simpa [hne] using hm)) hpn
  obtain ⟨p, hp, hpn⟩ := Nat.exists_prime_and_dvd (by omega : n ≠ 1)
  have hpq := only_q p hp hpn
  subst p
  obtain ⟨k, hk⟩ := hpn
  have hk1 : k ≠ 1 := by rintro rfl; exact hnq (by simpa using hk)
  obtain ⟨r, hr, hrk⟩ := Nat.exists_prime_and_dvd hk1
  have hrq := only_q r hr (hrk.trans (hk ▸ dvd_mul_left k q))
  have hq2 : q ^ 2 ∣ n := by rw [hk, pow_two]; exact Nat.mul_dvd_mul_left q (hrq ▸ hrk)
  have : Fact q.Prime := ⟨hq⟩
  have hval := (multiplicity_dvd_iff_le (by omega : n ≠ 0)).mp hq2
  have hm := cofactor_multiplicity hu (by omega) hab hq hq ho (hall q hq (hk ▸ dvd_mul_right q k)) hf
  simp at hm
  omega

/-- An odd common prime exponent can be removed from the two summands
when it does not divide the right base. Both resulting factors are powers. -/
theorem split_common_prime_power {x y c h u : ℕ} (hx : 0 < x)
    (hxy : x.Coprime y) (hh : h.Prime) (ho : Odd h) (hc : ¬h ∣ c)
    (hu : u ≠ 0) (he : x ^ h + y ^ h = c ^ u) :
    ∃ d e : ℕ, x + y = d ^ u ∧ x ^ h + y ^ h = (x + y) * e ^ u ∧ c = d * e := by
  have hd : x + y ∣ x ^ h + y ^ h := by
    exact_mod_cast ho.add_dvd_pow_add_pow (x : ℤ) (y : ℤ)
  obtain ⟨n, hn⟩ := hd
  have hnpos : 0 < n := by
    by_contra! hz
    have hz' : n = 0 := by omega
    simp [hz'] at hn
    omega
  have hcop : (x + y).Coprime n := by
    by_contra hncp
    obtain ⟨p, hp, hpL, hpn⟩ := Nat.Prime.not_coprime_iff_dvd.mp hncp
    have hpC := hp.dvd_of_dvd_pow (he ▸ hpn.trans (hn ▸ dvd_mul_left n (x + y)))
    have hne : p ≠ h := fun e => hc (e ▸ hpC)
    have hm := cofactor_multiplicity hx hnpos hxy hp hh ho hpL hn
    have hf : FiniteMultiplicity p n := Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, hnpos⟩
    exact (multiplicity_eq_zero hf).mp (by simpa [hne] using hm) hpn
  have hprod : (x + y) * n = c ^ u := hn.symm.trans he
  obtain ⟨d, hd⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hcop.gcd_eq_one) hprod
  obtain ⟨e, hne⟩ := exists_eq_pow_of_mul_eq_pow (Nat.isUnit_iff.mpr hcop.symm.gcd_eq_one)
    ((Nat.mul_comm n (x + y)).trans hprod)
  refine ⟨d, e, hd, hne ▸ hn, Nat.pow_left_injective hu ?_⟩
  change c ^ u = (d * e) ^ u
  rw [mul_pow, ← hd, ← hne, hprod]

private theorem two_mul_dvd_prime_sub_one {u v q r : ℕ} (hq : q.Prime) (ho : Odd q)
    (hr : r.Prime) (hd : r ∣ u ^ q + v ^ q) (hs : ¬r ∣ u + v) : 2 * q ∣ r - 1 := by
  let : Fact r.Prime := ⟨hr⟩
  have he : (u : ZMod r) ^ q + (v : ZMod r) ^ q = 0 := by
    simpa only [Nat.cast_add, Nat.cast_pow] using (ZMod.natCast_eq_zero_iff _ _).mpr hd
  have hne : (u : ZMod r) + (v : ZMod r) ≠ 0 := by
    intro h
    exact hs ((ZMod.natCast_eq_zero_iff _ _).mp (by simpa only [Nat.cast_add] using h))
  have hv : (v : ZMod r) ≠ 0 := by
    intro h
    simp [h, hq.ne_zero] at he
    simp [h, he] at hne
  let w := (u : ZMod r) / -(v : ZMod r)
  have hw : w ^ q = 1 := by
    have he' : (u : ZMod r) ^ q = (-(v : ZMod r)) ^ q := by
      rw [ho.neg_pow]
      exact eq_neg_of_add_eq_zero_left he
    dsimp only [w]
    rw [div_pow, he', div_self (pow_ne_zero _ (neg_ne_zero.mpr hv))]
  have hw0 : w ≠ 0 := by intro h; simp [h, hq.ne_zero] at hw
  have hw1 : w ≠ 1 := fun h => hne
    (add_eq_zero_iff_eq_neg.mpr ((div_eq_one_iff_eq (neg_ne_zero.mpr hv)).mp h))
  have horder : orderOf w = q := ((Nat.dvd_prime hq).mp (orderOf_dvd_of_pow_eq_one hw)).resolve_left
    (fun h => hw1 (orderOf_eq_one_iff.mp h))
  have hqr : q ∣ r - 1 := horder ▸ orderOf_dvd_of_pow_eq_one (ZMod.pow_card_sub_one_eq_one hw0)
  have hr2 : r ≠ 2 := by rintro rfl; exact hq.not_dvd_one hqr
  exact ho.coprime_two_left.mul_dvd_of_dvd_of_dvd
    (Nat.Odd.sub_odd (hr.odd_of_ne_two hr2) odd_one).two_dvd hqr

/-- In a primitive equation u^q + v^q = c^t, for q an odd prime and t ≥ 3,
two distinct primes divide c, and one is 1 modulo 2q. -/
theorem two_prime_divisors_of_odd_prime_sum {u v c q t : ℕ} (hu : 0 < u) (hv : 0 < v)
    (hab : u.Coprime v) (hq : q.Prime) (ho : Odd q) (ht : 3 ≤ t)
    (heq : u ^ q + v ^ q = c ^ t) :
    ∃ r s : ℕ, r.Prime ∧ s.Prime ∧ r ∣ c ∧ s ∣ c ∧ r ≠ s ∧ 2 * q ∣ r - 1 := by
  have hdiv : u + v ∣ u ^ q + v ^ q := by
    exact_mod_cast ho.add_dvd_pow_add_pow (u : ℤ) (v : ℤ)
  obtain ⟨n, hf⟩ := hdiv
  have hc : 1 < c := by
    apply (one_lt_pow_iff_of_nonneg c.zero_le (by omega : t ≠ 0)).mp
    rw [← heq]
    have := pow_pos hu q
    have := pow_pos hv q
    omega
  have hn : c < n := by
    by_contra! h
    have hsmall : c ^ t ≤ c * (u + v) := by
      rw [← heq, hf, mul_comm c]
      exact Nat.mul_le_mul_left _ h
    have hlarge : c ^ 2 ≤ u + v := Nat.le_of_mul_le_mul_left (calc
      c * c ^ 2 = c ^ 3 := by ring
      _ ≤ c ^ t := Nat.pow_le_pow_right (by omega) ht
      _ ≤ c * (u + v) := hsmall) (by omega)
    exact (mul_sum_lt_sum_pow hu hv hc (ReducedExponent.gt_two (Or.inr ⟨hq, ho⟩)) hlarge).not_ge
      (heq ▸ hsmall)
  have hnsum : n ∣ u ^ q + v ^ q := hf ▸ dvd_mul_left n (u + v)
  have hnq : n ≠ q := by
    rintro rfl
    exact hn.not_ge (Nat.le_of_dvd (by omega) (hq.dvd_of_dvd_pow (heq ▸ hnsum)))
  obtain ⟨r, hr, hrn, hrs⟩ := new_prime_in_cofactor hu hab hq ho (by omega) hnq hf
  obtain ⟨s, hs, hsd⟩ := Nat.exists_prime_and_dvd (by omega : u + v ≠ 1)
  have hrpow := hrn.trans hnsum
  exact ⟨r, s, hr, hs, hr.dvd_of_dvd_pow (heq ▸ hrpow),
    hs.dvd_of_dvd_pow (heq ▸ hsd.trans ⟨n, hf⟩), fun h => hrs (h ▸ hsd),
    two_mul_dvd_prime_sub_one hq ho hr hrpow hrs⟩

theorem two_prime_divisors_of_common_exponent {a b c x y z q : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hab : a.Coprime b) (hq : q.Prime) (ho : Odd q) (hdx : q ∣ x) (hdy : q ∣ y) (hz : 2 < z)
    (heq : a ^ x + b ^ y = c ^ z) :
    ∃ r s : ℕ, r.Prime ∧ s.Prime ∧ r ∣ c ∧ s ∣ c ∧ r ≠ s ∧ 2 * q ∣ r - 1 := by
  obtain ⟨i, rfl⟩ := hdx
  obtain ⟨j, rfl⟩ := hdy
  exact two_prime_divisors_of_odd_prime_sum (pow_pos ha i) (pow_pos hb j) (hab.pow i j) hq ho hz
    (by simpa only [pow_mul'] using heq)

private theorem primeFactors_grow_at_odd_power {x y h : ℕ} (hx : 1 < x) (hy : 1 < y)
    (hxy : x.Coprime y) (hh : h.Prime) (ho : Odd h) :
    (x + y).primeFactors ⊂ (x ^ h + y ^ h).primeFactors := by
  have hlarge := ReducedExponent.gt_two (Or.inr ⟨hh, ho⟩)
  have growth {t : ℕ} (ht : 1 < t) : h * t < t ^ h := by
    obtain ⟨m, hm⟩ : ∃ m, h = m + 3 := ⟨h - 3, by omega⟩
    have htwo (k : ℕ) : k + 3 < (2 : ℕ) ^ (k + 2) := by
      induction k with
      | zero => decide
      | succ k ih =>
        change k + 4 < (2 : ℕ) ^ ((k + 2) + 1)
        rw [pow_succ]
        omega
    rw [hm, show m + 3 = (m + 2) + 1 by rfl, pow_succ]
    exact Nat.mul_lt_mul_of_pos_right ((htwo m).trans_le (Nat.pow_le_pow_left ht _)) (by omega)
  have hd : x + y ∣ x ^ h + y ^ h := by
    exact_mod_cast ho.add_dvd_pow_add_pow (x : ℤ) (y : ℤ)
  obtain ⟨n, hn⟩ := hd
  have hgt := Nat.add_lt_add (growth hx) (growth hy)
  rw [← Nat.mul_add, hn, Nat.mul_comm h] at hgt
  have hhn : h < n := Nat.lt_of_mul_lt_mul_left hgt
  obtain ⟨p, hp, hpn, hnew⟩ := new_prime_in_cofactor (by omega) hxy hh ho (by omega) hhn.ne' hn
  have hpos : x ^ h + y ^ h ≠ 0 := by positivity
  apply (Finset.ssubset_iff_of_subset (Nat.primeFactors_mono ⟨n, hn⟩ hpos)).mpr
  exact ⟨p, Nat.mem_primeFactors.mpr ⟨hp, hpn.trans (hn ▸ dvd_mul_left n (x + y)), hpos⟩,
    fun hm => hnew (Nat.mem_primeFactors.mp hm).2.1⟩

/-- Each division by the same odd prime in both exponents peels off a
different prime divisor, including when the common prime divides c. -/
theorem prime_count_of_common_prime_power {a b c r s u h : ℕ} (ha : 1 < a) (hb : 1 < b)
    (hab : a.Coprime b) (hh : h.Prime) (ho : Odd h) (k : ℕ)
    (hr : 0 < r) (hs : 0 < s) (hu : u ≠ 0) (hdr : h ^ k ∣ r) (hds : h ^ k ∣ s)
    (he : a ^ r + b ^ s = c ^ u) : k + 1 ≤ c.primeFactors.card := by
  have count {x y : ℕ} (hx : 1 < x) (hy : 1 < y) (hxy : x.Coprime y) (j : ℕ) :
      j + 1 ≤ (x ^ (h ^ j) + y ^ (h ^ j)).primeFactors.card := by
    induction j with
    | zero =>
      simp only [pow_zero, pow_one, Nat.zero_add]
      obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd (by omega : x + y ≠ 1)
      exact Finset.card_pos.mpr ⟨p, Nat.mem_primeFactors.mpr ⟨hp, hpd, by omega⟩⟩
    | succ j ih =>
      have hj := pow_ne_zero j hh.ne_zero
      have ht := Finset.card_lt_card (primeFactors_grow_at_odd_power
        (Nat.one_lt_pow hj hx) (Nat.one_lt_pow hj hy) (hxy.pow _ _) hh ho)
      simpa only [pow_succ h, pow_mul] using Nat.succ_le_of_lt (ih.trans_lt ht)
  obtain ⟨i, hi⟩ := hdr
  obtain ⟨j, hj⟩ := hds
  have hi0 : i ≠ 0 := by rintro rfl; simp_all
  have hj0 : j ≠ 0 := by rintro rfl; simp_all
  have hbnd := count (Nat.one_lt_pow hi0 ha) (Nat.one_lt_pow hj0 hb) (hab.pow i j) k
  rw [← pow_mul, ← pow_mul, Nat.mul_comm i, Nat.mul_comm j, ← hi, ← hj, he, Nat.primeFactors_pow c hu] at hbnd
  exact hbnd

/-- Beal's conclusion when the right base is a prime power and an odd prime
divides both left exponents. All bases and exponents are unbounded. -/
theorem commonPrime_of_prime_power_rhs {a b p k x y z q : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hp : p.Prime) (hx : 2 < x) (hy : 2 < y) (hz : 2 < z)
    (hq : q.Prime) (ho : Odd q) (hdx : q ∣ x) (hdy : q ∣ y)
    (heq : a ^ x + b ^ y = (p ^ k) ^ z) : CommonPrime a b (p ^ k) := by
  apply (commonPrime_iff (by omega) (by omega) heq).mpr
  intro hab
  obtain ⟨r, s, hr, hs, hrC, hsC, hrs, _⟩ :=
    two_prime_divisors_of_common_exponent ha hb hab hq ho hdx hdy hz heq
  have hrp := ((Nat.dvd_prime hp).mp (hr.dvd_of_dvd_pow hrC)).resolve_left hr.ne_one
  have hsp := ((Nat.dvd_prime hp).mp (hs.dvd_of_dvd_pow hsC)).resolve_left hs.ne_one
  exact hrs (hrp.trans hsp.symm)

/- A finite list of residues accounts for every exponent ≥ 3 if it contains the
   cube and is closed under multiplication by the base, modulo m. -/
private abbrev ClosedPowers (a m : ℕ) (s : List ℕ) : Prop :=
  a ^ 3 % m ∈ s ∧ ∀ v ∈ s, v * a % m ∈ s

private theorem pow_mem_of_closed {a m : ℕ} {s : List ℕ} (hs : ClosedPowers a m s)
    (e : ℕ) (he : 3 ≤ e) : a ^ e % m ∈ s := by
  induction e, he using Nat.le_induction with
  | base => exact hs.1
  | succ n _ ih => simpa only [pow_succ, Nat.mod_mul_mod] using hs.2 _ ih

private def residues (a m : ℕ) : List ℕ := collect 60 (a ^ 3 % m) []
where
  collect : ℕ → ℕ → List ℕ → List ℕ
    | 0, _, seen => seen
    | k + 1, v, seen =>
      if v ∈ seen then seen else collect k (v * a % m) (v :: seen)

private abbrev Blocks (a b c m : ℕ) : Prop :=
  let sa := residues a m
  let sb := residues b m
  let sc := residues c m
  ClosedPowers a m sa ∧ ClosedPowers b m sb ∧ ClosedPowers c m sc ∧
    ∀ u ∈ sa, ∀ v ∈ sb, (u + v) % m ∉ sc

private theorem ne_of_blocks {a b c x y z m : ℕ} (h : Blocks a b c m)
    (hx : 3 ≤ x) (hy : 3 ≤ y) (hz : 3 ≤ z) : a ^ x + b ^ y ≠ c ^ z := by
  intro heq
  obtain ⟨ha, hb, hc, hsum⟩ := h
  apply hsum _ (pow_mem_of_closed ha x hx) _ (pow_mem_of_closed hb y hy)
  rw [← Nat.add_mod, heq]
  exact pow_mem_of_closed hc z hz

private def smallModulus (a b c : ℕ) : ℕ :=
  match a, b, c with
  | 1, 2, 3 => 513
  | 2, 3, 5 | 3, 4, 5 => 7992
  | 3, 5, 2 => 48825
  | _, _, _ => 120

-- The kernel checks each finite certificate, including closure of the residue lists.
private theorem small_certificates : ∀ a b c : Fin 7, 0 < a.val → a.val ≤ b.val →
    1 < c.val → a.val.Coprime b.val → Blocks a.val b.val c.val (smallModulus a b c) := by
  decide +kernel

/-- For bases at most six, all exponents greater than two are covered. -/
theorem commonPrime_of_bases_le_six {a b c x y z : ℕ} (ha : 0 < a) (hb : 0 < b)
    (ha6 : a ≤ 6) (hb6 : b ≤ 6) (hc6 : c ≤ 6)
    (hx : 2 < x) (hy : 2 < y) (hz : 2 < z) (heq : a ^ x + b ^ y = c ^ z) :
    CommonPrime a b c := by
  apply (commonPrime_iff (by omega) (by omega) heq).mpr
  intro hab
  have hc : 1 < c := by
    apply (one_lt_pow_iff_of_nonneg c.zero_le (by omega : z ≠ 0)).mp
    rw [← heq]
    have := pow_pos ha x
    have := pow_pos hb y
    omega
  let A : Fin 7 := ⟨a, by omega⟩
  let B : Fin 7 := ⟨b, by omega⟩
  let C : Fin 7 := ⟨c, by omega⟩
  rcases le_total a b with h | h
  · exact ne_of_blocks (small_certificates A B C ha h hc hab) hx hy hz heq
  · exact ne_of_blocks (small_certificates B A C hb h hc hab.symm) hy hx hz
      (by rwa [add_comm])

/-- Every positive modulus admits arbitrarily large pairwise coprime bases satisfying
the congruence for any Beal signature. The modulus can be the product of a finite
set of proposed tests. -/
theorem primitive_congruence_witness (m bound x y z : ℕ) (hm : 0 < m) (hx : x ≠ 0) :
    ∃ a b c : ℕ, bound < a ∧ bound < b ∧ bound < c ∧
      a.Coprime b ∧ a.Coprime c ∧ b.Coprime c ∧ a ^ x + b ^ y ≡ c ^ z [MOD m] := by
  let a := m * (bound + 1)
  let b := a + 1
  let c := a * b + 1
  have ha : bound < a := Nat.le_mul_of_pos_left _ hm
  have hb : 0 < b := by dsimp [b]; omega
  have hac : a ≤ a * b := Nat.le_mul_of_pos_right _ hb
  have h0 : a ≡ 0 [MOD m] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right m _)
  have h1 : b ≡ 1 [MOD m] := by simpa [b] using h0.add (Nat.ModEq.rfl (a := 1))
  have hc1 : c ≡ 1 [MOD m] := by
    simpa [c] using (h0.mul_right b).add (Nat.ModEq.rfl (a := 1))
  refine ⟨a, b, c, ha, by dsimp [b]; omega, by dsimp [c]; omega, by simp [b],
    by simp [c, Nat.coprime_iff_gcd_eq_one], by simp [c, Nat.coprime_iff_gcd_eq_one], ?_⟩
  have hleft : a ^ x + b ^ y ≡ 1 [MOD m] := by simpa [hx] using (h0.pow x).add (h1.pow y)
  exact hleft.trans (by simpa using (hc1.pow z).symm)

/-- Bézout gives a common scaling for two coprime power maps. -/
private theorem coprime_power_scale {G : Type*} [CommGroup G] {r s : ℕ}
    (h : r.Coprime s) (a : G) : ∃ x w : G, x ^ r = a * w ^ s := by
  have hab := Nat.gcd_eq_gcd_ab r s
  rw [h.gcd_eq_one] at hab
  refine ⟨a ^ r.gcdA s, a ^ (-r.gcdB s), ?_⟩
  rw [← zpow_natCast, ← zpow_mul, ← zpow_natCast, ← zpow_mul]
  calc
    a ^ (r.gcdA s * (r : ℤ)) = a ^ (1 + -r.gcdB s * (s : ℤ)) := by
      congr 1
      push_cast at hab
      linarith only [hab]
    _ = _ := by rw [zpow_add, zpow_one]

/-- Every noncuspidal Frey parameter is attained over any field when the
three exponents are pairwise coprime. -/
theorem exists_solution_with_parameter {K : Type*} [Field K] {r s u : ℕ}
    (hrs : r.Coprime s) (hru : r.Coprime u) (hsu : s.Coprime u)
    (t : K) (ht : t ≠ 0) (ht1 : t ≠ 1) :
    ∃ a b c : K, a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0 ∧
      a ^ r + b ^ s = c ^ u ∧ -(b ^ s) / a ^ r = t := by
  let T := Units.mk0 (-t) (neg_ne_zero.mpr ht)
  let S := Units.mk0 (1 - t) (sub_ne_zero.mpr ht1.symm)
  obtain ⟨x, v, hx⟩ := coprime_power_scale (hsu.mul_right hrs.symm) T
  obtain ⟨y, w, hy⟩ := coprime_power_scale (hsu.symm.mul_right hru.symm) S
  let A := v ^ u * w ^ s
  let B := x * w ^ r
  let C := y * v ^ r
  have hB : B ^ s = T * A ^ r := by
    simp only [A, B, mul_pow, hx, ← pow_mul]
    rw [Nat.mul_comm r s, mul_assoc]
  have hC : C ^ u = S * A ^ r := by
    simp only [A, C, mul_pow, hy, ← pow_mul]
    rw [Nat.mul_comm r u, mul_assoc, mul_comm (w ^ (s * r)) (v ^ (u * r))]
  have hb : (B : K) ^ s = -t * (A : K) ^ r := congrArg Units.val hB
  have hc : (C : K) ^ u = (1 - t) * (A : K) ^ r := congrArg Units.val hC
  refine ⟨A, B, C, A.ne_zero, B.ne_zero, C.ne_zero, ?_, ?_⟩
  · rw [hb, hc]
    ring
  · apply (div_eq_iff (pow_ne_zero _ A.ne_zero)).2
    rw [hb, neg_mul, neg_neg]

/-- Count unmarked points over the three branch values. Riemann–Hurwitz
gives the last inequality when at most three source points are marked. -/
theorem degree_one_of_three_marked_fibres {d m n₃ n₅ nₘ : ℕ}
    (hd : 0 < d) (hm : 11 ≤ m) (h₃ : 3 * n₃ ≤ d) (h₅ : 5 * n₅ ≤ d)
    (hₘ : m * nₘ ≤ d) (hRH : d + 2 ≤ n₃ + n₅ + nₘ + 3) : d = 1 := by
  have h₁₁ : 11 * nₘ ≤ d := (Nat.mul_le_mul_right nₘ hm).trans hₘ
  have hsmall : d < 3 := by omega
  omega

/-- A reduced source exponent divisible by an odd target prime equals it. -/
theorem reduced_eq_of_odd_prime_dvd {m n : ℕ} (hm : m.Prime) (hodd : 2 < m)
    (hn : ReducedExponent n) (hd : m ∣ n) : n = m := by
  rcases hn with rfl | ⟨hp, _⟩
  · have hmul : m ∣ 2 * 2 := hd
    have htwo : m ∣ 2 := (hm.dvd_mul.mp hmul).elim id id
    have := Nat.le_of_dvd (by decide : 0 < 2) htwo
    omega
  · rcases (Nat.dvd_prime hp).mp hd with h | h
    · exact (hm.ne_one h).elim
    · exact h.symm

private theorem even_power_relation_of_dvd_sum {a b r s p k : ℕ} (hc : p ∣ a ^ r + b ^ s)
    (hk : Even k) : ((a : ZMod p) ^ k) ^ r = ((b : ZMod p) ^ k) ^ s := by
  have he' : (a : ZMod p) ^ r + (b : ZMod p) ^ s = 0 := by
    simpa only [Nat.cast_add, Nat.cast_pow] using (ZMod.natCast_eq_zero_iff _ _).mpr hc
  calc
    ((a : ZMod p) ^ k) ^ r = ((a : ZMod p) ^ r) ^ k := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
    _ = ((b : ZMod p) ^ s) ^ k := by rw [eq_neg_of_add_eq_zero_left he', hk.neg_pow]
    _ = ((b : ZMod p) ^ k) ^ s := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]

/-- An even power kills the sign in a congruence at a divisor of the right base.
If it also kills the second base, the order of the first image divides its exponent. -/
theorem order_dvd_exponent_of_dvd_sum {a b r s p k : ℕ} (hc : p ∣ a ^ r + b ^ s)
    (hk : Even k) (hb : (b : ZMod p) ^ k = 1) : orderOf ((a : ZMod p) ^ k) ∣ r :=
  orderOf_dvd_of_pow_eq_one ((even_power_relation_of_dvd_sum hc hk).trans (by rw [hb, one_pow]))

/-- At q the order condition forces h^k into s. At p the same exponent s
then kills the second image, forcing h^k into r as well. The integer sum
needs at least k+1 distinct primes in its right base. -/
theorem prime_count_of_two_right_orders {a b c r s u h p q i j k : ℕ}
    (ha : 1 < a) (hb : 1 < b) (hab : a.Coprime b) (hh : h.Prime) (ho : Odd h)
    (hp : p ∣ c) (hq : q ∣ c) (hi : Even i) (hj : Even j)
    (hap : orderOf ((a : ZMod p) ^ i) = h ^ k) (hbp : ((b : ZMod p) ^ i) ^ (h ^ k) = 1)
    (haq : (a : ZMod q) ^ j = 1) (hbq : orderOf ((b : ZMod q) ^ j) = h ^ k)
    (hr : 0 < r) (hs : 0 < s) (hu : u ≠ 0) (he : a ^ r + b ^ s = c ^ u) :
    k + 1 ≤ c.primeFactors.card := by
  have hqsum : q ∣ b ^ s + a ^ r := by
    rw [add_comm, he]
    exact hq.trans (dvd_pow_self _ hu)
  have hds := order_dvd_exponent_of_dvd_sum hqsum hj haq
  rw [hbq] at hds
  have hrel := even_power_relation_of_dvd_sum (he ▸ hp.trans (dvd_pow_self _ hu)) hi
  have hpow : ((b : ZMod p) ^ i) ^ s = 1 := by
    obtain ⟨t, ht⟩ := hds
    rw [ht, pow_mul, hbp, one_pow]
  have hdr := orderOf_dvd_of_pow_eq_one (hrel.trans hpow)
  rw [hap] at hdr
  exact prime_count_of_common_prime_power ha hb hab hh ho k hr hs hu hdr hds he

/-- Once the two reduced exponents have a common odd prime divisor, some
prime of the actual right base must divide the sum of the original bases. -/
theorem prime_of_reduced_base_sum {a b c r s u h : ℕ} (hab : 1 < a + b)
    (hr : ReducedExponent r) (hs : ReducedExponent s) (hh : h.Prime) (ho : Odd h)
    (hdr : h ∣ r) (hds : h ∣ s) (he : a ^ r + b ^ s = c ^ u) :
    ∃ p : ℕ, p.Prime ∧ p ∣ c ∧ p ∣ a + b := by
  have hlarge := ReducedExponent.gt_two (Or.inr ⟨hh, ho⟩)
  rw [reduced_eq_of_odd_prime_dvd hh hlarge hr hdr, reduced_eq_of_odd_prime_dvd hh hlarge hs hds] at he
  obtain ⟨p, hp, hpsum⟩ := Nat.exists_prime_and_dvd (by omega : a + b ≠ 1)
  have hd : a + b ∣ a ^ h + b ^ h := by
    exact_mod_cast ho.add_dvd_pow_add_pow (a : ℤ) (b : ℤ)
  exact ⟨p, hp, hp.dvd_of_dvd_pow (he ▸ hpsum.trans hd), hpsum⟩

/-- If a left base is an h-th power, a second application of the residue
orders to the forced linear factor can exclude every reduced left pair. -/
theorem no_reduced_power_base_of_orders {a b p q h i j r s u : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hp : p.Prime) (hq : q.Prime) (hh : h.Prime) (ho : Odd h)
    (hi : Even i) (hj : Even j) (hbp : (b : ZMod p) ^ i = 1) (haq : (a : ZMod q) ^ j = 1)
    (hop : orderOf ((a : ZMod p) ^ i) = h) (hoq : orderOf ((b : ZMod q) ^ j) = h)
    (hcop : (a ^ h + b).Coprime (p * q))
    (hr : ReducedExponent r) (hs : ReducedExponent s) (hu : u ≠ 0) :
    (a ^ h) ^ r + b ^ s ≠ (p * q) ^ u := by
  intro he
  have hlarge := ReducedExponent.gt_two (Or.inr ⟨hh, ho⟩)
  have hqsum : q ∣ b ^ s + a ^ (h * r) := by
    rw [add_comm, pow_mul, he]
    exact (dvd_mul_left q p).trans (dvd_pow_self _ hu)
  have hds := order_dvd_exponent_of_dvd_sum hqsum hj haq
  rw [hoq] at hds
  have hsh := reduced_eq_of_odd_prime_dvd hh hlarge hs hds
  subst s
  have hdiv : a ^ r + b ∣ (p * q) ^ u := by
    rw [← he, ← pow_mul, Nat.mul_comm h r, pow_mul]
    exact_mod_cast ho.add_dvd_pow_add_pow ((a ^ r : ℕ) : ℤ) (b : ℤ)
  obtain ⟨l, hl, hlin⟩ := Nat.exists_prime_and_dvd (by have := pow_pos ha r; omega : a ^ r + b ≠ 1)
  have hlC := hl.dvd_of_dvd_pow (hlin.trans hdiv)
  rcases hl.dvd_mul.mp hlC with hlp | hlq
  · have hlp' := ((Nat.dvd_prime hp).mp hlp).resolve_left hl.ne_one
    subst p
    have hdr := order_dvd_exponent_of_dvd_sum (s := 1) (by simpa only [pow_one] using hlin) hi hbp
    rw [hop] at hdr
    have hrh := reduced_eq_of_odd_prime_dvd hh hlarge hr hdr
    subst r
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨l, hl, hlin, hlC⟩) hcop
  · have hlq' := ((Nat.dvd_prime hq).mp hlq).resolve_left hl.ne_one
    subst q
    have hd := order_dvd_exponent_of_dvd_sum (a := b) (r := 1)
      (by simpa only [pow_one, add_comm b] using hlin) hj haq
    rw [hoq] at hd
    exact hh.not_dvd_one hd

/-- A full prime-power modulus with three different prime exponents, and
the hypotheses excluding any reduced pair at the same bases. -/
theorem odd_order_descent_example :
    let a := 2157211594
    let b := 1117764607
    a.Coprime b ∧ (a * b).Coprime 341 ∧ (a ^ 5 + b).Coprime 341 ∧
    (341 ^ 3 : ℕ) ∣ (a ^ 5) ^ 7 + b ^ 5 ∧
    (a : ZMod 11) ^ 2 = 1 ∧ (b : ZMod 31) ^ 6 = 1 ∧
    (a : ZMod 31) ^ 6 = 4 ∧ (b : ZMod 11) ^ 2 = 9 ∧
    (4 : ZMod 31) ^ 5 = 1 ∧ (9 : ZMod 11) ^ 5 = 1 := by decide +kernel

theorem no_reduced_odd_order_example {r s u : ℕ} (hr : ReducedExponent r)
    (hs : ReducedExponent s) (hu : u ≠ 0) :
    (2157211594 ^ 5 : ℕ) ^ r + 1117764607 ^ s ≠ 341 ^ u := by
  obtain ⟨_, _, hc, _, haq, hbp, hap, hbq, hf, hg⟩ := odd_order_descent_example
  have : Fact (Nat.Prime 5) := ⟨by decide⟩
  apply no_reduced_power_base_of_orders (p := 31) (q := 11) (i := 6) (j := 2)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) hbp haq _ _ hc hr hs hu
  · rw [hap]
    exact orderOf_eq_prime hf (by decide)
  · rw [hbq]
    exact orderOf_eq_prime hg (by decide)

/-- For positive powers, a bound on the sum of the reciprocal exponents
gives a strict bound on the radical of the product of the bases. -/
theorem radical_pow_lt_of_exponent_sum {a b c r s u den num : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hr : 0 < r) (hs : 0 < s) (hu : 0 < u) (hd : 0 < den)
    (heq : a ^ r + b ^ s = c ^ u)
    (hsum : den * (s * u + r * u + r * s) ≤ num * (r * s * u)) :
    (∏ p ∈ (a * b * c).primeFactors, p) ^ den < (c ^ u) ^ num := by
  let H := c ^ u
  let R := ∏ p ∈ (a * b * c).primeFactors, p
  let N := r * s * u
  have hH : 0 < H := pow_pos hc _
  have hR : R ≤ a * b * c := Nat.le_of_dvd (by positivity) (Nat.prod_primeFactors_dvd _)
  have hA : a ^ r < H := by
    change _ < c ^ u
    rw [← heq]
    exact Nat.lt_add_of_pos_right (pow_pos hb _)
  have hB : b ^ s < H := by
    change _ < c ^ u
    rw [← heq]
    exact Nat.lt_add_of_pos_left (pow_pos ha _)
  have hprod : (a * b * c) ^ N < H ^ (s * u + r * u + r * s) := calc
    _ = (a ^ r) ^ (s * u) * (b ^ s) ^ (r * u) * H ^ (r * s) := by
      simp only [H, N, mul_pow, ← pow_mul]
      ac_rfl
    _ < H ^ (s * u) * H ^ (r * u) * H ^ (r * s) := by
      apply Nat.mul_lt_mul_of_pos_right _ (pow_pos hH _)
      exact (Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_left hA (by positivity))
        (by positivity)).trans (Nat.mul_lt_mul_of_pos_left
          (Nat.pow_lt_pow_left hB (by positivity)) (pow_pos hH _))
    _ = _ := by rw [pow_add, pow_add]
  have hlt : (R ^ N) ^ den < H ^ (num * N) := calc
    _ ≤ ((a * b * c) ^ N) ^ den := Nat.pow_le_pow_left (Nat.pow_le_pow_left hR _) _
    _ < (H ^ (s * u + r * u + r * s)) ^ den := Nat.pow_lt_pow_left hprod hd.ne'
    _ = H ^ (den * (s * u + r * u + r * s)) := by rw [← pow_mul, Nat.mul_comm]
    _ ≤ _ := Nat.pow_le_pow_right hH hsum
  change R ^ den < H ^ num
  by_contra! h
  have hle := Nat.pow_le_pow_left h N
  rw [← pow_mul H num N, ← pow_mul R den N] at hle
  rw [← pow_mul, Nat.mul_comm N den] at hlt
  exact (not_lt_of_ge hle) hlt

/-- In increasing order, these are all reduced labels whose reciprocal sum
can exceed 103/156. The two-cube alternative has no upper cutoff. -/
theorem reduced_reciprocal_partition {i j k : ℕ}
    (hi : ReducedExponent i) (hj : ReducedExponent j) (hk : ReducedExponent k)
    (hij : i ≤ j) (hjk : j ≤ k) :
    156 * (j * k + i * k + i * j) ≤ 103 * (i * j * k) ∨
    (i = 3 ∧ j = 3) ∨
    (i, j, k) ∈ [(3, 4, 4), (3, 4, 5), (3, 4, 7), (3, 4, 11),
      (3, 5, 5), (3, 5, 7), (4, 4, 4), (4, 4, 5)] := by
  have h3 : 3 ≤ i := hi.gt_two
  by_cases h13 : 13 ≤ k
  · by_cases h4 : 4 ≤ j
    · left
      obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le h3
      obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le h4
      obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le h13
      ring_nf
      omega
    · exact Or.inr (Or.inl ⟨by omega, by omega⟩)
  · have small {n : ℕ} (hn : ReducedExponent n) (hn13 : n < 13) :
        n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 7 ∨ n = 11 := by
      have hn3 := hn.gt_two
      rcases hn with rfl | ⟨hp, _⟩
      · decide
      · interval_cases n <;> revert hp <;> decide
    have si := small hi (by omega)
    have sj := small hj (by omega)
    have sk := small hk (by omega)
    rcases si with rfl | rfl | rfl | rfl | rfl <;>
      rcases sj with rfl | rfl | rfl | rfl | rfl <;>
      rcases sk with rfl | rfl | rfl | rfl | rfl <;>
      first | decide | omega

set_option exponentiation.threshold 2000 in
/-- The proposed height bound and the reciprocal-exponent bound together
place the triple below the published exhaustive height range. -/
theorem height_lt_of_radical_bound {H R : ℕ} (hR : R ^ 105 < H ^ 71)
    (hbound : H ^ 6 ≤ 2 ^ 96 * R ^ 7) : H < 2 ^ 80 := by
  have hprod : H ^ (19 + 71) < 2 ^ 1440 * H ^ 71 := calc
    H ^ (19 + 71) = (H ^ 6) ^ 15 := by rw [← pow_mul]
    _ ≤ (2 ^ 96 * R ^ 7) ^ 15 := Nat.pow_le_pow_left hbound _
    _ = 2 ^ 1440 * R ^ 105 := by rw [mul_pow, ← pow_mul, ← pow_mul]
    _ < 2 ^ 1440 * H ^ 71 := Nat.mul_lt_mul_of_pos_left hR (pow_pos (by decide) _)
  by_contra! h
  have hlarge : 2 ^ 1440 ≤ H ^ 19 := calc
    (2 : ℕ) ^ 1440 ≤ 2 ^ 1520 := Nat.pow_le_pow_right (by decide) (by decide)
    _ = (2 ^ 80) ^ 19 := by rw [← pow_mul]
    _ ≤ H ^ 19 := Nat.pow_le_pow_left h _
  rw [pow_add] at hprod
  exact (not_lt_of_ge (Nat.mul_le_mul_right _ hlarge)) hprod

/-- The Cohn point on the diagonal cubic also lies on the tangent at its input. -/
theorem cohn_cubic_tangent {K : Type*} [CommRing K] (u v : K) :
    (u * (u^3 + 2*v^3))^3 + (-v * (2*u^3 + v^3))^3 =
        (u^3 + v^3) * (u^3 - v^3)^3 ∧
    u^2 * (u * (u^3 + 2*v^3)) + v^2 * (-v * (2*u^3 + v^3)) =
        (u^3 + v^3) * (u^3 - v^3) := by
  constructor <;> ring

/-- For positive summands s and s+d, compare the doubled height and the
product of the three linear factors with powers of the original height. -/
theorem cohn_height_and_factors (s d : ℕ) :
    (2*s + d)^4 ≤ (s+d) * (3*s+d)^3 ∧
    (3*s+2*d) * (3*s+d) * d ≤ 2 * (2*s+d)^3 := by
  constructor
  · calc
      _ ≤ (2*s+d)^4 + (11*s^4 + 22*s^3*d + 12*s^2*d^2 + 2*s*d^3) :=
        Nat.le_add_right _ _
      _ = _ := by ring
  · calc
      _ ≤ (3*s+2*d)*(3*s+d)*d + (16*s^3 + 15*s^2*d + 3*s*d^2) :=
        Nat.le_add_right _ _
      _ = _ := by ring

/-- A prime occurring once needs one extra copy to supply the radical squared. -/
theorem radical_sq_le_mul_simple_primes {J : ℕ} (hJ : J ≠ 0) :
    (∏ p ∈ J.primeFactors, p)^2 ≤
    J * ∏ p ∈ J.primeFactors with J.factorization p = 1, p := by
  classical
  calc
    _ = ∏ p ∈ J.primeFactors, p^2 := by rw [Finset.prod_pow]
    _ ≤ ∏ p ∈ J.primeFactors, p^(J.factorization p) *
        (if J.factorization p = 1 then p else 1) := by
      apply Finset.prod_le_prod
      intro p hp
      have pp := Nat.prime_of_mem_primeFactors hp
      have hpos := pp.factorization_pos_of_dvd hJ (Nat.dvd_of_mem_primeFactors hp)
      split_ifs with h
      · simp [h, pow_two]
      · rw [mul_one]
        exact Nat.pow_le_pow_right pp.pos (by omega)
    _ = _ := by
      rw [Finset.prod_mul_distrib, ← Nat.prod_primeFactors_pow_factorization hJ,
        Finset.prod_filter]

/-- The proposed bound at the next height forces a lower bound on the
product of new primes occurring once in the Cohn factors. -/
theorem cohn_simple_prime_product {H H' R J : ℕ} (hH : 0 < H) (hJ : J ≠ 0)
    (hstep : H^4 ≤ H') (hold : R ≤ H) (hnew : J ≤ H^3)
    (hbound : H'^6 ≤ 2^96 * (R * ∏ p ∈ J.primeFactors, p)^7) :
    H^13 ≤ 2^192 * (∏ p ∈ J.primeFactors with J.factorization p = 1, p)^7 := by
  let R' := R * ∏ p ∈ J.primeFactors, p
  let Q := ∏ p ∈ J.primeFactors with J.factorization p = 1, p
  have hrad : R'^2 ≤ H^5 * Q := calc
    _ = R^2 * (∏ p ∈ J.primeFactors, p)^2 := mul_pow _ _ _
    _ ≤ H^2 * (J * Q) :=
      Nat.mul_le_mul (Nat.pow_le_pow_left hold 2) (radical_sq_le_mul_simple_primes hJ)
    _ ≤ H^2 * (H^3 * Q) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hnew)
    _ = _ := by ring
  change H^13 ≤ 2^192 * Q^7
  apply Nat.le_of_mul_le_mul_left _ (show 0 < H^35 from pow_pos hH _)
  calc
    H^35 * H^13 = (H^4)^12 := by ring
    _ ≤ H'^12 := Nat.pow_le_pow_left hstep _
    _ = (H'^6)^2 := by rw [← pow_mul]
    _ ≤ (2^96 * R'^7)^2 := Nat.pow_le_pow_left hbound _
    _ = 2^192 * (R'^2)^7 := by rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul]
    _ ≤ 2^192 * (H^5 * Q)^7 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hrad _)
    _ = _ := by ring

#print axioms cohn_cubic_tangent
#print axioms cohn_height_and_factors
#print axioms radical_sq_le_mul_simple_primes
#print axioms cohn_simple_prime_product
#print axioms height_lt_of_radical_bound
#print axioms radical_pow_lt_of_exponent_sum
#print axioms reduced_reciprocal_partition
#print axioms degree_one_of_three_marked_fibres
#print axioms reduced_eq_of_odd_prime_dvd
#print axioms split_common_prime_power
#print axioms order_dvd_exponent_of_dvd_sum
#print axioms prime_count_of_two_right_orders
#print axioms prime_of_reduced_base_sum
#print axioms no_reduced_power_base_of_orders
#print axioms odd_order_descent_example
#print axioms no_reduced_odd_order_example
#print axioms conjecture_iff_reduced
#print axioms no_solution_three_dvd
#print axioms no_solution_four_four_even
#print axioms two_prime_divisors_of_common_exponent
#print axioms prime_count_of_common_prime_power
#print axioms commonPrime_of_prime_power_rhs
#print axioms commonPrime_of_bases_le_six
#print axioms primitive_congruence_witness
#print axioms exists_solution_with_parameter

/-- Multiply the primewise bounds for a half factor. Only 2 may need
a correction to recover the indicated power of the radical. -/
theorem half_factor_radical {J m d : ℕ} (hJ : J ≠ 0)
    (hv : ∀ j ∈ J.primeFactors, m ≤ J.factorization j + if j = 2 then d else 0) :
    (∏ j ∈ J.primeFactors, j)^m ≤ J * 2^d := by
  classical
  calc
    _ = ∏ j ∈ J.primeFactors, j^m := by rw [Finset.prod_pow]
    _ ≤ ∏ j ∈ J.primeFactors, j^(J.factorization j) * (if j = 2 then 2^d else 1) := by
      apply Finset.prod_le_prod
      intro j hj
      have h := hv j hj
      by_cases htwo : j = 2
      · subst j
        have h' : m ≤ J.factorization 2 + d := by simpa using h
        simpa [pow_add] using Nat.pow_le_pow_right (by decide : 0 < 2) h'
      · have h' : m ≤ J.factorization j := by simpa [htwo] using h
        simpa [htwo] using Nat.pow_le_pow_right (Nat.prime_of_mem_primeFactors hj).pos h'
    _ ≤ J * 2^d := by
      rw [Finset.prod_mul_distrib, ← Nat.prod_primeFactors_pow_factorization hJ]
      apply Nat.mul_le_mul_left
      by_cases htwo : 2 ∈ J.primeFactors <;> simp [Finset.prod_ite_eq', htwo]
      exact Nat.succ_le_of_lt (by positivity)

/-- At a prime supported on exactly one half factor, a label prime to three
survives in the product with the cubic weight removed. -/
theorem half_noncubic_valuation {i F z p j : ℕ} (hi : i ≠ 0) (hF : F ≠ 0)
    (hp : p.Prime) (hp3 : p ≠ 3) (he : i*F^3 = z^p)
    (hdis : i.factorization j = 0 ∨ F.factorization j = 0)
    (hpos : 0 < (i*F).factorization j) : p ≤ (i*F).factorization j := by
  have hv := congrArg (fun t : ℕ => t.factorization j) he
  simp only [Nat.factorization_mul hi (pow_ne_zero _ hF), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at hv
  rw [Nat.factorization_mul hi hF, Finsupp.add_apply] at hpos ⊢
  apply Nat.le_of_dvd hpos
  rcases hdis with h | h
  · rw [h, Nat.zero_add] at hv ⊢
    have hdiv : p ∣ 3*F.factorization j := ⟨_, hv⟩
    exact (hp.dvd_mul.mp hdiv).resolve_left fun hd =>
      hp3 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp hd)
  · rw [h, Nat.mul_zero, Nat.add_zero] at hv
    rw [h, Nat.add_zero]
    exact ⟨_, hv⟩

/-- With b=a+k, the two linear products add to the one indexed by b.
The common normalization divides every product by the same delta. -/
theorem half_linear_product_sum (a k : ℕ) :
    a*(a+2*(a+k)) + (2*a+k)*k = (a+k)*(2*a+(a+k)) := by ring

/-- Every normalized linear product has square below three times the
original height, independent of which output carries which label. -/
theorem half_linear_product_size {J b F : ℕ} (hb : 0 < b) (hF : 0 < F)
    (hJ : J ≤ b*F) (hscale : b < 3*F) : J^2 < 3*(b*F^3) := calc
  _ ≤ (b*F)^2 := Nat.pow_le_pow_left hJ _
  _ = (b*F^2)*b := by ring
  _ < (b*F^2)*(3*F) := Nat.mul_lt_mul_of_pos_left hscale (by positivity)
  _ = _ := by ring

/-- Combine the actual radical factors. The two possible dyadic losses
after raising to a common power are 2^84 and 2^120. -/
theorem half_radical_product {r x y H J K c d : ℕ}
    (hr : r^3 ≤ H) (hx : x^5 ≤ c*J) (hy : y^7 ≤ d*K)
    (hJ : J^2 < 3*H) (hK : K^2 < 3*H) (hcd : c^42*d^30 ≤ 2^120) :
    (r*x*y)^105 < 2^60*3^18*H^53 := by
  have hH : 0 < H := by omega
  have hlarge : (r*x*y)^210 < 2^120*3^36*H^106 := calc
    _ = (r^3)^70 * (x^5)^42 * (y^7)^30 := by ring
    _ ≤ H^70 * (c*J)^42 * (d*K)^30 :=
      Nat.mul_le_mul (Nat.mul_le_mul (Nat.pow_le_pow_left hr _) (Nat.pow_le_pow_left hx _))
        (Nat.pow_le_pow_left hy _)
    _ = (c^42*d^30*H^70) * (J^2)^21 * (K^2)^15 := by ring
    _ ≤ (2^120*H^70) * (3*H)^21 * (K^2)^15 :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul (Nat.mul_le_mul_right _ hcd)
        (Nat.pow_le_pow_left hJ.le _))
    _ < (2^120*H^70) * (3*H)^21 * (3*H)^15 :=
      Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left hK (by decide)) (by positivity)
    _ = _ := by ring
  by_contra! h
  exact hlarge.not_ge (calc
    2^120*3^36*H^106 = (2^60*3^18*H^53)^2 := by ring
    _ ≤ ((r*x*y)^105)^2 := Nat.pow_le_pow_left h 2
    _ = (r*x*y)^210 := by ring)

/-- Absorb the absolute factor with the elementary height floor, then
with the stronger published height floor. -/
theorem half_radical_uniform_exponents {R H : ℕ} (h7 : 2^7 ≤ H)
    (h : R^105 < 2^60*3^18*H^53) :
    R^35 < H^22 ∧ (2^80 ≤ H → R^840 < H^433) := by
  have h90 : R^105 < 2^90*H^53 :=
    h.trans_le (Nat.mul_le_mul_right _ (by decide : 2^60*3^18 ≤ (2:ℕ)^90))
  constructor
  · have hc : (2:ℕ)^90 ≤ H^13 :=
      (by decide : (2:ℕ)^90 ≤ (2^7)^13).trans (Nat.pow_le_pow_left h7 13)
    by_contra! hcontra
    exact h90.not_ge (calc
      2^90*H^53 ≤ H^13*H^53 := Nat.mul_le_mul_right _ hc
      _ = (H^22)^3 := by ring
      _ ≤ (R^35)^3 := Nat.pow_le_pow_left hcontra 3
      _ = R^105 := by ring)
  · intro h80
    calc
      R^840 = (R^105)^8 := by ring
      _ < (2^90*H^53)^8 := Nat.pow_lt_pow_left h90 (by decide)
      _ = (2^80)^9*H^424 := by ring
      _ ≤ H^9*H^424 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left h80 9)
      _ = H^433 := by ring

#print axioms half_factor_radical
#print axioms half_noncubic_valuation
#print axioms half_linear_product_sum
#print axioms half_linear_product_size
#print axioms half_radical_product
#print axioms half_radical_uniform_exponents

/-- The labelled ordinate of the double gives t=X/H after adding one. -/
theorem conjugate_half_fibre {k : Type*} [CommRing k] (z : k) :
    (z+1)*(z-1)^3 + (2*z+1)^3 = z*(z+2)^3 := by ring

/-- The quartic and its rational inverse after clearing denominators.
Here j=n/d and t=u/d³ on the nonboundary fibre. -/
theorem conjugate_half_elimination {k : Type*} [CommRing k] (z : k) :
    let d := 2*z+1
    let n := z*(z+2)
    let u := z*(z+2)^3
    (n^2*d-u)^2 = 4*u*n*(d-n)^2 ∧ 2*u*(d-n)*z = n*(u-n^2*d) := by
  dsimp only
  constructor <;> ring

/-- Reciprocity and exchange of summands on the polynomial for the smaller ratio. -/
theorem conjugate_half_reorderings {k : Type*} [Field k] (t j : k) (ht : t ≠ 0) (hj : j ≠ 0) :
    let F : k → k → k := fun s x => (x^2-s)^2 - 4*s*x*(1-x)^2
    F (1-t) (1-j) = F t j ∧ t^2*j^4 * F t⁻¹ j⁻¹ = F t j := by
  dsimp only
  constructor
  · ring
  · field_simp [ht, hj]
    ring

#print axioms conjugate_half_fibre
#print axioms conjugate_half_elimination
#print axioms conjugate_half_reorderings

/-- Clear the two companion labels in the reciprocal sum bound 12/35. -/
theorem cubic_companion_product_bound {V W a b H : ℕ} (hH : 0 < H)
    (ha : 0 < a) (hb : 0 < b) (hV : V^a ≤ H) (hW : W^b ≤ H)
    (hs : 35*(a+b) ≤ 12*(a*b)) : (V*W)^35 ≤ H^12 := by
  have hprod : (V*W)^(a*b) ≤ H^(a+b) := calc
    _ = (V^a)^b * (W^b)^a := by rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm b a]
    _ ≤ H^b * H^a := Nat.mul_le_mul (Nat.pow_le_pow_left hV _) (Nat.pow_le_pow_left hW _)
    _ = _ := by rw [← pow_add, Nat.add_comm]
  have hbound : ((V*W)^35)^(a*b) ≤ (H^12)^(a*b) := calc
    _ = ((V*W)^(a*b))^35 := by rw [← pow_mul, ← pow_mul, Nat.mul_comm 35]
    _ ≤ (H^(a+b))^35 := Nat.pow_le_pow_left hprod _
    _ = H^(35*(a+b)) := by rw [← pow_mul, Nat.mul_comm 35]
    _ ≤ H^(12*(a*b)) := Nat.pow_le_pow_right hH hs
    _ = _ := pow_mul H 12 (a*b)
  by_contra! h
  exact (not_le_of_gt (Nat.pow_lt_pow_left h (Nat.mul_ne_zero ha.ne' hb.ne'))) hbound

set_option exponentiation.threshold 5460 in
/-- The radical exception gives more than H^(3/10) in primes occurring once in U. -/
theorem cubic_simple_prime_mass {H R U T : ℕ} (hH : 1 < H) (hU : U ≠ 0)
    (hcube : U^3 ≤ H) (hcomp : T^35 ≤ H^12)
    (hR : R ≤ (∏ l ∈ U.primeFactors, l) * T) (hex : H^103 ≤ R^156) :
    H^3 < (∏ l ∈ U.primeFactors with U.factorization l = 1, l)^10 := by
  let ρ := ∏ l ∈ U.primeFactors, l
  let Q := ∏ l ∈ U.primeFactors with U.factorization l = 1, l
  change R ≤ ρ*T at hR
  have hrad : ρ^2 ≤ U*Q := radical_sq_le_mul_simple_primes hU
  change H^3 < Q^10
  by_contra! hQ
  have hf : H^3605 ≤ H^3601 := calc
    H^3605 = (H^103)^35 := by ring
    _ ≤ (R^156)^35 := Nat.pow_le_pow_left hex _
    _ ≤ ((ρ*T)^156)^35 := Nat.pow_le_pow_left (Nat.pow_le_pow_left hR 156) 35
    _ = (ρ^2)^2730 * (T^35)^156 := by ring
    _ ≤ (U*Q)^2730 * (H^12)^156 :=
      Nat.mul_le_mul (Nat.pow_le_pow_left hrad _) (Nat.pow_le_pow_left hcomp _)
    _ = (U^3)^910 * (Q^10)^273 * (H^12)^156 := by ring
    _ ≤ H^910 * (H^3)^273 * (H^12)^156 := Nat.mul_le_mul_right _
      (Nat.mul_le_mul (Nat.pow_le_pow_left hcube _) (Nat.pow_le_pow_left hQ _))
    _ = H^3601 := by ring
  exact (not_le_of_gt (Nat.pow_lt_pow_right hH (by decide : 3601 < 3605))) hf

/-- The height floor and the base of a largest power pay for all excluded labels. -/
theorem cubic_removed_label_bound {p H : ℕ} (hfloor : 2^80 ≤ H) (hp : 2^p ≤ H) :
    (6*p^2)^5 < H := by
  have grow (d : ℕ) : (6*(80+d)^2)^5 < 2^(80+d) := by
    induction d with
    | zero => decide
    | succ d ih =>
      calc
        (6*(80+d.succ)^2)^5 ≤ 2*(6*(80+d)^2)^5 := by
          rw [Nat.succ_eq_add_one]
          ring_nf
          omega
        _ < 2*2^(80+d) := Nat.mul_lt_mul_of_pos_left ih (by decide)
        _ = 2^(80+d.succ) := by rw [Nat.add_succ, pow_succ, Nat.mul_comm]
  by_cases h : p ≤ 80
  · exact (Nat.pow_le_pow_left (Nat.mul_le_mul_left 6 (Nat.pow_le_pow_left h 2)) 5).trans_lt
      ((grow 0).trans_le hfloor)
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt (lt_of_not_ge h))
    exact (grow d).trans_le hp

/-- Remove exactly the primes dividing N from the multiplicity-one product.
For a cube with companion labels a,b take N=6ab. -/
theorem cubic_retained_prime_product {H R U T N p : ℕ} (hfloor : 2^80 ≤ H)
    (hp : 2^p ≤ H) (hN : 0 < N) (hlabels : N ≤ 6*p^2) (hU : U ≠ 0)
    (hcube : U^3 ≤ H) (hcomp : T^35 ≤ H^12)
    (hR : R ≤ (∏ l ∈ U.primeFactors, l) * T) (hex : H^103 ≤ R^156) :
    H < (∏ l ∈ U.primeFactors with U.factorization l = 1 ∧ ¬l ∣ N, l)^10 := by
  classical
  let S := U.primeFactors.filter (fun l => U.factorization l = 1)
  let J := ∏ l ∈ S with ¬l ∣ N, l
  have hmass : H^3 < (∏ l ∈ S, l)^10 := cubic_simple_prime_mass
    (lt_of_lt_of_le (by decide : 1 < (2:ℕ)^80) hfloor) hU hcube hcomp hR hex
  have hsub : S.filter (fun l => l ∣ N) ⊆ N.primeFactors := by
    intro l hl
    obtain ⟨hs, hdiv⟩ := Finset.mem_filter.mp hl
    exact Nat.mem_primeFactors.mpr
      ⟨Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hs).1, hdiv, hN.ne'⟩
  have hdrop : (∏ l ∈ S with l ∣ N, l) ∣ N :=
    (Finset.prod_dvd_prod_of_subset _ _ _ hsub).trans (Nat.prod_primeFactors_dvd N)
  have hprod : (∏ l ∈ S, l) ≤ N*J := calc
    _ = (∏ l ∈ S with l ∣ N, l) * J :=
      (Finset.prod_filter_mul_prod_filter_not S (fun l => l ∣ N) (fun l => l)).symm
    _ ≤ _ := Nat.mul_le_mul_right J (Nat.le_of_dvd hN hdrop)
  have hcost : N^5 ≤ H := (Nat.pow_le_pow_left hlabels _).trans
    (cubic_removed_label_bound hfloor hp).le
  suffices hJ : H < J^10 by simpa [J, S, Finset.filter_filter] using hJ
  by_contra! h
  exact (Nat.lt_irrefl (H^3)) <| calc
    H^3 < (∏ l ∈ S, l)^10 := hmass
    _ ≤ (N*J)^10 := Nat.pow_le_pow_left hprod _
    _ = (N^5)^2 * J^10 := by ring
    _ ≤ H^2 * H := Nat.mul_le_mul (Nat.pow_le_pow_left hcost _) h
    _ = H^3 := by ring

/-- The other two terms are units at a prime dividing a primitive cube base once. -/
theorem cubic_retained_multiplicity {U T l : ℕ} (hU : U ≠ 0) (hT : T ≠ 0)
    (hone : U.factorization l = 1) (hunit : ¬l ∣ T) : (U^3*T).factorization l = 3 := by
  simp [Nat.factorization_mul (pow_ne_zero 3 hU) hT, Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, hone,
    Nat.factorization_eq_zero_of_not_dvd hunit]

#print axioms cubic_companion_product_bound
#print axioms cubic_simple_prime_mass
#print axioms cubic_removed_label_bound
#print axioms cubic_retained_prime_product
#print axioms cubic_retained_multiplicity

end Beal
