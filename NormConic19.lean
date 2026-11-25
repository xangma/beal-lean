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

/-- At a split good prime an even norm makes the content parity valid at either factor. -/
theorem split_content_parity (a b : ℤ) (hn : (a + b) % 2 = 0) :
    a % 2 = min a b % 2 ∧ b % 2 = min a b % 2 := by
  by_cases h : a ≤ b
  · rw [min_eq_left h]
    omega
  · rw [min_eq_right (by omega : b ≤ a)]
    omega

end NormConic19
