import Mathlib.Tactic

namespace Beal.RemainderMedian

/-- For d = 4 on a fourth power outside L, or d = 2 on a square outside L,
an odd term missing the global power supplies an odd trace prime through L. -/
theorem odd_trace {T d L : ℕ} (hT : T ≠ 0) (ho : ¬ 2 ∣ T)
    (hout : ∀ t ∈ T.primeFactors, L < t → d ∣ T.factorization t)
    (hbad : ¬ ∃ x, T = x ^ d) :
    ∃ t : ℕ, t.Prime ∧ t ≠ 2 ∧ t ∣ T ∧ t ≤ L ∧ ¬ d ∣ T.factorization t := by
  by_contra h
  apply hbad
  refine ⟨T.factorization.prod (fun t v => t ^ (v / d)), ?_⟩
  rw [← powMonoidHom_apply, map_finsuppProd]
  nth_rw 1 [← Nat.prod_factorization_pow_eq_self hT]
  refine Finsupp.prod_congr (fun t ht => ?_)
  have hd : d ∣ T.factorization t := by
    rcases lt_or_ge L t with hlt | hle
    · exact hout t ht hlt
    have hdiv := Nat.dvd_of_mem_primeFactors ht
    exact Classical.byContradiction fun hnd =>
      h ⟨t, Nat.prime_of_mem_primeFactors ht, fun he => ho (he ▸ hdiv), hdiv, hle, hnd⟩
  rw [powMonoidHom_apply, ← pow_mul, Nat.div_mul_cancel hd]

/-- Depths outside L on a square and cube, and on a fourth power with
an actual odd label. No upper bound on the base multiplicity is used. -/
theorem outside_indices {v w r : ℕ} (hv : 2 ∣ v) (hc : 3 ∣ v)
    (hw : 4 ∣ w) (hr : Odd r) (ht : r ∣ w) : 6 ∣ v ∧ 4*r ∣ w := by
  exact ⟨(by decide : Nat.Coprime 2 3).mul_dvd_of_dvd_of_dvd hv hc,
    (hr.coprime_two_left.pow_left 2).mul_dvd_of_dvd_of_dvd hw ht⟩

/-- For an r-th power, the coefficient depth at index 2r is 0 or r.
The index 2r also divides every depth divisible by 4r. -/
theorem coefficient (r v : ℕ) :
    r*v = r*(v%2) + (2*r)*(v/2) ∧ (v%2 = 0 ∨ v%2 = 1) ∧ 2*r ∣ 4*r := by
  refine ⟨?_, by omega, ⟨2, by ring⟩⟩
  calc
    r*v = r*(v%2 + 2*(v/2)) := by rw [Nat.mod_add_div]
    _ = _ := by ring

/-- Cleared inequality 1/n + 1/m + 1/2 ≤ 11/12. -/
theorem reciprocal {n m : ℕ} (hn : 6 ≤ n) (hm : 4 ≤ m) :
    12 * (2*m + 2*n + n*m) ≤ 11 * (2*n*m) := by
  nlinarith [Nat.mul_le_mul_left m hn, Nat.mul_le_mul_right n hm]

/-- Coefficients can overlap the roots in their own terms. -/
theorem proper {a b x y n m : ℕ} (hn : n ≠ 0) (hm : m ≠ 0)
    (h : Nat.Coprime (a*x^n) (b*y^m)) : Nat.Coprime x y := by
  have hx : x ∣ a*x^n := dvd_mul_of_dvd_right (dvd_pow_self x hn) a
  have hy : y ∣ b*y^m := dvd_mul_of_dvd_right (dvd_pow_self y hm) b
  exact (h.of_dvd_left hx).of_dvd_right hy

/-- A fixed ratio in positive coprime coordinates determines the pair. -/
theorem ratio {x y u v : ℕ} (hxy : Nat.Coprime x y) (huv : Nat.Coprime u v)
    (h : x*v = u*y) : x = u ∧ y = v := by
  constructor
  · exact Nat.dvd_antisymm
      (hxy.dvd_of_dvd_mul_right (h ▸ dvd_mul_right x v))
      (huv.dvd_of_dvd_mul_right (h.symm ▸ dvd_mul_right u y))
  · exact Nat.dvd_antisymm
      (hxy.symm.dvd_of_dvd_mul_left (h.symm ▸ dvd_mul_left y u))
      (huv.symm.dvd_of_dvd_mul_left (h ▸ dvd_mul_left v x))

#print axioms odd_trace
#print axioms outside_indices
#print axioms coefficient
#print axioms reciprocal
#print axioms proper
#print axioms ratio

end Beal.RemainderMedian
