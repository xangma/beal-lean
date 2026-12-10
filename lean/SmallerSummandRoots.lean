import Mathlib.Tactic

namespace Beal.SmallerSummandRoots

/-- All three paired factors, for any choices of signs of the roots. -/
theorem three_products {F : Type*} [CommRing F] {a b c X Y : F}
    (ha : a ^ 2 = X - Y) (hb : b ^ 2 = X) (hc : c ^ 2 = X + Y) :
    (a - b) * (a + b) = -Y ∧ (b - c) * (b + c) = -Y ∧
    (c - a) * (c + a) = 2 * Y := by
  constructor
  · linear_combination ha - hb
  constructor
  · linear_combination hb - hc
  · linear_combination hc - ha

/-- Cyclic formulas let the uniquely deep difference occupy any of the three slots. -/
theorem cyclic_invariant {F : Type*} [CommRing F] {u v t : F} (h : u + v + t = 0) :
    (v - u) ^ 2 + 3 * u * v = u ^ 2 - v * t ∧
    u ^ 2 - v * t = v ^ 2 - t * u ∧ v ^ 2 - t * u = t ^ 2 - u * v := by
  constructor
  · linear_combination v * h
  constructor
  · linear_combination (u - v) * h
  · linear_combination (v - t) * h

/-- Depths of j after removing the common valuation of the three differences. -/
theorem even_depths (e k : ℤ) :
    8 * e - 2 * (k * e - (k - 1) * e) = 6 * e ∧
    8 * e - 2 * ((k - 1) * e - e) = (12 - 2 * k) * e ∧
    8 * e - 2 * (k * e - e) = (10 - 2 * k) * e := by
  constructor
  · ring
  constructor <;> ring

#print axioms three_products
#print axioms cyclic_invariant
#print axioms even_depths

end Beal.SmallerSummandRoots
