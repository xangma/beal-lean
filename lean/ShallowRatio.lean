import Mathlib.Tactic
import Mathlib.FieldTheory.Finite.Basic

/-! Necessary conditions at a prime dividing V exactly once, for an integral binomial root. -/
namespace Beal.ShallowRatio

-- Keep the quadratic term to divide the cofactor by k when k divides x - y.
private lemma expansion (x y : ℤ) (n : ℕ) :
    ∃ t : ℤ, x^(n+2) - y^(n+2) = (x-y) *
      ((n+2 : ℤ)*y^(n+1) + (x-y)*(((n+2).choose 2 : ℕ)*y^n + (x-y)*t)) := by
  induction n with
  | zero => exact ⟨0, by norm_num; ring⟩
  | succ n ih =>
    obtain ⟨t, ht⟩ := ih
    refine ⟨x*t + ((n+2).choose 2 : ℕ)*y^n, ?_⟩
    rw [show (n.succ+2).choose 2 = n+2 + (n+2).choose 2 by
          rw [Nat.choose_succ_succ, Nat.choose_one_right]]
    push_cast
    rw [pow_succ x (n+2), pow_succ y (n+2)]
    linear_combination (norm := (simp only [pow_succ]; ring)) x * ht

private lemma first_order (x y : ℤ) {n : ℕ} (hn : 2 ≤ n) :
    ∃ t : ℤ, x^n - y^n = (x-y) * ((n : ℤ)*y^(n-1) + (x-y)*t) := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le' hn
  obtain ⟨t, ht⟩ := expansion x y r
  exact ⟨_, by push_cast; exact ht⟩

private lemma lift_power {m : ℕ} (hm : m.Prime) {x y : ℤ} (h : x ≡ y [ZMOD (m : ℤ)]) :
    x^m ≡ y^m [ZMOD (m : ℤ)^2] := by
  obtain ⟨t, ht⟩ := first_order y x hm.two_le
  apply Int.modEq_of_dvd
  rw [ht, sq]
  exact mul_dvd_mul h.dvd (dvd_add (dvd_mul_right _ _) (dvd_mul_of_dvd_left h.dvd _))

private lemma cancel_mod {c x y d : ℤ} (hc : IsCoprime d c)
    (h : c*x ≡ c*y [ZMOD d]) : x ≡ y [ZMOD d] := by
  apply Int.modEq_of_dvd
  apply hc.dvd_of_dvd_mul_left
  rw [mul_sub]
  exact h.dvd

/-- Two modular power identities suffice, even with an arbitrary multiplier prime to m. -/
theorem shallow_ratio_congruence {m : ℕ} (hm : m.Prime) {k V α A B : ℤ}
    (hk : IsCoprime (m : ℤ) k) (hv : (m : ℤ) ∣ V)
    (ha : A^m ≡ k*(V-α) [ZMOD (m : ℤ)^2])
    (hb : B^m ≡ -α [ZMOD (m : ℤ)^2]) :
    V ≡ α*(1-k^(m-1)) [ZMOD (m : ℤ)^2] := by
  have d : (m : ℤ) ∣ (m : ℤ)^2 := dvd_pow_self _ (by decide)
  have e : k*B ≡ A [ZMOD (m : ℤ)] := by
    have h := (Int.ModEq.pow_prime_eq_self hm B).symm.trans (hb.of_dvd d)
    have g := (Int.ModEq.pow_prime_eq_self hm A).symm.trans (ha.of_dvd d)
    apply (h.mul_left k).trans
    apply Int.ModEq.trans _ g.symm
    apply Int.modEq_of_dvd
    convert dvd_mul_of_dvd_right hv k using 1
    ring
  have j := lift_power hm e.symm
  rw [mul_pow] at j
  have l := ha.symm.trans (j.trans (hb.mul_left (k^m)))
  apply cancel_mod hk.pow_left
  have eq : k^m = k^(m-1)*k := by rw [← pow_succ, Nat.sub_add_cancel hm.pos]
  rw [eq] at l
  convert l.add_right (k*α) using 1 <;> ring

