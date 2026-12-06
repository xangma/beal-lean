import Std

namespace Beal.OddCompanionWitness

/-- Failure at an odd multiplicity makes each distinct nondividing label equal to
    the prime under test. Two such labels therefore force a witness. -/
theorem two_labels {p q l m : Nat} (hpq : p ≠ q) (hp : ¬ p ∣ m) (hq : ¬ q ∣ m)
    (fp : l ≠ p → p ∣ m) (fq : l ≠ q → q ∣ m) : False := by
  by_cases hl : l = p
  · exact hq (fq (hl ▸ hpq))
  · exact hp (fp hl)

/-- At a positive valuation on an e-th power, a further divisor not dividing e
    raises the valuation to at least twice e. -/
theorem double_depth {e m p : Nat} (hm : 0 < m) (he : e ∣ m) (hp : p ∣ m)
    (hne : ¬ p ∣ e) : 2 * e ≤ m := by
  obtain ⟨k, rfl⟩ := he
  have hk : 2 ≤ k := by
    by_cases hzero : k = 0
    · simp [hzero] at hm
    by_cases hone : k = 1
    · simp [hone] at hp
      exact False.elim (hne hp)
    omega
  simpa [Nat.mul_comm] using Nat.mul_le_mul_left e hk

/-- The canonical separation of a prime's depth from the square and p-th-power
    factors in a cube base, at primes outside 6p. -/
theorem local_cube_base {p h : Nat} :
    (¬ 2 ∣ h → p ∣ h) ↔ (∃ a b : Nat, h = 2*a+p*b ∧ (a = 0 ∨ b = 0)) := by
  constructor
  · intro hyp
    by_cases even : 2 ∣ h
    · obtain ⟨a, ha⟩ := even
      exact ⟨a, 0, by simpa using ha, Or.inr rfl⟩
    · obtain ⟨b, hb⟩ := hyp even
      exact ⟨0, b, by simpa using hb, Or.inl rfl⟩
  · rintro ⟨a, b, hab, ha | hb⟩ odd
    · exact ⟨b, by simpa [ha] using hab⟩
    · exact False.elim (odd ⟨a, by simpa [hb] using hab⟩)

set_option exponentiation.threshold 5000 in
/-- The five clearings of C < (2^80)^g in the radical comparison. -/
theorem height_floor_margins :
    6^770 < 2^(80*51) ∧ 210^175 < 2^(80*17) ∧ 210^105 < 2^(80*13) ∧
    210^70 < 2^(80*11) ∧ 66^66 < 2^(80*5) := by decide

/-- Saving at a prime with positive depth h in the p-th-power factor of a cube base. -/
theorem power_factor_saving {p h : Nat} (hp : 2 ≤ p) (hh : 1 ≤ h) :
    2 + (p-2)*h ≤ p*h := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hp
  simp [Nat.add_mul]
  omega

#print axioms two_labels
#print axioms double_depth
#print axioms local_cube_base
#print axioms height_floor_margins
#print axioms power_factor_saving

end Beal.OddCompanionWitness
