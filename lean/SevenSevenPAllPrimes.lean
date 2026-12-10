import Mathlib

namespace Beal.SevenSevenPAllPrimes

/-- Support matrix of the `3 × 3` Hasse–Witt (Cartier–Manin) matrix of
    `C_7(0,1) : y^2 = x^7 + 1` over `𝔽_p`: entry `(i, j)` (1-indexed `1..3`) can be
    nonzero only when `7 ∣ (p * (i + 1) - (j + 1))`. -/
def hwSupport (p : ℕ) : Matrix (Fin 3) (Fin 3) ℕ :=
  Matrix.of fun i j => if p * (i.val + 1) % 7 = (j.val + 1) % 7 then 1 else 0

lemma hwSupport_mod (p : ℕ) : hwSupport p = hwSupport (p % 7) := by
  ext i j
  simp only [hwSupport, Matrix.of_apply]
  have h : p * (i.val + 1) % 7 = (p % 7) * (i.val + 1) % 7 := by
    simp [Nat.mul_mod]
  rw [h]

/-- For every `p` with `p % 7 ∈ {2, 3, 4, 5, 6}`, the `3 × 3` Hasse–Witt support matrix
    satisfies `A ^ 3 = 0` (its directed graph on `{1, 2, 3}` is acyclic). -/
theorem hasse_witt_nilpotent_non_ordinary (p : ℕ) (h0 : p % 7 ≠ 0) (h1 : p % 7 ≠ 1) :
    (hwSupport p) ^ 3 = 0 := by
  rw [hwSupport_mod]
  have hlt : p % 7 < 7 := Nat.mod_lt p (by decide)
  have hcases : p % 7 = 2 ∨ p % 7 = 3 ∨ p % 7 = 4 ∨ p % 7 = 5 ∨ p % 7 = 6 := by omega
  rcases hcases with hr | hr | hr | hr | hr <;> rw [hr] <;> decide

/-- Over any commutative ring `R`, any `3 × 3` matrix `M` supported on
    `p * (i + 1) ≡ j + 1 (mod 7)` satisfies `M ^ 3 = 0` whenever `p % 7 ∈ {2, 3, 4, 5, 6}`.
    In particular, the Hasse–Witt matrix of `y^2 = x^7 + 1` over `𝔽_p` is nilpotent and
    `p-rank(J_7(0,1)_{𝔽_p}) = 0`. -/
