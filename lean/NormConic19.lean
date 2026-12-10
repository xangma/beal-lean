module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Ring.Equiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

public section

namespace NormConic19

/-- The quadratic norm in the integral coordinates used by the two conics over the scalar extension. -/
theorem theta_norm {F : Type*} [CommRing F] {θ ν : F} (hθ : θ ^ 2 - θ = ν)
    (u v : F) : (u + v * θ) * (u + v * (1 - θ)) = u ^ 2 + u * v - ν * v ^ 2 := by
  linear_combination -v ^ 2 * hθ

/-- A square norm gives a base-field representative of the squareclass. -/
theorem fixed_representative {L : Type*} [Field L] (σ : L ≃+* L)
    (hinv : Function.Involutive σ) {x h : L} (hx : x ≠ 0) (hh : σ h = h)
    (hn : x * σ x = h ^ 2) :
    ∃ t y : L, σ t = t ∧ t ≠ 0 ∧ x = t * y ^ 2 := by
  by_cases hz : x + h = 0
  · have he : x = -h := eq_neg_of_add_eq_zero_left hz
    refine ⟨x, 1, ?_, hx, by simp⟩
    rw [he, map_neg, hh]
  · let t := x + σ x + 2 * h
    have ht : σ t = t := by
      dsimp [t]
      simp only [map_add, map_mul, map_ofNat, hinv x, hh]
      ring
    have prod : x * t = (x + h) ^ 2 := by
      dsimp [t]
      linear_combination hn
    have ht0 : t ≠ 0 := by
      intro h0
      exact (pow_ne_zero 2 hz) (by rw [← prod, h0, mul_zero])
    refine ⟨t, x / (x + h), ht, ht0, ?_⟩
    rw [div_pow, ← prod]
    field_simp [hx, ht0]

/-- A square of a traceless quaternion gives homogeneous coordinates on the unit norm conic. -/
theorem quaternion_square_norm {R : Type*} [CommRing R] {d ε Y U V s : R}
    (hs : s ^ 2 = d * Y ^ 2 + ε * (U ^ 2 - d * V ^ 2)) :
    (s * U - d * Y * V) ^ 2 - d * (Y * U - s * V) ^ 2 =
      ε * (U ^ 2 - d * V ^ 2) ^ 2 := by
  linear_combination (U ^ 2 - d * V ^ 2) * hs

/-- Changing the quadratic extension exchanges the two coefficients of a norm equation. -/
theorem switched_norm {R : Type*} [CommRing R] {a b j κ ε : R}
    (hn : a ^ 2 - κ * b ^ 2 = ε * j ^ 2) :
    (2 * a) ^ 2 - ε * (2 * j) ^ 2 = κ * (2 * b) ^ 2 := by
  linear_combination 4 * hn

/-- In the compositum the original and switched elements represent the same squareclass. -/
theorem switched_square {R : Type*} [CommRing R] {a t h : R}
    (hn : a ^ 2 - t ^ 2 = h ^ 2) :
    (a + t) * (2 * (a + h)) = (a + t + h) ^ 2 := by
  linear_combination hn

/-- The four signed sums of three square roots split into two complementary pairs. -/
theorem quartic_pair_factors {R : Type*} [CommRing R] (x a b c : R) :
    ((x - a) ^ 2 - (b + c) ^ 2) * ((x + a) ^ 2 - (b - c) ^ 2) =
      x ^ 4 - 2 * (a ^ 2 + b ^ 2 + c ^ 2) * x ^ 2 - 8 * (a * b * c) * x +
      (a ^ 2 + b ^ 2 + c ^ 2) ^ 2 -
      4 * (a ^ 2 * b ^ 2 + b ^ 2 * c ^ 2 + c ^ 2 * a ^ 2) := by
  ring

/-- A norm from the quartic resolvent gives integral-basis coordinates on the unit conic. -/
theorem quartic_norm_point {R : Type*} [CommRing R] {u v t φ ν κ ε : R}
    (hn : u ^ 2 - ε * v ^ 2 = κ * t ^ 2) (hκ : κ = (1 + 4 * ν) * φ ^ 2) :
    (u - φ * t) ^ 2 + (u - φ * t) * (2 * φ * t) - ν * (2 * φ * t) ^ 2 =
      ε * v ^ 2 := by
  rw [hκ] at hn
  linear_combination hn

/-- The discriminant of a difference of two squares of linear forms. -/
theorem conic_discriminant {R : Type*} [CommRing R] (a b c d κ : R) :
    (2 * a * b - 2 * κ * c * d) ^ 2 -
      4 * (a ^ 2 - κ * c ^ 2) * (b ^ 2 - κ * d ^ 2) =
      4 * κ * (a * d - b * c) ^ 2 := by
  ring

