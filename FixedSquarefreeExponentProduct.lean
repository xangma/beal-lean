import Std

namespace Beal.FixedSquarefreeExponentProduct

/-- The moving prime changes neither prescribed unit digit. -/
theorem unit_fourth_mod_ten (q : Nat) (h2 : q % 2 ≠ 0) (h5 : q % 5 ≠ 0) :
    q^4 % 10 = 1 := by
  have cases : q % 10 = 1 ∨ q % 10 = 3 ∨ q % 10 = 7 ∨ q % 10 = 9 := by omega
  rw [Nat.pow_mod]
  rcases cases with h | h | h | h <;> simp [h]

/-- Raising a principal 5-adic unit to its fifth power adds exactly one depth. -/
theorem fifth_power_lift (t : Nat) :
    ∃ c : Nat, (1+5*t)^5 = 1+25*t*(1+5*c) := by
  exact ⟨2*t+10*t^2+25*t^3+25*t^4, by grind⟩

/-- A positive small defect divisible by the fixed part must miss the other full factor. -/
theorem missing_prime_power {d q defect : Nat} (coprime : d.Coprime q)
    (fixed : d ∣ defect) (pos : 0 < defect) (small : defect < d*q) : ¬q ∣ defect := by
  intro h
  exact (Nat.not_le_of_lt small) (Nat.le_of_dvd pos (coprime.mul_dvd_of_dvd_of_dvd fixed h))

end Beal.FixedSquarefreeExponentProduct
