import Mathlib.Tactic

namespace Beal.MixedOddTarget

/-- The sign of the cubic coordinate and the sign of the target are free. -/
theorem invariants {R : Type*} [CommRing R] (a b x y t : R)
    (ht : a*x^3 + b*y^2 = t) :
    let A := 3*a*b*x
    let B := 2*a*b^2*y
    (-16)*(4*A^3+27*B^2) = -1728*a^2*b^3*t ∧
    (-48)*A = -144*a*b*x ∧ (-864)*B = -1728*a*b^2*y := by
  dsimp only
  rw [← ht]
  exact ⟨by ring, by ring, by ring⟩

/-- At a target prime of characteristic at least 5, c₄ is nonzero. -/
theorem target_unit {F : Type*} [Field F] {a b x y : F}
    (hc : (144 : F) ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (hy : y ≠ 0)
    (ht : a*x^3 + b*y^2 = 0) : -144*a*b*x ≠ 0 := by
  have hx : x ≠ 0 := by
    intro h
    rw [h, zero_pow (by decide : 3 ≠ 0), mul_zero, zero_add] at ht
    exact mul_ne_zero hb (pow_ne_zero 2 hy) ht
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr hc) ha) hb) hx

/-- At 3 on the target, v(j) = 3 − r*k, so the depth of the pole
is positive and indivisible by r. -/
theorem three_pole {r k : ℤ} (hr : 5 ≤ r) (hk : 1 ≤ k) :
    3 - r*k < 0 ∧ ¬ r ∣ 3 - r*k := by
  constructor
  · nlinarith
  · intro h
    have h3 : r ∣ 3 := by simpa using dvd_add h (dvd_mul_right r k)
    have := Int.le_of_dvd (by decide : (0 : ℤ) < 3) h3
    omega

/-- With both square parts bounded, compare the two quartic and the
two mixed orientations. Infinity for a missing t₅ means the mixed
alternative below has no finite trace prime. -/
theorem costs_at_cutoff (b t t₅ u₃ v₃ u₄ v₄ : ℕ) :
    b < min (max t (min u₄ v₄)) (max t₅ (min u₃ v₃)) ↔
    (t ≤ b → b < u₄ ∧ b < v₄) ∧ (t₅ ≤ b → b < u₃ ∧ b < v₃) := by
  omega

/-- Two odd square classes supported on 3 alone, with at most one 3,
are both trivial and the even term is a summand. -/
theorem small_odd_classes {u v e : ℕ}
    (hu : u % 8 = 1 ∨ u % 8 = 3) (hv : v % 8 = 1 ∨ v % 8 = 3)
    (hdis : u % 8 ≠ 3 ∨ v % 8 ≠ 3)
    (he : 8 ∣ e) (hs : u+v=e ∨ u+e=v ∨ v+e=u) :
    u % 8 = 1 ∧ v % 8 = 1 ∧ (u+e=v ∨ v+e=u) := by omega

/-- Outside the squarefree part, if the tests are detected at separate
primes only, their multiplicities have the following residues. -/
theorem separate_depths (m n : ℕ) (hm : 4 ∣ m) (hmc : ¬ 3 ∣ m)
    (hn : 2 ∣ n) (hnc : 3 ∣ n) (hnf : ¬ 4 ∣ n) :
    (m % 12 = 4 ∨ m % 12 = 8) ∧ n % 12 = 6 := by omega

#print axioms invariants
#print axioms target_unit
#print axioms three_pole
#print axioms costs_at_cutoff
#print axioms small_odd_classes
#print axioms separate_depths

end Beal.MixedOddTarget
