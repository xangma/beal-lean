import Std

namespace Beal.IntrinsicFactorMultipliers

variable {R : Type} [Lean.Grind.CommRing R]

/-- Clear the denominators in the two signed companion-power tests on a single ratio. -/
theorem companion_tests (s b c y z l plus minus : R)
    (norm : plus * minus = -b*s) (trace : plus + minus = 2*b*y)
    (diff : plus - minus = 2*l*z) (radicand : l^2 = -b*c) :
    s * (plus + minus)^2 = -4*(b*y^2)*(plus*minus) ∧
    s * (plus - minus)^2 = 4*(c*z^2)*(plus*minus) := by
  constructor
  · rw [trace, norm]
    grind
  · rw [diff, norm]
    grind

/-- Full companion depth puts the wild local unit into 1+P^(e+1). -/
theorem wild_companion_depth (e n v : Nat) (ram : 1 ≤ e ∧ e ≤ 2)
    (power : 3 ≤ n) (depth : 2*v = e*n) : e+1 ≤ v := by
  have cases : e = 1 ∨ e = 2 := by omega
  rcases cases with h | h <;> subst e <;> omega

/-- Exact norm under the Pell multiplications used in the fixed-allocation control. -/
theorem pell_product (a b c d : R) :
    (a*c+17*b*d)^2 - 17*(a*d+b*c)^2 =
    (a^2-17*b^2)*(c^2-17*d^2) := by grind

end Beal.IntrinsicFactorMultipliers
