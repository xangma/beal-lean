module

public import QuarticSupport
public import Mathlib.FieldTheory.Finite.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.RingTheory.Norm.Basic
public import Mathlib.RingTheory.Ideal.Quotient.Operations
public import Mathlib.Tactic.Ring

/-! Character arithmetic for outside primes. The prime existence step in
QuarticRay.md uses class field theory and is explicit in the hypotheses. -/
public section
namespace Beal.QuarticRay

open Beal.QuarticSupport

/-- Take out a rational factor to obtain exact norm one. The even power
makes the element positive at every real embedding. -/
theorem norm_correction {K L : Type*} [Field K] [Field L] [Algebra K L]
    [FiniteDimensional K L] {x : L} (hx : x ≠ 0) (d : ℕ) :
    Algebra.norm K ((x ^ Module.finrank K L / algebraMap K L (Algebra.norm K x))^(2*d)) = 1 := by
  have hn : Algebra.norm K x ≠ 0 := Algebra.norm_ne_zero_iff.mpr hx
  have ha : algebraMap K L (Algebra.norm K x) ≠ 0 := by simpa using hn
  rw [map_pow]
  suffices Algebra.norm K (x ^ Module.finrank K L / algebraMap K L (Algebra.norm K x)) = 1 by
    rw [this, one_pow]
  apply mul_right_cancel₀ (Algebra.norm_ne_zero_iff.mpr ha)
  rw [← map_mul, div_mul_cancel₀ _ ha, one_mul, map_pow, Algebra.norm_algebraMap]

/-- The square-zero input to the support theorem follows at every ramified
factor P² directly from the residue field size and the two unit conditions. -/
theorem ramified_product {A : Type*} [CommRing A] (P : Ideal A) [P.IsMaximal]
    [Fintype (A ⧸ P)] (N : ℕ) (hn : Fintype.card (A ⧸ P) - 1 ∣ N)
    (x y : A ⧸ P^2) (hx : IsUnit x) (hy : IsUnit y) :
    digit N x * digit N y = 0 := by
  let _ := Ideal.Quotient.field P
  let red : (A ⧸ P^2) →+* A ⧸ P := Ideal.Quotient.factor (Ideal.pow_le_self (by decide))
  have step (z : A ⧸ P^2) (hz : IsUnit z) : red (digit N z) = 0 := by
    obtain ⟨k,hk⟩ := hn
    unfold digit
    rw [map_sub, map_one, map_pow, hk, pow_mul,
      FiniteField.pow_card_sub_one_eq_one _ (hz.map red).ne_zero, one_pow, sub_self]
  obtain ⟨a,ha⟩ := Ideal.Quotient.mk_surjective (digit N x)
  obtain ⟨b,hb⟩ := Ideal.Quotient.mk_surjective (digit N y)
  have hp (z : A ⧸ P^2) (hz : IsUnit z) (t : A)
      (ht : Ideal.Quotient.mk (P^2) t = digit N z) : t ∈ P := by
    apply Ideal.Quotient.eq_zero_iff_mem.mp
    change red (Ideal.Quotient.mk (P^2) t) = 0
    rw [ht, step z hz]
  rw [← ha, ← hb, ← map_mul, Ideal.Quotient.eq_zero_iff_mem, pow_two]
  exact Ideal.mul_mem_mul (hp x hx a ha) (hp y hy b hb)

#print axioms ramified_product

/-- The digit map takes 1+v to v on a square-zero ideal. -/
theorem digit_section {R : Type*} [CommRing R] (r N : ℕ) [CharP R r]
    (hN : r ∣ N+1) (v : R) (hv : v*v = 0) :
    IsUnit (1+v) ∧ digit N (1+v) = v := by
  have h : (1+v)*(1-v) = 1 := by linear_combination -hv
  have hpow (k : ℕ) : (1+v)^k = 1+(k:R)*v := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, ih, Nat.cast_succ]
      linear_combination (k:R) * hv
  have hc : (N:R) + 1 = 0 := by
    rw [← Nat.cast_one (R:=R), ← Nat.cast_add]
    obtain ⟨k,hk⟩ := hN
    rw [hk, Nat.cast_mul, CharP.cast_eq_zero R r, zero_mul]
  refine ⟨IsUnit.of_mul_eq_one _ h, ?_⟩
  unfold digit
  rw [hpow, eq_neg_of_add_eq_zero_left hc]
  ring

/-- One inverse multiplier works in all the elementary r-groups. -/
theorem invert_weight {r b : ℕ} (hr : 1 < r) (hb : b.Coprime r) :
    ∃ k : ℕ, ∀ (G : Type*) [AddCommGroup G], (∀ x : G, r • x = 0) →
      ∀ x : G, b • (k • x) = x := by
  let _ : Fact (1 < r) := ⟨hr⟩
  let _ : NeZero r := ⟨by omega⟩
  let k := ((b : ZMod r)⁻¹).val
  have hk : b*k % r = 1 := by
    rw [← ZMod.val_natCast]
    simp only [Nat.cast_mul, k, ZMod.natCast_zmod_val, ZMod.coe_mul_inv_eq_one b hb, ZMod.val_one]
  refine ⟨k, ?_⟩
  intro G inst tors x
  rw [← mul_smul, ← Nat.mod_add_div (b*k) r, hk, add_smul, one_smul,
      mul_smul, tors, add_zero]

