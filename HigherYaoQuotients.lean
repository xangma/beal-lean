import Mathlib.Tactic

namespace Beal.HigherYaoQuotients

/-- Descent over a torsion field. The central element need act by minus
one only on the q-torsion. No coprimality of the group order is used. -/
theorem descend_division {G A : Type*} [Group G] [AddCommGroup A] [DistribMulAction G A]
    (q : ℕ) (hq : Odd q) (τ : G) (hc : ∀ g : G, g * τ = τ * g)
    (neg : ∀ x : A, q • x = 0 → τ • x = -x)
    (R T : A) (fixed : ∀ g : G, g • R = R) (div : q • T = R) :
    ∃ S : A, q • S = R ∧ ∀ g : G, g • S = S := by
  let U := T + τ • T
  have hU : ∀ g : G, g • U = U := by
    intro g
    have diff : q • (g • T - T) = 0 := by
      rw [smul_sub, smul_comm q g T, div, fixed, sub_self]
    have h := neg _ diff
    rw [smul_sub, ← mul_smul, ← hc g, mul_smul] at h
    unfold U
    rw [smul_add]
    exact sub_eq_zero.mp (by rw [show g • T + g • τ • T - (T + τ • T) =
      (g • T - T) + (g • τ • T - τ • T) by abel, h, add_neg_cancel])
  have du : q • U = 2 • R := by
    unfold U
    rw [smul_add, smul_comm q τ T, div, fixed, two_smul]
  obtain ⟨m, hm⟩ := hq
  refine ⟨(m+1) • U - R, ?_, ?_⟩
  · rw [smul_sub, smul_comm q (m+1) U, du, ← mul_smul,
      show (m+1)*2 = q+1 by omega, add_smul, one_smul]
    abel
  · intro g
    rw [smul_sub, smul_comm g (m+1) U, hU, fixed]

/-- Cancel the rational depth from the exact local division. -/
theorem local_division {A : Type*} [AddCommGroup A] (q a k d : ℕ)
    (ha : a ≤ k) (hd : d ≤ k-a)
    (hinj : Function.Injective (fun x : A => q^a • x))
    (R Y : A) (h : q^a • R = q^k • Y) :
    ∃ T : A, q^d • T = R := by
  refine ⟨q^(k-a-d) • Y, hinj ?_⟩
  change q^a • (q^d • q^(k-a-d) • Y) = q^a • R
  rw [h, ← mul_smul, ← mul_smul, ← pow_add, ← pow_add,
    show a + d + (k-a-d) = k by omega]

/-- If the translation subgroup fills the reduction modulo q, it fills
the whole module killed by q^d. -/
theorem full_image {A : Type*} [AddCommGroup A] (q d : ℕ) (U : AddSubgroup A)
    (exp : ∀ x : A, q^d • x = 0)
    (red : ∀ x : A, ∃ y ∈ U, ∃ z : A, x = y + q • z) :
    U = ⊤ := by
  have lift (n : ℕ) (x : A) : ∃ y ∈ U, ∃ z : A, x = y + q^n • z := by
    induction n generalizing x with
    | zero => exact ⟨0, U.zero_mem, x, by simp⟩
    | succ n ih =>
      obtain ⟨y, hy, z, rfl⟩ := red x
      obtain ⟨w, hw, t, rfl⟩ := ih z
      refine ⟨y + q • w, U.add_mem hy (U.nsmul_mem hw q), t, ?_⟩
      rw [smul_add, pow_succ', mul_smul, add_assoc]
  apply top_unique
  intro x _
  obtain ⟨y, hy, z, he⟩ := lift d x
  rwa [he, exp, add_zero]

/-- In a compatible choice of division points the translation at the
lower layer is obtained by multiplying the higher translation. -/
theorem reduce_translation {G A : Type*} [Group G] [AddCommGroup A] [DistribMulAction G A]
    (g : G) (m : ℕ) (S T : A) (h : m • T = S) :
    m • (g • T - T) = g • S - S := by
  rw [smul_sub, smul_comm m g T, h]

/-- The shortfall from forcing both towers to a specified layer costs
at least this many rational divisions on a failing tower. -/
theorem missing_layer (a k d : ℕ) (h : k-a < d) (hd : d ≤ k) :
    k-d+1 ≤ a := by omega

/-- Pass from a single mark's product to its weighted lost depths. -/
theorem weighted_loss {ι : Type*} (s : Finset ι) (p : ι → ℝ) (a : ι → ℕ)
    (hp : ∀ i ∈ s, 0 < p i) (D H : ℝ) (hD : 0 < D)
    (h : (∏ i ∈ s, p i ^ a i)^2 * D ≤ H) :
    (∑ i ∈ s, (a i : ℝ) * Real.log (p i)) ≤ Real.log (H / D) / 2 := by
  have hpos : 0 < ∏ i ∈ s, p i ^ a i :=
    Finset.prod_pos (fun i hi => pow_pos (hp i hi) _)
  have hlog := Real.log_le_log (pow_pos hpos 2) ((le_div_iff₀ hD).mpr h)
  rw [Real.log_pow, Real.log_prod (fun i hi => (pow_pos (hp i hi) (a i)).ne')] at hlog
  simp only [Real.log_pow, Nat.cast_ofNat] at hlog
  linarith

/-- Total loss, summed over all six marks even when both tests at a
single prime lose depth. U is the common upper bound for the six ratios. -/
theorem six_losses (loss : Fin 6 → ℝ) (U : ℝ)
    (h : ∀ i, loss i ≤ Real.log U / 2) :
    (∑ i, loss i) ≤ 3 * Real.log U := by
  calc
    _ ≤ ∑ _i : Fin 6, Real.log U / 2 := Finset.sum_le_sum (fun i _ => h i)
    _ = _ := by simp; ring

#print axioms descend_division
#print axioms local_division
#print axioms full_image
#print axioms reduce_translation
#print axioms missing_layer
#print axioms weighted_loss
#print axioms six_losses

end Beal.HigherYaoQuotients
