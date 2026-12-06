import Std

namespace Beal.FreyIsogenyUnitPairs

private theorem sum_rows (a s : Int) (xs : List Int)
    (rows : ∀ x ∈ xs, a * x + s = 0) :
    a * xs.sum + (xs.length : Int) * s = 0 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have first := rows x (by simp)
    have tail := ih (fun y hy => rows y (by simp [hy]))
    simp only [List.sum_cons, List.length_cons, Int.natCast_succ, Int.mul_add,
      Int.add_mul, Int.one_mul]
    omega

/-- Every integer relation killed by all rows of a·I + J vanishes for a > 0. -/
theorem valuation_rows_independent (a : Int) (ha : 0 < a) (ns : List Int)
    (rows : ∀ n ∈ ns, a * n + ns.sum = 0) : ∀ n ∈ ns, n = 0 := by
  have total := sum_rows a ns.sum ns rows
  rw [← Int.add_mul] at total
  have positive : 0 < a + (ns.length : Int) := by omega
  have zeroSum : ns.sum = 0 := (Int.mul_eq_zero.mp total).resolve_left (by omega)
  intro n hn
  have row := rows n hn
  rw [zeroSum, Int.add_zero] at row
  exact (Int.mul_eq_zero.mp row).resolve_left (by omega)

/-- Clearing the denominator in the chord formula at a marked root. -/
theorem marked_translation (x a b c : Int) :
    (b-a)*(x-a) - (a-b)*(a-c) = (b-a)*(x-c) := by grind

/-- Strict inequality after clearing the denominators of the two norms. -/
theorem product_sum_lt (x y p : Nat) (hx : 0 < x) (hy : 0 < y) (hp : 0 < p) :
    x^(p+1) + y^(p+1) < (x+y)^(p+1) := by
  have h₁ := Nat.pow_lt_pow_left (a := x) (b := x+y) (by omega) (n := p) (by omega)
  have h₂ := Nat.pow_lt_pow_left (a := y) (b := x+y) (by omega) (n := p) (by omega)
  have h := Nat.add_lt_add (Nat.mul_lt_mul_of_pos_left h₁ hx)
    (Nat.mul_lt_mul_of_pos_left h₂ hy)
  simpa only [Nat.pow_succ, Nat.mul_add, Nat.mul_comm x, Nat.mul_comm y] using h

end Beal.FreyIsogenyUnitPairs
