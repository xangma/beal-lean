import Std

namespace Beal.DyadicQuadraticMoves

/-- The signed identity before primitive normalization. -/
theorem raw_identity (a b u v : Int) :
    (a*u-b*v)^2 + 4*a*b*u*v = (a*u+b*v)^2 := by grind

/-- Both odd weighted magnitudes require a further division of the terms by four. -/
theorem equal_depth_halves (i j : Int) :
    (i-j)^2 + (2*i+1)*(2*j+1) = (i+j+1)^2 := by grind

/-- The signed factors used when the marked square with the selected odd part is even. -/
theorem fifth_factor_pair (w t : Int) :
    (w+t)*(w-t) = w^2-t^2 ∧ (w+t)-(w-t) = 2*t := by
  constructor <;> grind

/-- The three Mordell coefficients exhaust the possible exponents modulo six. -/
theorem even_depth_mod_six (a : Nat) :
    2*a % 6 = 0 ∨ 2*a % 6 = 2 ∨ 2*a % 6 = 4 := by omega

/-- A coefficient exponent congruent to one supplies an even middle fifth root. -/
theorem fifth_remainder_one (a : Nat) (ha : 0 < a) (h : (a+1)%5 = 1) :
    0 < (a+1)/5 := by omega

/-- Four further steps require at least two large-exponent products. -/
theorem no_four_further_steps (a b c d : Bool)
    (first : (a || b) = true) (last : (c || d) = true)
    (atMostOne : a.toNat + b.toNat + c.toNat + d.toNat ≤ 1) : False := by
  revert first last atMostOne
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms raw_identity
#print axioms equal_depth_halves
#print axioms fifth_factor_pair
#print axioms even_depth_mod_six
#print axioms fifth_remainder_one
#print axioms no_four_further_steps

end Beal.DyadicQuadraticMoves
