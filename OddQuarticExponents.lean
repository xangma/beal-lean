import Mathlib.Tactic

namespace Beal.OddQuarticExponents

/-- Both signed quartics, with t a chosen square root of the radicand. -/
theorem signed_norm {R : Type*} [CommRing R] (a b x y ε t : R)
    (ht : t^2 = -ε*a*b) :
    ((a*x)^2 + t*(a*y^2))*((a*x)^2 - t*(a*y^2)) =
      a^3 * (a*x^4 + ε*b*y^4) := by
  linear_combination -(a*y^2)^2 * ht

/-- The quotient by the point (0,0) is the twist by -2 of the conjugate. -/
theorem model_identities {R : Type*} [CommRing R] (u t : R) :
    let A := 4*u
    let B := 2*(u^2+t)
    let C := 2*(u^2-t)
    (-2)*A = (-2)*(4*u) ∧ A^2 - 4*B = (-2)^2*C ∧
    16*B^2*(A^2 - 4*B) = 2^9*(u^2+t)^2*(u^2-t) := by
  dsimp only
  exact ⟨rfl, by ring, by ring⟩

theorem quotient_map {F : Type*} [Field F] (A B X Y : F)
    (hX : X ≠ 0) (hY : Y^2 = X^3 + A*X^2 + B*X) :
    let X' := X+A+B/X
    let Y' := Y*(1-B/X^2)
    Y'^2 = X'^3 - 2*A*X'^2 + (A^2 - 4*B)*X' := by
  dsimp only
  rw [mul_pow, hY]
  field_simp
  ring

/-- At a prime of the target the two norm factors cannot both vanish,
and c4 remains a unit. Only characteristic two is excluded. -/
theorem multiplicative {F : Type*} [Field F] (u h h' : F)
    (h2 : (2 : F) ≠ 0) (hu : u ≠ 0) (hs : h+h' = 2*u^2) (hz : h*h' = 0) :
    (h = 0 ∧ h' ≠ 0 ∨ h' = 0 ∧ h ≠ 0) ∧
      16*((4*u)^2 - 3*(2*h)) ≠ 0 := by
  have hn : h+h' ≠ 0 := hs.symm ▸ mul_ne_zero h2 (pow_ne_zero 2 hu)
  rcases mul_eq_zero.mp hz with e | e
  · subst h
    refine ⟨Or.inl ⟨rfl, by simpa using hn⟩, ?_⟩
    rw [show (16 : F)*((4*u)^2 - 3*(2*0)) = 2^8*u^2 by ring]
    exact mul_ne_zero (pow_ne_zero _ h2) (pow_ne_zero _ hu)
  · subst h'
    refine ⟨Or.inr ⟨rfl, by simpa using hn⟩, ?_⟩
    rw [show h = 2*u^2 by simpa using hs]
    rw [show (16 : F)*((4*u)^2 - 3*(2*(2*u^2))) = 2^6*u^2 by ring]
    exact mul_ne_zero (pow_ne_zero _ h2) (pow_ne_zero _ hu)

/-- The sign exponent κ(g)δ(h) is a two-cocycle. -/
theorem sign_cocycle (κg κh δh δj : ZMod 2) :
    κg*δh + (κg+κh)*δj = κh*δj + κg*(δh+δj) := by ring

/-- The two determinant signs cancel at complex conjugation, κ(c)=1. -/
theorem conjugation_sign (δ : ZMod 2) : 1*δ + δ = 0 := by
  revert δ
  decide

theorem scalar_removal {R : Type*} [CommRing R] {ξ : R} (q : R)
    {M : ℕ} (hξ : ξ^M = 1) : (ξ*(1+q))^M = (1+q)^M := by
  rw [mul_pow, hξ, one_mul]

theorem trace_power_gap (q : ℝ) (a : ℂ) (M : ℕ) (hM : 0 < M)
    (hq : 1 < q) (ha : ‖a‖^2 ≤ 4*q) : a^M ≠ ((1+q : ℝ) : ℂ)^M := by
  have ht : ‖a‖ < 1 + q := by nlinarith [sq_pos_of_pos (sub_pos.mpr hq)]
  intro he
  have he' := congrArg norm he
  rw [norm_pow, norm_pow, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (by linarith : 0 < 1+q)] at he'
  exact (pow_lt_pow_left₀ ht (norm_nonneg a) hM.ne').ne he'

#print axioms signed_norm
#print axioms model_identities
#print axioms quotient_map
#print axioms multiplicative
#print axioms sign_cocycle
#print axioms conjugation_sign
#print axioms scalar_removal
#print axioms trace_power_gap

end Beal.OddQuarticExponents
