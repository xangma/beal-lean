import Mathlib.Tactic

/-! Arithmetic checks for the Laurent coordinates and the two generators
of the marked permutations. The geometric argument is in BaseRatioDescent.md. -/
namespace Beal.BaseRatioDescent

/-- With pairwise coprime labels, append any row of weight one to the
exponents of the two marked ratios. -/
theorem distinct_det (r s u a b c : ℤ)
    (hw : s*u*a + r*u*b + r*s*c = 1) :
    Matrix.det !![r, 0, -u; 0, s, -u; a, b, c] = 1 := by
  rw [Matrix.det_fin_three]
  simp
  linear_combination hw

/-- With labels n,n,h the first invariant is P/Q, without the nth power. -/
theorem repeated_det (n h a b c : ℤ)
    (hw : h*a + h*b + n*c = 1) :
    Matrix.det !![1, -1, 0; 0, -n, h; a, b, c] = -1 := by
  rw [Matrix.det_fin_three]
  simp
  linear_combination -hw

/-- Neither generator introduces any common factor to cancel. -/
theorem primitive_generators {a b : ℤ} (hab : IsCoprime a b) :
    IsCoprime (b-a) b ∧ IsCoprime b a := by
  refine ⟨?_, hab.symm⟩
  simpa [sub_eq_add_neg, add_comm] using hab.neg_left.add_mul_left_left 1

end Beal.BaseRatioDescent
