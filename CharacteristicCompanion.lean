import Mathlib.Tactic

namespace Beal.CharacteristicCompanion

/-- After the Dickson substitution, the shifted critical value is a square
divided by u^p. -/
theorem dickson_square (u v s : ℂ) (p : ℕ) (huv : u*v = s^2) :
    u^p * (u^p + v^p - 2*s^p) = (u^p - s^p)^2 := by
  have h : u^p * v^p = (s^p)^2 := by
    rw [← mul_pow, huv, ← pow_mul, ← pow_mul, Nat.mul_comm]
  linear_combination h

theorem paired_roots (u v s a b : ℂ) (huv : u*v = s^2) (hab : a*b = 1) :
    (u-s*a)*(u-s*b) = u*(u+v-s*(a+b)) := by
  linear_combination s^2 * hab - huv

/-- The nonzero loop positions do not coincide after division by π. -/
theorem distinct_positions {p g i j : ℕ} (hp : p.Prime) (hg : p = 2*g+1)
    (hij : i < j) (hj : j ≤ g) : ¬p ∣ j^2 - i^2 := by
  have h : j^2 - i^2 = (j+i)*(j-i) := by
    have hsub := Nat.sub_add_cancel (le_of_lt hij)
    apply Nat.sub_eq_of_eq_add
    nlinarith [congrArg (fun t : ℕ => (j+i)*t) hsub]
  rw [h, hp.dvd_mul]
  exact not_or.mpr ⟨Nat.not_dvd_of_pos_of_lt (by omega) (by omega),
    Nat.not_dvd_of_pos_of_lt (by omega) (by omega)⟩

theorem thickness {g n : ℕ} (hg : 2 ≤ g) (hn : 3 ≤ n) :
    let p := 2*g + 1
    let m := 2*g*n - p
    0 < m ∧ m + p = 2*g*n ∧ m = 2*g*(n-1) - 1 := by
  dsimp only
  have a : 2*g*n = 2*g*(n-1) + 2*g := by
    calc
      _ = 2*g*(n-1+1) := by rw [Nat.sub_add_cancel (by omega : 1 ≤ n)]
      _ = _ := by ring
  have b : 4 ≤ 2*g*(n-1) := by nlinarith [show 2 ≤ n-1 by omega]
  omega

/-- The residual class survives multiplication by any ramification index
prime to r, including the factor two in the elliptic discriminant. -/
theorem thickness_persists {p r n m e : ℕ} (hr : r.Prime) (hp : 0 < p) (hpr : p < r)
    (hn : r ∣ n) (hm : m+p = (p-1)*n) (he : ¬r ∣ e) : ¬r ∣ e*m := by
  intro h
  have hd := (hr.dvd_mul.mp h).resolve_left he
  have hs : r ∣ m+p := hm.symm ▸ (dvd_mul_of_dvd_right hn (p-1))
  exact Nat.not_dvd_of_pos_of_lt hp hpr ((Nat.dvd_add_right hd).mp hs)

theorem elliptic_sign (x j k : ℤ) :
    (-k^2) * (j^2*x^2) = -(j*k*x)^2 := by ring

theorem unit_identity (t : ℂ) : (t+1)*(t^2 - t + 1) = t^3+1 := by ring

/-- Simultaneous change of basis for the nontrivial tame transvection and
arithmetic Frobenius after removing the scalar sign. -/
theorem local_match {F : Type*} [Field F] (u w q : F) (hu : u ≠ 0) (hq : q ≠ 1) :
    ∃ P : Matrix (Fin 2) (Fin 2) F, P.det ≠ 0 ∧
      P * !![1,u;0,1] = !![1,1;0,1] * P ∧
      P * !![q,w;0,1] = !![q,0;0,1] * P := by
  refine ⟨!![1,w/(q-1);0,u], ?_, ?_, ?_⟩
  · simpa [Matrix.det_fin_two] using hu
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, add_comm]
  · have h : q-1 ≠ 0 := sub_ne_zero.mpr hq
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
    field_simp
    ring

#print axioms dickson_square
#print axioms paired_roots
#print axioms distinct_positions
#print axioms thickness
#print axioms thickness_persists
#print axioms elliptic_sign
#print axioms unit_identity
#print axioms local_match

end Beal.CharacteristicCompanion