/-- The same generator meets all prescribed characters. There is just one
prime-lifting hypothesis for elements coprime to the complete modulus.
The scalar factor (the power of the norm) is invisible to each character. -/
theorem simultaneous {A : Type*} [CommRing A] {ι : Type*} [Finite ι]
    (I : ι → Ideal A) (cop : Pairwise (Function.onFun IsCoprime I))
    (G : ι → Type*) [∀ i, AddCommGroup (G i)]
    (χ : ∀ i, A ⧸ I i → G i)
    (onto : ∀ i (t : G i), ∃ v, IsUnit v ∧ χ i v = t)
    (mul : ∀ i x y, IsUnit x → IsUnit y → χ i (x*y) = χ i x + χ i y)
    (power : ∀ i x, IsUnit x → ∀ k : ℕ, χ i (x^k) = k • χ i x)
    (r a m d : ℕ) (hr : 1 < r) (hb : (2*a*(m*(2*d))).Coprime r)
    (tors : ∀ i (x : G i), r • x = 0)
    (good : A → Prop)
    (lift : ∀ x : A, (∀ i, IsUnit (Ideal.Quotient.mk (I i) x)) →
      ∃ π : A, good π ∧ ∀ i, IsUnit (Ideal.Quotient.mk (I i) π) ∧
        ∃ c, IsUnit c ∧ χ i c = 0 ∧
          Ideal.Quotient.mk (I i) π * c = (Ideal.Quotient.mk (I i) x)^(m*(2*d)))
    (t : ∀ i, G i) :
    ∃ π : A, good π ∧ ∀ i, (2*a) • χ i (Ideal.Quotient.mk (I i) π) = t i := by
  obtain ⟨k,hk⟩ := invert_weight hr hb
  choose u hu hχ using fun i => onto i (k • t i)
  obtain ⟨x,hx⟩ := Ideal.pi_quotient_surjective cop u
  obtain ⟨π,hπ,he⟩ := lift x (fun i => by rw [hx]; exact hu i)
  refine ⟨π,hπ,?_⟩
  intro i
  obtain ⟨hunit,c,hc,hzero,heq⟩ := he i
  have h := congrArg (χ i) heq
  rw [mul i _ _ hunit hc, hzero, add_zero, hx, power i _ (hu i), hχ] at h
  rw [h, ← mul_smul (2*a) (m*(2*d))]
  exact hk (G i) (tors i) (t i)

/-- Scaling a direction by a square scales the prescribed Y by a (2m)-th
power and preserves the trace-square witness. -/
theorem scale {R : Type*} [CommRing R] (m : ℕ) (V W Y Z t u x b : R)
    (eq : V^4 + W*Y^2 = Z^m) (sq : 2*t = u*x^2) :
    (V*b^m)^4 + W*(Y*b^(2*m))^2 = (Z*b^4)^m ∧
    2*(t*b^2) = u*(x*b)^2 := by
  constructor
  · rw [mul_pow, mul_pow, ← pow_mul, ← pow_mul, mul_pow Z, ← pow_mul]
    rw [show m*4 = 4*m by omega, show 2*m*2 = 4*m by omega]
    rw [← eq]
    ring
  · rw [← mul_assoc, sq, mul_pow, mul_assoc]

/-- In the changing rows the freely chosen compensator norm contributes a
square modulo 2m-th powers, since d*r is invertible modulo m. -/
theorem adjust_norm {R : Type*} [CommMonoid R] (W : R) (m r d k t : ℕ)
    (inv : r*d*k = 1 + m*t) :
    (W^k)^(2*r*d) = W^2 * (W^t)^(2*m) := by
  rw [← pow_mul, ← pow_mul, ← pow_add]
  congr 1
  calc
    k * (2*r*d) = 2 * (r*d*k) := by ring
    _ = 2 + t * (2*m) := by rw [inv]; ring

/-- If all unprojected logs coincide, their sum being zero recovers every
coordinate when r does not divide the degree. -/
theorem recover_scalar {r m : ℕ} (hr : 1 < r) (hm : m.Coprime r)
    {G : Type*} [AddCommGroup G] (tors : ∀ x : G, r • x = 0)
    (u : Fin m → G) (c : G) (hc : ∀ i, u i = c)
    (hs : (∑ i, u i) = 0) : ∀ i, u i = 0 := by
  obtain ⟨k,hk⟩ := invert_weight hr hm
  have h : m • c = 0 := by simpa [hc] using hs
  intro i
  rw [hc, ← hk G tors c, ← mul_smul, Nat.mul_comm, mul_smul, h, smul_zero]

#print axioms scale
#print axioms adjust_norm
#print axioms recover_scalar
#print axioms norm_correction
#print axioms digit_section
#print axioms simultaneous
end Beal.QuarticRay
