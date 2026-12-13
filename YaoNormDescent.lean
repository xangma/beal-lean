import Mathlib.Tactic

namespace Beal.YaoNormDescent

/-- Extension followed by norm is multiplication by the degree.
If this is invertible on the target of the norm, the norm is onto. -/
theorem norm_onto {M N : Type*} [AddCommGroup M] [AddCommGroup N]
    (n : M →+ N) (j : N →+ M) (d : ℕ)
    (hnj : ∀ x, n (j x) = d • x) (hu : Function.Surjective fun x : N => d • x) :
    Function.Surjective n := by
  intro y
  obtain ⟨x, hx⟩ := hu y
  exact ⟨j x, (hnj x).trans hx⟩

/-- Factorization of a functional through a norm, given the ideal-class
trace identity and the inverse of the degree on its values. -/
theorem norm_iff {G M N A : Type*} [Group G] [Fintype G]
    [AddCommGroup M] [AddCommGroup N] [AddCommGroup A] [DistribMulAction G M]
    (n : M →+ N) (j : N →+ M)
    (hn : ∀ (g : G) x, n (g • x) = n x)
    (hjn : ∀ x, j (n x) = ∑ g : G, g • x)
    (u : A →+ A) (hu : ∀ y, u (Fintype.card G • y) = y) (f : M →+ A) :
    (∃ f' : N →+ A, ∀ x, f x = f' (n x)) ↔ ∀ (g : G) x, f (g • x) = f x := by
  constructor
  · rintro ⟨f', hf⟩ g x
    rw [hf, hn, hf]
  · intro hf
    refine ⟨u.comp (f.comp j), fun x => ?_⟩
    simp only [AddMonoidHom.comp_apply, hjn, map_sum, hf, Finset.sum_const,
      Finset.card_univ, hu]

/-- A single element acting without eigenvalue one kills every invariant
scalar projection of the equivariant quotient. -/
theorem no_scalar {M V A : Type*} [AddCommGroup V] [AddCommGroup A]
    (g : M → M) (ρ : V → V) (π : M → V) (f : V →+ A)
    (hπ : Function.Surjective π) (he : ∀ x, π (g x) = ρ (π x))
    (hr : Function.Surjective fun y => ρ y - y)
    (hf : ∀ x, f (π (g x)) = f (π x)) : f = 0 := by
  ext z
  obtain ⟨y, rfl⟩ := hr z
  obtain ⟨x, rfl⟩ := hπ y
  simp only [map_sub, ← he, hf, sub_self, AddMonoidHom.zero_apply]

/-- Conjugating on one CM field at a time isolates its norm-one factor. -/
theorem separate {C D : Type*} [CommGroup C] [CommGroup D] (u u' : C) (v v' : D) :
    (u',v) * (u,v)⁻¹ = (u'/u,1) ∧ (u,v') * (u,v)⁻¹ = (1,v'/v) := by
  simp [div_eq_mul_inv]

/-- Containing both norm kernels and surjecting on joint determinants
suffices for the full fibre product. -/
theorem joint_norm {C D J : Type*} [CommGroup C] [CommGroup D] [CommGroup J]
    (n : C →* J) (m : D →* J) (I : Subgroup (C × D))
    (hC : ∀ x, n x = 1 → (x,1) ∈ I) (hD : ∀ y, m y = 1 → (1,y) ∈ I)
    (hd : ∀ t, ∃ u v, (u,v) ∈ I ∧ n u = t ∧ m v = t) :
    ∀ x y, n x = m y → (x,y) ∈ I := by
  intro x y h
  obtain ⟨u,v,huv,hu,hv⟩ := hd (n x)
  have h₁ := hC (x/u) (by simp [hu])
  have h₂ := hD (y/v) (by simp [hv, h])
  simpa using I.mul_mem (I.mul_mem h₁ h₂) huv

/-- The rational ratio underlying simultaneous descent. -/
theorem twist_ratio {F : Type*} [Field F] (s : F) (hs : s ≠ 0) (hs' : 1-s ≠ 0) :
    (-s*(1-s)^2)^3 / (s^2*(1-s)^3)^2 = -1/s := by
  field_simp

/-- In the remaining quartic placement the sum and either signed
difference cannot be odd squares. -/
theorem quartic_residues (x y : ℤ) (hx : Even x) (hy : Odd y) :
    (3*y^2+2*x^2)%8 = 3 ∧ (3*y^2-2*x^2)%8 = 3 ∧ (2*x^2-3*y^2)%8 = 5 := by
  obtain ⟨u, rfl⟩ := hx
  obtain ⟨v, rfl⟩ := hy
  have hu : 2*(u+u)^2 = 8*u^2 := by ring
  have hv : ∃ w : ℤ, 3*(2*v+1)^2 = 8*w+3 := by
    obtain ⟨z,hz⟩ : Even (v*(v+1)) := by
      rcases Int.even_or_odd v with h|h
      · exact h.mul_right _
      · exact (show Even (v+1) from h.add_one).mul_left _
    exact ⟨3*z, by linear_combination 12*hz⟩
  obtain ⟨w, hw⟩ := hv
  rw [hu, hw]
  omega

end Beal.YaoNormDescent
