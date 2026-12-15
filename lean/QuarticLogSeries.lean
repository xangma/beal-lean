module
public import Mathlib.Analysis.Normed.Group.Ultra
public import Mathlib.Analysis.Normed.Field.Basic
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.NumberTheory.Padics.PadicNumbers
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Analysis.SpecificLimits.Normed

/-! Integration, convergence, divided differences and formal logarithm norms
for the local arguments in QuarticRankThree.md and QuarticSeptic.md. -/
public section
namespace Beal.QuarticLogSeries
open IsUltrametricDist

/-- In degree n+3 the denominator of an integrated series costs at most
n/4 powers of p, for p ≥ 7. -/
theorem denominator {p : ℕ} (hp : 7 ≤ p) (n : ℕ) :
    4 * multiplicity p (n+3) ≤ n := by
  have aux (k : ℕ) : 4 * (k+1)+3 ≤ p^(k+1) := by
    induction k with
    | zero => simpa using hp
    | succ k ih =>
      rw [pow_succ]
      nlinarith
  have h := Nat.le_of_dvd (by omega : 0 < n+3) (pow_multiplicity_dvd p (n+3))
  cases he : multiplicity p (n+3) with
  | zero => simp
  | succ k =>
    rw [he] at h
    exact Nat.le_of_add_le_add_right ((aux k).trans h)

variable {K : Type*} [NormedField K]

/-- Use ρ² = ‖s‖ and s² = -p. The hypothesis on d is the bound on the
coefficient of h^(n+2) of the derivative, before integration. -/
theorem integrated {p : ℕ} (hp : 7 ≤ p) {ρ : ℝ} (hr : 0 < ρ) (hl : ρ < 1)
    (hn : ∀ n : ℕ, ‖((n+3 : ℕ) : K)‖ = ρ^(4*multiplicity p (n+3)))
    {d : ℕ → K} (hd : ∀ n, ‖d n‖ ≤ ρ^(2*(n+2))) (n : ℕ) :
    ‖d n / ((n+3 : ℕ) : K)‖ ≤ ρ^(n+4) := by
  rw [norm_div, hn, div_le_iff₀ (pow_pos hr _), ← pow_add]
  exact (hd n).trans (pow_le_pow_of_le_one hr.le hl.le (by have := denominator hp n; omega))

theorem monomial [IsUltrametricDist K] {x y : K} (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (n : ℕ) :
    ‖x^n-y^n‖ ≤ ‖x-y‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show x^(n+1)-y^(n+1) = x*(x^n-y^n)+y^n*(x-y) by ring]
    apply (norm_add_le_max _ _).trans
    rw [norm_mul,norm_mul,norm_pow]
    exact max_le ((mul_le_of_le_one_left (norm_nonneg _) hx).trans ih)
      (mul_le_of_le_one_left (norm_nonneg _) (pow_le_one₀ (norm_nonneg _) hy))

variable [CompleteSpace K] {ρ : ℝ} {a : ℕ → K} {x y : K}

noncomputable def tail (a : ℕ → K) (x : K) : K := ∑' n, a n * x^(n+3)

theorem converges (hr : 0 ≤ ρ) (hl : ρ < 1)
    (ha : ∀ n, ‖a n‖ ≤ ρ^(n+4)) (hx : ‖x‖ ≤ 1) :
    HasSum (fun n => a n * x^(n+3)) (tail a x) := by
  apply Summable.hasSum
  refine Summable.of_norm_bounded (summable_geometric_of_lt_one hr hl) fun n => ?_
  rw [norm_mul,norm_pow]
  exact (mul_le_of_le_one_right (norm_nonneg _) (pow_le_one₀ (norm_nonneg _) hx)).trans
    ((ha n).trans (pow_le_pow_of_le_one hr hl.le (by omega)))

variable [IsUltrametricDist K]

/-- Precision of the quadratic approximation also holds after dividing
the difference by x-y, uniformly over the closed unit disk. -/
theorem difference (hr : 0 ≤ ρ) (hl : ρ < 1) (ha : ∀ n, ‖a n‖ ≤ ρ^(n+4))
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    ‖tail a x - tail a y‖ ≤ ρ^4 * ‖x-y‖ := by
  rw [← ((converges hr hl ha hx).sub (converges hr hl ha hy)).tsum_eq]
  apply norm_tsum_le_of_forall_le
  intro n
  rw [← mul_sub, norm_mul]
  exact mul_le_mul ((ha n).trans (pow_le_pow_of_le_one hr hl.le (by omega)))
    (monomial hx hy _) (norm_nonneg _) (pow_nonneg hr _)

theorem unique (hr : 0 ≤ ρ) (hl : ρ < 1) (ha : ∀ n, ‖a n‖ ≤ ρ^(n+4))
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) {b c : K} (hu : ‖b+c*(x+y)‖ = 1)
    (he : b*x+c*x^2+tail a x = b*y+c*y^2+tail a y) : x = y := by
  have h : tail a x - tail a y = (b+c*(x+y))*(y-x) := by
    linear_combination he
  have hle := difference hr hl ha hx hy
  rw [h,norm_mul,hu,one_mul,norm_sub_rev y] at hle
  by_contra hne
  exact (mul_lt_of_lt_one_left (norm_pos_iff.mpr (sub_ne_zero.mpr hne))
    (pow_lt_one₀ hr hl (by decide : (4 : ℕ) ≠ 0))).not_ge hle

