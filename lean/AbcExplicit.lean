import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Tactic.Positivity

namespace Beal.AbcExplicit
set_option maxRecDepth 4096

/-- Local definitions matching project 11. We take the external result as an argument. -/
def radical (m : ℕ) := ∏ p ∈ m.primeFactors, p

def tower : ℕ → ℕ → ℕ
  | 0, x => x
  | h + 1, x => 2 ^ tower h x

def rationalABC : Prop := ∀ n : ℕ, ∀ a b c : ℕ,
    0 < a → 0 < b → a.Coprime b → a + b = c →
    (c : ℝ) ≤ (tower 3 (12*n+90) : ℕ) * (radical (a*b*c) : ℝ) ^ (1 + 1 / ((n : ℝ)+1))

theorem eliminate {H R K : ℝ} (hh : 0 < H) (hr : 0 ≤ R)
    (h : H ≤ K * R ^ (1 + 1 / ((2 : ℝ)+1))) (g : R^105 < H^71) :
    H^31 < K^315 := by
  have hk : 0 < K := pos_of_mul_pos_left (hh.trans_le h) (by positivity)
  have hp := pow_le_pow_left₀ hh.le h 315
  rw [mul_pow, ← Real.rpow_mul_natCast hr,
    show (1 + 1 / ((2 : ℝ)+1)) * (315 : ℕ) = (420 : ℕ) by norm_num,
    Real.rpow_natCast] at hp
  have hg := pow_lt_pow_left₀ g (pow_nonneg hr 105) (show 4 ≠ (0 : ℕ) by decide)
  rw [← pow_mul, ← pow_mul] at hg
  apply lt_of_mul_lt_mul_right _ (pow_nonneg hh.le 284)
  rw [← pow_add]
  exact hp.trans_lt (mul_lt_mul_of_pos_left hg (pow_pos hk 315))

theorem cutoff (abc : rationalABC) {X Y H : ℕ} (hx : 0 < X) (hy : 0 < Y)
    (cop : X.Coprime Y) (eq : X + Y = H) (gap : radical (X*Y*H)^105 < H^71) :
    H^31 < (tower 3 114)^315 := by
  have h := abc 2 X Y H hx hy cop eq
  rw [show 12 * 2 + 90 = (114 : ℕ) by decide, Nat.cast_ofNat] at h
  have g : (radical (X*Y*H) : ℝ)^105 < (H : ℝ)^71 := by
    rw [← Nat.cast_pow, ← Nat.cast_pow, Nat.cast_lt]
    exact gap
  have hh : 0 < H := eq ▸ Nat.add_pos_left hx Y
  have res := eliminate (Nat.cast_pos.mpr hh) (Nat.cast_nonneg _) h g
  rw [← Nat.cast_pow, ← Nat.cast_pow, Nat.cast_lt] at res
  exact res

#print axioms cutoff
end Beal.AbcExplicit
