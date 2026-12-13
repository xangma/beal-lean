import Mathlib.Tactic

namespace Beal.BoundedCovers

/-- A cube colored by split witnesses except for at most b*n^2 deleted
points has three same-color forward returns from one point. -/
theorem returns {n b : ℕ} {C : Type} [Fintype C]
    (S : Finset (Fin 3 → Fin n)) (color : (Fin 3 → Fin n) → C)
    (large : b + 3 * Fintype.card C < n)
    (kept : n^3 ≤ S.card + b*n^2) :
    ∃ x ∈ S, ∀ i : Fin 3, ∃ y ∈ S, color y = color x ∧
      x i < y i ∧ ∀ j, j ≠ i → y j = x j := by
  classical
  by_contra bad
  push Not at bad
  have last : ∀ x : S, ∃ i : Fin 3, ∀ y : S, color y = color x →
      x.val i < y.val i → ¬ (∀ j, j ≠ i → y.val j = x.val j) := by
    intro x
    obtain ⟨i, hi⟩ := bad x x.property
    exact ⟨i, fun y h lt all => by
      obtain ⟨j,hj,ne⟩ := hi y y.property h lt
      exact ne (all j hj)⟩
  choose axis ha using last
  let code (x : S) : C × Fin 3 × Fin n × Fin n :=
    (color x, axis x, x.val (axis x + 1), x.val (axis x + 2))
  have inj : Function.Injective code := by
    intro x y h
    simp only [code, Prod.mk.injEq] at h
    obtain ⟨hc,hi,h1,h2⟩ := h
    rw [← hi] at h1 h2
    have side : ∀ j, j ≠ axis x → y.val j = x.val j := by
      intro j hj
      have cases3 : ∀ a j : Fin 3, j ≠ a → j = a+1 ∨ j = a+2 := by decide
      rcases cases3 _ _ hj with rfl|rfl
      · exact h1.symm
      · exact h2.symm
    rcases lt_trichotomy (x.val (axis x)) (y.val (axis x)) with lt|eq|gt
    · exact (ha x y hc.symm lt side).elim
    · apply Subtype.ext
      funext j
      by_cases hj : j = axis x
      · rwa [hj]
      · exact (side j hj).symm
    · rw [hi] at gt side
      exact (ha y x hc gt (fun j hj => (side j hj).symm)).elim
  have count := Fintype.card_le_of_injective code inj
  simp only [Fintype.card_prod, Fintype.card_fin, Fintype.card_coe] at count
  have pos : 0 < n := by omega
  nlinarith [Nat.mul_lt_mul_of_pos_right large (show 0 < n^2 by positivity)]

end Beal.BoundedCovers
