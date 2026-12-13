import Mathlib.Tactic

/-! Algebraic checks for CubeWronskian.md. -/
namespace Beal.CubeWronskian

/-- After removing the radical of y, either cube factor can replace y². -/
theorem replacements (p a y : ℤ) :
    (p*a+y)^2 ≡ y^2 [ZMOD p] ∧
    (p*a)^2-p*a*y+y^2 ≡ y^2 [ZMOD p] := by
  constructor
  · exact Int.modEq_of_dvd ⟨-a*(p*a+2*y), by ring⟩
  · exact Int.modEq_of_dvd ⟨a*(y-p*a), by ring⟩

/-- Test whether the rational candidate is already an integer. -/
theorem direct_test {D E n m : ℤ} (he : E ≠ 0) (hc : IsCoprime D m) :
    D*E ∣ n*(E*m) ↔ D ∣ n := by
  rw [show n*(E*m) = (n*m)*E by ring, mul_dvd_mul_iff_right he]
  exact ⟨hc.dvd_of_dvd_mul_right, fun h => dvd_mul_of_dvd_left h _⟩

/-- An uncancelled denominator forces a nonzero correction. -/
theorem correction {p d z n : ℤ} (hp : 0 < p) (hd : 0 < d)
    (h : d*z ≡ n [ZMOD p]) (hbad : ¬ d ∣ n) : p ≤ d*|z| + |n| := by
  obtain ⟨k, hk⟩ := h.dvd
  have hn : k ≠ 0 := by
    intro hz
    apply hbad
    exact ⟨z, by rw [hz, mul_zero] at hk; omega⟩
  have ht := abs_sub n (d*z)
  rw [hk, abs_mul, abs_of_pos hp, abs_mul, abs_of_pos hd] at ht
  have h1 : 1 ≤ |k| := Int.add_one_le_iff.mpr (abs_pos.mpr hn)
  nlinarith

/-- A change by p*k on one prime can be compensated inside its cube block
exactly when F divides U*k. The factor three cancels. -/
theorem local_change (U F k : ℤ) :
    (∃ b : ℤ, 3*U*k + 3*F*b = 0) ↔ F ∣ U*k := by
  constructor
  · rintro ⟨b,h⟩
    refine ⟨-b, ?_⟩
    apply mul_left_cancel₀ (by decide : (3 : ℤ) ≠ 0)
    linear_combination h
  · rintro ⟨b,h⟩
    exact ⟨-b, by linear_combination 3*h⟩

end Beal.CubeWronskian
