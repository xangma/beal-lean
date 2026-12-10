import Std

namespace Beal.OnePrimeOnASummand

variable {R : Type} [Lean.Grind.CommRing R]

/-- The auxiliary quadratic value on the same primitive norm generator. -/
theorem corrected_quadratic (F G J f g c k b : R) (s : Nat)
    (norm : F*f^2 + G*g^2 = J*c^2) (power : k*(G*g^2) = b^s) :
    k*(J*c^2 - F*f^2) = b^s := by grind

/-- The three distinct linear factors used in the bounded-index unit equation. -/
theorem three_root_relation (f g a b c : R) :
    (b-c)*(f-a*g) + (c-a)*(f-b*g) = (b-a)*(f-c*g) := by grind

/-- The corrected valuation cannot also be the valuation of an uncorrected power. -/
theorem correction_survives {s a : Nat} (hs : 3 ≤ s) (h : s ∣ a+2) :
    ¬ s ∣ a := by
  intro ha
  have h₂ : s ∣ 2 := by simpa using Nat.dvd_sub h ha
  have := Nat.le_of_dvd (by decide : 0 < 2) h₂
  omega

/-- Both signs persist to an odd multiple of the residue order index. -/
theorem odd_multiple_preserves_sign (t : R) (m k : Nat) (h : (t^m)^2 = 1) :
    t^(m*(2*k+1)) = t^m := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show m*(2*(k+1)+1) = m*(2*k+1)+(m+m) by grind,
      Lean.Grind.Semiring.pow_add t (m*(2*k+1)) (m+m), ih,
      Lean.Grind.Semiring.pow_add t m m]
    grind

#print axioms corrected_quadratic
#print axioms three_root_relation
#print axioms correction_survives
#print axioms odd_multiple_preserves_sign

end Beal.OnePrimeOnASummand
