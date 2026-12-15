module
public import Mathlib.Tactic
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! The algebra and numerical implications of the two effective Mordell applications. -/
public section
namespace Beal.MordellUnits

section
variable {F : Type*} [Field F]

theorem cubic {u : F} (hu : u ≠ 0) (h1 : u ≠ 1) :
    u*(u-1)*(u*(u-1))⁻¹ - 1 = 0 := by
  rw [mul_inv_cancel₀ (mul_ne_zero hu (sub_ne_zero.mpr h1)), sub_self]

theorem differences {x y : F} (hx : x ≠ 1) :
    1 - (y-1)/(x-1) = (x-y)/(x-1) := by field_simp; ring

theorem transform {x z : F} (h : 1-z*x ≠ 0) (hz : 1-z^2 ≠ 0) :
    let u := (x-z)/(1-z*x)
    1-u = (1+z)*(1-x)/(1-z*x) ∧ x = (u+z)/(1+z*u) := by
  dsimp
  have he : 1+z*((x-z)/(1-z*x)) ≠ 0 := by
    rw [show 1+z*((x-z)/(1-z*x)) = (1-z^2)/(1-z*x) by field_simp; ring]
    exact div_ne_zero hz h
  constructor
  · simp only [div_eq_mul_inv]
    linear_combination -(mul_inv_cancel₀ h)
  · rw [eq_div_iff he]
    simp only [div_eq_mul_inv]
    linear_combination -(x-z)*(mul_inv_cancel₀ h)

theorem recover {w z : F} (hw : w ≠ 1) (hz : z ≠ 1) :
    let a := (w-z)/(w-1)
    w = (a-z)/(a-1) := by
  dsimp
  have he : (w-z)/(w-1)-1 ≠ 0 := by
    rw [show (w-z)/(w-1)-1 = (1-z)/(w-1) by field_simp; ring]
    exact div_ne_zero (sub_ne_zero.mpr (Ne.symm hz)) (sub_ne_zero.mpr hw)
  rw [eq_div_iff he]; field_simp; ring

theorem sextic {w s W : F} (hs : s^2 = -W) :
    (1+s*w)^7 + (1-s*w)^7 = 2*(1-21*W*w^2+35*W^2*w^4-7*W^3*w^6) := by
  rw [show W = -(s^2) by rw [hs, neg_neg]]
  ring

theorem seventh {b c t v a w s : F} (ht : t ≠ 0) (ha : a^2=2*t)
    (ha0 : a ≠ 0) (h : b^7+c^7 = 2*v^2)
    (hb : t*(1+s*w)=2*b) (hc : t*(1-s*w)=2*c) :
    (1+s*w)^7 + (1-s*w)^7 = 2*(16*v/(a*t^3))^2 := by
  apply mul_left_cancel₀ (pow_ne_zero 7 ht)
  rw [mul_add, ← mul_pow, ← mul_pow, hb, hc, mul_pow, mul_pow, ← mul_add, h]
  have h2 : (2:F) ≠ 0 := by
    intro he
    rw [he, zero_mul] at ha
    exact pow_ne_zero 2 ha0 ha
  rw [div_pow, mul_pow a, ha]
  field_simp
  ring
end

open Real
set_option exponentiation.threshold 512

/-- Compress the field and support terms after applying the genus zero bound. -/
theorem compression {h G : ℝ} (hh : 0 ≤ h) (hg : 2 ≤ G)
    (hb : h ≤ 3^(2^420 : ℕ) * (2 * (4*G)^(2^55 : ℕ))) :
    log (1+h) ≤ 2^422 + 2^57 * G := by
  have hx : (1:ℝ) ≤ 3^(2^420 : ℕ) := one_le_pow₀ (by norm_num)
  have hy : 1 ≤ (4*G)^(2^55 : ℕ) := one_le_pow₀ (by linarith)
  have hp : 0 < 4*G := by linarith
  have h' : 1+h ≤ 4 * 3^(2^420 : ℕ) * (4*G)^(2^55 : ℕ) := by
    generalize (3:ℝ)^(2^420 : ℕ) = u at *
    generalize (4*G)^(2^55 : ℕ) = v at *
    nlinarith
  refine (log_le_log (by linarith : 0 < 1+h) h').trans ?_
  rw [log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
      log_pow, log_pow]
  push_cast
  linarith only [log_le_sub_one_of_pos hp, log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 4),
    log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 3)]

theorem primeBound {L G k d ρ P : ℝ}
    (hd : 1/2 ≤ d) (hk : 3 ≤ k) (hp : 0 < ρ) (hs : ρ*k ≤ 4)
    (hdp : d ≤ 2*P) (hg : G ≤ 1361*(k^2*d))
    (hb : L ≤ 2^423 + 2^58 * G) : ρ^2 * L ≤ 2^429 * P := by
  have h : 1 ≤ k^2*d := by
    have h₁ : (9:ℝ) ≤ k^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_right h₁ (show 0 ≤ d by linarith)]
  have hL : L ≤ 2^424 * (k^2*d) := by linarith
  have hs' : (ρ*k)^2 ≤ 16 := by nlinarith [show 0 < ρ*k by positivity]
  linarith [mul_le_mul_of_nonneg_left hL (sq_nonneg ρ),
    mul_le_mul_of_nonneg_right hs' (show 0 ≤ d by linarith)]

theorem linearCost {L G k b ρ P z : ℝ}
    (hp : 0 < ρ) (hz : 0 ≤ z) (hk : 0 ≤ k) (hs : ρ*k ≤ 4) (hb : 0 ≤ b) (hd : b ≤ 2*P+z)
    (hg : G ≤ 301*k*b) (hl : L ≤ 2^423 + 2^58 * G) :
    ρ*(L-2^423) ≤ 2^70*(P+z) := by
  have h₁ : L-2^423 ≤ 2^67*k*b := by linarith [mul_nonneg hk hb]
  linarith [mul_le_mul_of_nonneg_left h₁ hp.le, mul_le_mul_of_nonneg_right hs hb]

#print axioms linearCost
#print axioms seventh
#print axioms compression
#print axioms primeBound
end Beal.MordellUnits
