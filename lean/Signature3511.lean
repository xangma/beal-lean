import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.QuadraticAlgebra.Basic
import Mathlib.AlgebraicGeometry.EllipticCurve.Weierstrass
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.FieldTheory.Separable
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic

/-!
# Trace tests for the signature (3,5,11)

For A³ + B⁵ = C¹¹, take (a,b,c) = (B,-C,A) in Pacetti–Villagra Torcomian,
*On the generalized Fermat equation of signature (5,p,3)*, §7.
When C is odd and divisible by 15, Theorem 7.8 gives level (45) over K = ℚ(√5)
once residual irreducibility is established. The same level applies when
10 ∣ A and 3 ∣ C, when 6 ∣ B and 5 ∣ C, and when 10 ∣ A and 3 ∣ B.
In the last case the Frey curve acquires good reduction over a quintic
extension at 3, where the quadratic self-twist of form e stays ramified.
More generally, if 3 ∣ B*C and 5 ∣ A*C then every odd C is excluded.
For even C, point counts over small local extensions give irreducibility
whenever 3 ∣ B or 5 ∣ A. In the remaining reducible case a unit relation
above 11 and the joint trace comparison at 29 force 870 ∣ C. The branches
of the two nodal fibres at 2 and 29 then identify the quadratic character.
Eleven splits in K. The two coefficient reductions of a fixed Frobenius trace
must come from the same algebraic number. A rational trace repeats. For a
quadratic trace the two residues have its prescribed sum and product.

Signature3511.md gives the local argument. CuspExclusion.md uses the resulting
residual lines and divisibilities to exclude the full level-(45) branch.
This file checks the valuations, matrix arguments, orbit identifications and
trace comparisons. The Frey representation, local type and modularity theorems,
the twisting theorem and the completeness of the Hecke catalogue are external
inputs. verify_signature3511.py recomputes the auxiliary trace tables.

Sources for the tables:
* https://sweet.ua.pt/apacetti/papers/3rp.pdf (Theorem 7.8 and equations 37–40).
* https://github.com/lucasvillagra/GFE-5p3/blob/e88f914c577ab6cf9a45e5cdd82c1993477fb423/Outputs/Data.txt
* LMFDB hmf_forms and hmf_hecke, field 2.2.5.1 and level 2025.1.
  https://www.lmfdb.org/ModularForm/GL2/TotallyReal/?field_label=2.2.5.1&level_norm=2025
-/

namespace Beal.Signature3511

/-- The exponent-two conductor test at 3 when 3 divides A. Here u is
the residue of A after removing its entire power of 3. -/
theorem conductorAtThreeForCubicBase :
    ∀ u b : ZMod 9, u.val % 3 ≠ 0 →
      ((b ^ 5 = 2 * u ^ 3 ∨ b ^ 5 = -(2 * u ^ 3)) ↔ (b = 4 ∨ b = -4)) := by
  decide +kernel

/-- An odd right side forces exactly one of the two summands' bases to be
even, so only the zero and infinity specializations occur at 2. -/
theorem distinctParity {A B C : ℕ} (h : A^3 + B^5 = C^11) (hc : Odd C) :
    (A : ZMod 2) ≠ (B : ZMod 2) := by
  have h₂ : (A : ZMod 2)^3 + (B : ZMod 2)^5 = (C : ZMod 2)^11 := by
    simpa only [Nat.cast_add, Nat.cast_pow] using congrArg (fun n : ℕ => (n : ZMod 2)) h
  obtain ⟨k, hk⟩ := hc
  have hc₂ : (C : ZMod 2) = 1 := by simp [hk, show (2 : ZMod 2) = 0 by decide]
  rw [hc₂, one_pow] at h₂
  exact (by decide +kernel : ∀ u v : ZMod 2, u^3 + v^5 = 1 → u ≠ v) _ _ h₂

/-- A prime of the right-hand base divides neither left-hand base. -/
theorem unitsAtPrimeOfRightBase {A B C p : ℕ} (h : A^3 + B^5 = C^11) (hab : A.Coprime B)
    (hp : p.Prime) (hc : p ∣ C) : ¬ p ∣ A ∧ ¬ p ∣ B := by
  have hs : p ∣ A^3 + B^5 := h ▸ hc.trans (dvd_pow_self C (by decide : 11 ≠ 0))
  have noBoth : p ∣ A → p ∣ B → False := fun ha hb =>
    (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, ha, hb⟩) hab
  constructor
  · intro ha
    have ha₃ := ha.trans (dvd_pow_self A (by decide : 3 ≠ 0))
    exact noBoth ha (hp.dvd_of_dvd_pow ((Nat.dvd_add_iff_right ha₃).mpr hs))
  · intro hb
    have hb₅ := hb.trans (dvd_pow_self B (by decide : 5 ≠ 0))
    exact noBoth (hp.dvd_of_dvd_pow ((Nat.dvd_add_iff_left hb₅).mpr hs)) hb

/-- In the odd multiple-of-15 case the denominator of 1−t is a unit at 3
and 5, and the numerator is divisible by 15¹¹. -/
theorem atPrimesOfFifteen {A B C : ℕ} (h : A^3 + B^5 = C^11) (hab : A.Coprime B)
    (hc : 15 ∣ C) :
    (∀ p : ℕ, p.Prime → p ∣ 15 → ¬ p ∣ A ∧ ¬ p ∣ B) ∧ 15^11 ∣ A^3 + B^5 :=
  ⟨fun _ hp hd => unitsAtPrimeOfRightBase h hab hp (hd.trans hc), h ▸ pow_dvd_pow_of_dvd hc 11⟩

/-- In the two additional cases an even left base already forces C odd. -/
theorem oddRightOfEvenBase {A B C : ℕ} (h : A^3 + B^5 = C^11) (hab : A.Coprime B)
    (heven : 2 ∣ A ∨ 2 ∣ B) : Odd C := by
  by_contra hodd
  have h₂ : 2 ∣ C := (even_iff_two_dvd.mp (Nat.not_odd_iff_even.mp hodd))
  obtain ⟨ha, hb⟩ := unitsAtPrimeOfRightBase h hab Nat.prime_two h₂
  exact heven.elim ha hb

/-- Each stated divisibility pattern gives the same two conductor exponents.
The last disjunction chooses a place with special inertia according to parity. -/
theorem inputsForThreeExclusions {A B C : ℕ} (h : A^3 + B^5 = C^11) (hab : A.Coprime B)
    (pattern : (Odd C ∧ 15 ∣ C) ∨ (10 ∣ A ∧ 3 ∣ C) ∨ (6 ∣ B ∧ 5 ∣ C)) :
    Odd C ∧ 3 ∣ B*C ∧ 5 ∣ A*C ∧ ((2 ∣ A ∧ 3 ∣ C) ∨ (2 ∣ B ∧ 5 ∣ C)) := by
  rcases pattern with ⟨ho, h15⟩ | ⟨h10, h3⟩ | ⟨h6, h5⟩
  · have h3 := dvd_trans (by decide : 3 ∣ 15) h15
    have h5 := dvd_trans (by decide : 5 ∣ 15) h15
    refine ⟨ho, dvd_mul_of_dvd_right h3 _, dvd_mul_of_dvd_right h5 _, ?_⟩
    have parity := (by decide +kernel : ∀ x y : ZMod 2, x ≠ y → x = 0 ∨ y = 0)
      _ _ (distinctParity h ho)
    exact parity.elim (fun ha => Or.inl ⟨(ZMod.natCast_eq_zero_iff _ _).mp ha, h3⟩)
      (fun hb => Or.inr ⟨(ZMod.natCast_eq_zero_iff _ _).mp hb, h5⟩)
  · have h2 := dvd_trans (by decide : 2 ∣ 10) h10
    have h5 := dvd_trans (by decide : 5 ∣ 10) h10
    exact ⟨oddRightOfEvenBase h hab (Or.inl h2), dvd_mul_of_dvd_right h3 _,
      dvd_mul_of_dvd_left h5 _, Or.inl ⟨h2, h3⟩⟩
  · have h2 := dvd_trans (by decide : 2 ∣ 6) h6
    have h3 := dvd_trans (by decide : 3 ∣ 6) h6
    exact ⟨oddRightOfEvenBase h hab (Or.inr h2), dvd_mul_of_dvd_left h3 _,
      dvd_mul_of_dvd_right h5 _, Or.inr ⟨h2, h5⟩⟩

theorem inputsForFormE {A B C : ℕ} (h : A^3 + B^5 = C^11) (hab : A.Coprime B)
    (h10 : 10 ∣ A) (h3 : 3 ∣ B) :
    Odd C ∧ 2 ∣ A ∧ 3 ∣ B*C ∧ 5 ∣ A*C ∧ (A : ZMod 3) ≠ 0 := by
  have h2 := dvd_trans (by decide : 2 ∣ 10) h10
  refine ⟨oddRightOfEvenBase h hab (Or.inl h2), h2, dvd_mul_of_dvd_left h3 _,
    dvd_mul_of_dvd_left (dvd_trans (by decide : 5 ∣ 10) h10) _, ?_⟩
  intro ha
  exact (Nat.Prime.not_coprime_iff_dvd.mpr
    ⟨3, by decide, (ZMod.natCast_eq_zero_iff _ _).mp ha, h3⟩) hab

