import Mathlib.Tactic

namespace Beal.DirectCompanionIsogeny

theorem signed_differences {F : Type*} [CommRing F] (u v t : F)
    (hu : u^2 = 1+t) (hv : v^2 = 1-t) :
    (u-1)*(u+1) = t ∧ (v-1)*(v+1) = -t ∧ (u-v)*(u+v) = 2*t := by
  refine ⟨?_, ?_, ?_⟩
  · linear_combination hu
  · linear_combination hv
  · linear_combination hu - hv

/-- c4 and the discriminant for y² = x(x-a)(x-b). -/
theorem marked_invariants {F : Type*} [CommRing F] (a b : F) :
    (4*(-a-b))^2 - 24*(2*a*b) = 16*(a^2-a*b+b^2) ∧
    -(4*(-a-b))^2*(-(a*b)^2) - 8*(2*a*b)^3 = 16*(a*b*(a-b))^2 := by
  constructor <;> ring

theorem normalized_dyadic_numerator :
    ∀ a b : ZMod 2, a ≠ 0 ∨ b ≠ 0 → a^2-a*b+b^2=1 := by decide

/-- Both signed numerators exceed 32 in the rational-square exception. -/
theorem rational_numerators (m n : ℝ) (hm : 0 ≤ m) (hn : 0 ≤ n)
    (hsize : 128^2 < m^2) (hratio : 2*n^2 < m^2) :
    32 < m-n ∧ 32 < m+n := by
  have hm' : 128 < m := by
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 128 + m by positivity)]
  have hseparation : 4*n < 3*m := by
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 4*n+3*m by positivity)]
  constructor <;> linarith

end Beal.DirectCompanionIsogeny

#print axioms Beal.DirectCompanionIsogeny.signed_differences
#print axioms Beal.DirectCompanionIsogeny.marked_invariants
#print axioms Beal.DirectCompanionIsogeny.normalized_dyadic_numerator
#print axioms Beal.DirectCompanionIsogeny.rational_numerators
