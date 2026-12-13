import Mathlib.Tactic

namespace Beal.SplitYaoSupport

/-- Use the original mark at the upper torsion level. -/
theorem original_mark {A : Type*} [AddCommGroup A] (q a d : ℕ)
    (ha : a ≤ d) (P R T : A) (hp : q^a • R = P) (hr : q^(d-a) • T = R) :
    q^d • T = P := by
  rw [← hp, ← hr, ← mul_smul, ← pow_add, Nat.add_sub_of_le ha]

/-- All division points of the original mark are fixed by this local
action when one is fixed and the full torsion of that level is fixed. -/
theorem split_translation {G A : Type*} [Group G] [AddCommGroup A] [DistribMulAction G A]
    (g : G) (n : ℕ) (T U : A) (h : n • T = n • U) (hu : g • U = U)
    (hf : ∀ x : A, n • x = 0 → g • x = x) :
    g • T - T = 0 := by
  have ht := hf (T-U) (by rw [smul_sub, h, sub_self])
  rw [smul_sub, hu] at ht
  exact sub_eq_zero.mpr (sub_left_inj.mp ht)

/-- Project the full translation image onto lower torsion without
changing the source group. Divisibility is used over the algebraic closure. -/
theorem project_image {G A : Type*} [AddCommGroup A]
    (q m b : ℕ) (τ : G → A)
    (full : ∀ x, (∃ g, τ g = x) ↔ q^(m+b) • x = 0)
    (div : Function.Surjective fun x : A => q^b • x) (x : A) :
    (∃ g, q^b • τ g = x) ↔ q^m • x = 0 := by
  constructor
  · rintro ⟨g, rfl⟩
    rw [← mul_smul, ← pow_add]
    exact (full _).mp ⟨g, rfl⟩
  · intro hx
    obtain ⟨y, rfl⟩ := div x
    rw [← mul_smul, ← pow_add] at hx
    obtain ⟨g, rfl⟩ := (full y).mpr hx
    exact ⟨g, rfl⟩

/-- The first-layer commutator map is multiplicative because the
translation subgroup is central over the first torsion field. -/
theorem comm_mul {G : Type*} [Group G] (t h k : G)
    (hc : Commute h (t*k*t⁻¹*k⁻¹)) :
    t*(h*k)*t⁻¹*(h*k)⁻¹ = (t*h*t⁻¹*h⁻¹)*(t*k*t⁻¹*k⁻¹) := by
  calc
    _ = t*h*t⁻¹*((t*k*t⁻¹*k⁻¹)*h⁻¹) := by group
    _ = _ := by rw [← hc.inv_left.eq, ← mul_assoc]

theorem comm_lift {G : Type*} [Group G] (t h z : G) (hz : Commute z h) :
    (t*z)*h*(t*z)⁻¹*h⁻¹ = t*h*t⁻¹*h⁻¹ := by
  rw [mul_assoc t z h, hz.eq]
  group

/-- If the prescribed half-depth projection cannot be made at d=k,
charge the entire multiplicity to the lost rational depth. -/
theorem depth_cost (r k a : ℕ) (hr : 3 ≤ r) (hk : k = (r-1)/2) :
    (a+(k+1)/2 ≤ k ↔ 2*a ≤ k) ∧ (k < a+(k+1)/2 → r ≤ 4*a) := by
  omega

theorem omitted_mass {ι : Type*} (s : Finset ι) (p : ι → ℝ) (r a : ι → ℕ)
    (U : ℝ) (hp : ∀ i ∈ s, 1 ≤ p i)
    (cost : ∀ i ∈ s, r i ≤ 4 * a i)
    (loss : (∑ i ∈ s, (a i : ℝ) * Real.log (p i)) ≤ 3 * Real.log U) :
    (∑ i ∈ s, (r i : ℝ) * Real.log (p i)) ≤ 12 * Real.log U := by
  calc
    _ ≤ ∑ i ∈ s, 4 * ((a i : ℝ) * Real.log (p i)) := by
      refine Finset.sum_le_sum (fun i hi => ?_)
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast cost i hi) (Real.log_nonneg (hp i hi))
    _ ≤ _ := by rw [← Finset.mul_sum]; linarith

/-- The varying-set height comparison after h/2 absorbs the mass term.
L denotes 1+log h and D denotes L to the power eta. -/
theorem support_window (h L D W C K T : ℝ) (hh : 0 < h)
    (hC : 0 ≤ C) (hK : 0 ≤ K) (hD : 0 ≤ D)
    (unit : h ≤ K*L + 2*C*K*W*L^2) (small : K*L ≤ h/2)
    (support : W*L^2*D ≤ T*h) :
    D ≤ 4*C*K*T := by
  apply le_of_mul_le_mul_right _ hh
  have h₁ : h ≤ 4*C*K*W*L^2 := by linarith
  calc
    _ ≤ D*(4*C*K*W*L^2) := mul_le_mul_of_nonneg_left h₁ hD
    _ = (4*C*K)*(W*L^2*D) := by ring
    _ ≤ (4*C*K)*(T*h) := mul_le_mul_of_nonneg_left support (by positivity)
    _ = _ := by ring

#print axioms original_mark
#print axioms split_translation
#print axioms project_image
#print axioms comm_mul
#print axioms comm_lift
#print axioms depth_cost
#print axioms omitted_mass
#print axioms support_window

end Beal.SplitYaoSupport