/-- The residue units required by the two smooth models follow from primitivity. -/
theorem unitsForLocalModels {A B : ℕ} (hab : A.Coprime B) :
    (3 ∣ B → (A : ZMod 3) ≠ 0) ∧ (5 ∣ A → (B : ZMod 5) ≠ 0) := by
  constructor
  · intro hb ha
    exact (Nat.Prime.not_coprime_iff_dvd.mpr
      ⟨3, Nat.prime_three, (ZMod.natCast_eq_zero_iff _ _).mp ha, hb⟩) hab
  · intro ha hb
    exact (Nat.Prime.not_coprime_iff_dvd.mpr
      ⟨5, Nat.prime_five, ha, (ZMod.natCast_eq_zero_iff _ _).mp hb⟩) hab

theorem remainingRightBase {A B C : ℕ} (hc : Even C)
    (h3 : 3 ∣ B*C) (h5 : 5 ∣ A*C) (hb : ¬ 3 ∣ B) (ha : ¬ 5 ∣ A) : 30 ∣ C := by
  have h3c := (Nat.prime_three.dvd_mul.mp h3).resolve_left hb
  have h5c := (Nat.prime_five.dvd_mul.mp h5).resolve_left ha
  have h6 := (by decide : Nat.Coprime 2 3).mul_dvd_of_dvd_of_dvd (even_iff_two_dvd.mp hc) h3c
  exact (by decide : Nat.Coprime 6 5).mul_dvd_of_dvd_of_dvd h6 h5c

theorem rightBaseAfterPrime29 {C : ℕ} (h30 : 30 ∣ C) (h29 : 29 ∣ C) : 870 ∣ C :=
  (by decide : Nat.Coprime 30 29).mul_dvd_of_dvd_of_dvd h30 h29

theorem rightBaseAfterSplitPrimes {C : ℕ} (h870 : 870 ∣ C) (h19 : 19 ∣ C)
    (h31 : 31 ∣ C) (h41 : 41 ∣ C) (h59 : 59 ∣ C) (h61 : 61 ∣ C) : 75613658370 ∣ C := by
  have h := Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd h870 h19)
    h31) h41) h59) h61
  exact h

theorem rightBaseAfterEleven {C : ℕ} (h : 75613658370 ∣ C) (h11 : 11 ∣ C) :
    831750242070 ∣ C := Nat.lcm_dvd h h11

theorem rightBaseAfterInertPrimes {C : ℕ} (h : 831750242070 ∣ C)
    (h7 : 7 ∣ C) (h13 : 13 ∣ C) (h23 : 23 ∣ C) : 1740853256652510 ∣ C :=
  Nat.lcm_dvd (Nat.lcm_dvd (Nat.lcm_dvd h h7) h13) h23

/-- A negative parameter in lowest terms recovers the two powers exactly.
The imposed divisor of C gives an eleventh-power modulus for their sum. -/
theorem reducedParameter {A B C m n D : ℕ} (hA : A ≠ 0) (hn : n ≠ 0)
    (hab : A.Coprime B) (hmn : m.Coprime n) (hsol : A^3 + B^5 = C^11) (hd : D ∣ C)
    (ht : -(m : ℚ) / n = -(B : ℚ)^5 / (A : ℚ)^3) :
    m = B^5 ∧ n = A^3 ∧ m+n = C^11 ∧ D^11 ∣ m+n ∧ D^11 ≤ 2*max m n := by
  have haQ : (A : ℚ) ≠ 0 := by exact_mod_cast hA
  have hnQ : (n : ℚ) ≠ 0 := by exact_mod_cast hn
  have he := (div_eq_div_iff hnQ (pow_ne_zero 3 haQ)).mp ht
  have hQ : (m : ℚ)*(A : ℚ)^3 = (n : ℚ)*(B : ℚ)^5 := by linarith
  have h : m*A^3 = n*B^5 := by exact_mod_cast hQ
  have hc := (hab.symm.pow_left 5).pow_right 3
  have hm : m = B^5 := Nat.dvd_antisymm
    (hmn.dvd_of_dvd_mul_left (h ▸ dvd_mul_right m (A^3)))
    (hc.dvd_of_dvd_mul_right (h.symm ▸ dvd_mul_left (B^5) n))
  have hden : n = A^3 := Nat.dvd_antisymm
    (hmn.symm.dvd_of_dvd_mul_left (h.symm ▸ dvd_mul_right n (B^5)))
    (hc.symm.dvd_of_dvd_mul_right (h ▸ dvd_mul_left (A^3) m))
  have hsum : m+n = C^11 := by rw [hm, hden, add_comm, hsol]
  have hdvd : D^11 ∣ m+n := hsum ▸ pow_dvd_pow_of_dvd hd 11
  have hle := Nat.le_of_dvd (by omega : 0 < m+n) hdvd
  exact ⟨hm, hden, hsum, hdvd, by
    have := Nat.le_max_left m n
    have := Nat.le_max_right m n
    omega⟩

theorem candidateHeight {m n : ℕ} (h : 1740853256652510^11 ≤ 2*max m n) :
    10^167 < max m n := by
  have : (2*10^167 : ℕ) < 1740853256652510^11 := by decide +kernel
  omega

/-- At 11 the Weil polynomial is X⁴−sX³+cX²−11sX+121. If a subgroup
of order 121 is killed by Frobenius plus 1 and by Frobenius minus 10,
the two degrees give a double root −1 modulo 11. -/
theorem signedDegreesAtEleven (s c : ℤ) (hneg : 121 ∣ 122 + 12*s + c)
    (hten : 121 ∣ 10121 - 1110*s + 100*c) : 11 ∣ s+2 ∧ 11 ∣ c-1 := by
  obtain ⟨a, ha⟩ := hneg
  obtain ⟨b, hb⟩ := hten
  let d := 100*a-b-17-19*s
  have hs : s+2 = 11*d := by dsimp [d]; omega
  exact ⟨⟨d, hs⟩, ⟨11*a-9-12*d, by omega⟩⟩

/-- The order of contact with t = 1 determines a multiple of the exponent. -/
theorem parameterContact {A B C p q : ℕ} [Fact q.Prime] (hA : A ≠ 0) (hC : C ≠ 0)
    (h : A^3 + B^5 = C^p) (hqA : ¬ q ∣ A) :
    padicValRat q (-(B : ℚ)^5 / (A : ℚ)^3 - 1) = (p : ℤ) * multiplicity q C := by
  have hA' : (A : ℚ) ≠ 0 := by exact_mod_cast hA
  have hC' : (C : ℚ) ≠ 0 := by exact_mod_cast hC
  have hQ : (A : ℚ)^3 + (B : ℚ)^5 = (C : ℚ)^p := by exact_mod_cast h
  have ht : -(B : ℚ)^5 / (A : ℚ)^3 - 1 = -((C : ℚ)^p / (A : ℚ)^3) := by
    field_simp [hA']
    linarith
  rw [ht, padicValRat.neg, padicValRat.div (pow_ne_zero _ hC') (pow_ne_zero _ hA'),
      padicValRat.pow, padicValRat.pow, padicValRat.of_nat, padicValRat.of_nat,
      multiplicity_eq_zero_of_not_dvd hqA]
  simp

/-- Valuation threshold in Proposition 7.4 at a prime dividing C. -/
theorem parameterValuation {A B C q : ℕ} [hq : Fact q.Prime] (hA : A ≠ 0) (hC : C ≠ 0)
    (h : A^3 + B^5 = C^11) (hab : A.Coprime B) (hc : q ∣ C) :
    11 ≤ padicValRat q (-(B : ℚ)^5 / (A : ℚ)^3 - 1) := by
  rw [parameterContact hA hC h (unitsAtPrimeOfRightBase h hab hq.out hc).1]
  have hqC := one_le_multiplicity_of_dvd hC hc
  omega

/-- The discriminant, j numerator and Tate splitting data for the companion curve. -/
theorem companionInvariants (t : ℚ) :
    let E : WeierstrassCurve ℚ := ⟨1, 0, 0, 0, -t/432⟩
    E.c₄ = 1 ∧ E.c₆ = 2*t-1 ∧ E.Δ = t*(1-t)/432 := by
  refine ⟨?_, ?_, ?_⟩ <;>
    simp only [WeierstrassCurve.c₄, WeierstrassCurve.c₆, WeierstrassCurve.Δ,
      WeierstrassCurve.b₂, WeierstrassCurve.b₄, WeierstrassCurve.b₆, WeierstrassCurve.b₈] <;> ring

/-- Factor the numerator of j − 1728 on X₀(5). -/
theorem companionIsogenyFactorization (s : ℚ) :
    (s^2 + 10*s + 5)^3 - 1728*s = (s^2 + 4*s - 1)^2 * (s^2 + 22*s + 125) := by
  ring

/-- A rational 5-isogeny parameter for the companion gives a point on a fixed quartic. -/
theorem companionIsogenyQuartic {s t : ℚ} (hr : s^2 + 4*s - 1 ≠ 0)
    (h : t*(1-t)*(s^2 + 10*s + 5)^3 = 432*s) :
    (((1-2*t)*(s^2 + 10*s + 5)^2)/(s^2 + 4*s - 1))^2 =
      (s^2 + 10*s + 5)*(s^2 + 22*s + 125) := by
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hr)]
  linear_combination -4*(s^2 + 10*s + 5)*h

