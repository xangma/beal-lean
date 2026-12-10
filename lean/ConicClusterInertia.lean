import Std

namespace Beal.ConicClusterInertia

variable {R : Type} [Lean.Grind.CommRing R]
attribute [local instance] Lean.Grind.Semiring.natCast

/-- The first digit of ((1+π)^i-1)/π at every marked root. -/
theorem cluster_sections (π : R) (i : Nat) :
    ∃ c : R, (1 + π)^i = 1 + (i : R) * π + π^2 * c := by
  induction i with
  | zero => exact ⟨0, by rw [Lean.Grind.Semiring.natCast_zero]; grind⟩
  | succ i ih =>
    obtain ⟨c, hc⟩ := ih
    refine ⟨(i : R) + c * (1 + π), ?_⟩
    rw [Lean.Grind.Semiring.pow_succ, Lean.Grind.Semiring.natCast_succ, hc]
    grind

/-- The node relation on the two infinity charts, with 2 invertible at p. -/
theorem node_equation (π s t : R) (chart : 2*s*t + π*(s+t) = 0) :
    (2*s + π)*(2*t + π) = π^2 := by grind

/-- Riemann–Hurwitz on the generic curve and the two tails exhausts the genus. -/
theorem genus_budget (p q g a b cycles : Int)
    (total : 2*g-2 = -2*q + 2*p*(q-1))
    (plus : 2*a-2 = -2*q + (p+1)*(q-1))
    (minus : 2*b-2 = -2*q + (p+1)*(q-1))
    (glue : g = a+b+cycles) :
    a = b ∧ cycles = 0 ∧ 2*g = (q-1)*(2*(p-1)) := by
  constructor
  · grind
  · constructor <;> grind

end Beal.ConicClusterInertia
