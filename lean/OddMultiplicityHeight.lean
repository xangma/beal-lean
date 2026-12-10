import Std

namespace Beal.OddMultiplicityHeight

/-- When the original exponent is odd, removing the squarefree part leaves this square. -/
theorem odd_coordinate (d u t : Nat) :
    (d*u^2)^(2*t+1) = d * (d^t*u^(2*t+1))^2 := by
  simp only [Nat.mul_pow, ← Nat.pow_mul]
  rw [Nat.pow_succ d (2*t), Nat.mul_comm t 2, Nat.mul_comm (2*t+1) 2]
  grind

/-- Cleared form of 1/a + 1/b + 1/c ≤ 17/26 for the entire large-median tail. -/
theorem median_tail {a b c : Nat} (ha : 2 ≤ a) (hb : 13 ≤ b) (hc : 13 ≤ c) :
    26*(a*b+a*c+b*c) ≤ 17*a*b*c := by
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hb
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hc
  have h : 17*(2+i)*(13+j)*(13+k) =
      26*((2+i)*(13+j)+(2+i)*(13+k)+(13+j)*(13+k)) +
      (2197*i+52*j+52*k+195*i*j+195*i*k+8*j*k+17*i*j*k) := by grind
  rw [h]
  omega

/-- Equivalent to 1/(2a) + 1/(2b) + 1/2 ≤ 11/12 for the projected signature. -/
theorem projected_reciprocals {a b : Nat} (ha : 2 ≤ a) (hb : 3 ≤ b) :
    6*(a+b) ≤ 5*a*b := by
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hb
  have h : 5*(2+i)*(3+j) = 6*((2+i)+(3+j)) + (9*i+4*j+5*i*j) := by grind
  rw [h]
  omega

/-- Clear a positive reciprocal gap. The applications are (n,m)=(26,17),(602,401). -/
theorem height_below_gap {H R D n m : Nat} (h : H ≤ R^3)
    (hb : R^(2*n) < D^n*H^m) (gap : 2*n = 3*m+1) : H < D^(3*n) := by
  have bound : H^(2*n) < D^(3*n)*H^(3*m) := calc
    H^(2*n) ≤ (R^3)^(2*n) := Nat.pow_le_pow_left h _
    _ = (R^(2*n))^3 := by rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm 3 (2*n)]
    _ < (D^n*H^m)^3 := Nat.pow_lt_pow_left hb (by decide)
    _ = D^(3*n)*H^(3*m) := by
      rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm n 3, Nat.mul_comm m 3]
  rw [gap, Nat.pow_succ, Nat.mul_comm (H^(3*m)) H] at bound
  by_cases ok : H < D^(3*n)
  · exact ok
  · have le := Nat.mul_le_mul_right (H^(3*m)) (Nat.le_of_not_gt ok)
    exact False.elim ((Nat.not_le_of_gt bound) le)

#print axioms odd_coordinate
#print axioms median_tail
#print axioms projected_reciprocals
#print axioms height_below_gap

end Beal.OddMultiplicityHeight