/-- Exact level norms and Hecke traces at either prime over 11 for the
weight-two newforms of level dividing (2)(3)(√5) over ℚ(√5). -/
def companionLevelsAtEleven : List (ℕ × ℤ) := [(36, 2), (45, -4), (180, 0)]

/-- Multiplicative reduction at 11 rules out every companion form modulo
every prime p ≥ 13. The two possible Frobenius traces are 12 and −12. -/
theorem noCompanionFormAtEleven {p level : ℕ} (hp : p.Prime) (hlarge : 13 ≤ p)
    {a s : ℤ} (ha : (level, a) ∈ companionLevelsAtEleven) (hs : s = 12 ∨ s = -12) :
    ¬ a ≡ s [ZMOD (p : ℤ)] := by
  intro h
  have hd : (p : ℤ) ∣ (Nat.factorial 8 : ℕ) := by
    apply h.dvd.trans
    simp only [companionLevelsAtEleven, List.mem_cons, List.not_mem_nil, or_false,
      Prod.mk.injEq] at ha
    rcases ha with ⟨_, rfl⟩ | ⟨_, rfl⟩ | ⟨_, rfl⟩ <;>
      rcases hs with rfl | rfl <;> decide
  have hd' : p ∣ Nat.factorial 8 := by exact_mod_cast hd
  have hsmall : p ≤ 8 := (Nat.Prime.dvd_factorial hp).mp hd'
  omega

/-- Residues of the odd cubic base when its signed squareclass is a
square at 5 and 11, and the equation forces A = ±1 mod 11. -/
theorem commonLineResidues :
    ((List.range 220).filter fun a =>
      a % 2 == 1 && (a % 5 == 1 || a % 5 == 4) && (a % 11 == 1 || a % 11 == 10) &&
      (List.range 11).any (fun x => x*x % 11 ==
        (if a % 4 == 1 then a % 11 else (11 - a % 11) % 11))) = [1,89,131,219] := by
  decide +kernel

/-- Take M = 9h, v = M^(p−1), m = M^p. The factor 1+v*k is a local
p-th power at each prime of M for p ≥ 13. -/
theorem commonCuspIntegers (h v a b m : ℤ) (ha : a = 3*h*v-1)
    (hm : m = 9*h*v) (hb : b = 1+a*m^2) :
    IsCoprime a b ∧ ∃ k : ℤ, a^3+b^5 = m*(1+v*k) := by
  refine ⟨⟨-m^2, 1, ?_⟩, ⟨-3*h+3*h^2*v+9*h*a*(b^4+b^3+b^2+b+1), ?_⟩⟩
  · rw [hb]; ring
  · rw [hb, hm, ha]; ring

/-! At 2, the residue of the unit part of the parameter is 1. We evaluate
the two Jacobi sums in (38) and (39) over 𝔽₁₆. A four-bit integer represents
a polynomial modulo X⁴+X+1. Multiplication by X shifts and reduces by 19
(binary 10011). Addition of 1 toggles the low bit. -/

private def powerOfX : ℕ → ℕ
  | 0 => 1
  | k + 1 =>
    let v := 2 * powerOfX k
    if v < 16 then v else v ^^^ 19

private def powers : List ℕ := (List.range 15).map powerOfX

theorem nonzeroFieldElementsAtTwo :
    (∀ k : Fin 15, k.val + 1 ∈ powers) ∧ powers.length = 15 ∧ powerOfX 15 = 1 := by
  decide +kernel

/-- Point count of y² + x³y = x, using the multiplicative subgroup of
order 3 or 15 in the polynomial basis above, and both points at infinity. -/
private def quinticEvenPoints (stride : ℕ) : ℕ :=
  let elements := 0 :: (List.range (15 / stride)).map fun i => powerOfX (stride * i)
  let mul := fun x y => if x = 0 ∨ y = 0 then 0
    else powerOfX ((powers.idxOf x + powers.idxOf y) % 15)
  2 + (elements.map fun x =>
    let cube := mul (mul x x) x
    elements.countP fun y => (mul y y ^^^ mul cube y) == x).sum

theorem quinticEvenPointCounts : quinticEvenPoints 5 = 5 ∧ quinticEvenPoints 1 = 33 := by
  decide +kernel