/-- Specialise the integration estimate to the base field with the
standard p-adic norm. -/
theorem padic_integrated {p : ℕ} [Fact p.Prime] (hp : 7 ≤ p)
    (hr : 0 < ρ) (hl : ρ < 1) (hρ : ρ^4 = (p : ℝ)⁻¹)
    {d : ℕ → ℚ_[p]} (hd : ∀ n, ‖d n‖ ≤ ρ^(2*(n+2))) (n : ℕ) :
    ‖d n / ((n+3 : ℕ) : ℚ_[p])‖ ≤ ρ^(n+4) := by
  refine integrated hp hr hl ?_ hd n
  intro i
  have h : ((i+3 : ℕ) : ℚ_[p]) ≠ 0 := by exact_mod_cast (by omega : i+3 ≠ 0)
  rw [Padic.norm_eq_zpow_neg_valuation h, Padic.valuation_natCast,
    zpow_neg, zpow_natCast, pow_mul, hρ, inv_pow]

/-- In a single residue class the linear term controls the divided difference. -/
theorem simple (hr : 0 ≤ ρ) (hl : ρ < 1) (ha : ∀ n, ‖a n‖ ≤ ρ^(n+4))
    (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (hxy : ‖x-y‖ < 1)
    {b c : K} (hc : ‖c‖ ≤ 1) (hu : ‖b+2*c*y‖ = 1)
    (he : b*x+c*x^2+tail a x = b*y+c*y^2+tail a y) : x = y := by
  apply unique hr hl ha hx hy _ he
  have h : ‖c*(x-y)‖ < 1 := by
    rw [norm_mul]
    exact (mul_le_of_le_one_left (norm_nonneg _) hc).trans_lt hxy
  have hne : ‖b+2*c*y‖ ≠ ‖c*(x-y)‖ := by rw [hu]; exact h.ne'
  rw [show b+c*(x+y) = b+2*c*y+c*(x-y) by ring,
    norm_add_eq_max_of_norm_ne_norm hne,hu,max_eq_left h.le]

/-- The logarithm of an odd formal group with integral invariant
differential has the same norm as t throughout the open disk for e ≤ 2.
Here the invariant differential (without dt) has the form 1 + ∑ a n * t^(n+2). -/
theorem formal_log_norm {p : ℕ} (hp : 7 ≤ p) (hr : 0 < ρ) (hl : ρ < 1)
    (hn : ∀ n : ℕ, ‖((n+3 : ℕ) : K)‖ = ρ^(4*multiplicity p (n+3)))
    (ha : ∀ n, ‖a n‖ ≤ 1) {t : K} (ht : ‖t‖ ≤ ρ^2) :
    let f := fun n : ℕ => a n * t^(n+3) / ((n+3 : ℕ) : K)
    Summable f ∧ ‖t + ∑' n, f n‖ = ‖t‖ := by
  intro f
  have hd (n : ℕ) : ‖a n * t^(n+2)‖ ≤ ρ^(2*(n+2)) := by
    rw [norm_mul,norm_pow,pow_mul]
    exact (mul_le_of_le_one_left (pow_nonneg (norm_nonneg _) _) (ha n)).trans
      (pow_le_pow_left₀ (norm_nonneg _) ht _)
  let g := fun n : ℕ => a n * t^(n+2) / ((n+3 : ℕ) : K)
  have hb : ∀ n, ‖g n‖ ≤ ρ^(n+4) := integrated hp hr hl hn hd
  have hs : Summable g := by
    apply Summable.of_norm_bounded (summable_geometric_of_lt_one hr.le hl)
    exact fun n => (hb n).trans (pow_le_pow_of_le_one hr.le hl.le (by omega))
  have hsmall : ‖∑' n, g n‖ < 1 := by
    apply lt_of_le_of_lt _ (pow_lt_one₀ hr.le hl (by decide : (4 : ℕ) ≠ 0))
    exact norm_tsum_le_of_forall_le fun n =>
      (hb n).trans (pow_le_pow_of_le_one hr.le hl.le (by omega))
  have hfg : f = fun n => t * g n := by
    funext n
    dsimp [f,g]
    rw [show n+3 = n+2+1 by omega, pow_succ]
    ring
  rw [hfg]
  refine ⟨hs.mul_left t, ?_⟩
  rw [tsum_mul_left, ← mul_one_add, norm_mul,
    norm_add_eq_max_of_norm_ne_norm (by rw [norm_one]; exact hsmall.ne'),
    norm_one, max_eq_left hsmall.le, mul_one]

#print axioms padic_integrated
#print axioms difference
#print axioms simple
#print axioms formal_log_norm
end Beal.QuarticLogSeries
