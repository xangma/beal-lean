import Mathlib.Tactic

namespace Beal.SummandGapDoubling

/-- This identity gives each square class in the four torsion translates. -/
theorem ratio_square_class {N V A B C D : ℚ} (hB : B ≠ 0) (hV : V ≠ 0)
    (h : N * V ^ 2 = A * B * C * D) : N * A / B = C * D * (A / V) ^ 2 := by
  field_simp [hB, hV]
  linear_combination A * h

/-- The two gaps in the three squares from a primitive Pythagorean triangle. -/
theorem progression_gap (m n : ℤ) :
    ((m ^ 2 - n ^ 2) + 2 * m * n) ^ 2 - (m ^ 2 + n ^ 2) ^ 2 =
      4 * m * n * (m - n) * (m + n) ∧
    (m ^ 2 + n ^ 2) ^ 2 - ((m ^ 2 - n ^ 2) - 2 * m * n) ^ 2 =
      4 * m * n * (m - n) * (m + n) := by constructor <;> ring

/-- Both choices of the odd parameter give signed like-power progressions. -/
theorem signed_progressions {m n a b c : ℤ} {s : ℕ} (hs : Odd s)
    (ha : a ^ s = m - n) (hb : b ^ s = m + n) :
    (m = c ^ s → b ^ s + a ^ s = 2 * c ^ s) ∧
    (n = c ^ s → b ^ s + (-a) ^ s = 2 * c ^ s) := by
  rw [hs.neg_pow, ha, hb]
  constructor <;> intro h <;> omega

/-- If all local two-torsion is rational, every local half of a rational double lifts. -/
theorem lift_local_half {G L : Type*} [AddCommGroup G] [AddCommGroup L]
    (i : G →+ L) (hi : Function.Injective i)
    (ht : ∀ t : L, t + t = 0 → ∃ T : G, i T = t)
    {Q R : G} {W : L} (hR : R + R = Q) (hW : W + W = i Q) :
    ∃ S : G, S + S = Q ∧ i S = W := by
  have hd : (W - i R) + (W - i R) = 0 := by
    rw [show (W - i R) + (W - i R) = (W + W) - (i R + i R) by abel,
      hW, ← map_add, hR, sub_self]
  obtain ⟨T, hT⟩ := ht _ hd
  have hS : i (R + T) = W := by rw [map_add, hT]; abel
  exact ⟨R + T, hi (by rw [map_add, hS, hW]), hS⟩

/-- The reduced labels give an actual exponent greater than one on the denominator. -/
theorem denominator_multiplicities {s v : ℕ} (h : s ∣ 2 * v) :
    (Odd s → s ∣ v) ∧ (s = 4 → 2 ∣ v) := by
  constructor
  · intro hodd
    exact hodd.coprime_two_right.dvd_of_dvd_mul_left h
  · intro hs
    subst s
    omega

/-- Cancelling the supported part of the denominator, even if b and u overlap. -/
theorem scaled_abscissa (A : ℚ) {b u : ℚ} (hb : b ≠ 0) (hu : u ≠ 0) (f : ℕ) :
    b ^ 2 * (A / (b * u ^ f) ^ 2) = A / (u ^ f) ^ 2 := by
  field_simp [hb, hu]

#print axioms ratio_square_class
#print axioms progression_gap
#print axioms signed_progressions
#print axioms lift_local_half
#print axioms denominator_multiplicities
#print axioms scaled_abscissa

end Beal.SummandGapDoubling