/-- Exponents of ζ for χᵃ(x) χᵇ(1−x), with x running over 𝔽₁₆ minus 0 and 1. -/
private def jacobiExponents (a b : ℕ) : List ℕ :=
  (List.range' 1 14).map fun k => (a*k + b * powers.idxOf (powerOfX k ^^^ 1)) % 15

private def jacobi {R : Type*} [CommRing R] (w : R) (a b : ℕ) : R :=
  ((jacobiExponents a b).map fun k => w ^ k).sum

/-- Exact identities at any root of Φ₁₅. The weight-one Frobenius trace
over 𝔽₁₆ is the negative of the corresponding sum. -/
theorem jacobiAtTwo {R : Type*} [CommRing R] (w : R)
    (hw : w^8 - w^7 + w^5 - w^4 + w^3 - w + 1 = 0) :
    jacobi w 2 7 + jacobi w 9 8 = 8 ∧ jacobi w 2 8 + jacobi w 10 7 = 7 := by
  have t₁ : jacobiExponents 2 7 = [0,0,14,0,5,13,2,0,7,10,1,11,8,4] := by decide +kernel
  have t₂ : jacobiExponents 9 8 = [11,7,4,14,5,8,0,13,2,10,0,1,0,0] := by decide +kernel
  have t₃ : jacobiExponents 2 8 = [4,8,13,1,0,11,11,2,14,0,13,7,14,7] := by decide +kernel
  have t₄ : jacobiExponents 10 7 = [8,1,8,2,0,1,13,4,4,0,14,2,7,11] := by decide +kernel
  simp only [jacobi, t₁, t₂, t₃, t₄, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
  constructor
  · linear_combination (2*w + 4*w^2 + 4*w^3 + 4*w^4 + 4*w^5 + 2*w^6) * hw
  · linear_combination (-3 + 3*w^2 + 6*w^3 + 6*w^4 + 6*w^5 + 3*w^6) * hw

private abbrev F := ZMod 11

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩

/-- The golden ratio satisfies X²−X−1. Its two reductions above 11 are
4 and 8. Reducing u+v·(1+√5)/2 at both gives its trace and norm modulo 11. -/
theorem pairedCoefficientReductions :
    ∀ u v : F, (u + 4*v) + (u + 8*v) = 2*u + v ∧
      (u + 4*v) * (u + 8*v) = u^2 + u*v - v^2 := by decide +kernel

/-- The totally positive unit ((1+√5)/2)² reduces to 5 and 9 above 11.
Reciprocity for the square of a finite-flat line character forces its
two inertia exponents to agree. -/
theorem reducibleUnitConstraint :
    ((4 : F)^2 = 5 ∧ (8 : F)^2 = 9) ∧
    ∀ i j : Fin 2, (5 : F)^(2*i.val) * 9^(2*j.val) = 1 → i = j := by decide +kernel

theorem reducibleCharacterTrace : ∀ a d : F, a ≠ 0 → d ≠ 0 → a^2 = 1 ∨ a^2 = d^2 →
    a + d/a = d+1 ∨ a + d/a = -(d+1) := by decide +kernel

/-- At 2 the cyclotomic quadratic characters have signs (+,−), and at 29
they have signs (−,−). The two nodal Frobenius signs determine their product. -/
theorem nodalSignsDetermineTwist : ∀ i j : Fin 2, (-1 : F)^j.val = -1 →
    (-1 : F)^i.val * (-1 : F)^j.val = 1 → i = 1 ∧ j = 1 := by decide +kernel

/-- If Frobenius over 𝔽₄ has trace r and determinant 4, its square has
trace r²−8. Either allowed trace over 𝔽₁₆ forces irreducibility of the
quadratic Frobenius polynomial over 𝔽₁₁. -/
theorem noFrobeniusEigenvalueAtTwo :
    ∀ r : F, r^2 - 8 = -8 ∨ r^2 - 8 = -7 → ∀ x : F, x^2 - r*x + 4 ≠ 0 := by
  decide +kernel

private abbrev Mat₂ (k : Type*) := Matrix (Fin 2) (Fin 2) k

theorem traceSquare {k : Type*} [CommRing k] (M : Mat₂ k) :
    (M * M).trace = M.trace^2 - 2 * M.det := by
  simp only [Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, Matrix.det_fin_two]
  ring

/-- In a rational eigenbasis for complex conjugation, its diagonal is (1,−1).
A common invariant line over an extension would give the equations below.
The nonsplit Frobenius polynomial over 𝔽₁₁ rules out both coordinate lines. -/
theorem noCommonEigenvectorOfNonsplit {L : Type*} [Field L] [Algebra F L] (M : Mat₂ F)
    (hns : ∀ z : F, z^2 - M.trace*z + M.det ≠ 0)
    {x y s t : L} (hne : x ≠ 0 ∨ y ≠ 0) (hc₀ : x = s*x) (hc₁ : -y = s*y)
    (hf₀ : algebraMap F L (M 0 0)*x + algebraMap F L (M 0 1)*y = t*x)
    (hf₁ : algebraMap F L (M 1 0)*x + algebraMap F L (M 1 1)*y = t*y) : False := by
  have hbc : M 0 1 * M 1 0 ≠ 0 := by
    intro hzero
    apply hns (M 0 0)
    rw [Matrix.det_fin_two, Matrix.trace_fin_two, hzero]
    ring
  have htwo : (2 : L) ≠ 0 := by
    simpa only [map_ofNat] using (map_ne_zero (algebraMap F L)).mpr (by decide : (2 : F) ≠ 0)
  by_cases hx : x = 0
  · have hy := hne.resolve_left (fun h => h hx)
    have hb := (map_ne_zero (algebraMap F L)).mpr (left_ne_zero_of_mul hbc)
    exact (mul_ne_zero hb hy) (by simpa [hx] using hf₀)
  · have hs : s = 1 := mul_right_cancel₀ hx (show s*x = 1*x by simpa using hc₀.symm)
    rw [hs, one_mul] at hc₁
    have hy : y = 0 :=
      (mul_eq_zero.mp (show (2 : L)*y = 0 by linear_combination -hc₁)).resolve_left htwo
    have hc := (map_ne_zero (algebraMap F L)).mpr (right_ne_zero_of_mul hbc)
    exact (mul_ne_zero hc hx) (by simpa [hy] using hf₁)

theorem noCommonEigenvectorAtTwo {L : Type*} [Field L] [Algebra F L] (M : Mat₂ F)
    (hdet : M.det = 4) (ht : M.trace^2 - 8 = -8 ∨ M.trace^2 - 8 = -7)
    {x y s t : L} (hne : x ≠ 0 ∨ y ≠ 0) (hc₀ : x = s*x) (hc₁ : -y = s*y)
    (hf₀ : algebraMap F L (M 0 0)*x + algebraMap F L (M 0 1)*y = t*x)
    (hf₁ : algebraMap F L (M 1 0)*x + algebraMap F L (M 1 1)*y = t*y) : False :=
  noCommonEigenvectorOfNonsplit M (by rw [hdet]; exact noFrobeniusEigenvalueAtTwo M.trace ht)
    hne hc₀ hc₁ hf₀ hf₁

/-- On inertia, a special representation has trace twice a unit. Conjugacy
to a quadratic twist would force trace zero wherever the twist takes value −1.
This also applies when residual monodromy vanishes. -/
theorem specialInertiaExcludesSelfTwist {G k : Type*} [Group G] [Field k] (h₂ : (2 : k) ≠ 0)
    (ρ : G →* (Mat₂ k)ˣ) (η : G →* kˣ) (I : Subgroup G)
    (hram : ∃ g ∈ I, (η g : k) = -1)
    (hspecial : ∀ g ∈ I, ∃ u : kˣ, (ρ g : Mat₂ k).trace = 2*(u : k)) :
    ¬ ∃ P : (Mat₂ k)ˣ, ∀ g, (P : Mat₂ k) * ↑(ρ g) * ↑P⁻¹ = (η g : k) • (ρ g : Mat₂ k) := by
  rintro ⟨P, hP⟩
  obtain ⟨g, hg, hη⟩ := hram
  obtain ⟨u, hu⟩ := hspecial g hg
  have ht := congrArg Matrix.trace (hP g)
  rw [Matrix.trace_units_conj, Matrix.trace_smul, hη, smul_eq_mul, neg_one_mul] at ht
  have hzero : (2 : k) * (ρ g : Mat₂ k).trace = 0 := by linear_combination ht
  rw [hu] at hzero
  exact (mul_ne_zero h₂ (mul_ne_zero h₂ u.ne_zero)) hzero

/-! Good reduction above 3 when 3 ∣ B. In the Frey curve (32), invert the
coordinate by x = −B²/(A u) and multiply y by u³/t, where t = −B⁵/A³.
The resulting monic sextic has integral coefficients. -/

private def freySextic {R : Type*} [CommRing R] (a b x : R) : R :=
  x^6 + 10*b*x^3 + 12*a*x + 5*b^2

theorem sexticScaling {R : Type*} [CommRing R] (a b h x : R) :
    freySextic (h^5*a) (h^3*b) (h*x) = h^6*freySextic a b x := by
  unfold freySextic
  ring

/-- Each nonzero residue pair comes from the representative (s³,s²). -/
theorem nonzeroSexticRepresentative {k : Type*} [Field k] {a b : k} (ha : a ≠ 0) (hb : b ≠ 0) :
    let s := b^5/a^3
    let h := a^2/b^3
    h^5*s^3 = a ∧ h^3*s^2 = b := by
  dsimp
  constructor <;> field_simp [ha,hb]

/-- Outside characteristics 2, 3, 5, every repeated root of the monic
sextic forces a³+b⁵=0. The implication holds over any field extension. -/
theorem repeatedRootForcesBadParameter {k : Type*} [Field k] {a b x : k}
    (h2 : (2 : k) ≠ 0) (h5 : (5 : k) ≠ 0) (h6 : (6 : k) ≠ 0)
    (hf : freySextic a b x = 0) (hd : 6*x^5+30*b*x^2+12*a = 0) : a^3+b^5=0 := by
  unfold freySextic at hf
  have hcrit : (6 : k)*(x^5+5*b*x^2+2*a) = 0 := by linear_combination hd
  have ha : 2*a = -(x^2*(x^3+5*b)) := by
    linear_combination (mul_eq_zero.mp hcrit).resolve_left h6
  have hquad : (5 : k)*(x^6+4*b*x^3-b^2) = 0 := by linear_combination x*hd - hf
  have hc := (mul_eq_zero.mp hquad).resolve_left h5
  have hpow := congrArg (fun t : k => t^3) ha
  have h : (2 : k)^3*(a^3+b^5) = 0 := by
    linear_combination hpow - ((x^3)^3+11*b*(x^3)^2+32*b^2*x^3+8*b^3)*hc
  exact (mul_eq_zero.mp h).resolve_left (pow_ne_zero _ h2)

theorem freySexticChange {k : Type*} [Field k] {a b u : k}
    (ha : a ≠ 0) (hb : b ≠ 0) (hu : u ≠ 0) :
    let t := -b^5/a^3
    let x := -b^2/(a*u)
    (u^3/t)^2 * (5*x^6 - 12*x^5 + 10*t*x^3 + t^2) = freySextic a b u := by
  dsimp [freySextic]
  field_simp [ha, hb, hu]
  ring

/-- The integral model at 2 is obtained by putting v = 2y + u³ + B in v² = f(u). -/
theorem freyIntegralModel {R : Type*} [CommRing R] (a b u y : R) :
    (2*y + u^3 + b)^2 - freySextic a b u =
      4 * (y^2 + (u^3+b)*y - (2*b*u^3 + 3*a*u + b^2)) := by
  unfold freySextic
  ring

/-- For odd A and B, the special fibre at 2 normalizes by
y = u + (u²+u+1)z. The two branches over a node are indexed by
the roots of z²+(u+1)z+1. -/
theorem nodalNormalizationAtTwo {k : Type*} [Field k] [CharP k 2] (u z : k) :
    let d := u^2+u+1
    let y := u+d*z
    y^2+(u^3+1)*y-(u+1) = d^2*(z^2+(u+1)*z+1) := by
  dsimp
  linear_combination -(u^3+u^2+u+1+u^2*(u^2+u+1)*z) * (CharP.cast_eq_zero k 2)

theorem nonsplitNodesAtTwo {k : Type*} [Field k] [Fintype k] [CharP k 2]
    (h4 : Fintype.card k = 4) {u : k} (hu : u^2+u+1=0) (z : k) :
    z^2+(u+1)*z+1 ≠ 0 := by
  intro hz
  have hz0 : z ≠ 0 := fun h => by simp [h] at hz
  by_cases h1 : z = 1
  · subst z
    have hu1 : u = -1 := by linear_combination hz - (CharP.cast_eq_zero k 2)
    norm_num [hu1] at hu
  · have hc : z^3 = 1 := by simpa [h4] using FiniteField.pow_card_sub_one_eq_one z hz0
    have hprod : (z-1)*(z^2+z+1) = 0 := by linear_combination hc
    have hquad := (mul_eq_zero.mp hprod).resolve_left (sub_ne_zero.mpr h1)
    have huz : u*z = 0 := by linear_combination hz - hquad
    simp [(mul_eq_zero.mp huz).resolve_right hz0] at hu

/-- The t=1 sextic has two double roots. Its normalization is the conic
z²=5x²−2x+1. At 29 its four branches above the nodes are rational. -/
theorem nodalFactorizationAtOne {R : Type*} [CommRing R] (x : R) :
    5*x^6-12*x^5+10*x^3+1 = (x^2-x-1)^2*(5*x^2-2*x+1) := by ring

theorem splitNodesAt29 : ∀ x : ZMod 29, x^2-x-1 = 0 ↔ x = 6 ∨ x = 24 := by
  decide +kernel

theorem branchesAt29 : ∀ x z : ZMod 29, x^2-x-1 = 0 →
    (z^2 = 5*x^2-2*x+1 ↔
     (x=6 ∧ (z=13 ∨ z=16)) ∨ (x=24 ∧ (z=7 ∨ z=22))) := by decide +kernel

/-- The two node branches at t=1 have the same square class. The last
identity identifies it after multiplication by the class of −3. -/
theorem toricBranchClasses {R : Type*} [CommRing R] {w : R} (hw : w^2-w-1 = 0) :
    5*w^2-2*w+1 = 3*(w+2) ∧ (3*(w+2))*(3*(1-w+2)) = 45 ∧
    (w-1)^2-4 = -(w+2) := by
  refine ⟨?_, ?_, ?_⟩
  · linear_combination 5*hw
  · linear_combination -9*hw
  · linear_combination hw

private def blockSumAtFive (r : ℕ) (weighted : Bool) : ℤ :=
  let x : ℤ := 5*r
  let sign : ℤ := if weighted then -1 else 1
  (x+1) + sign*(x+2) + sign*(x+3) + (x+4)

private theorem initialBlockSums (n : ℕ) :
    (∑ i ∈ Finset.range n, blockSumAtFive i false) = 10*(n : ℤ)^2 ∧
    (∑ i ∈ Finset.range n, blockSumAtFive i true) = 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ih.1, ih.2]
    constructor <;> simp [blockSumAtFive] <;> ring

/-- In the upper half of the residues modulo 5p, p=2m+1, the incomplete
block consists of 5m+3, 5m+4. Multiples of p have zero contribution mod p.
Twice the ordinary sum is −1 mod p; the quadratic-character sum is 1. -/
theorem stickelbergerHalfIntervalSums (m : ℕ) :
    let full := fun b => (∑ i ∈ Finset.range (2*m+1), blockSumAtFive i b) -
                         (∑ i ∈ Finset.range (m+1), blockSumAtFive i b)
    2 * ((5*(m : ℤ)+3)+(5*m+4)+full false) + 1 = 15*(2*(m : ℤ)+1)^2 ∧
    -(5*(m : ℤ)+3)+(5*m+4)+full true = 1 := by
  dsimp only
  rw [(initialBlockSums _).1, (initialBlockSums _).1,
    (initialBlockSums _).2, (initialBlockSums _).2]
  push_cast
  constructor <;> ring

/-- For even A and odd B the affine reduction is y² + (x³+1)y = 1.
If its y derivative vanishes, its x derivative is nonzero. The reciprocal
chart at infinity has y derivative 1 and precisely the points w = 0, 1. -/
theorem smoothCubicEvenFibreAtTwo {k : Type*} [Field k] [CharP k 2] :
    (∀ x y : k, y^2 + (x^3+1)*y = 1 → x^3+1 ≠ 0 ∨ x^2*y ≠ 0) ∧
    (∀ w : k, w^2+w = 0 ↔ w = 0 ∨ w = 1) := by
  have h2 : (2 : k) = 0 := CharP.cast_eq_zero k 2
  constructor
  · intro x y h
    by_cases hx : x^3+1 = 0
    · have hx' : x ≠ 0 := fun hz => by simp [hz] at hx
      have hy : y ≠ 0 := fun hz => by simp [hz] at h
      exact Or.inr (mul_ne_zero (pow_ne_zero _ hx') hy)
    · exact Or.inl hx
  · intro w
    rw [← sub_eq_zero (a := w) (b := 1), ← mul_eq_zero]
    constructor <;> intro h
    · linear_combination h - w*h2
    · linear_combination h + w*h2

private theorem pointsOverFour {k : Type*} [Field k] [Fintype k] [CharP k 2]
    (h4 : Fintype.card k = 4) (x y : k) :
    y^2 + (x^3+1)*y = 1 ↔ (x = 0 ∧ y ≠ 0 ∧ y ≠ 1) ∨ (x ≠ 0 ∧ y = 1) := by
  have h2 : (2 : k) = 0 := CharP.cast_eq_zero k 2
  have cube {z : k} (hz : z ≠ 0) : z^3 = 1 := by
    simpa [h4] using FiniteField.pow_card_sub_one_eq_one z hz
  by_cases hx : x = 0
  · subst x
    simp only [zero_pow (by decide : 3 ≠ 0), zero_add, one_mul, true_and,
      ne_eq, not_true_eq_false, false_and, or_false]
    constructor
    · intro h
      exact ⟨fun hz => by simp [hz] at h, fun ho => by simp [ho] at h⟩
    · rintro ⟨hy, hy'⟩
      have hp : (y-1)*(y^2+y+1) = 0 := by linear_combination cube hy
      have hh := (mul_eq_zero.mp hp).resolve_left (sub_ne_zero.mpr hy')
      linear_combination hh - h2
  · have add1 : (1 : k)+1 = 0 := by linear_combination h2
    have root : y^2 = 1 ↔ y = 1 := by
      constructor
      · intro h
        by_contra hy
        apply pow_ne_zero 2 (sub_ne_zero.mpr hy)
        linear_combination h + (1-y)*h2
      · rintro rfl
        exact one_pow _
    rw [cube hx, add1, zero_mul, add_zero, root]
    tauto

/-- Two points above infinity, two affine points above x = 0 and one
above each of the three nonzero x. This holds for any field of size four. -/
theorem cubicEvenPointCount {k : Type*} [Field k] [Fintype k] [DecidableEq k] [CharP k 2]
    (h4 : Fintype.card k = 4) :
    2 + ∑ x : k, (Finset.univ.filter fun y : k => y^2 + (x^3+1)*y = 1).card = 7 := by
  have fibre (x : k) : (Finset.univ.filter fun y : k => y^2 + (x^3+1)*y = 1).card =
      (if x = 0 then 1 else 0) + 1 := by
    by_cases hx : x = 0
    · have hs : (Finset.univ.filter fun y : k => y^2 + (x^3+1)*y = 1) =
          ((Finset.univ : Finset k).erase 0).erase 1 := by
        ext y
        rw [Finset.mem_filter, pointsOverFour h4]
        simp [hx, and_comm]
      rw [hs, Finset.card_erase_of_mem (by simp), Finset.card_erase_of_mem (by simp),
        Finset.card_univ, h4]
      simp [hx]
    · have hs : (Finset.univ.filter fun y : k => y^2 + (x^3+1)*y = 1) = {1} := by
        ext y
        simp [pointsOverFour h4, hx]
      simp [hs, hx]
  simp_rw [fibre]
  simp [Finset.sum_add_distrib, h4]

private def scaledSextic {R : Type*} [CommRing R] (π a b x : R) : R :=
  x^6 + 10*π^2*b*x^3 + 4*a*x + 5*π^4*b^2

/-- With B = 3b, set u = πX and v = π³Y in the monic model. -/
theorem freySexticScale {R : Type*} [CommRing R] (π a b x : R) (hπ : π^5 = 3) :
    freySextic a (3*b) (π*x) = (π^3)^2 * scaledSextic π a b x := by
  unfold freySextic scaledSextic
  rw [show (12 : R) = 4*3 by norm_num, ← hπ]
  ring

theorem reduceScaledSextic {R k : Type*} [CommRing R] [Field k] [CharP k 3]
    (φ : R →+* k) (π a b x : R) (hπ : φ π = 0) :
    φ (scaledSextic π a b x) = (φ x)^6 + φ a * φ x := by
  have h4 : (4 : k) = 1 := by linear_combination (CharP.cast_eq_zero k 3)
  simp [scaledSextic, map_ofNat, hπ, h4]

/-- Squarefreeness holds over every residue-field extension. In the
reciprocal chart the points above infinity satisfy w² = 1, with 2w nonzero. -/
theorem smoothFibreAtThree {k : Type*} [Field k] [CharP k 3] {a : k} (ha : a ≠ 0) :
    (Polynomial.X^6 + Polynomial.C a * Polynomial.X).Separable ∧
      ∀ w : k, w^2 = 1 → 2*w ≠ 0 := by
  have h3 : (3 : k) = 0 := CharP.cast_eq_zero k 3
  have h6 : (6 : k) = 0 := by linear_combination 2*h3
  constructor
  · rw [Polynomial.separable_def, Polynomial.derivative_add, Polynomial.derivative_X_pow,
      Polynomial.derivative_C_mul, Polynomial.derivative_X]
    change IsCoprime _ (Polynomial.C (6 : k) * _ + Polynomial.C a * 1)
    rw [h6, map_zero, zero_mul, zero_add, mul_one]
    exact ⟨0, Polynomial.C a⁻¹, by simp [← map_mul, ha]⟩
  · intro w hw
    have h2 : (2 : k) ≠ 0 := fun hz => one_ne_zero (by linear_combination h3 - hz : (1 : k) = 0)
    exact mul_ne_zero h2 (fun hz => by simp [hz] at hw)

/-- If π stays a uniformizer in an unramified extension, −3 has no square
root there. Squaring a putative relation z² = −3 gives 4v(z) = 10. -/
theorem noUnramifiedRootMinusThree {k : Type*} [Field k] (v : kˣ →* Multiplicative ℤ)
    (π z : kˣ) (hπ : (v π).toAdd = 1) (h3 : (π : k)^5 = 3) : (z : k)^2 ≠ -3 := by
  intro hz
  have eq : z^4 = π^10 := by
    apply Units.ext
    change (z : k)^4 = (π : k)^10
    calc
      _ = ((z : k)^2)^2 := by ring
      _ = ((π : k)^5)^2 := by rw [hz, h3]; ring
      _ = _ := by ring
  have val := congrArg (fun u : kˣ => (v u).toAdd) eq
  simp [hπ] at val
  omega

/-! At 5, write A = 5a and adjoin π³ = √5 to K, so π⁶ = 5. -/
private def scaledSexticAtFive {R : Type*} [CommRing R] (π a b x : R) : R :=
  x^6 + 2*π^3*b*x^3 + 12*π*a*x + b^2

theorem freySexticScaleAtFive {R : Type*} [CommRing R] (π a b x : R) (hπ : π^6 = 5) :
    freySextic (5*a) b (π*x) = (π^3)^2 * scaledSexticAtFive π a b x := by
  unfold freySextic scaledSexticAtFive
  rw [show (10 : R) = 2*5 by norm_num, ← hπ]
  ring

theorem reduceScaledSexticAtFive {R k : Type*} [CommRing R] [Field k]
    (φ : R →+* k) (π a b x : R) (hπ : φ π = 0) :
    φ (scaledSexticAtFive π a b x) = (φ x)^6 + (φ b)^2 := by
  simp [scaledSexticAtFive, hπ]

theorem smoothFibreAtFive {k : Type*} [Field k] [CharP k 5] {b : k} (hb : b ≠ 0) :
    (Polynomial.X^6 + Polynomial.C (b^2)).Separable ∧
      ∀ w : k, w^2 = 1 → 2*w ≠ 0 := by
  have h5 : (5 : k) = 0 := CharP.cast_eq_zero k 5
  have h6 : (6 : k) = 1 := by linear_combination h5
  constructor
  · rw [Polynomial.separable_def, Polynomial.derivative_add, Polynomial.derivative_X_pow,
      Polynomial.derivative_C]
    change IsCoprime _ (Polynomial.C (6 : k) * Polynomial.X^5 + 0)
    rw [h6, map_one, one_mul, add_zero]
    have hu : Polynomial.C ((b^2)⁻¹) * Polynomial.C (b^2) = 1 := by
      rw [← map_mul, inv_mul_cancel₀ (pow_ne_zero _ hb), map_one]
    refine ⟨Polynomial.C ((b^2)⁻¹), -Polynomial.C ((b^2)⁻¹)*Polynomial.X, ?_⟩
    linear_combination hu
  · intro w hw
    have h2 : (2 : k) ≠ 0 := fun hz => one_ne_zero (by linear_combination h5 - 2*hz : (1 : k) = 0)
    exact mul_ne_zero h2 (fun hz => by simp [hz] at hw)

/-- With d = √5, four times the discriminant of the quadratic for ζ₅
over K is −2d(d+1). The factor −2(d+1) is a unit at 5. -/
theorem cyclotomicDiscriminantAtFive {R : Type*} [CommRing R] {d : R} (hd : d^2 = 5) :
    (d-1)^2 - 16 = -2*d*(d+1) := by linear_combination 3*hd

/-- Over the cubic extension and its unramified extensions, the discriminant
has odd valuation since d = π³. -/
theorem noUnramifiedCyclotomicRootAtFive {k : Type*} [Field k] (v : kˣ →* Multiplicative ℤ)
    (π u z : kˣ) (hπ : (v π).toAdd = 1) (hu : (v u).toAdd = 0) : z^2 ≠ π^3*u := by
  intro hz
  have hv := congrArg (fun y : kˣ => (v y).toAdd) hz
  simp [hπ, hu] at hv
  omega

/-! Count points of the two smooth monic sextics over their prime fields and
quadratic extensions. In both residue characteristics, 2 is a nonsquare. -/
private abbrev QuadResidue (p : ℕ) := QuadraticAlgebra (ZMod p) 2 0

private instance quadResidueFintype (p : ℕ) [NeZero p] : Fintype (QuadResidue p) :=
  Fintype.ofEquiv (ZMod p × ZMod p) (QuadraticAlgebra.equivProd (2 : ZMod p) 0).symm

local instance : Fact (Nat.Prime 5) := ⟨Nat.prime_five⟩
private instance : Fact (∀ r : ZMod 3, r^2 ≠ 2 + 0*r) := ⟨by decide +kernel⟩
private instance : Fact (∀ r : ZMod 5, r^2 ≠ 2 + 0*r) := ⟨by decide +kernel⟩

private def monicSexticPoints {k : Type*} [Field k] [Fintype k] [DecidableEq k]
    (rhs : k → k) : ℕ :=
  2 + (Finset.univ.filter fun xy : k × k => xy.2^2 = rhs xy.1).card

theorem localPointCountsAtThree : ∀ a : ZMod 3, a ≠ 0 →
    monicSexticPoints (fun x : ZMod 3 => x^6 + a*x) = 4 ∧
    monicSexticPoints (fun x : QuadResidue 3 => x^6 + QuadraticAlgebra.C a*x) = 10 := by
  decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem localPointCountsAtFive : ∀ b : ZMod 5, b ≠ 0 →
    monicSexticPoints (fun x : ZMod 5 => x^6 + b^2) = 6 ∧
    monicSexticPoints (fun x : QuadResidue 5 => x^6 + (QuadraticAlgebra.C b)^2) = 46 := by
  decide +kernel

/-- The genus-two monic Frobenius polynomial from the counts over q and q². -/
private def genusTwoFrobenius {R : Type*} [CommRing R] (q n₁ n₂ : ℤ) (x : R) : R :=
  let s : ℤ := q + 1 - n₁
  let c : ℤ := (s^2 - (q^2 + 1 - n₂)) / 2
  x^4 - (s : R)*x^3 + (c : R)*x^2 - ((q*s : ℤ) : R)*x + ((q^2 : ℤ) : R)

theorem localFrobeniusPolynomials {R : Type*} [CommRing R] (x : R) :
    genusTwoFrobenius 3 4 10 x = x^4 + 9 ∧
    genusTwoFrobenius 5 6 46 x = (x^2+5)^2 := by
  constructor <;> norm_num [genusTwoFrobenius]
  ring

/-- At 3, K has residue degree two, so the relevant Frobenius is squared.
Its square is −9 by Cayley–Hamilton. At 5, the residue degree is one. -/
theorem noLocalFrobeniusRoot : ∀ x : F, x^2 + 9 ≠ 0 ∧ (x^2 + 5)^2 ≠ 0 := by
  decide +kernel

/-! The three rows below are the monic trace polynomials in the authors'
Data.txt. Each list is in its published order. -/
private inductive TracePoly
  | lin (b : F)           -- X + b
  | quad (b c : F)        -- X² + bX + c

open TracePoly

private def generic17 : List TracePoly :=
  [lin 31, lin 10, lin 17, lin 7, lin 15, lin 2, lin (-20), lin 6, lin 11, lin (-23), lin (-18),
   lin 20, lin (-28), lin 20, lin (-20)]

private def zero17 : List TracePoly :=
  [lin 578]

private def infinity17 : List TracePoly :=
  [lin 382]

private def generic29 : List TracePoly :=
  [quad 9 19, quad 3 (-9), lin 1, quad (-8) 11, quad (-5) (-25), quad 8 11, quad (-13) 31,
   quad (-2) (-44), quad 7 11, quad 0 (-5), quad (-1) (-11), quad (-3) (-59), lin 5,
   quad (-2) (-44), quad 8 11, quad 6 (-11), quad (-14) 44, quad 12 31, quad (-4) (-41),
   quad 3 1, quad (-1) (-1), quad 5 (-55), lin 5, quad (-2) (-4), quad 12 16, quad 17 71,
   quad 3 (-29)]

private def zero29 : List TracePoly :=
  [lin 58]

private def infinity29 : List TracePoly :=
  [lin 58]

private def generic41 : List TracePoly :=
  [quad 1 (-11), quad 5 (-25), quad 1 (-31), quad 8 (-29), quad (-11) 19, quad (-6) (-11),
   quad 10 5, quad 5 (-25), quad (-3) (-59), quad (-2) (-4), quad (-4) (-1), quad (-10) 5,
   quad 18 76, quad (-2) (-4), quad (-7) 1, quad 7 (-49), quad 16 44, quad (-2) (-4),
   quad (-14) 29, quad 8 (-4), quad (-8) 11, quad 13 31, quad (-3) (-9), quad 4 (-1), lin 7,
   quad 12 16, quad (-8) 11, quad (-11) (-1), quad 6 (-11), quad (-3) (-99), quad 2 (-4),
   quad 5 (-25), quad 15 55, quad 17 71, quad 2 (-19), quad (-11) 29, quad 8 (-29),
   quad 10 (-20), quad (-2) (-19)]

private def zero41 : List TracePoly :=
  [quad (-4) (-5116), quad 61 (-1601), quad (-19) (-361), quad 101 2399, quad (-139) 4679]

private def infinity41 : List TracePoly :=
  [lin 82]

private def hasRoot (r : F) : TracePoly → Bool
  | lin b => r + b == 0
  | quad b c => r^2 + b*r + c == 0

/-- A necessary condition for a root with square d in any extension field:
for X²+bX+c the root satisfies bX=−(d+c). -/
private def hasRootWithSquare (d : F) : TracePoly → Bool
  | lin b => b^2 == d
  | quad b c => (d + c)^2 == d * b^2

/-- Tracks both coefficient reductions of a single trace with the indicated
minimal polynomial over ℚ. A linear polynomial supplies the same residue twice. -/
private def hasRootPair (r s : F) : TracePoly → Bool
  | lin b => r == -b && s == -b
  | quad b c => r+s == -b && r*s == c

private def levelLoweringTrace (n r : F) : Bool :=
  r == n + 1 || r == -(n + 1)

/-- At a fixed prime above 29 the two characters can have independent signs.
Every ordinary parameter and both good boundary specializations fail. -/
theorem reducibleForcesBadReductionAt29 : ∀ r s : F,
    (r = 29+1 ∨ r = -(29+1)) → (s = 29+1 ∨ s = -(29+1)) →
    generic29.any (hasRootPair r s) = false ∧
    (zero29 ++ infinity29).any (hasRootPair (r^2-2*29) (s^2-2*29)) = false := by
  decide +kernel

-- At all three auxiliary primes the residue degree of ℚ(ζ₁₅)/K is two.
private def at17 (r : F) : Bool :=
  let n : F := 17^2
  generic17.any (hasRoot r) ||
    (zero17 ++ infinity17).any (hasRoot (r^2 - 2*n)) || levelLoweringTrace n r

private def at29WithSquare (d : F) : Bool :=
  generic29.any (hasRootWithSquare d) ||
    (zero29 ++ infinity29).any (hasRoot (d - 2*29)) || d == (29 + 1 : F)^2

/-- The two signs in the level-lowering case are allowed to vary independently. -/
def at41Pair (r s : F) : Bool :=
  generic41.any (hasRootPair r s) ||
    (zero41 ++ infinity41).any (hasRootPair (r^2 - 2*41) (s^2 - 2*41)) ||
    (levelLoweringTrace 41 r && levelLoweringTrace 41 s)

/-- Orbit suffixes used by the LMFDB for the levels dividing (45). -/
inductive Form | a | b | c | d | e | f | g | h | i | j | k | l | m | n
  deriving DecidableEq, BEq, Repr

private inductive ExactEigenvalue
  | integer (a : ℤ)
  | quadratic (b c : ℤ)  -- minimal polynomial X²+bX+c
  deriving DecidableEq, BEq

private structure TwistRow where
  levelNorm : ℕ
  orbit : Form
  atTwo : ℤ
  atEleven : ExactEigenvalue

/-- All weight-two orbits for the nine divisor levels of (45). The eigenvalue
at (2) is rational. The prime over 11 is (11,1−3w), w=(1+√5)/2.
In each quadratic row the coefficient at this prime is a field generator. -/
private def divisorLevelCatalogue : List TwistRow :=
  [⟨45, .a, -3, .integer (-4)⟩,
   ⟨81, .a, -1, .integer 0⟩,
   ⟨225, .a, 0, .integer 2⟩,
   ⟨225, .b, 3, .integer (-4)⟩,
   ⟨225, .c, 0, .integer 2⟩,
   ⟨405, .a, -3, .integer 4⟩,
   ⟨405, .b, 2, .quadratic (-3) (-9)⟩,
   ⟨405, .c, 2, .quadratic 3 (-9)⟩,
   ⟨2025, .a, 0, .integer (-2)⟩,
   ⟨2025, .b, 3, .integer 4⟩,
   ⟨2025, .c, 4, .integer 0⟩,
   ⟨2025, .d, -4, .integer 0⟩,
   ⟨2025, .e, 1, .integer 0⟩,
   ⟨2025, .f, 0, .integer (-2)⟩,
   ⟨2025, .g, -2, .quadratic 0 (-18)⟩,
   ⟨2025, .h, 0, .quadratic 9 19⟩,
   ⟨2025, .i, 3, .quadratic 0 (-8)⟩,
   ⟨2025, .j, -2, .quadratic 3 (-9)⟩,
   ⟨2025, .k, -3, .quadratic 0 (-8)⟩,
   ⟨2025, .l, 0, .quadratic (-9) 19⟩,
   ⟨2025, .m, -2, .quadratic (-3) (-9)⟩,
   ⟨2025, .n, 2, .quadratic 0 (-18)⟩]

private def orbitMatches (test : TwistRow → Bool) : List (ℕ × Form) :=
  (divisorLevelCatalogue.filter test).map fun row => (row.levelNorm, row.orbit)

/-- Twisting by K(ζ₃)/K preserves the coefficient at (2). Each of these
three rational-coefficient forms is identified by that one value. -/
theorem uniqueOrbitsAtTwo :
    orbitMatches (·.atTwo == 4) = [(2025, .c)] ∧
    orbitMatches (·.atTwo == -4) = [(2025, .d)] ∧
    orbitMatches (·.atTwo == 1) = [(2025, .e)] := by decide +kernel

/-- The two individual squares follow from the trace over 𝔽₁₆. Counting
over 𝔽₄ fixes the sign, since the full Jacobian trace is 4 + 1 − 7. -/
theorem signedTracesAtTwo :
    ∀ r s : F, r^2 = 1 → s^2 = 1 → r+s = 4+1-7 → r = -1 ∧ s = -1 := by
  decide +kernel

theorem noSignedCandidateAtTwo :
    orbitMatches (fun row => row.levelNorm == 2025 && (row.atTwo : F) == -1) = [] := by
  decide +kernel

/-- If 2 divides C, equation (40) requires the trace ±(4+1) modulo 11. -/
theorem noEvenRightCandidateAtTwo :
    orbitMatches (fun row => row.levelNorm == 2025 && levelLoweringTrace 4 (row.atTwo : F)) = [] := by
  decide +kernel

/-- For variable exponent the comparisons at 2 and 11 use the exact integers. -/
theorem uniformHeckeTraces :
    (divisorLevelCatalogue.filter (·.levelNorm == 2025)).all
      (fun row => row.atTwo.natAbs ≤ 4 && row.atTwo != -1) = true ∧
    orbitMatches (fun row => row.levelNorm == 2025 && row.atTwo == 0) =
      [(2025, .a), (2025, .f), (2025, .h), (2025, .l)] ∧
    orbitMatches (fun row => row.levelNorm == 2025 && row.atEleven == .integer (-2)) =
      [(2025, .a), (2025, .f)] := by decide +kernel

/-- Twisting by K(ζ₅)/K fixes the actual coefficient at the selected prime
over 11. Its minimal polynomial identifies the orbit. Since the coefficient
generates the field, fixing it also identifies the individual eigenform. -/
theorem uniqueOrbitsAtEleven :
    orbitMatches (·.atEleven == .quadratic 9 19) = [(2025, .h)] ∧
    orbitMatches (·.atEleven == .quadratic (-9) 19) = [(2025, .l)] := by decide +kernel

def forms : List Form := [.a, .b, .f, .g, .i, .j, .k, .m, .n]

theorem remainingAfterSelfTwists :
    ((divisorLevelCatalogue.filter fun row => row.levelNorm == 2025 &&
      !([4, -4, 1].contains row.atTwo ||
        [.quadratic 9 19, .quadratic (-9) 19].contains row.atEleven)).map (·.orbit)) = forms := by
  decide +kernel

/-- The cubic base is A and the quintic base is B. -/
inductive EvenBase | cubic | quintic
  deriving DecidableEq

private def squareAtTwo : EvenBase → F
  | .cubic => 1      -- t reduces to infinity
  | .quintic => 0    -- t reduces to zero

def candidatesAtTwo (side : EvenBase) : List Form :=
  ((divisorLevelCatalogue.filter fun row => row.levelNorm == 2025 &&
    (row.atTwo : F)^2 == squareAtTwo side).map (·.orbit))

theorem candidatesAtTwoByParity :
    candidatesAtTwo .cubic = [.e] ∧ candidatesAtTwo .quintic = [.a, .f, .h, .l] := by
  decide +kernel

/-- A representation unramified on I has trace 2 there. A ramified quadratic
self-twist forces trace zero at an element with character −1. -/
theorem unramifiedExcludesTraceTwist {G : Type*} [Group G]
    (ρ : G →* (Mat₂ F)ˣ) (η : G →* Fˣ) (I : Subgroup G)
    (hgood : ∀ g ∈ I, ρ g = 1) (hram : ∃ g ∈ I, (η g : F) = -1) :
    ¬ ∀ g, (ρ g : Mat₂ F).trace = (η g : F) * (ρ g : Mat₂ F).trace := by
  intro hform
  obtain ⟨g, hg, hη⟩ := hram
  have ht := hform g
  rw [hgood g hg, hη] at ht
  norm_num [Matrix.trace_fin_two] at ht
  exact (by decide : (2 : F) ≠ -2) ht

/-- The candidate selected at 2 self-twists by η₃. -/
theorem noFormEOverQuintic {G : Type*} [Group G] {orbit : Form} (hf : orbit ∈ candidatesAtTwo .cubic)
    (ρ : G →* (Mat₂ F)ˣ) (η : G →* Fˣ) (I : Subgroup G)
    (hgood : ∀ g ∈ I, ρ g = 1) (hram : ∃ g ∈ I, (η g : F) = -1)
    (hform : orbit = .e → ∀ g, (ρ g : Mat₂ F).trace = (η g : F) * (ρ g : Mat₂ F).trace) :
    False :=
  unramifiedExcludesTraceTwist ρ η I hgood hram (hform (by simpa [candidatesAtTwoByParity.1] using hf))

/-- After excluding the η₅ self-twists over the cubic extension, a and f
are the only candidates with B even. -/
theorem candidatesOverCubicAtFive {G : Type*} [Group G] {orbit : Form}
    (hf : orbit ∈ candidatesAtTwo .quintic) (ρ : G →* (Mat₂ F)ˣ) (η : G →* Fˣ) (I : Subgroup G)
    (hgood : ∀ g ∈ I, ρ g = 1) (hram : ∃ g ∈ I, (η g : F) = -1)
    (hform : orbit = .h ∨ orbit = .l → ∀ g, (ρ g : Mat₂ F).trace = (η g : F) * (ρ g : Mat₂ F).trace) :
    orbit = .a ∨ orbit = .f := by
  have hno := fun h => unramifiedExcludesTraceTwist ρ η I hgood hram (hform h)
  simp only [candidatesAtTwoByParity.2, List.mem_cons, List.not_mem_nil, or_false] at hf
  tauto

/-- Remove the verified ramified self-twists for the corresponding parity. -/
def candidatesAfterInertia (side : EvenBase) : List Form :=
  let selfTwists : List Form := match side with
    | .cubic => [.c, .d, .e]
    | .quintic => [.h, .l]
  (candidatesAtTwo side).filter fun orbit => !selfTwists.contains orbit

theorem survivorsByParity :
    candidatesAfterInertia .cubic = [] ∧ candidatesAfterInertia .quintic = [.a, .f] := by
  decide +kernel

/-- The integral trace at 17 and its counterpart squared at either prime over
29 when that square is rational. At 29, g and n have eigenvalues ±√18,
and i and k have ±(3/2)√8. The test at 17 already excludes j and m. -/
private def sieveTraces : Form → ℤ × Option ℤ
  | .a => (-30, some 100)
  | .b => (30, some 4)
  | .c => (34, some 0)
  | .d => (-34, some 0)
  | .e => (-14, some 0)
  | .f => (30, some 100)
  | .g => (28, some 18)
  | .h => (0, some 0)
  | .i => (18, some 18)
  | .j => (10, none)
  | .k => (-18, some 18)
  | .l => (0, some 0)
  | .m => (10, none)
  | .n => (-28, some 18)

def survives (form : Form) : Bool :=
  let (trace, square) := sieveTraces form
  at17 trace && square.all (fun d => at29WithSquare d)

theorem survivorsAt17And29 : forms.filter survives = [.a, .b, .f] := by decide +kernel

/-- The exact Hecke eigenvalues of a, b, f at either prime over 41 are 8,
−10, 8. Both reductions can independently choose any of these three forms. -/
theorem noCompatiblePairAt41 :
    ∀ r s : F, (r = 8 ∨ r = -10) → (s = 8 ∨ s = -10) → at41Pair r s = false := by
  decide +kernel

/-- Hecke traces at 41 for the orbits left by the tests at 17 and 29. -/
def survivorsWithTrace41 : List (Form × F) :=
  [(.a, 8), (.b, -10), (.f, 8)]

theorem allSurvivorsHaveTrace41 :
    survivorsWithTrace41.map Prod.fst = forms.filter survives := by decide +kernel

/-- No ordered pair of surviving orbits satisfies the joint trace condition. -/
theorem noSurvivingFormPair :
    survivorsWithTrace41.all (fun left =>
      survivorsWithTrace41.all fun right => !at41Pair left.2 right.2) = true := by decide +kernel

/-- The primary obstruction uses only 2 and 41. Each of the two coefficient
primes may supply its own orbit. Known Hecke coefficients at 41 constrain
only the corresponding orbit, so the trace hypotheses also apply before
any candidate has been eliminated. -/
theorem noParityCompatiblePair (side : EvenBase) {left right : Form} {r s : F}
    (hl : left ∈ candidatesAfterInertia side) (hr : right ∈ candidatesAfterInertia side)
    (h₁ : ∀ v, (left, v) ∈ survivorsWithTrace41 → r = v)
    (h₂ : ∀ v, (right, v) ∈ survivorsWithTrace41 → s = v) :
    at41Pair r s = false := by
  cases side with
  | cubic => simp [survivorsByParity.1] at hl
  | quintic =>
    have fixed {orbit : Form} {v : F} (h : orbit ∈ candidatesAfterInertia .quintic)
        (he : ∀ w, (orbit, w) ∈ survivorsWithTrace41 → v = w) : v = 8 := by
      have horbit : orbit = .a ∨ orbit = .f := by
        simpa only [survivorsByParity.2, List.mem_cons, List.not_mem_nil, or_false] using h
      rcases horbit with rfl | rfl <;> exact he 8 (by simp [survivorsWithTrace41])
    rw [fixed hl h₁, fixed hr h₂]
    decide +kernel

end Beal.Signature3511

#print axioms Beal.Signature3511.distinctParity
#print axioms Beal.Signature3511.unitsAtPrimeOfRightBase
#print axioms Beal.Signature3511.oddRightOfEvenBase
#print axioms Beal.Signature3511.inputsForThreeExclusions
#print axioms Beal.Signature3511.inputsForFormE
#print axioms Beal.Signature3511.unitsForLocalModels
#print axioms Beal.Signature3511.remainingRightBase
#print axioms Beal.Signature3511.rightBaseAfterPrime29
#print axioms Beal.Signature3511.rightBaseAfterSplitPrimes
#print axioms Beal.Signature3511.rightBaseAfterEleven
#print axioms Beal.Signature3511.rightBaseAfterInertPrimes
#print axioms Beal.Signature3511.reducedParameter
#print axioms Beal.Signature3511.candidateHeight
#print axioms Beal.Signature3511.signedDegreesAtEleven
#print axioms Beal.Signature3511.atPrimesOfFifteen
#print axioms Beal.Signature3511.parameterContact
#print axioms Beal.Signature3511.parameterValuation
#print axioms Beal.Signature3511.companionInvariants
#print axioms Beal.Signature3511.companionIsogenyFactorization
#print axioms Beal.Signature3511.companionIsogenyQuartic
#print axioms Beal.Signature3511.noCompanionFormAtEleven
#print axioms Beal.Signature3511.commonLineResidues
#print axioms Beal.Signature3511.commonCuspIntegers
#print axioms Beal.Signature3511.nonzeroFieldElementsAtTwo
#print axioms Beal.Signature3511.jacobiAtTwo
#print axioms Beal.Signature3511.pairedCoefficientReductions
#print axioms Beal.Signature3511.reducibleUnitConstraint
#print axioms Beal.Signature3511.reducibleCharacterTrace
#print axioms Beal.Signature3511.nodalSignsDetermineTwist
#print axioms Beal.Signature3511.reducibleForcesBadReductionAt29
#print axioms Beal.Signature3511.noFrobeniusEigenvalueAtTwo
#print axioms Beal.Signature3511.traceSquare
#print axioms Beal.Signature3511.noCommonEigenvectorAtTwo
#print axioms Beal.Signature3511.noCommonEigenvectorOfNonsplit
#print axioms Beal.Signature3511.specialInertiaExcludesSelfTwist
#print axioms Beal.Signature3511.freySexticChange
#print axioms Beal.Signature3511.sexticScaling
#print axioms Beal.Signature3511.nonzeroSexticRepresentative
#print axioms Beal.Signature3511.repeatedRootForcesBadParameter
#print axioms Beal.Signature3511.freyIntegralModel
#print axioms Beal.Signature3511.nodalNormalizationAtTwo
#print axioms Beal.Signature3511.nonsplitNodesAtTwo
#print axioms Beal.Signature3511.nodalFactorizationAtOne
#print axioms Beal.Signature3511.splitNodesAt29
#print axioms Beal.Signature3511.branchesAt29
#print axioms Beal.Signature3511.toricBranchClasses
#print axioms Beal.Signature3511.stickelbergerHalfIntervalSums
#print axioms Beal.Signature3511.smoothCubicEvenFibreAtTwo
#print axioms Beal.Signature3511.cubicEvenPointCount
#print axioms Beal.Signature3511.quinticEvenPointCounts
#print axioms Beal.Signature3511.uniformHeckeTraces
#print axioms Beal.Signature3511.signedTracesAtTwo
#print axioms Beal.Signature3511.noSignedCandidateAtTwo
#print axioms Beal.Signature3511.freySexticScale
#print axioms Beal.Signature3511.reduceScaledSextic
#print axioms Beal.Signature3511.smoothFibreAtThree
#print axioms Beal.Signature3511.noUnramifiedRootMinusThree
#print axioms Beal.Signature3511.noFormEOverQuintic
#print axioms Beal.Signature3511.freySexticScaleAtFive
#print axioms Beal.Signature3511.reduceScaledSexticAtFive
#print axioms Beal.Signature3511.smoothFibreAtFive
#print axioms Beal.Signature3511.cyclotomicDiscriminantAtFive
#print axioms Beal.Signature3511.noUnramifiedCyclotomicRootAtFive
#print axioms Beal.Signature3511.localPointCountsAtThree
#print axioms Beal.Signature3511.localPointCountsAtFive
#print axioms Beal.Signature3511.localFrobeniusPolynomials
#print axioms Beal.Signature3511.noLocalFrobeniusRoot
#print axioms Beal.Signature3511.noEvenRightCandidateAtTwo
#print axioms Beal.Signature3511.candidatesOverCubicAtFive
#print axioms Beal.Signature3511.uniqueOrbitsAtTwo
#print axioms Beal.Signature3511.uniqueOrbitsAtEleven
#print axioms Beal.Signature3511.remainingAfterSelfTwists
#print axioms Beal.Signature3511.candidatesAtTwoByParity
#print axioms Beal.Signature3511.survivorsByParity
#print axioms Beal.Signature3511.survivorsAt17And29
#print axioms Beal.Signature3511.noCompatiblePairAt41
#print axioms Beal.Signature3511.allSurvivorsHaveTrace41
#print axioms Beal.Signature3511.noSurvivingFormPair
#print axioms Beal.Signature3511.noParityCompatiblePair
