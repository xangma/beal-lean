import Std

namespace Beal.BoundedRadicalQuality

/-- Clearing the reciprocal sum away from the unique exceptional edge triple. -/
theorem six_times_edge_sum {a b c : Nat} (ha : 3 ≤ a) (hab : a < b)
    (hbc : b < c) (cop : a.Coprime c) (hne : ¬ (a = 3 ∧ b = 4 ∧ c = 5)) :
    6 * (a + b + c) ≤ a * b * c := by
  by_cases h : b = 4
  · have ha3 : a = 3 := by omega
    subst a
    subst b
    have h5 : c ≠ 5 := fun hc => hne ⟨rfl, rfl, hc⟩
    have h6 : c ≠ 6 := by
      intro hc
      subst c
      exact (by decide : ¬ Nat.Coprime 3 6) cop
    omega
  · have hb : 5 ≤ b := by omega
    have hc : 6 ≤ c := by omega
    obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le ha
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hb
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hc
    have hexp : (3+i)*(5+j)*(6+k) = 6*((3+i)+(5+j)+(6+k)) +
        (6 + 24*i + 12*j + 9*k + 6*i*j + 5*i*k + 3*j*k + i*j*k) := by grind
    rw [hexp]
    omega

/-- On (3,4,5), placing the extra label on the largest order 20 gives a
corrected exponent (3p+1)/(20p) at most 11/70. -/
theorem extra_label_gain (p : Nat) (hp : 7 ≤ p) :
    70 * (3 * p + 1) ≤ 11 * (20 * p) := by omega

/-- The integer numerator of a positive reciprocal gap bounds its inverse
uniformly in the third edge. Here w*c = D + t, with D the numerator. -/
theorem positive_gap {w c D t : Nat} (hw : 1 ≤ w) (hd : 1 ≤ D)
    (h : w * c = D + t) : c ≤ D * (1 + t) := by
  have hc := Nat.mul_le_mul_right c hw
  have ht := Nat.mul_le_mul_right t hd
  simp only [Nat.one_mul] at hc ht
  rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Restoring a coefficient prime keeps precisely its Euclidean remainder.
The cofactor starts as a (k*d)-th power. -/
theorem restore_depth (q v t k d : Nat) :
    q ^ v * t ^ (k * d) = q ^ (v % d) * (q ^ (v / d) * t ^ k) ^ d := by
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, ← Nat.mul_assoc, ← Nat.pow_add,
    Nat.mul_comm (v / d) d, Nat.mod_add_div]

/-- In each of the three positive placements the height is bounded by the
coefficients times the a-th power of the height of the reduced fraction. -/
theorem height_from_chart (A C x z a b term : Nat)
    (placement : A * x ^ a + term = C * z ^ (b * a) ∨
      A * x ^ a + C * z ^ (b * a) = term ∨ term + C * z ^ (b * a) = A * x ^ a) :
    max (A * x ^ a) (max term (C * z ^ (b * a))) ≤ (A + C) * (max x (z ^ b)) ^ a := by
  have upper : max (A * x ^ a) (max term (C * z ^ (b * a))) ≤
      A * x ^ a + C * z ^ (b * a) := by omega
  apply Nat.le_trans upper
  rw [Nat.pow_mul, Nat.add_mul]
  exact Nat.add_le_add
    (Nat.mul_le_mul_left A (Nat.pow_le_pow_left (Nat.le_max_left x (z ^ b)) a))
    (Nat.mul_le_mul_left C (Nat.pow_le_pow_left (Nat.le_max_right x (z ^ b)) a))

theorem fifth_power_search_range : (6 : Nat) ^ 30 < 2 ^ 80 := by decide

#print axioms six_times_edge_sum
#print axioms extra_label_gain
#print axioms positive_gap
#print axioms restore_depth
#print axioms height_from_chart
#print axioms fifth_power_search_range

end Beal.BoundedRadicalQuality
