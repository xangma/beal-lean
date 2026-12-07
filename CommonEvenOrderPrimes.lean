import Std

namespace Beal.CommonEvenOrderPrimes

/-- Complementary divisors of the very same term give the exact overlap. -/
theorem common_cofactor (E a b : Nat) (ha : a ∣ E) (hb : b ∣ E) :
    Nat.gcd (E / a) (E / b) = E / Nat.lcm a b := by
  have test (t : Nat) :
      t ∣ Nat.gcd (E / a) (E / b) ↔ t ∣ E / Nat.lcm a b := by
    rw [Nat.dvd_gcd_iff, Nat.dvd_div_iff_mul_dvd ha, Nat.dvd_div_iff_mul_dvd hb,
        Nat.dvd_div_iff_mul_dvd (Nat.lcm_dvd ha hb), ← Nat.lcm_dvd_iff, Nat.lcm_mul_right]
  exact Nat.dvd_antisymm ((test _).mp (Nat.dvd_refl _)) ((test _).mpr (Nat.dvd_refl _))

/-- Turn the real difference trace bound into a height estimate even on a small summand. -/
theorem height_from_difference_trace (E B k : Nat) (hB : 2 ≤ B) (hE : 2 * B^k ≤ E) :
    (E + B^(k+1))^k < E^(k+1) := by
  have hp : 0 < B^k := Nat.pow_pos (by omega)
  have h1 := Nat.mul_le_mul_right E hB
  have h2 := Nat.mul_le_mul_right B hE
  rw [Nat.mul_assoc, ← Nat.pow_succ, Nat.mul_comm E B] at h2
  change 2 * B^(k+1) ≤ B * E at h2
  have hsum : E + B^(k+1) ≤ B * E := by omega
  calc
    (E + B^(k+1))^k ≤ (B * E)^k := Nat.pow_le_pow_left hsum k
    _ = B^k * E^k := Nat.mul_pow B E k
    _ < E * E^k := Nat.mul_lt_mul_of_pos_right (by omega) (Nat.pow_pos (by omega))
    _ = E^(k+1) := by rw [Nat.pow_succ, Nat.mul_comm]

/-- After clearing denominators the worst mixed-placement exponent is at least 1/10. -/
theorem mixed_mass_margin (p q : Int) (hp : 5 ≤ p) (hq : 5 ≤ q) :
    20*q*(p-1) + 20*p^2 ≤ 9*p*q*(p-1) := by
  have ha : 0 ≤ (p-5)*(25*p-20) := Int.mul_nonneg (by omega) (by omega)
  have hb : 0 ≤ (q-5)*(p-1)*(9*p-20) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  have hid : 9*p*q*(p-1) - (20*q*(p-1)+20*p^2) =
      (p-5)*(25*p-20) + (q-5)*(p-1)*(9*p-20) := by grind
  omega

/-- At a divisor of the even coordinate the conic makes minus the product a square. -/
theorem sign_product {R : Type} [Lean.Grind.CommRing R] (a b c x y z : R)
    (eqn : a*x^2 + b*y^2 + c*z^2 = 0) :
    -(a*b)*x^2 = (b*y)^2 + b*c*z^2 := by grind

#print axioms common_cofactor
#print axioms height_from_difference_trace
#print axioms mixed_mass_margin
#print axioms sign_product

end Beal.CommonEvenOrderPrimes