-- An mth power modulo m² is fixed by raising to m. Descend this through
-- the kth power using the unit derivative k*x^(k-1) modulo m.
private lemma descend_power {m k : ℕ} (hm : m.Prime) (hk : k.Prime)
    (hc : IsCoprime (m : ℤ) k) {x z : ℤ} (hx : IsCoprime (m : ℤ) x)
    (h : x^k ≡ z^m [ZMOD (m : ℤ)^2]) : x^m ≡ x [ZMOD (m : ℤ)^2] := by
  have h₁ := Int.ModEq.pow_prime_eq_self hm x
  have h₂ : (x^m)^k ≡ x^k [ZMOD (m : ℤ)^2] := by
    rw [← pow_mul, mul_comm m k, pow_mul]
    exact (h.pow m).trans ((lift_power hm (Int.ModEq.pow_prime_eq_self hm z)).trans h.symm)
  obtain ⟨t, ht⟩ := first_order (x^m) x hk.two_le
  have hd := h₂.symm.dvd
  rw [ht, mul_add] at hd
  have dd : (m : ℤ)^2 ∣ (x^m-x)*((x^m-x)*t) := by
    rw [sq]
    exact mul_dvd_mul h₁.symm.dvd (dvd_mul_of_dvd_left h₁.symm.dvd _)
  apply Int.ModEq.symm
  apply Int.modEq_of_dvd
  exact (hc.mul_right hx.pow_right).pow_left.dvd_of_dvd_mul_right
    ((dvd_add_left dd).mp hd)

private lemma signed_factor {x y z : ℤ} {m : ℕ} (ho : Odd m)
    (hc : IsCoprime x y) (h : x*y = z^m) : ∃ A : ℤ, x = A^m := by
  have ha := congrArg Int.natAbs h
  rw [Int.natAbs_mul, Int.natAbs_pow] at ha
  obtain ⟨a, he⟩ := exists_eq_pow_of_mul_eq_pow
    (Nat.isUnit_iff.mpr (Int.isCoprime_iff_nat_coprime.mp hc).gcd_eq_one) ha
  rcases Int.natAbs_eq_iff.mp he with e | e
  · exact ⟨a, by simpa using e⟩
  · exact ⟨-(a : ℤ), by rw [ho.neg_pow]; simpa using e⟩

