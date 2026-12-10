import Mathlib.Tactic

namespace Beal.GapPrimeTraces

/-- For even X divisible by 3 the neighboring odd residues are -1 and 1. -/
theorem odd_square_at_twenty_four : ∀ n : ZMod 24,
    n.val % 2 = 1 → n.val % 3 ≠ 0 → -n^2 = 23 ∧ n^2 = 1 := by decide

/-- The two endpoint reductions have the same quadratic family parameter squared. -/
theorem endpoint_parameter {F : Type*} [Field F] {a b c d t : F}
    (h : a*c = 2*d^2-b^2) (hz : a*c = 0) (hb : b = t*d) (hd : d ≠ 0) :
    t^2 = 2 := by
  rw [hz, hb] at h
  have hprod : (t^2-2)*d^2 = 0 := by linear_combination h
  exact sub_eq_zero.mp ((mul_eq_zero.mp hprod).resolve_right (pow_ne_zero 2 hd))

theorem endpoint_cubic {F : Type*} [CommRing F] (x t : F) (h : t^2 = 2) :
    (x-t)*(x^2+2*x+2-t^2) = x*(x+2)*(x-t) := by rw [h]; ring

/-- The eighth-root identity gives the square class of 2+t at a split prime. -/
theorem split_edge {F : Type*} [Field F] (z : F) (hz : z ≠ 0) :
    z*(2+(z+z⁻¹)) = (1+z)^2 := by field_simp; ring

/-- Distinct absolute traces over the quadratic field in the 7 mod 16 case. -/
theorem conjugate_trace_magnitudes (a b l : ℤ) (ha : a % 8 = 0)
    (hb : b % 8 = 4) (hl : l % 16 = 7) :
    a^2-2*l ≠ b^2-2*l ∧ a^2-2*l ≠ -(b^2-2*l) := by
  obtain ⟨i, hi⟩ : ∃ i : ℤ, a = 8*i := ⟨a/8, by omega⟩
  obtain ⟨j, hj⟩ : ∃ j : ℤ, b = 8*j+4 := ⟨b/8, by omega⟩
  obtain ⟨k, hk⟩ : ∃ k : ℤ, l = 16*k+7 := ⟨l/16, by omega⟩
  subst a; subst b; subst l
  constructor <;> intro h <;> ring_nf at h <;> omega

end Beal.GapPrimeTraces

#print axioms Beal.GapPrimeTraces.odd_square_at_twenty_four
#print axioms Beal.GapPrimeTraces.endpoint_parameter
#print axioms Beal.GapPrimeTraces.endpoint_cubic
#print axioms Beal.GapPrimeTraces.split_edge
#print axioms Beal.GapPrimeTraces.conjugate_trace_magnitudes
