import Mathlib.NumberTheory.FLT.Basic
import Mathlib.Tactic

namespace Beal.DisjointWitnessFailure

/-- Failure of the retained-prime test on all odd primes other than p. -/
def Misses (p n : ℕ) : Prop :=
  ∀ t : ℕ, t.Prime → t ≠ 2 → t ≠ p → p ∣ n.factorization t

/-- A coprime factor keeps the full depth at each of its prime divisors. -/
theorem misses_on_factor {p a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (cop : a.Coprime b) (h : Misses p (a * b)) : Misses p a := by
  intro t ht htwo hchar
  by_cases hta : t ∣ a
  · have htb : ¬ t ∣ b := by
      intro hd
      have hg := Nat.dvd_gcd hta hd
      rw [cop.gcd_eq_one] at hg
      exact ht.ne_one (Nat.dvd_one.mp hg)
    simpa [Nat.factorization_mul ha hb, Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd htb] using h t ht htwo hchar
  · simp [Nat.factorization_eq_zero_of_not_dvd hta]

private theorem power_of_depths {p n : ℕ} (hn : n ≠ 0)
    (depths : ∀ t ∈ n.primeFactors, p ∣ n.factorization t) : ∃ x, n = x ^ p := by
  refine ⟨n.factorization.prod (fun t v => t ^ (v / p)), ?_⟩
  rw [← powMonoidHom_apply, map_finsuppProd]
  nth_rw 1 [← Nat.prod_factorization_pow_eq_self hn]
  refine Finsupp.prod_congr (fun t ht => ?_)
  rw [powMonoidHom_apply, ← pow_mul, Nat.div_mul_cancel (depths t ht)]

/-- A nonshared odd companion must contain the exceptional characteristic
at a depth indivisible by that characteristic. -/
theorem characteristic_on_odd_companion {p n : ℕ} (hn : n ≠ 0) (odd : ¬ 2 ∣ n)
    (h : Misses p n) (unshared : ¬ ∃ x, n = x ^ p) :
    p ∣ n ∧ ¬ p ∣ n.factorization p := by
  have bad : ¬ p ∣ n.factorization p := by
    intro hd
    apply unshared
    apply power_of_depths hn
    intro t ht
    by_cases heq : t = p
    · simpa [heq] using hd
    · have htwo : t ≠ 2 := fun he => odd (he ▸ Nat.dvd_of_mem_primeFactors ht)
      exact h t (Nat.prime_of_mem_primeFactors ht) htwo heq
  refine ⟨?_, bad⟩
  by_contra hp
  exact bad (by simp [Nat.factorization_eq_zero_of_not_dvd hp])

/-- With p absent from the odd part n, the full coefficient on 2^k n is
just 2^(k mod p); the reconstructed power includes the other dyadic depth. -/
theorem dyadic_coefficient {p n : ℕ} (k : ℕ) (hn : n ≠ 0)
    (odd : ¬ 2 ∣ n) (absent : ¬ p ∣ n) (h : Misses p n) :
    ∃ y : ℕ, 2 ^ k * n = 2 ^ (k % p) * y ^ p := by
  obtain ⟨z, hz⟩ := power_of_depths hn (fun t ht =>
    h t (Nat.prime_of_mem_primeFactors ht)
      (fun he => odd (he ▸ Nat.dvd_of_mem_primeFactors ht))
      (fun he => absent (he ▸ Nat.dvd_of_mem_primeFactors ht)))
  refine ⟨2 ^ (k / p) * z, ?_⟩
  rw [hz, mul_pow, ← pow_mul, ← mul_assoc, ← pow_add, Nat.mul_comm (k / p) p,
    Nat.mod_add_div]

/-- One and the same odd input prime occurs in its squarefree part and
with a multiplicity divisible by its true label. -/
theorem nonsquare_input_prime {w p : ℕ} (odd : ¬ 2 ∣ w ^ p) (ns : ¬ IsSquare (w ^ p)) :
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

/-- At a failing p, the opposite odd q-power has p on its actual base.
Its multiplicity is indivisible by p and divisible by q. -/
theorem characteristic_on_opposite_root {p q w : ℕ} (hp : p.Prime) (hw : w ≠ 0)
    (odd : ¬ 2 ∣ w ^ q) (h : Misses p (w ^ q)) (unshared : ¬ ∃ x, w ^ q = x ^ p) :
    p ∣ w ∧ ¬ p ∣ (w ^ q).factorization p ∧ q ∣ (w ^ q).factorization p := by
  obtain ⟨hd, hdepth⟩ := characteristic_on_odd_companion (pow_ne_zero _ hw) odd h unshared
  refine ⟨hp.dvd_of_dvd_pow hd, hdepth, ?_⟩
  simp [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]

#print axioms misses_on_factor
#print axioms characteristic_on_odd_companion
#print axioms dyadic_coefficient
#print axioms nonsquare_input_prime
#print axioms characteristic_on_opposite_root

end Beal.DisjointWitnessFailure

namespace Beal.TotalWitnessFailure

/-- At an odd third term, signed FLT and failure at the shared label force
the characteristic into the third base, selecting the order-prime alternative. -/
theorem odd_third_cofactor_bound {p s w P : ℕ} {a b : ℤ} (hp : p.Prime)
    (flt : FermatLastTheoremFor p) (ha : a ≠ 0) (hb : b ≠ 0) (hw : w ≠ 0)
    (odd : ¬ 2 ∣ w ^ s) (sum : a ^ p - b ^ p = (w : ℤ) ^ s)
    (miss : Beal.DisjointWitnessFailure.Misses p (w ^ s))
    (cofactor : 2 * p + 1 ≤ P ∨ ¬ p ∣ w) :
    p ∣ w ∧ ¬ p ∣ (w ^ s).factorization p ∧ 2 * p + 1 ≤ P := by
  have nonpower : ¬ ∃ z : ℕ, w ^ s = z ^ p := by
    rintro ⟨z, hz⟩
    have hn : z ≠ 0 := by
      rintro rfl
      rw [zero_pow hp.ne_zero] at hz
      exact pow_ne_zero s hw hz
    have hzpow : (w : ℤ) ^ s = (z : ℤ) ^ p := by exact_mod_cast hz
    apply (fermatLastTheoremFor_iff_int.mp flt) z b a (by exact_mod_cast hn) hb ha
    rw [← hzpow, ← sum, sub_add_cancel]
  obtain ⟨hd, hv⟩ := Beal.DisjointWitnessFailure.characteristic_on_odd_companion
    (pow_ne_zero s hw) odd miss nonpower
  have hbase := hp.dvd_of_dvd_pow hd
  exact ⟨hbase, hv, cofactor.resolve_right (fun h => h hbase)⟩

#print axioms odd_third_cofactor_bound

end Beal.TotalWitnessFailure
