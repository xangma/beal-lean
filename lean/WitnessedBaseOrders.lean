import Std

namespace Beal.WitnessedBaseOrders

/-- Apply to the orders before and after taking the k-th power in a finite group. -/
theorem order_divisor_iff {p k before after : Nat} (hk : p.Coprime k)
    (h₁ : after ∣ before) (h₂ : before ∣ k * after) :
    p ∣ after ↔ p ∣ before :=
  ⟨fun h => Nat.dvd_trans h h₁,
   fun h => hk.dvd_of_dvd_mul_left (Nat.dvd_trans h h₂)⟩

/-- The homogeneous cofactor, also for negative coordinates. -/
def cofactor (u v : Int) : Nat → Int
  | 0 => 0
  | n + 1 => u ^ n + v * cofactor u v n

theorem cofactor_identity (u v : Int) (n : Nat) :
    (u-v) * cofactor u v n = u^n-v^n := by
  induction n with
  | zero => simp [cofactor]
  | succ n ih =>
    simp only [cofactor, Int.pow_succ]
    calc
      _ = (u-v)*u^n + v*((u-v)*cofactor u v n) := by grind
      _ = _ := by rw [ih]; grind

/-- In particular this congruence holds modulo p² whenever p² divides v. -/
theorem cofactor_residue (u v : Int) (n : Nat) :
    v ∣ cofactor u v (n+1) - u^n := by
  exact ⟨cofactor u v n, by simp only [cofactor]; omega⟩

end Beal.WitnessedBaseOrders
