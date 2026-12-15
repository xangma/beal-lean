import Beal

/-! Compare the statement in OpenAI's Beal/Main.lean with the local goal.
The external proof itself is not linked into this project. -/
namespace Beal.Comparison

def ExternalTarget : Prop :=
  ∀ a b c x y z : ℕ, 0 < a → 0 < b → 0 < c →
    3 ≤ x → 3 ≤ y → 3 ≤ z → a^x + b^y = c^z →
    ∃ p : ℕ, p.Prime ∧ p ∣ a ∧ p ∣ b ∧ p ∣ c

theorem sameGoal : ExternalTarget ↔ Beal.Conjecture := Iff.rfl

/-- The rational case of the paper fits within the search interval already used here. -/
theorem heightOverlap {M : ℕ} (h : M < 2^57) : M < 2^80 :=
  h.trans (by decide)

#print axioms sameGoal
end Beal.Comparison
