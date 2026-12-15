import TangentSpread

/-! Integer identities for the affine tangent lattice. E and G below
are already primitive. T is dual to G and E × V = G. -/
namespace Beal.TangentNormalization
open Beal.TangentSpread

/-- The affine coordinate along V is the signed index plus the
corresponding coordinate of the original point. -/
theorem index_shift (E G T O P : Vec) (n : ℤ) (ht : dot T G = 1)
    (hn : cross E P = cross E O + n • G) :
    dot T (cross E P) = dot T (cross E O) + n := by
  rw [hn]
  simp [dot] at ht ⊢
  linear_combination n * ht

/-- Cramer's identity in a unimodular frame. -/
theorem frame (E V T P : Vec) (ht : dot T (cross E V) = 1) :
    P = dot (cross V T) P • E + dot T (cross E P) • V + dot (cross E V) P • T := by
  funext i
  fin_cases i <;> simp [dot, cross] at ht ⊢
  · linear_combination -P 0 * ht
  · linear_combination -P 1 * ht
  · linear_combination -P 2 * ht

private theorem row_dvd (m : ℤ) (a b : Vec) (h : ∀ i, m ∣ b i) :
    m ∣ dot a b :=
  dvd_add (dvd_add (dvd_mul_of_dvd_right (h 0) _) (dvd_mul_of_dvd_right (h 1) _))
    (dvd_mul_of_dvd_right (h 2) _)

/-- A modulus divides the cross product exactly when it divides both
nonradial frame coordinates. -/
theorem cross_test (m : ℤ) (E V T P : Vec) (ht : dot T (cross E V) = 1) :
    (∀ i, m ∣ cross E P i) ↔ m ∣ dot T (cross E P) ∧ m ∣ dot (cross E V) P := by
  constructor
  · intro h
    refine ⟨row_dvd m T _ h, ?_⟩
    rw [show dot (cross E V) P = -dot V (cross E P) by simp [dot, cross]; ring]
    exact dvd_neg.mpr (row_dvd m V _ h)
  · rintro ⟨ha, hb⟩ i
    have eq : cross E P = dot T (cross E P) • cross E V +
        dot (cross E V) P • cross E T := by
      conv_lhs => rhs; rw [frame E V T P ht]
      funext j
      fin_cases j <;> simp [cross] <;> ring
    rw [eq, Pi.add_apply, Pi.smul_apply, Pi.smul_apply, smul_eq_mul, smul_eq_mul]
    exact dvd_add (dvd_mul_of_dvd_left ha _) (dvd_mul_of_dvd_left hb _)

/-- A common divisor of the two weighted base factors divides the
corresponding affine minor. -/
theorem weighted_minor {m E F B C x y : ℤ}
    (h₁ : m ∣ E*C) (h₂ : m ∣ F*B) (hx : B ∣ x) (hy : C ∣ y) :
    m ∣ E*y - F*x :=
  dvd_sub (h₁.trans (mul_dvd_mul_left E hy)) (h₂.trans (mul_dvd_mul_left F hx))

end Beal.TangentNormalization
