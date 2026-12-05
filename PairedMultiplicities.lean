import Std

namespace Beal.PairedMultiplicities

/-- In the reversed depth-five ordering, an odd square plus an odd fourth
power would vanish modulo eight. -/
theorem depth_five_order : ∀ x u : Fin 8, x.val % 2 = 1 → u.val % 2 = 1 →
    (x.val ^ 2 + u.val ^ 4) % 8 ≠ 0 := by decide

/-- After the second coprime factorization, the sum of the halves is not a square. -/
theorem depth_five_halves : ∀ u v w : Fin 16,
    v.val % 2 = 1 → w.val % 2 = 1 →
    u.val ^ 2 % 16 ≠ (v.val ^ 4 + 2 * w.val ^ 4) % 16 := by decide

/-- If an odd term contains three and the even square class is two,
three cannot divide the smaller odd root. -/
theorem triadic_owner : ∀ b c : Fin 3, b.val % 3 ≠ 0 →
    c.val ^ 2 % 3 ≠ (2 * b.val ^ 2) % 3 := by decide

private theorem period_twenty (a n : Nat) (h : a ^ 20 % 25 = 1) :
    a ^ (20 * n + 1) % 25 = a % 25 := by
  rw [Nat.pow_add, Nat.pow_mul, Nat.pow_one, Nat.mul_mod, Nat.pow_mod, h]
  simp

/-- At every pair of exponents one modulo twenty the control's sum has
5-adic valuation one. No factorization or extrapolation of a sample is used. -/
theorem control_mod_twenty_five (i j : Nat) :
    (14 ^ (20 * i + 1) + 51 ^ (20 * j + 1)) % 25 = 15 := by
  rw [Nat.add_mod, period_twenty 14 i (by decide), period_twenty 51 j (by decide)]

#print axioms depth_five_order
#print axioms depth_five_halves
#print axioms triadic_owner
#print axioms control_mod_twenty_five

end Beal.PairedMultiplicities
