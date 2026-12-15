module
public import Mathlib.RingTheory.WittVector.Identities
public import Mathlib.RingTheory.WittVector.Teichmuller
public import Mathlib.RingTheory.WittVector.Truncated
public import Mathlib.Tactic

/-! Clearing the Witt ratios in the scaled vanishing argument.
The lift to rational polynomial coefficients for Teichmüller multiplication
follows the ghost-map strategy of Mathlib.RingTheory.WittVector.Teichmuller.
All Witt operations and identities below use mathlib. -/
public section
namespace Beal.WittTransport
open WittVector

variable {p : ℕ} [hp : Fact p.Prime] {R S : Type*} [CommRing R] [CommRing S]

private theorem scaleInvertible [Invertible (p : R)] (a : R) (x : WittVector p R) :
    teichmuller p a * x = WittVector.mk p (fun j => a^(p^j)*x.coeff j) := by
  apply (ghostMap.bijective_of_invertible p R).injective
  funext n
  simp only [ghostMap_apply, map_mul, ghostComponent_teichmuller]
  rw [ghostComponent_apply, ghostComponent_apply, aeval_wittPolynomial, aeval_wittPolynomial,
    Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have h : i ≤ n := Nat.le_of_lt_succ (Finset.mem_range.mp hi)
  rw [WittVector.coeff_mk, mul_pow, ← pow_mul, ← pow_add, Nat.add_sub_of_le h]
  ring

private theorem scaleIntegers {σ : Type*} (a : MvPolynomial σ ℤ)
    (x : WittVector p (MvPolynomial σ ℤ)) (j : ℕ) :
    (teichmuller p a * x).coeff j = a^(p^j)*x.coeff j := by
  let f := MvPolynomial.map (σ := σ) (Int.castRingHom ℚ)
  apply MvPolynomial.map_injective (σ := σ) (Int.castRingHom ℚ) Int.cast_injective
  change f _ = f _
  rw [← map_coeff, map_mul, map_teichmuller, scaleInvertible, WittVector.coeff_mk,
    map_mul, map_pow, map_coeff]

/-- Coefficient law over an arbitrary base, including nonperfect rings in characteristic p. -/
theorem scaleCoeff (a : R) (x : WittVector p R) (j : ℕ) :
    (teichmuller p a * x).coeff j = a^(p^j)*x.coeff j := by
  obtain ⟨u, rfl⟩ := MvPolynomial.counit_surjective R a
  obtain ⟨y, rfl⟩ := WittVector.map_surjective (p := p) (MvPolynomial.counit R)
    (MvPolynomial.counit_surjective R) x
  rw [← map_teichmuller, ← map_mul, map_coeff, scaleIntegers, map_mul, map_pow, map_coeff]

/-- A nilpotent error of index m+1 costs only m extra powers. -/
theorem clearError (x y : R) (w m : ℕ) (hy : y^(m+1) = 0) :
    x^w ∣ (x+y)^(w+m) := by
  rw [add_pow]
  apply Finset.dvd_sum
  intro i _
  by_cases hi : w ≤ i
  · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (pow_dvd_pow x hi) _) _
  · rw [pow_eq_zero_of_le (show m+1 ≤ w+m-i by omega) hy]
    simp

variable [CharP R p]

/-- A first-coordinate zero in length m+1 is killed by raising to m+1. -/
theorem nilpotentTail (x : WittVector p R) (hx : x.coeff 0 = 0) (m : ℕ) :
    (truncate (m+1) x)^(m+1) = 0 := by
  let y := WittVector.mk p (fun j => x.coeff (j+1))
  have hy : x = verschiebung y := by
    apply WittVector.ext
    rintro (_ | j)
    · exact hx
    · rfl
  have ha (n : ℕ) : ∃ z : WittVector p R, x^n = (verschiebung^[n]) z := by
    induction n with
    | zero => exact ⟨1, by rw [pow_zero]; rfl⟩
    | succ n ih =>
      obtain ⟨z, hz⟩ := ih
      rw [pow_succ, hz, hy]
      exact ⟨_, iterate_verschiebung_mul z y n 1⟩
  rw [← map_pow, ← RingHom.mem_ker, mem_ker_truncate]
  obtain ⟨z,hz⟩ := ha (m+1)
  rw [hz]
  intro j hj
  exact iterate_verschiebung_coeff_eq_zero z hj

