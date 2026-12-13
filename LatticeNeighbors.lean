import Mathlib.Tactic

namespace Beal.LatticeNeighbors

/-- Clear each of the three pairs using the same signed determinant. -/
theorem minors {a b c P Q R m n l sign : ℤ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (seed : a*P+b*Q=c*R) (row : a*m+b*n=c*l)
    (det : a*m*(b*Q)-b*n*(a*P)=sign*a*b*c) :
    m*Q-n*P=sign*c ∧ m*R-l*P=sign*b ∧ l*Q-n*R=sign*a := by
  refine ⟨?_, ?_, ?_⟩
  · apply mul_left_cancel₀ (mul_ne_zero ha hb)
    linear_combination det
  · apply mul_left_cancel₀ (mul_ne_zero ha hc)
    linear_combination det - a*m*seed + a*P*row
  · apply mul_left_cancel₀ (mul_ne_zero hb hc)
    linear_combination det + b*n*seed - b*Q*row

/-- For any other point on the same side the integer shift is nonpositive. -/
theorem nearest {d h H j k : ℤ} (hd : 0 < d)
    (hH : 0 < H) (hj : 0 < j) (upper : h < H) (shift : h=d*j+k*H) :
    h ≤ d*j ∧ (h=d*j ↔ k=0) := by
  have hk : k ≤ 0 := by
    by_contra! hn
    nlinarith [mul_pos hd hj, mul_le_mul_of_nonneg_right (show 1 ≤ k by omega) hH.le]
  have hle := mul_nonpos_of_nonpos_of_nonneg hk hH.le
  exact ⟨by linarith, by rw [shift]; simp [ne_of_gt hH]⟩

/-- If both complementary points are positive, c has no positive
representation by the residual summands. The congruence forces u=M mod P. -/
theorem no_positive_sum {M N P Q c u v k : ℤ} (hP : 0 < P) (hQ : 0 < Q)
    (hM : M < P) (hN : 0 < N) (hu : 0 < u) (hv : 0 < v)
    (det : M*Q-N*P=c) (rep : u*Q+v*P=c) (shift : M-u=k*P) : False := by
  have hk : k ≤ 0 := by
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_right (show 1 ≤ k by omega) hP.le]
  have h := mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg hk hP.le) hQ.le
  have he : k*P*Q=(N+v)*P := by linear_combination det - rep - Q*shift
  exact (not_lt_of_ge h) (he.symm ▸ mul_pos (add_pos hN hv) hP)

end Beal.LatticeNeighbors
