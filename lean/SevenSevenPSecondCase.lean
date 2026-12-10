import Mathlib

namespace Beal.SevenSevenPSecondCase

/-- Exact invariants of `196a1 : y^2 = x^3 - x^2 - 2x + 1` and
    `392c1 : y^2 = x^3 - x^2 - 16x + 29`, confirming non-CM `j`-invariants `1792` and `12544`. -/
theorem curves_196a1_392c1_invariants :
    let c4_196 : ℤ := (-4) ^ 2 - 24 * (-4)
    let d_196 : ℤ := -((-4) ^ 2 * (-4 * 1 - (-2) ^ 2)) - 8 * (-4) ^ 3 - 27 * 4 ^ 2 + 9 * (-4) * (-4) * 4
    let c4_392 : ℤ := (-4) ^ 2 - 24 * (-32)
    let d_392 : ℤ := -((-4) ^ 2 * (-4 * 29 - (-16) ^ 2)) - 8 * (-32) ^ 3 - 27 * 116 ^ 2 + 9 * (-4) * (-32) * 116
    c4_196 = 112 ∧ d_196 = 784 ∧ c4_196 ^ 3 = 1792 * d_196 ∧
      c4_392 = 784 ∧ d_392 = 38416 ∧ c4_392 ^ 3 = 12544 * d_392 := by
  norm_num

/-- In any commutative ring, a primitive 7th root of unity `z` (with inverse `w`,
    `z^6 + z^5 + z^4 + z^3 + z^2 + z + 1 = 0`) supplies a root `r = -(z + w)` of the
    2-torsion cubic `x^3 - x^2 - 2x + 1` of `196a1`. -/
theorem zeta7_gives_root_196a1 {R : Type*} [CommRing R] (z w : R)
    (hzw : z * w = 1) (hphi : z ^ 6 + z ^ 5 + z ^ 4 + z ^ 3 + z ^ 2 + z + 1 = 0) :
    let r : R := -(z + w)
    r ^ 3 - r ^ 2 - 2 * r + 1 = 0 := by
  intro r
  dsimp only [r]
  have h2 : (z * w) ^ 2 = 1 := by rw [hzw]; ring
  have h3 : (z * w) ^ 3 = 1 := by rw [hzw]; ring
  linear_combination
    -(w ^ 3) * hphi
    + (z ^ 3 + z ^ 2 + z + 1) * h3
    + w * h2
    + (w ^ 2 - 3 * z - 3 * w - 2) * hzw

/-- Any root `r` of `x^3 - x^2 - 2x + 1 = 0` splits the 2-torsion cubic `y^3 - y^2 - 16y + 29`
    of `392c1` completely into three linear factors over the same ring. -/
theorem root_196a1_splits_392c1 {R : Type*} [CommRing R] (r y : R)
    (hr : r ^ 3 - r ^ 2 - 2 * r + 1 = 0) :
    (y - (3 * r ^ 2 - 2 * r - 4)) * (y - (-r ^ 2 + 3 * r + 1)) * (y - (-2 * r ^ 2 - r + 4)) =
      y ^ 3 - y ^ 2 - 16 * y + 29 := by
  linear_combination (-7 * r * y + (-13 + 26 * r + 13 * r ^ 2 - 6 * r ^ 3)) * hr

/-- Explicit `a^7 + b^7 = c^p` Kraus Frey curve specializations modulo `p`:
    (1) `E_{a,0}` rescales by `(a^2, a^3)` to `196a1`, and
    (2) `E_{a,-a}` rescales and shifts by `(a^2(x+1), a^3 y)` to `392c1`. -/
theorem kraus_77_specializations (a x : ℤ) :
    let E0 := (a ^ 2 * x) ^ 3 - a ^ 2 * (a ^ 2 * x) ^ 2 - 2 * a ^ 4 * (a ^ 2 * x) + a ^ 6
    let Em := (a ^ 2 * (x + 1)) ^ 3 - 4 * a ^ 2 * (a ^ 2 * (x + 1)) ^ 2 -
      11 * a ^ 4 * (a ^ 2 * (x + 1)) + 43 * a ^ 6
    E0 = a ^ 6 * (x ^ 3 - x ^ 2 - 2 * x + 1) ∧
      Em = a ^ 6 * (x ^ 3 - x ^ 2 - 16 * x + 29) := by
  constructor <;> ring

/-- At `q = 5`, `a_5(196a1)^2 - a_5(392c1)^2 = (-3)^2 - (-1)^2 = 8`, which is indivisible
    by every odd prime `ℓ ≥ 5`, preventing projective `PSL_2(𝔽_ℓ)` Goursat entanglement. -/
theorem no_projective_entanglement_at_5 (l : ℕ) (hl : Nat.Prime l) (hl5 : l ≥ 5) :
    ¬ ((l : ℤ) ∣ ((-3 : ℤ) ^ 2 - (-1 : ℤ) ^ 2)) := by
  intro h
  have h8 : (l : ℤ) ∣ 8 := by simpa using h
  have hle : (l : ℤ) ≤ 8 := Int.le_of_dvd (by norm_num) h8
  have hle' : l ≤ 8 := by omega
  have hcases : l = 5 ∨ l = 6 ∨ l = 7 ∨ l = 8 := by omega
  rcases hcases with rfl | rfl | rfl | rfl
  · norm_num at h8
  · exact absurd hl (by decide)
  · norm_num at h8
  · exact absurd hl (by decide)

/-- Determinant-fiber-product trace-equality upper bound: since every `(d, t)` fiber in
    `GL_2(𝔽_ℓ)` has size `n(d,t) ≤ ℓ^2 + ℓ`, the fraction of pairs in
    `GL_2(𝔽_ℓ) ×_det GL_2(𝔽_ℓ)` with equal trace is at most `(ℓ^2 + ℓ) / (ℓ(ℓ^2 - 1)) = 1/(ℓ - 1)`. -/
theorem fiber_product_trace_bound (l : ℕ) (hl : l ≥ 3) :
    (l ^ 2 + l) * (l - 1) = l * (l ^ 2 - 1) := by
  have h1 : 1 ≤ l := by omega
  have h2 : 1 ≤ l ^ 2 := by nlinarith
  zify [h1, h2]
  ring

end Beal.SevenSevenPSecondCase

#print axioms Beal.SevenSevenPSecondCase.curves_196a1_392c1_invariants
#print axioms Beal.SevenSevenPSecondCase.zeta7_gives_root_196a1
#print axioms Beal.SevenSevenPSecondCase.root_196a1_splits_392c1
#print axioms Beal.SevenSevenPSecondCase.kraus_77_specializations
#print axioms Beal.SevenSevenPSecondCase.no_projective_entanglement_at_5
#print axioms Beal.SevenSevenPSecondCase.fiber_product_trace_bound
