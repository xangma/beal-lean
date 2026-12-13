import Mathlib.Tactic

namespace Beal.WeightedRadicalCost

/-- Full depth paid for deleting a prime, for any lower bound on depth. -/
theorem distinct_price {ι : Type*} (s : Finset ι) (x v : ι → ℝ)
    (B d : ℝ) (hd : 0 < d) (hx : ∀ i ∈ s, 0 ≤ x i)
    (hv : ∀ i ∈ s, d ≤ v i) (cost : (∑ i ∈ s, v i * x i) ≤ B) :
    (∑ i ∈ s, x i) ≤ B / d := by
  rw [le_div_iff₀ hd, mul_comm, Finset.mul_sum]
  exact le_trans (Finset.sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_right (hv i hi) (hx i hi)) cost

/-- Charge the actual depths using a nonnegative price per unit of mass.
The eligible set may include primes which are not deleted. -/
theorem price_bound {ι : Type*} (s a : Finset ι) (hs : s ⊆ a) (x v : ι → ℝ)
    (B t : ℝ) (ht : 0 ≤ t) (hx : ∀ i ∈ a, 0 ≤ x i)
    (cost : (∑ i ∈ s, v i * x i) ≤ B) :
    (∑ i ∈ s, x i) ≤ t*B + ∑ i ∈ a, max 0 (1-t*v i) * x i := by
  calc
    _ ≤ ∑ i ∈ s, (t * (v i * x i) + max 0 (1-t*v i) * x i) := by
      refine Finset.sum_le_sum fun i hi => ?_
      have h := mul_le_mul_of_nonneg_right (le_max_right (0:ℝ) (1-t*v i)) (hx i (hs hi))
      linarith
    _ ≤ _ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum]
      exact add_le_add (mul_le_mul_of_nonneg_left cost ht)
        (Finset.sum_le_sum_of_subset_of_nonneg hs fun i hi _ =>
          mul_nonneg (le_max_left _ _) (hx i hi))

/-- A replacement leader x gets less discount than its predecessor y. -/
theorem reorder (x y : ℝ) (hx : 0 < x) (hlog : 1 ≤ Real.log x) (hxy : x ≤ y) :
    Real.log y / y ≤ Real.log x / x := by
  have hy := hx.trans_le hxy
  have h := Real.log_le_sub_one_of_pos (div_pos hy hx)
  rw [Real.log_div hy.ne' hx.ne'] at h
  have hh : Real.log y - Real.log x + 1 ≤ y / x := by linarith
  rw [le_div_iff₀ hx] at hh
  rw [div_le_div_iff₀ hy hx]
  nlinarith [mul_nonneg (sub_nonneg.mpr hxy) (sub_nonneg.mpr hlog)]

/-- For two or more retained primes above five, a,b are the two largest
logs and c is the sum of the other logs. -/
theorem linear_cost (a b c : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 0 ≤ c) :
    a+b+c ≤ 2*(a*b*Real.exp c) := by
  have h₁ : 1 ≤ a*b := one_le_mul_of_one_le_of_one_le ha hb
  have h₂ : a+b ≤ 2*(a*b) := by nlinarith
  have he := mul_le_mul_of_nonneg_left (Real.add_one_le_exp c)
    (show 0 ≤ a*b from by linarith)
  linarith [mul_le_mul_of_nonneg_right h₁ hc]

/-- If c is nonzero, the second largest prime is at least eleven. -/
theorem pair_cost (a b c : ℝ) (hc : 0 ≤ c) (h : c = 0 ∨ (2 ≤ a ∧ 2 ≤ b)) :
    (a+b+c)^2 - a^2 - b^2 ≤ 2*(a*b*Real.exp c) := by
  rcases h with rfl | ⟨ha,hb⟩
  · rw [Real.exp_zero]; linarith
  have h₁ : 4 ≤ a*b := by nlinarith
  have h₂ : a+b ≤ a*b := by nlinarith
  have he : (1+c/2)^2 ≤ Real.exp c := by
    have h₃ : 1+c/2 ≤ Real.exp (c/2) := by linarith [Real.add_one_le_exp (c/2)]
    calc
      _ ≤ (Real.exp (c/2))^2 := pow_le_pow_left₀ (by positivity) h₃ 2
      _ = _ := by rw [sq, ← Real.exp_add, add_halves]
  have h₄ := mul_le_mul_of_nonneg_left he (show 0 ≤ a*b from by linarith)
  linarith [sq_nonneg c, mul_le_mul_of_nonneg_right h₂ hc,
    mul_le_mul_of_nonneg_right h₁ (sq_nonneg c)]

/-- The same sum of pairs dominates the cross terms from the three owners. -/
theorem three_owners (x y z σ : ℝ) (h : σ ≤ x^2+y^2+z^2) :
    2*(x*y+x*z+y*z) ≤ (x+y+z)^2-σ := by linarith

/-- The largest original logarithm bounds each retained logarithm.
Here σ is the sum of their squares, f their sum, and l a lower bound on f. -/
theorem outside_largest (l f a σ : ℝ) (hl : 0 ≤ l) (hf : l ≤ f)
    (ha : a ≤ l) (h : σ ≤ a*f) : l*(l-a) ≤ f^2-σ := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hf) (show 0 ≤ f+l-a from by linarith)]

/-- Direct obstruction when log R is at least γ times log H.
Here L is (1+log h)^(2+η), h=log H. -/
theorem positive_exponent (γ h L T : ℝ) (hg : 0 < γ) (hh : 0 < h) (hL : 0 < L)
    (hb : γ*h ≤ 16*Real.sqrt h + T*h/(6*Real.log 5*L))
    (large : (32/γ)^2 < h) : 3*Real.log 5*γ*L ≤ T := by
  have h₁ : 32/γ < Real.sqrt h := by
    by_contra! hn
    have h₂ := pow_le_pow_left₀ (Real.sqrt_nonneg h) hn 2
    rw [Real.sq_sqrt hh.le] at h₂
    linarith
  rw [div_lt_iff₀ hg] at h₁
  have h₂ := mul_le_mul_of_nonneg_right h₁.le (Real.sqrt_nonneg h)
  have h₃ : 32*Real.sqrt h ≤ γ*h := by
    nlinarith [congrArg (fun v => γ*v) (Real.sq_sqrt hh.le)]
  have h₄ : γ*h/2 ≤ T*h/(6*Real.log 5*L) := by linarith
  have hlog : 0 < Real.log 5 := Real.log_pos (by norm_num)
  rw [le_div_iff₀ (by positivity)] at h₄
  apply le_of_mul_le_mul_right _ hh
  linarith

#print axioms distinct_price
#print axioms price_bound
#print axioms reorder
#print axioms linear_cost
#print axioms pair_cost
#print axioms three_owners
#print axioms outside_largest
#print axioms positive_exponent

end Beal.WeightedRadicalCost
