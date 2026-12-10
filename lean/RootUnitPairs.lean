import Std

namespace Beal.RootUnitPairs

/-- The integer vectors on a primitive rational line are the integer multiples of its generator. -/
theorem primitive_ratio_line {i j a b u v : Int}
    (bezout : u*i + v*j = 1) (proportional : a*j = b*i) :
    ∃ n : Int, a = n*i ∧ b = n*j := by
  refine ⟨u*a+v*b, ?_, ?_⟩
  · calc
      a = a*(u*i+v*j) := by rw [bezout, Int.mul_one]
      _ = u*a*i+v*(a*j) := by grind
      _ = (u*a+v*b)*i := by rw [proportional]; grind
  · calc
      b = b*(u*i+v*j) := by rw [bezout, Int.mul_one]
      _ = u*(b*i)+v*b*j := by grind
      _ = (u*a+v*b)*j := by rw [← proportional]; grind

/-- The common primes of a primitive sum and difference occur in their gcd only at depth one at 2. -/
theorem signed_gcd_dvd_two {x y : Nat} (cop : x.Coprime y) (order : y ≤ x) :
    (x+y).gcd (x-y) ∣ 2 := by
  have hp := Nat.gcd_dvd_left (x+y) (x-y)
  have hm := Nat.gcd_dvd_right (x+y) (x-y)
  have hx := Nat.dvd_add hp hm
  have hy := Nat.dvd_sub hp hm
  rw [show x+y+(x-y) = 2*x by omega] at hx
  rw [show x+y-(x-y) = 2*y by omega] at hy
  have h := Nat.dvd_gcd hx hy
  simpa [Nat.gcd_mul_left, show x.gcd y = 1 from cop] using h

/-- If both factors are whole powers of the same base, the smaller one divides two. -/
theorem common_base_difference_dvd_two {x y S h k : Nat}
    (positive : 0 < S) (cop : x.Coprime y) (order : y ≤ x) (minus : x-y = S^h) (plus : x+y = S^k) :
    x-y ∣ 2 := by
  have hd := signed_gcd_dvd_two cop order
  rcases Nat.le_total h k with hk | kh
  · have small : x-y ∣ x+y := by rw [minus, plus]; exact Nat.pow_dvd_pow S hk
    exact Nat.dvd_trans (Nat.dvd_gcd small (Nat.dvd_refl _)) hd
  · have le := Nat.pow_le_pow_right positive kh
    rw [← plus, ← minus] at le
    have eq : x+y = x-y := by omega
    rw [eq, Nat.gcd_self] at hd
    exact hd

#print axioms primitive_ratio_line
#print axioms signed_gcd_dvd_two
#print axioms common_base_difference_dvd_two

end Beal.RootUnitPairs