/-- Denominator clearance as a divisibility over the original Witt vectors. -/
theorem scaleDivides (z : WittVector p R) (w m : ℕ) :
    (truncate (m+1) z)^w ∣
      (truncate (m+1) (teichmuller p (z.coeff 0)))^(w+m) := by
  have h : (teichmuller p (z.coeff 0)-z).coeff 0 = 0 := by
    change constantCoeff (_ - z) = 0
    rw [map_sub, sub_eq_zero]
    rfl
  have hn := nilpotentTail _ h m
  rw [map_sub] at hn
  have hs := clearError (truncate (m+1) z) _ w m hn
  rw [add_comm (truncate (m+1) z), sub_add_cancel] at hs
  exact hs

omit [CharP R p] in
/-- Applying a coefficient map respects finite precision. -/
theorem mapTruncate {u v : WittVector p R} {n : ℕ}
    (f : R →+* S) (h : truncate n u = truncate n v) :
    truncate n (WittVector.map f u) = truncate n (WittVector.map f v) := by
  apply TruncatedWittVector.ext
  intro i
  have h' := congrArg (TruncatedWittVector.coeff i) h
  rw [coeff_truncate, coeff_truncate] at h'
  rw [coeff_truncate, coeff_truncate, map_coeff, map_coeff, h']

/-- On any base change, a Witt ratio y=x/z^w is cleared
coordinatewise using the stated powers of z₀. The numerator b is chosen
over the starting ring, before the map to S and the ratio are supplied. -/
theorem clearRatio (z x : WittVector p R) (w m : ℕ) :
    ∃ b : WittVector p R, ∀ (f : R →+* S),
      ∀ y : WittVector p S,
      truncate (m+1) (WittVector.map f z)^w * truncate (m+1) y =
        truncate (m+1) (WittVector.map f x) →
      ∀ i ≤ m, f (b.coeff i) = (f (z.coeff 0))^((w+m)*p^i) * y.coeff i := by
  obtain ⟨c,hc⟩ := scaleDivides z w m
  obtain ⟨a,ha⟩ := truncate_surjective p (m+1) R c
  rw [← ha, ← map_pow (truncate _) z, ← map_mul, ← map_pow (truncate _)] at hc
  refine ⟨a*x, ?_⟩
  intro f y hy i hi
  have he := mapTruncate f hc
  simp only [map_pow, map_teichmuller, map_mul] at he
  have hr : truncate (m+1) (WittVector.map f (a*x)) =
      truncate (m+1) (teichmuller p ((f (z.coeff 0))^(w+m)) * y) := by
    rw [map_mul, map_mul, map_mul, map_pow, map_pow, he, ← hy]
    ring
  have heq := congrArg (TruncatedWittVector.coeff ⟨i, Nat.lt_succ_of_le hi⟩) hr
  rw [coeff_truncate, coeff_truncate, map_coeff, scaleCoeff, ← pow_mul] at heq
  exact heq

/-- Scaling by the zeroth coefficient suffices to make the entire truncated
Witt vector invertible, with no perfection assumption. -/
theorem truncatedUnit (z : WittVector p R) (m : ℕ) (h : IsUnit (z.coeff 0)) :
    IsUnit (truncate (m+1) z) := by
  have hd := scaleDivides z 1 m
  rw [pow_one] at hd
  exact isUnit_of_dvd_unit hd (((h.map (teichmuller p)).map (truncate (m+1))).pow _)

theorem existsRatio (z x : WittVector p R) (w m : ℕ) (h : IsUnit (z.coeff 0)) :
    ∃ y : WittVector p R,
      truncate (m+1) z^w * truncate (m+1) y = truncate (m+1) x := by
  obtain ⟨u, hu⟩ := (truncatedUnit z m h).pow w
  obtain ⟨y, hy⟩ := truncate_surjective p (m+1) R (↑u⁻¹ * truncate (m+1) x)
  exact ⟨y, by rw [hy, ← hu, ← mul_assoc, Units.mul_inv, one_mul]⟩

variable {ι A : Type*} [CommRing A]

/-- Clear a coordinate polynomial over any coefficient ring, for every
base map f into S and all simultaneous ratios agreeing to precision m+1.
The scale exponent is measured in units of the zeroth Witt coordinate. -/
theorem transport (z : WittVector p R) (x : ι → WittVector p R) (w : ι → ℕ)
    (m L : ℕ) (a : A →+* R) (F : MvPolynomial (ι × Fin (m+1)) A)
    (hF : ∀ d ∈ F.support, (∑ j ∈ d.support, (w j.1 + m) * p^j.2.val * d j) ≤ L) :
    ∃ b : R, ∀ (f : R →+* S) (y : ι → WittVector p S),
      (∀ i, truncate (m+1) (WittVector.map f z)^(w i) * truncate (m+1) (y i) =
        truncate (m+1) (WittVector.map f (x i))) →
      f b = (f (z.coeff 0))^L *
        MvPolynomial.eval₂ (f.comp a) (fun j => (y j.1).coeff j.2.val) F := by
  choose c hc using fun i => clearRatio (S := S) z (x i) (w i) m
  let cost (j : ι × Fin (m+1)) := (w j.1 + m)*p^j.2.val
  let total (d : (ι × Fin (m+1)) →₀ ℕ) := ∑ j ∈ d.support, cost j * d j
  refine ⟨∑ d ∈ F.support, z.coeff 0^(L-total d) * a (F.coeff d) *
    ∏ j ∈ d.support, (c j.1).coeff j.2.val ^ d j, ?_⟩
  intro f y hy
  rw [map_sum, MvPolynomial.eval₂_eq, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro d hd
  have e : (∏ j ∈ d.support, f ((c j.1).coeff j.2.val) ^ d j) =
      f (z.coeff 0)^total d * ∏ j ∈ d.support, (y j.1).coeff j.2.val ^ d j := by
    rw [show f (z.coeff 0)^total d =
      ∏ j ∈ d.support, f (z.coeff 0)^(cost j*d j) from
        (Finset.prod_pow_eq_pow_sum _ _ _).symm, ← Finset.prod_mul_distrib]
    apply Finset.prod_congr rfl
    intro j _
    rw [hc j.1 f (y j.1) (hy j.1) j.2.val (Nat.le_of_lt_succ j.2.isLt), mul_pow, ← pow_mul]
  simp only [map_mul, map_prod, map_pow]
  rw [e, RingHom.comp_apply]
  have h : f (z.coeff 0)^(L-total d)*f (z.coeff 0)^total d = f (z.coeff 0)^L := by
    rw [← pow_add, Nat.sub_add_cancel (show total d ≤ L from hF d hd)]
  rw [← h]
  ring

/-- The transported element has degree L under simultaneous scaling.
The two base maps agree on coefficients, scale z by a Teichmüller vector
and scale xᵢ by its wᵢ-th power. Only the first map needs to invert z₀. -/
theorem homogeneousTransport [CharP S p] (z : WittVector p R) (x : ι → WittVector p R)
    (w : ι → ℕ) (m L : ℕ) (a : A →+* R) (F : MvPolynomial (ι × Fin (m+1)) A)
    (hF : ∀ d ∈ F.support, (∑ j ∈ d.support, (w j.1 + m) * p^j.2.val * d j) ≤ L) :
    ∃ b : R, (∀ (f : R →+* S) (y : ι → WittVector p S),
      (∀ i, truncate (m+1) (WittVector.map f z)^(w i) * truncate (m+1) (y i) =
        truncate (m+1) (WittVector.map f (x i))) →
      f b = (f (z.coeff 0))^L *
        MvPolynomial.eval₂ (f.comp a) (fun j => (y j.1).coeff j.2.val) F) ∧
      ∀ (f g : R →+* S) (t : S), f.comp a = g.comp a → IsUnit (f (z.coeff 0)) →
        WittVector.map g z = teichmuller p t * WittVector.map f z →
        (∀ i, WittVector.map g (x i) = teichmuller p t ^ w i * WittVector.map f (x i)) →
        g b = t^L * f b := by
  obtain ⟨b,hb⟩ := transport (S := S) z x w m L a F hF
  refine ⟨b,hb,?_⟩
  intro f g t ha hu hz hx
  have hu' : IsUnit ((WittVector.map f z).coeff 0) := by rw [map_coeff]; exact hu
  choose y hy using fun i => existsRatio (WittVector.map f z) (WittVector.map f (x i))
    (w i) m hu'
  have hy' (i : ι) : truncate (m+1) (WittVector.map g z)^(w i) * truncate (m+1) (y i) =
      truncate (m+1) (WittVector.map g (x i)) := by
    rw [hz, hx i, map_mul, mul_pow, mul_assoc, hy i, map_mul, map_pow]
  have hz' : g (z.coeff 0) = t * f (z.coeff 0) := by
    rw [← map_coeff, hz, scaleCoeff, pow_zero, pow_one, map_coeff]
  rw [hb g y hy', hb f y hy, hz', ha, mul_pow, mul_assoc]

#print axioms nilpotentTail
#print axioms scaleDivides
#print axioms clearRatio
#print axioms transport
#print axioms homogeneousTransport

end Beal.WittTransport
