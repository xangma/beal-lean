module
public import AbcVanishing

/-! Arithmetic of ordinary test ideals, independent of the Witt transfer. -/
public section
namespace Beal.OrdinaryTest

def rounds (g d : ℕ) := (g+d-1)/d

theorem rounds_spec {g d : ℕ} (hd : 0 < d) : g ≤ d * rounds g d := by
  have h := Nat.mod_add_div (g+d-1) d
  have h' := Nat.mod_lt (g+d-1) hd
  unfold rounds
  omega

/-- If b factors of U survive reduction and c packets of d have been
replaced by the corresponding linear form, the weight is at least this much. -/
theorem packet {w : ℝ} {b c g d : ℕ} (hw : 0 ≤ w) (hw' : w ≤ 1)
    (hd : 0 < d) (h : g ≤ b+d*c) :
    w * (rounds g d : ℝ) ≤ b + w*c := by
  have hb : b ≤ b*d := Nat.le_mul_of_pos_right b hd
  have hi : rounds g d < b+c+1 := by
    unfold rounds
    rw [Nat.div_lt_iff_lt_mul hd, Nat.add_mul, Nat.add_mul, Nat.mul_comm c d]
    omega
  have h' : (rounds g d : ℝ) ≤ (b:ℝ)+c := by
    exact_mod_cast (show rounds g d ≤ b+c by omega)
  nlinarith [mul_le_mul_of_nonneg_left h' hw, mul_le_mul_of_nonneg_right hw' (Nat.cast_nonneg b)]

/-- Explicit witness for the minimum, using a product of powers of the linear forms. -/
theorem witness {R : Type} [CommRing R] {L W U : R} {g d : ℕ}
    (hd : 0 < d) (h : L = W*U^d) : U^g ∣ L^(rounds g d) := by
  rw [h,mul_pow,← pow_mul]
  exact dvd_mul_of_dvd_right (pow_dvd_pow U (rounds_spec hd)) _

/-- One summand's contribution to the stage-zero test with L=W U^d.
Here a,b denote log W and log U, both divided by log H. -/
theorem contribution {a b d g : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hg : (d-1)*10000000000-4*513^2*d ≤ g) :
    10000000000*((a+d*b)-(a+b))-4*513^2*(a+d*b) ≤ g*b := by
  linarith [mul_le_mul_of_nonneg_right hg hb]

/-- The only possible price discrepancy is in the third linear form.
This is the gap in log-height units. -/
theorem discrepancy {g b d w v : ℝ} (hd : 0 < d) (hg : 0 ≤ g)
    (hw : 0 ≤ w) (hb : d*b ≤ w+v) (p : ℝ) (hp : g ≤ d*p) :
    g*b ≤ w*p+(g/d)*v := by
  field_simp
  linarith [mul_le_mul_of_nonneg_left hb hg, mul_le_mul_of_nonneg_left hp hw]

theorem impossibleZero {x y cost : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hy : y ≤ 1) (hc : cost ≤ 71/105) :
    (max x (1/10000)+y)*10000000000+3220000000 + 10000000000/1000 <
      (x+y+1-cost)*10000000000-4*513^2*(x+y+1) := by
  rcases le_total x (1/10000) with h|h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

theorem impossibleOne {y κ : ℝ} (hy : 999/1000 ≤ y) (hk : 0 ≤ κ) :
    2*(2*κ+1) < 2*y*(3*κ+2) := by nlinarith

/-- Reyssat's example meets the cost hypothesis even though 2 is not a power. -/
theorem reyssat : (2:ℕ) + 109*3^10 = 23^5 ∧ Nat.Coprime 2 (109*3^10) ∧
    (2*109*3*23:ℕ)^105 < (23^5)^71 := by decide +kernel

#print axioms reyssat
#print axioms packet
#print axioms witness
#print axioms impossibleZero
end Beal.OrdinaryTest
