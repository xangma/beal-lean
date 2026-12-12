import Mathlib.Tactic

namespace Beal.RetainedPrimeHeight

/-- The two actual roots at a prime absent from the stripped coefficient. -/
theorem outside_root_depth {c x b p r t : ℕ} (hc : c ≠ 0) (hx : x ≠ 0)
    (unit : ¬ t ∣ c) (heq : c * x ^ p = b ^ r) :
    p * x.factorization t = r * b.factorization t := by
  have h := congrArg (fun n : ℕ => n.factorization t) heq
  simpa [Nat.factorization_mul hc (pow_ne_zero p hx), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul,
    Nat.factorization_eq_zero_of_not_dvd unit] using h

/-- Both depths have the same remaining multiplier for coprime labels. -/
theorem common_root_depth {p r n m : ℕ} (hp : 0 < p) (cop : p.Coprime r)
    (heq : p * n = r * m) : ∃ h, n = r * h ∧ m = p * h := by
  have dvd : p ∣ r * m := ⟨n, heq.symm⟩
  obtain ⟨h, hh⟩ := cop.dvd_of_dvd_mul_left dvd
  refine ⟨h, Nat.eq_of_mul_eq_mul_left hp ?_, hh⟩
  rw [heq, hh, mul_left_comm]

/-- A common scaling of the three signed terms cannot change the valuation
of an affine ratio at a place where all diagonal coefficients are units. -/
theorem chart_depth_invariant {p shift u v u' v' : ℤ} (hp : p ≠ 0)
    (hu : p * (u' - u) = shift) (hv : p * (v' - v) = shift) :
    u' - v' = u - v := by
  have h := mul_left_cancel₀ hp (hu.trans hv.symm)
  omega

#print axioms outside_root_depth
#print axioms common_root_depth
#print axioms chart_depth_invariant

end Beal.RetainedPrimeHeight