/-- Remainder of the quartic on division by a monic quadratic. -/
theorem quadratic_remainder {R : Type*} [CommRing R] (x a b s₁ s₂ : R) :
    x ^ 4 - 2 * s₁ * x ^ 2 - 8 * x + s₁ ^ 2 - 4 * s₂ =
      (x ^ 2 + a * x + b) * (x ^ 2 - a * x + a ^ 2 - b - 2 * s₁) +
      (-a ^ 3 + 2 * a * b + 2 * s₁ * a - 8) * x +
      (b ^ 2 - a ^ 2 * b + 2 * s₁ * b + s₁ ^ 2 - 4 * s₂) := by
  ring

/-- Product of a quadratic at the four roots of X⁴ + tX² + uX + d. -/
def quarticQuadraticNorm {R : Type*} [CommRing R] (a b c t u d : R) : R :=
  a ^ 4 - 2 * a ^ 3 * c * t +
    a ^ 2 * (b ^ 2 * t + 3 * b * c * u + 2 * c ^ 2 * d + c ^ 2 * t ^ 2) +
    a * (-b ^ 3 * u - 4 * b ^ 2 * c * d - b * c ^ 2 * t * u - 2 * c ^ 3 * d * t +
      c ^ 3 * u ^ 2) +
    d * (b ^ 4 + b ^ 2 * c ^ 2 * t - b * c ^ 3 * u + c ^ 4 * d)

/-- Evaluate the norm using two quadratic factors of the depressed quartic. -/
theorem quadratic_factor_norm {R : Type*} [CommRing R] (a b c s t v : R) :
    let pair := fun (h k : R) =>
      (a - k * c) ^ 2 - h * (a - k * c) * (b - h * c) + k * (b - h * c) ^ 2
    pair s t * pair (-s) v =
      quarticQuadraticNorm a b c (t + v - s ^ 2) (s * (v - t)) (t * v) := by
  dsimp [quarticQuadraticNorm]
  ring

/-- The norm of twice the quadratic representative equals sixteen times the conic discriminant.
The three cᵢ are the coefficients of W² reduced by e³ = s₁e² - s₂e + 1. -/
theorem quadratic_representative_norm {R : Type*} [CommRing R] (w₀ w₁ w₂ s₁ s₂ : R) :
    let c₀ := w₀ ^ 2 + 2 * w₁ * w₂ + s₁ * w₂ ^ 2
    let c₁ := 2 * w₀ * w₁ - 2 * s₂ * w₁ * w₂ + (1 - s₁ * s₂) * w₂ ^ 2
    let c₂ := w₁ ^ 2 + 2 * w₀ * w₂ + 2 * s₁ * w₁ * w₂ + (s₁ ^ 2 - s₂) * w₂ ^ 2
    quarticQuadraticNorm (2 * w₀ + s₁ * w₁ + (s₁ ^ 2 - 2 * s₂) * w₂)
      (-2 * w₂) (-w₁ - s₁ * w₂) (-2 * s₁) (-8) (s₁ ^ 2 - 4 * s₂) =
      16 * ((c₀ - s₂ * c₂) ^ 2 - 4 * c₂ * (c₁ + s₁ * c₂)) := by
  dsimp [quarticQuadraticNorm]
  ring

/-- The linear norm curve maps to a point on the quadratic twist of the resolvent elliptic curve. -/
theorem linear_cover_identity {R : Type*} [CommRing R] (e t s₁ s₂ : R)
    (he : e ^ 3 - s₁ * e ^ 2 + s₂ * e - 1 = 0) :
    e * (2 * e - 2 * t * (e ^ 2 - s₁ * e + s₂) - s₁ - t ^ 2) ^ 2 =
      4 * (t ^ 3 + s₂ * t ^ 2 + s₁ * t + 1) +
      (t ^ 4 - 2 * s₁ * t ^ 2 - 8 * t + s₁ ^ 2 - 4 * s₂) * e := by
  linear_combination
    (4 * (e ^ 2 * t ^ 2 - e * s₁ * t ^ 2 - 2 * e * t + s₁ * t + s₂ * t ^ 2 + t ^ 3 + 1)) * he

/-- At a split good prime an even norm makes the content parity valid at either factor. -/
theorem split_content_parity (a b : ℤ) (hn : (a + b) % 2 = 0) :
    a % 2 = min a b % 2 ∧ b % 2 = min a b % 2 := by
  by_cases h : a ≤ b
  · rw [min_eq_left h]
    omega
  · rw [min_eq_right (by omega : b ≤ a)]
    omega

end NormConic19