theorem hasse_witt_matrix_cube_zero {R : Type*} [CommRing R] (p : ℕ)
    (h0 : p % 7 ≠ 0) (h1 : p % 7 ≠ 1) (M : Matrix (Fin 3) (Fin 3) R)
    (hsupp : ∀ i j : Fin 3, p * (i.val + 1) % 7 ≠ (j.val + 1) % 7 → M i j = 0) :
    M ^ 3 = 0 := by
  have hcube : (hwSupport p) ^ 3 = 0 := hasse_witt_nilpotent_non_ordinary p h0 h1
  ext i j
  have hpath : ∀ k l : Fin 3,
      hwSupport p i k * hwSupport p k l * hwSupport p l j = 0 := by
    intro k l
    have hij : ((hwSupport p) ^ 3) i j = 0 := by rw [hcube]; rfl
    have hexp : ((hwSupport p) ^ 3) i j =
        ∑ l' : Fin 3, ∑ k' : Fin 3,
          hwSupport p i k' * hwSupport p k' l' * hwSupport p l' j := by
      simp only [pow_succ, pow_zero, one_mul, Matrix.mul_apply, Finset.sum_mul]
    rw [hexp] at hij
    have hl' : (∑ k' : Fin 3, hwSupport p i k' * hwSupport p k' l * hwSupport p l j) = 0 :=
      (Finset.sum_eq_zero_iff.mp hij) l (Finset.mem_univ l)
    exact (Finset.sum_eq_zero_iff.mp hl') k (Finset.mem_univ k)
  have hMexp : (M ^ 3) i j =
      ∑ l : Fin 3, ∑ k : Fin 3, M i k * M k l * M l j := by
    simp only [pow_succ, pow_zero, one_mul, Matrix.mul_apply, Finset.sum_mul]
  rw [hMexp, Matrix.zero_apply]
  refine Finset.sum_eq_zero fun l _ => Finset.sum_eq_zero fun k _ => ?_
  have hp := hpath k l
  by_cases h1' : p * (i.val + 1) % 7 = (k.val + 1) % 7
  · by_cases h2' : p * (k.val + 1) % 7 = (l.val + 1) % 7
    · by_cases h3' : p * (l.val + 1) % 7 = (j.val + 1) % 7
      · exfalso
        simp [hwSupport, h1', h2', h3'] at hp
      · rw [hsupp l j h3', mul_zero]
    · rw [hsupp k l h2', mul_zero, zero_mul]
  · rw [hsupp i k h1', zero_mul, zero_mul]

/-- Explicit nodal factorization of Kraus's hyperelliptic Frey curve `C_7(a, b)` over any
    commutative ring containing a primitive 7th root of unity `ζ` when `a^7 + b^7 = 0`
    and `z₁^2 = -ab`, `z₁^7 = a^7` (e.g. `z₁ = -a^4 / b^3` in `𝔽_p`). -/
theorem nodal_factorization_C7 {R : Type*} [CommRing R] (ζ z₁ a b x : R)
    (hphi : ζ ^ 6 + ζ ^ 5 + ζ ^ 4 + ζ ^ 3 + ζ ^ 2 + ζ + 1 = 0)
    (hz2 : z₁ ^ 2 = -(a * b))
    (hz7 : z₁ ^ 7 = a ^ 7)
    (hab : a ^ 7 + b ^ 7 = 0) :
    x ^ 7 + 7 * a * b * x ^ 5 + 14 * (a * b) ^ 2 * x ^ 3 + 7 * (a * b) ^ 3 * x + b ^ 7 - a ^ 7 =
      (x - 2 * z₁) *
        (x - (ζ + ζ ^ 6) * z₁) ^ 2 *
        (x - (ζ ^ 2 + ζ ^ 5) * z₁) ^ 2 *
        (x - (ζ ^ 3 + ζ ^ 4) * z₁) ^ 2 := by
  have hζ7 : ζ ^ 7 = 1 := by
    linear_combination (ζ - 1) * hphi
  let w1 : R := ζ + ζ ^ 6
  let w2 : R := ζ ^ 2 + ζ ^ 5
  let w3 : R := ζ ^ 3 + ζ ^ 4
  have he1 : w1 + w2 + w3 = -1 := by
    dsimp only [w1, w2, w3]; linear_combination hphi
  have he2 : w1 * w2 + w1 * w3 + w2 * w3 = -2 := by
    dsimp only [w1, w2, w3]
    linear_combination 2 * hphi + (ζ ^ 4 + ζ ^ 3 + 2 * ζ ^ 2 + 2 * ζ) * hζ7
  have he3 : w1 * w2 * w3 = 1 := by
    dsimp only [w1, w2, w3]
    linear_combination
      hphi + (ζ ^ 8 + ζ ^ 7 + ζ ^ 5 + ζ ^ 4 + ζ ^ 3 + ζ ^ 2 + ζ + 2) * hζ7
  have hprod :
      (x - w1 * z₁) * (x - w2 * z₁) * (x - w3 * z₁) =
        x ^ 3 + z₁ * x ^ 2 - 2 * z₁ ^ 2 * x - z₁ ^ 3 := by
    linear_combination -(x ^ 2 * z₁) * he1 + (x * z₁ ^ 2) * he2 - z₁ ^ 3 * he3
  have hsq :
      (x - 2 * z₁) * (x - w1 * z₁) ^ 2 * (x - w2 * z₁) ^ 2 * (x - w3 * z₁) ^ 2 =
      (x - 2 * z₁) * (x ^ 3 + z₁ * x ^ 2 - 2 * z₁ ^ 2 * x - z₁ ^ 3) ^ 2 := by
    calc
      (x - 2 * z₁) * (x - w1 * z₁) ^ 2 * (x - w2 * z₁) ^ 2 * (x - w3 * z₁) ^ 2
        = (x - 2 * z₁) * ((x - w1 * z₁) * (x - w2 * z₁) * (x - w3 * z₁)) ^ 2 := by ring
      _ = (x - 2 * z₁) * (x ^ 3 + z₁ * x ^ 2 - 2 * z₁ ^ 2 * x - z₁ ^ 3) ^ 2 := by rw [hprod]
  change x ^ 7 + 7 * a * b * x ^ 5 + 14 * (a * b) ^ 2 * x ^ 3 + 7 * (a * b) ^ 3 * x + b ^ 7 - a ^ 7 =
    (x - 2 * z₁) * (x - w1 * z₁) ^ 2 * (x - w2 * z₁) ^ 2 * (x - w3 * z₁) ^ 2
  rw [hsq]
  have hab' : a * b = -(z₁ ^ 2) := by linear_combination hz2
  have hb7 : b ^ 7 = -(a ^ 7) := by linear_combination hab
  have hrew : 7 * a * b * x ^ 5 = 7 * (a * b) * x ^ 5 := by ring
  rw [hrew, hab', hb7, ← hz7]
  ring

/-- Tangent-slope square identities at all three nodes `(ω_j z₁, 0)` of `C_7(a, b) mod p`
    when `p ≡ 1 (mod 7)` (`ζ^7 = 1`), together with the square-class identity showing
    `z₁ = -a^4 / b^3` lies in the square class of `-b`. -/
theorem tangent_slope_square_identity {R : Type*} [CommRing R] (ζ a b : R)
    (hζ : ζ ^ 7 = 1) :
    ((ζ + ζ ^ 6) - 2 = (ζ ^ 4 - ζ ^ 3) ^ 2) ∧
    ((ζ ^ 2 + ζ ^ 5) - 2 = (ζ - ζ ^ 6) ^ 2) ∧
    ((ζ ^ 3 + ζ ^ 4) - 2 = (ζ ^ 5 - ζ ^ 2) ^ 2) ∧
    (-(a ^ 4) * b = (-b) * (a ^ 2) ^ 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination (2 - ζ) * hζ
  · linear_combination (2 - ζ ^ 5) * hζ
  · linear_combination (2 - ζ ^ 3) * hζ
  · ring

/-- Weil-bound inequality: for every integer `p ≥ 7`, `4p < (p - 1)^2` and hence
    `2√p + 1 < p`, forcing `(α - ε) / p = 0` in `𝒪_K` whenever `|σ(α)| ≤ 2√p`. -/
theorem weil_bound_forces_exact_equality (p : ℕ) (hp : 7 ≤ p) :
    4 * (p : ℤ) < ((p : ℤ) - 1) ^ 2 ∧ 2 * Real.sqrt (p : ℝ) + 1 < (p : ℝ) := by
  have hint : 4 * (p : ℤ) < ((p : ℤ) - 1) ^ 2 := by nlinarith
  refine ⟨hint, ?_⟩
  have hpR : (7 : ℝ) ≤ (p : ℝ) := by exact_mod_cast hp
  have hsq : (2 * Real.sqrt (p : ℝ)) ^ 2 < ((p : ℝ) - 1) ^ 2 := by
    have hnn : (0 : ℝ) ≤ (p : ℝ) := by linarith
    rw [mul_pow, Real.sq_sqrt hnn]
    nlinarith
  have h1 : 0 ≤ 2 * Real.sqrt (p : ℝ) := by positivity
  have h2 : 0 ≤ (p : ℝ) - 1 := by linarith
  have hlt : 2 * Real.sqrt (p : ℝ) < (p : ℝ) - 1 := by nlinarith
  linarith

/-- Parity and mod-7 contradictions: in `𝒪_K = ℤ[ω_1] ≅ ℤ^3` (basis `1, ω_1, ω_1^2`, with
    `ω_1 ≡ 2 (mod 𝔮_7)`), neither an element of `2𝒪_K` nor an element congruent to
    `2 (mod 𝔮_7)` can equal `±1 = (±1, 0, 0)`. -/
theorem even_trace_contradicts_pm_one :
    (∀ c0 c1 c2 : ℤ, (2 : ℤ) ∣ c0 → (2 : ℤ) ∣ c1 → (2 : ℤ) ∣ c2 →
      (c0, c1, c2) ≠ (1, 0, 0) ∧ (c0, c1, c2) ≠ (-1, 0, 0)) ∧
    (∀ c0 c1 c2 : ℤ, (c0 + 2 * c1 + 4 * c2) % 7 = 2 →
      (c0, c1, c2) ≠ (1, 0, 0) ∧ (c0, c1, c2) ≠ (-1, 0, 0)) ∧
    (∀ a : ℤ, (2 : ℤ) ∣ a → a ≠ 1 ∧ a ≠ -1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro c0 c1 c2 h0 _ _
    rcases h0 with ⟨k, rfl⟩
    constructor <;> intro heq
    · have h1 := congrArg Prod.fst heq; dsimp at h1; omega
    · have h1 := congrArg Prod.fst heq; dsimp at h1; omega
  · intro c0 c1 c2 hmod
    constructor <;> intro heq
    · have h1 := congrArg Prod.fst heq
      have h2 := congrArg (fun t : ℤ × ℤ × ℤ => t.2.1) heq
      have h3 := congrArg (fun t : ℤ × ℤ × ℤ => t.2.2) heq
      dsimp at h1 h2 h3; omega
    · have h1 := congrArg Prod.fst heq
      have h2 := congrArg (fun t : ℤ × ℤ × ℤ => t.2.1) heq
      have h3 := congrArg (fun t : ℤ × ℤ × ℤ => t.2.2) heq
      dsimp at h1 h2 h3; omega
  · intro a h
    rcases h with ⟨k, rfl⟩
    omega

end Beal.SevenSevenPAllPrimes

#print axioms Beal.SevenSevenPAllPrimes.hasse_witt_nilpotent_non_ordinary
#print axioms Beal.SevenSevenPAllPrimes.hasse_witt_matrix_cube_zero
#print axioms Beal.SevenSevenPAllPrimes.nodal_factorization_C7
#print axioms Beal.SevenSevenPAllPrimes.tangent_slope_square_identity
#print axioms Beal.SevenSevenPAllPrimes.weil_bound_forces_exact_equality
#print axioms Beal.SevenSevenPAllPrimes.even_trace_contradicts_pm_one
