import Mathlib.Tactic

namespace Beal.OddSquareWitnesses

/-- Euler's congruence on every unit residue modulo 25. -/
theorem unit_twentieth : ∀ x : ZMod 25, x.val % 5 ≠ 0 → x ^ 20 = 1 := by
  decide

/-- A power of three that carries one unit fifth power to another modulo 25
has exponent divisible by five. The units can represent signed integers. -/
theorem fifth_power_coefficient {k : ℕ} {u v : ZMod 25}
    (hu : u.val % 5 ≠ 0) (hv : v.val % 5 ≠ 0)
    (h : 3 ^ k * u ^ 5 = v ^ 5) : 5 ∣ k := by
  have h4 := congrArg (fun x : ZMod 25 => x ^ 4) h
  change (3 ^ k * u ^ 5) ^ 4 = (v ^ 5) ^ 4 at h4
  rw [mul_pow, ← pow_mul u, ← pow_mul v, unit_twentieth u hu,
    unit_twentieth v hv, mul_one, ← pow_mul, Nat.mul_comm k 4, pow_mul,
    show (3 : ZMod 25) ^ 4 = 6 by decide] at h4
  have period : (6 : ZMod 25) ^ (k % 5) = 1 := by
    calc
      (6 : ZMod 25) ^ (k % 5) = 6 ^ (k % 5 + 5 * (k / 5)) := by
        rw [pow_add, pow_mul, show (6 : ZMod 25) ^ 5 = 1 by decide, one_pow, mul_one]
      _ = 1 := by rwa [Nat.mod_add_div]
  have residues : ∀ i : Fin 5, (6 : ZMod 25) ^ i.val = 1 → i.val = 0 := by decide
  exact Nat.dvd_of_mod_eq_zero (residues ⟨k % 5, Nat.mod_lt _ (by decide)⟩ period)

#print axioms unit_twentieth
#print axioms fifth_power_coefficient

end Beal.OddSquareWitnesses
