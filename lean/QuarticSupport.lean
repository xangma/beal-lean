module

public import Mathlib.Data.Nat.Factorization.Defs
public import Mathlib.Tactic.Abel
public import Mathlib.Algebra.CharP.Lemmas
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Tactic.LinearCombination

/-! Local algebra for the quartic support test. The input ring is the product of
the ramified factors at r. Its square-zero ideal is the kernel of reduction to
the residue fields. The number field and the finite sets are computed separately. -/
public section

namespace Beal.QuarticSupport

variable {R : Type*} [CommRing R]

/-- At r dividing Y, both m-th powers reduce to the same nonzero scalar.
Thus the difference square has no infinitesimal part. -/
theorem fixed_difference (r d m k : ℕ) [Fact r.Prime] [CharP R r]
    (b c v : R) (hb : b^m = v) (hc : c^m = v) (hv : v^(r-1) = 1)
    (hd : r^d = m * (r-1) * k + 1) :
    (-((b-c)^2))^(r^d) = -((b-c)^2) := by
  have fixed (x : R) (hx : x^m = v) : x^(r^d) = x := by
    rw [hd, pow_succ, pow_mul, pow_mul, hx, hv, one_pow, one_mul]
  have h : (b-c)^(r^d) = b-c := by
    rw [sub_pow_char_pow, fixed b hb, fixed c hc]
  rw [← zero_sub ((b-c)^2), sub_pow_char_pow, zero_pow (by
    have := (Fact.out : r.Prime).pos
    exact (Nat.pow_pos this).ne')]
  rw [← pow_mul, Nat.mul_comm 2, pow_mul, h]

theorem unit_period (h : R) (u : IsUnit h) (N : ℕ) (hf : h^(N+1) = h) :
    h^N = 1 := by
  apply u.mul_left_cancel
  rw [← pow_succ', hf, mul_one]

/-- A unit whose N-th power differs from one by a square-zero element. -/
@[expose] def digit (N : ℕ) (x : R) := 1 - x^N

theorem digit_mul (N : ℕ) (x y : R) (h : digit N x * digit N y = 0) :
    digit N (x*y) = digit N x + digit N y := by
  unfold digit at *
  rw [mul_pow]
  linear_combination -h

theorem digit_pow (N : ℕ) (x : R) (hx : digit N x * digit N x = 0) (n : ℕ) :
    digit N (x^n) = (n:R) * digit N x := by
  induction n with
  | zero => simp [digit]
  | succ n ih =>
    rw [pow_succ, digit_mul, ih, Nat.cast_succ, add_mul, one_mul]
    rw [ih, mul_assoc, hx, mul_zero]

theorem digit_prod {ι : Type*} (N : ℕ) (x : ι → R) (a : ι → ℕ)
    (h : ∀ i j, digit N (x i) * digit N (x j) = 0) (s : Finset ι) :
    digit N (∏ i ∈ s, (x i)^(a i)) = ∑ i ∈ s, (a i : R) * digit N (x i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [digit]
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi, Finset.sum_insert hi, digit_mul, ih, digit_pow _ _ (h i i)]
    rw [ih, digit_pow _ _ (h i i), Finset.mul_sum]
    apply Finset.sum_eq_zero
    intro j _
    rw [mul_mul_mul_comm, h i j, mul_zero]

/-- The residual r-th power is eliminated without knowing a root or its logarithm. -/
theorem support_equation {ι : Type*} (r N : ℕ) [CharP R r]
    (x : ι → R) (a : ι → ℕ) (s : Finset ι) (z H : R)
    (h : ∀ i j, digit N (x i) * digit N (x j) = 0)
    (hz : digit N z * digit N z = 0)
    (he : H = (∏ i ∈ s, x i ^ a i) * z^r) (hp : H^N = 1) :
    (∑ i ∈ s, (a i : R) * digit N (x i)) = 0 := by
  have hz' : digit N (z^r) = 0 := by
    rw [digit_pow _ _ hz, CharP.cast_eq_zero R r, zero_mul]
  have hd : digit N H = 0 := by simp [digit, hp]
  rw [he, digit_mul, hz', add_zero, digit_prod N x a h] at hd
  · exact hd
  · rw [hz', mul_zero]

section Sieve
variable {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]

/-- Joint linear map on the multiplicities of the exceptional prime ideals. -/
def equations (A : X →+ R) (B : Y →+ R) (D E : Y →+ X) (y : Y) : R × X :=
  (B y - A (D y), E y - D y)

/-- A certificate tries pairs of vectors, recovers the only possible support
vector using a right inverse for row vectors, and tests the remaining places. -/
theorem pair_exclusion (A : X →+ R) (B : Y →+ R) (D E : Y →+ X)
    (c : R) (inv : R × X → Y) (hinv : ∀ y, inv (equations A B D E y) = y)
    (S T : Set X) (later : X → Y → Prop)
    (test : ∀ x ∈ S, ∀ z ∈ T,
      let t := (-c - A x, z - x)
      let y := inv t
      equations A B D E y = t → ¬ later (x - D y) y)
    (n : X) (y : Y) (ram : A n + B y + c = 0)
    (first : n + D y ∈ S) (second : n + E y ∈ T) (rest : later n y) : False := by
  have key : (-c - A (n + D y), n + E y - (n + D y)) = equations A B D E y := by
    unfold equations
    rw [map_add]
    have hc : -c = A n + B y := (eq_neg_of_add_eq_zero_left ram).symm
    rw [hc]
    congr 1 <;> abel
  have h := test _ first _ second
  dsimp only at h
  rw [key, hinv, add_sub_cancel_right] at h
  exact h rfl rest

/-- An outside factor whose full character vector is in the span of the
allowed columns can be absorbed, simultaneously at every tested prime. -/
theorem absorb {ι : Type*} (A : X →+ R) (B : Y →+ R) (D : ι → Y →+ X)
    (c u : R) (v : ι → X) (n dn : X) (y dy : Y)
    (hu : u = A dn + B dy) (hv : ∀ i, v i = dn + D i dy)
    (ram : A n + B y + c + u = 0) :
    A (n + dn) + B (y + dy) + c = 0 ∧
    ∀ i, (n + dn) + D i (y + dy) = (n + D i y) + v i := by
  constructor
  · rw [hu] at ram
    rw [map_add, map_add]
    exact (show _ = A n + B y + c + (A dn + B dy) by abel).trans ram
  · intro i
    rw [hv, map_add]
    abel

/-- If the outside class were zero, the same correction would remove it
at the ramified prime and all split primes. The certificate forbids this.
Index i and j are the first two split primes. -/
theorem nonzero_class {ι G : Type*} [Zero G] (i j : ι)
    (A : X →+ R) (B : Y →+ R) (D : ι → Y →+ X)
    (c u : R) (v : ι → X) (n : X) (y : Y)
    (S : ι → Set X) (ram : A n + B y + c + u = 0)
    (split : ∀ l, n + D l y + v l ∈ S l)
    (g : G) (span : g = 0 → ∃ dn dy, u = A dn + B dy ∧ ∀ l, v l = dn + D l dy)
    (inv : R × X → Y) (hinv : ∀ t, inv (equations A B (D i) (D j) t) = t)
    (test : ∀ x ∈ S i, ∀ z ∈ S j,
      let t := (-c - A x, z - x)
      let w := inv t
      equations A B (D i) (D j) w = t → ¬ ∀ l, x - D i w + D l w ∈ S l) :
    g ≠ 0 := by
  intro h
  obtain ⟨dn,dy,hu,hv⟩ := span h
  obtain ⟨ram',eq⟩ := absorb A B D c u v n dn y dy hu hv ram
  have ok (l : ι) : (n + dn) + D l (y + dy) ∈ S l := by
    rw [eq]
    exact split l
  exact pair_exclusion A B (D i) (D j) c inv hinv (S i) (S j)
    (fun n' y' => ∀ l, n' + D l y' ∈ S l) test _ _ ram' (ok i) (ok j) ok

end Sieve

/-- The power requirement forces divisibility at the ramified test prime. -/
theorem ramified_input {U W Y a r : ℕ} (hr : r.Prime) (hrW : r ∣ W)
    (hs : ¬ r^2 ∣ W) (ha : 3 ≤ a) (he : U^a = W * Y^2) : r ∣ Y := by
  have hu : r ∣ U := hr.dvd_of_dvd_pow (he.symm ▸ dvd_mul_of_dvd_left hrW (Y^2) : r ∣ U^a)
  have h : r^2 ∣ W * Y^2 := by
    rw [← he]
    exact (pow_dvd_pow_of_dvd hu 2).trans (pow_dvd_pow U (by omega))
  by_contra hn
  have hc := (hr.coprime_iff_not_dvd.mpr hn).pow 2 2
  exact hs (hc.dvd_of_dvd_mul_right h)

/-- Transfer of the forced prime and its multiplicity to the Beal base. -/
theorem transfer {U W Y a r q : ℕ} (hr : r.Prime) (hr2 : 2 < r)
    (hw : W ≠ 0) (hy : Y ≠ 0) (he : U^a = W * Y^2)
    (hq : ¬ q ∣ W) (hn : ¬ r ∣ Y.factorization q) :
    q ∣ U ∧ ¬ r ∣ a ∧ ¬ r ∣ U.factorization q ∧ Even (a * U.factorization q) := by
  have h := congrArg (fun t : ℕ => t.factorization q) he
  simp only [Nat.factorization_pow, Nat.factorization_mul hw (pow_ne_zero 2 hy),
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul,
    Nat.factorization_eq_zero_of_not_dvd hq, zero_add] at h
  have nd : ¬ r ∣ a * U.factorization q := by
    rw [h]
    intro hd
    rcases hr.dvd_mul.mp hd with h2 | hY
    · exact (not_le.mpr hr2) (Nat.le_of_dvd (by decide) h2)
    · exact hn hY
  refine ⟨?_, fun d => nd (dvd_mul_of_dvd_left d _), fun d => nd (dvd_mul_of_dvd_right d _), ?_⟩
  · by_contra hU
    rw [Nat.factorization_eq_zero_of_not_dvd hU, mul_zero] at nd
    exact nd (dvd_zero _)
  · rw [h]
    exact even_two_mul _

/-- In the quotient of the joint character space by the allowed columns,
a nonzero total needs a nonzero contributor of multiplicity prime to r.
No restriction on the number or size of outside primes is used. -/
theorem outside_witness {G : Type*} [AddCommGroup G] (r : ℕ)
    (torsion : ∀ x : G, r • x = 0)
    (s : Finset ℕ) (e : ℕ → ℕ) (v : ℕ → G)
    (h : (∑ q ∈ s, e q • v q) ≠ 0) :
    ∃ q ∈ s, ¬ r ∣ e q ∧ v q ≠ 0 := by
  by_contra nh
  apply h
  apply Finset.sum_eq_zero
  intro q hq
  by_cases hd : r ∣ e q
  · obtain ⟨k,hk⟩ := hd
    rw [hk, Nat.mul_comm, mul_smul, torsion, smul_zero]
  · have hv : v q = 0 := by
      by_contra hv
      exact nh ⟨q, hq, hd, hv⟩
    rw [hv, smul_zero]

/-- Arithmetic conclusion of the character obstruction. The trace-field
calculation supplies the nonzero class of the sum when r divides Y. -/
theorem beal_witness {G : Type*} [AddCommGroup G] {r U W Y a bound : ℕ}
    (hr : r.Prime) (hr2 : 2 < r) (hrW : r ∣ W) (hs : ¬ r^2 ∣ W)
    (ha : 3 ≤ a) (ho : Odd a) (hw : W ≠ 0) (hy : Y ≠ 0)
    (he : U^a = W * Y^2) (torsion : ∀ x : G, r • x = 0)
    (s : Finset ℕ) (v : ℕ → G)
    (out : ∀ q ∈ s, q.Prime ∧ bound < q ∧ ¬ q ∣ W)
    (obstruction : r ∣ Y → (∑ q ∈ s, Y.factorization q • v q) ≠ 0) :
    ∃ q, q.Prime ∧ bound < q ∧ ¬ q ∣ W ∧ q ∣ U ∧
      Even (U.factorization q) ∧ ¬ r ∣ U.factorization q ∧ ¬ r ∣ a ∧ v q ≠ 0 := by
  obtain ⟨q,hq,hnd,hv⟩ := outside_witness r torsion s _ v
    (obstruction (ramified_input hr hrW hs ha he))
  obtain ⟨hp, hlarge, hW⟩ := out q hq
  obtain ⟨hu, hra, hmult, hpar⟩ := transfer hr hr2 hw hy he hW hnd
  refine ⟨q,hp,hlarge,hW,hu,?_,hmult,hra,hv⟩
  rcases Nat.even_or_odd (U.factorization q) with h | h
  · exact h
  · obtain ⟨k,hk⟩ := ho.mul h
    obtain ⟨j,hj⟩ := hpar
    omega

/-- Pass to the square part without assuming its prime support is disjoint from W. -/
theorem square_part {q r D U W : ℕ} (hw : W ≠ 0) (hd : D ≠ 0)
    (h : U = W * D^2) (out : ¬ q ∣ W) (hn : ¬ r ∣ U.factorization q) :
    q ∣ D ∧ ¬ r ∣ D.factorization q := by
  rw [h, Nat.factorization_mul hw (pow_ne_zero 2 hd), Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd out, zero_add, Nat.factorization_pow,
    Finsupp.smul_apply, smul_eq_mul] at hn
  refine ⟨?_, fun hq => hn (dvd_mul_of_dvd_right hq 2)⟩
  by_contra hq
  rw [Nat.factorization_eq_zero_of_not_dvd hq, mul_zero] at hn
  exact hn (dvd_zero _)

/-- The actual (m,W,r) parameters used by the support calculation. -/
def parameters : List (ℕ × ℕ × ℕ) :=
  [(5,7,7), (5,31,31), (5,71,71), (5,111,37),
   (7,15,5), (7,47,47), (7,79,79), (7,95,19), (7,127,127)]

/-- Check the coprimality for the rational m factor and the exponent needed
for Frobenius on both m-th roots before extending to a multiple of d. -/
theorem parameter_check : ∀ t ∈ parameters,
    let m := t.1
    let w := t.2.1
    let r := t.2.2
    r.Prime ∧ 2 < r ∧ r ∣ w ∧ ¬ r^2 ∣ w ∧
    Nat.Coprime r (m*(m-1)) ∧ m*(r-1) ∣ r^(m*(m-1))-1 := by
  decide

#print axioms parameter_check
#print axioms square_part
#print axioms fixed_difference
#print axioms unit_period
#print axioms support_equation
#print axioms pair_exclusion
#print axioms nonzero_class
#print axioms beal_witness
end Beal.QuarticSupport
