import Mathlib.Tactic

namespace Beal.QuarticInertia

/-- Common multiplier k and separate fourth-power redistributions.
Here t is a chosen square root of the original radicand. -/
theorem rescale {F : Type*} [Field F] (a b x y t ε k m n : F)
    (hm : m ≠ 0) (hn : n ≠ 0) (ht : t^2 = -ε*a*b) :
    let a' := k*a/m^4
    let b' := k*b/n^4
    let t' := k*t/(m^2*n^2)
    let c := k/m^3
    t'^2 = -ε*a'*b' ∧
    a'*(m*x) = c*(a*x) ∧
    a'*(n*y)^2*t' = c^2 * (a*y^2*t) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩ <;> field_simp
  rw [ht]
  ring

/-- X = π^6 x, Y = π^9 y scales the two coefficients by π^6, π^12. -/
theorem scale_good_model {R : Type*} [CommRing R] (π a b x y : R) :
    (π^9*y)^2 - ((π^6*x)^3 + (π^6*a)*(π^6*x)^2 + (π^12*b)*(π^6*x)) =
    π^18 * (y^2 - (x^3+a*x^2+b*x)) := by ring

/-- Reduced tame action on the good model. -/
theorem tame_action {F : Type*} [Field F] (i b x y : F)
    (hi : i^2 = -1) (hp : y^2 = x^3 + b*x) :
    (i*y)^2 = (-x)^3 + b*(-x) ∧ i*(i*y) = -y := by
  rw [mul_pow, hi, hp, ← mul_assoc i i, ← pow_two, hi]
  constructor <;> ring

/-- A determinant-one operator squaring to -I cannot be scalar in odd
characteristic. Statements about the reduction and Weil pairing are written. -/
theorem nonscalar {F : Type*} [Field F] [NeZero (2 : F)] (t : F)
    (hdet : t*t = 1) (hsq : t^2 = -1) : False := by
  rw [pow_two, hdet] at hsq
  exact two_ne_zero (α := F) (by linear_combination hsq)

/-- Odd companion labels preserve depth 2 mod 4 in both directions. -/
theorem odd_label (k n : ℕ) : (2*k+1)*n % 4 = 2 ↔ n % 4 = 2 := by
  rw [Nat.mul_mod, Nat.add_mod, Nat.mul_mod 2 k 4]
  have hk := Nat.mod_lt k (by decide : 0 < 4)
  have hn := Nat.mod_lt n (by decide : 0 < 4)
  interval_cases k % 4 <;> interval_cases n % 4 <;> decide

#print axioms rescale
#print axioms scale_good_model
#print axioms tame_action
#print axioms nonscalar
#print axioms odd_label

end Beal.QuarticInertia
