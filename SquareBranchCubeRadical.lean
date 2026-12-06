import Std

namespace Beal.SquareBranchCubeRadical

/-- Moving the sixth power to the right keeps the whole even fifth power in both orders. -/
theorem signed_fifth {u v d b : Int}
    (h : u^6 + (d*b^2)^5 = v^14 ∨ v^14 + (d*b^2)^5 = u^6) :
    (v^7)^2 + (-(d*b^2))^5 = u^6 ∨ (v^7)^2 + (d*b^2)^5 = u^6 := by
  rcases h with h | h
  · left; grind
  · right; grind

/-- The cleared reciprocal bound for all triples at or above (3,5,11). -/
theorem reciprocal_tail {a b c : Nat} (ha : 3 ≤ a) (hb : 5 ≤ b) (hc : 11 ≤ c) :
    165*(b*c+a*c+a*b) ≤ 103*a*b*c := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hb
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hc
  have h : 103*(3+i)*(5+j)*(11+k) =
      165*((5+j)*(11+k)+(3+i)*(11+k)+(3+i)*(5+j)) +
      (3025*i+1089*j+225*k+968*i*j+350*i*k+144*j*k+103*i*j*k) := by grind
  rw [h]
  omega

set_option exponentiation.threshold 600 in
/-- The published height floor absorbs even the largest squarefree coefficient six. -/
theorem radical_cube_lt {R H d : Nat} (hH : 2^80 ≤ H) (hd : d ≤ 6)
    (hb : R^330 < d^165 * H^103) : R^3 < H := by
  have coeff : d^165 ≤ H^7 := calc
    d^165 ≤ 6^165 := Nat.pow_le_pow_left hd _
    _ ≤ (2^80)^7 := by decide
    _ ≤ H^7 := Nat.pow_le_pow_left hH _
  have upper : R^330 < H^110 := calc
    R^330 < d^165 * H^103 := hb
    _ ≤ H^7 * H^103 := Nat.mul_le_mul_right _ coeff
    _ = H^110 := (Nat.pow_add H 7 103).symm
  by_cases h : R^3 < H
  · exact h
  · have le : H ≤ R^3 := Nat.le_of_not_gt h
    have lower := Nat.pow_le_pow_left le 110
    rw [← Nat.pow_mul] at lower
    exact False.elim ((Nat.not_le_of_gt upper) lower)

#print axioms signed_fifth
#print axioms reciprocal_tail
#print axioms radical_cube_lt

end Beal.SquareBranchCubeRadical
