import Mathlib.Tactic

namespace Beal.CompanionExponent

/-- The Dickson polynomial evaluated by its recurrence. -/
def dickson (T h : ℂ) : ℕ → ℂ
  | 0 => 2
  | 1 => T
  | n + 2 => T * dickson T h (n + 1) - h * dickson T h n

theorem dickson_sum (u v : ℂ) (n : ℕ) :
    dickson (u + v) (u * v) n = u ^ n + v ^ n := by
  induction n using Nat.twoStepInduction with
  | zero => norm_num [dickson]
  | one => simp [dickson]
  | more n ih ih' =>
    rw [dickson, ih, ih']
    simp only [pow_succ]
    ring

/-- The even powers of the twist clear the nonconstant coefficients.
The odd power also gives the signed constant of the integral model. -/
theorem twist_coefficients (a x y Z : ℚ) (g : ℕ)
    (hx : x ≠ 0) (hy : y ≠ 0) (hz : Z ≠ 0)
    (he : Z = x ^ (2*g+1) + a * y ^ (2*g+1)) :
    let t := x ^ (2*g+1) / Z
    let d := -Z / (x*y) ^ g
    d ^ 2 * (t * (1-t)) = a*x*y ∧
    d ^ (2*g+1) * (t * (1-t)) ^ g * (2*t-1) =
      a ^ g * (a * y ^ (2*g+1) - x ^ (2*g+1)) := by
  dsimp only
  have h : (-Z / (x*y) ^ g) ^ 2 * (x ^ (2*g+1) / Z * (1 - x ^ (2*g+1) / Z)) =
      a*x*y := by
    rw [show 1 - x ^ (2*g+1) / Z = a * y ^ (2*g+1) / Z by field_simp; linarith]
    rw [mul_pow, show 2*g+1 = g+g+1 by omega, pow_add, pow_add, pow_add y, pow_add y]
    field_simp
  refine ⟨h, ?_⟩
  rw [pow_succ _ (2*g), pow_mul, mul_right_comm _ (-Z / (x*y) ^ g), ← mul_pow, h,
      mul_pow, mul_pow, mul_pow]
  field_simp
  linear_combination a ^ g * he

theorem critical_product (a x y : ℤ) (g : ℕ) :
    (a ^ g * (a * y ^ (2*g+1) - x ^ (2*g+1))) ^ 2 - 4 * (-a*x*y) ^ (2*g+1) =
      a ^ (2*g) * (x ^ (2*g+1) + a * y ^ (2*g+1)) ^ 2 := by
  rw [mul_pow (-a*x), mul_pow (-a), neg_pow, pow_succ (-1 : ℤ), pow_mul, neg_one_sq,
      one_pow, one_mul]
  ring

/-- The intermediate coefficients are strictly above the one Newton side. -/
theorem newton_strict {g j m : ℕ} (hj : 0 < j) (hm : 0 < m) :
    (2*j) * (g*m) < (2*g+1) * (j*m) := by
  nlinarith [Nat.mul_pos hj hm]

theorem newton_denominator {p g e m : ℕ} (hp : p.Prime) (hg : 0 < g) (hgp : g < p)
    (he : 0 < e) (hep : e < p) (hm : 0 < m) (hmp : m < p) :
    ¬ p ∣ e * (g*m) := by
  simp only [hp.dvd_mul]
  exact not_or.mpr ⟨Nat.not_dvd_of_pos_of_lt he hep, not_or.mpr
    ⟨Nat.not_dvd_of_pos_of_lt hg hgp, Nat.not_dvd_of_pos_of_lt hm hmp⟩⟩

/-- An invariant even subset of one odd orbit is empty. -/
theorem fixed_even_subset {α : Type*} [Fintype α] (odd : Odd (Fintype.card α))
    (S : Finset α) (he : Even S.card) (orbit : ∀ i ∈ S, ∀ j : α, j ∈ S) :
    S = ∅ := by
  by_contra h
  obtain ⟨i, hi⟩ := Finset.nonempty_iff_ne_empty.mpr h
  have hall : S = Finset.univ := Finset.eq_univ_of_forall (orbit i hi)
  rw [hall, Finset.card_univ] at he
  exact (Nat.not_even_iff_odd.mpr odd) he

theorem elliptic_relation (x y i j k : ℂ) :
    (j-k)*(x^2 + i*x*y + y^2) + (k-i)*(x^2 + j*x*y + y^2) +
      (i-j)*(x^2 + k*x*y + y^2) = 0 := by ring

theorem trace_gap {q t : ℝ} (hq : 1 < q) (ht : t ^ 2 ≤ 4*q) :
    t ≠ 1 + q ∧ t ≠ -(1 + q) := by
  have h : 0 < (q-1)^2 := sq_pos_of_pos (by linarith)
  constructor <;> intro e <;> rw [e] at ht <;> nlinarith

#print axioms dickson_sum
#print axioms twist_coefficients
#print axioms critical_product
#print axioms newton_strict
#print axioms newton_denominator
#print axioms fixed_even_subset
#print axioms elliptic_relation
#print axioms trace_gap

end Beal.CompanionExponent