-- With F = V - α divisible by k, write the product as kF times q.
-- Since k divides choose k 2, q reduces to α^(k-1) modulo F.
private lemma divided_factor {V α z : ℤ} {k m : ℕ} (hk : k.Prime) (ho : Odd k)
    (hm : Odd m) (hc : IsCoprime (V-α) α) (hd : (k : ℤ) ∣ V-α)
    (h : V^k - α^k = z^m) : ∃ A : ℤ, (k : ℤ)*(V-α) = A^m := by
  have div : k ∣ k.choose 2 := by
    obtain ⟨r, hr⟩ := ho
    rw [Nat.choose_two_right, show k-1 = 2*r by omega, ← mul_assoc, Nat.mul_comm k 2,
      mul_assoc, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
    exact dvd_mul_right _ _
  obtain ⟨b, hb⟩ := Int.natCast_dvd_natCast.mpr div
  obtain ⟨c, hcv⟩ := hd
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le' hk.two_le
  obtain ⟨t, ht⟩ := expansion V α n
  let q := α^(n+1) + (V-α)*(b*α^n+c*t)
  have hq : IsCoprime (V-α) q := hc.pow_right.add_mul_left_right _
  have hq' := hq.of_isCoprime_of_dvd_left (show ((n+2 : ℕ) : ℤ) ∣ V-α from ⟨c, hcv⟩)
  apply signed_factor hm (hq'.mul_left hq)
  rw [← h, ht, hb]
  unfold q
  push_cast at *
  linear_combination (norm := ring) -((V-α)^2*t)*hcv

/-- The signed right-hand base z absorbs δ, since m is odd. -/
theorem shallow_signed {k m : ℕ} (hk : k.Prime) (ho : Odd k) (hm : m.Prime)
    (hlt : k < m) {V α z : ℤ} (hc : IsCoprime V α)
    (hv : (m : ℤ) ∣ V) (hs : ¬ (m : ℤ)^2 ∣ V) (h : V^k - α^k = z^m) :
    (k : ℤ) ∣ z ∧ (∃ A : ℤ, (k : ℤ)*(V-α) = A^m) ∧
    (-α)^m ≡ -α [ZMOD (m : ℤ)^2] ∧
    V ≡ α*(1-(k : ℤ)^(m-1)) [ZMOD (m : ℤ)^2] := by
  have om := hm.odd_of_ne_two (ne_of_gt (lt_of_le_of_lt hk.two_le hlt))
  have hmk := Nat.isCoprime_iff_coprime.mpr ((Nat.coprime_primes hm hk).mpr hlt.ne')
  have hb : (-α)^m ≡ -α [ZMOD (m : ℤ)^2] := by
    apply descend_power hm hk hmk (hc.of_isCoprime_of_dvd_left hv).neg_right (z := z)
    apply Int.modEq_of_dvd
    rw [← h, ho.neg_pow, sub_neg_eq_add, sub_add_cancel]
    exact dvd_trans (pow_dvd_pow_of_dvd hv 2) (pow_dvd_pow V hk.two_le)
  have hf : IsCoprime (V-α) α := by simpa [sub_eq_add_neg] using hc.add_mul_left_left (-1)
  have pk : Prime (k : ℤ) := Int.prime_iff_natAbs_prime.mpr (by simpa)
  obtain ⟨t, ht⟩ := first_order V α hk.two_le
  have prod := ht.symm.trans h
  -- Otherwise F itself is an mth power. Multiplier 1 would force m² ∣ V.
  have hd : (k : ℤ) ∣ V-α := by
    by_contra hn
    have cop := ((pk.coprime_iff_not_dvd.mpr hn).symm.mul_right
      (hf.pow_right (n := k-1))).add_mul_left_right t
    obtain ⟨A, ha⟩ := signed_factor om cop prod
    have ha' : A^m ≡ 1*(V-α) [ZMOD (m : ℤ)^2] := by rw [one_mul, ha]
    have bad := shallow_ratio_congruence hm (isCoprime_one_right) hv ha' hb
    exact hs (Int.modEq_zero_iff_dvd.mp (by simpa using bad))
  have hz := pk.dvd_of_dvd_pow (show (k : ℤ) ∣ z^m by
    rw [← prod]; exact dvd_mul_of_dvd_left hd _)
  obtain ⟨A, ha⟩ := divided_factor hk ho om hf hd h
  have ha' : A^m ≡ (k : ℤ)*(V-α) [ZMOD (m : ℤ)^2] := by rw [ha]
  exact ⟨hz, ⟨A, ha⟩, hb, shallow_ratio_congruence hm hmk hv ha' hb⟩

/-- All signed primitive inputs, with no ordering or primality condition on a.
The first power congruence uses the exact witness A. The second uses B = -α. -/
theorem primitive_shallow_ratio {k m a : ℕ} (hk : k.Prime) (ho : Odd k)
    (hm : m.Prime) (hlt : k < m) {V U Z α ε δ : ℤ} (hc : IsCoprime V U)
    (he : ε = 1 ∨ ε = -1) (hd : δ = 1 ∨ δ = -1)
    (hα : α^k = ε * U^a) (h : V^k - α^k = δ * Z^m)
    (hv : (m : ℤ) ∣ V) (hs : ¬ (m : ℤ)^2 ∣ V) :
    (k : ℤ) ∣ Z ∧
    (∃ A : ℤ, (k : ℤ)*(V-α) = A^m ∧ A^m ≡ (k : ℤ)*(V-α) [ZMOD (m : ℤ)^2]) ∧
    (-α)^m ≡ -α [ZMOD (m : ℤ)^2] ∧
    V ≡ α*(1-(k : ℤ)^(m-1)) [ZMOD (m : ℤ)^2] := by
  have hcα : IsCoprime V α := by
    apply IsCoprime.of_isCoprime_of_dvd_right _ (dvd_pow_self α hk.ne_zero)
    rw [hα]
    rcases he with rfl | rfl
    · simpa using hc.pow_right (n := a)
    · simpa using (hc.pow_right (n := a)).neg_right
  have om := hm.odd_of_ne_two (ne_of_gt (lt_of_le_of_lt hk.two_le hlt))
  have hz : V^k - α^k = (δ*Z)^m := by
    rw [h]
    rcases hd with rfl | rfl <;> simp [om.neg_pow]
  obtain ⟨dk, ⟨A, ha⟩, hb, result⟩ := shallow_signed hk ho hm hlt hcα hv hs hz
  refine ⟨?_, ⟨A, ha, by rw [ha]⟩, hb, result⟩
  rcases hd with rfl | rfl <;> simpa using dk

end Beal.ShallowRatio
