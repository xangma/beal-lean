import Mathlib.Tactic

/-! Integer lattice identities for TangentSpread.md. The two Bézout witnesses
encode primitivity after dividing the Euler and gradient rows by their contents. -/
namespace Beal.TangentSpread

abbrev Vec := Fin 3 → ℤ

def dot (a b : Vec) := a 0 * b 0 + a 1 * b 1 + a 2 * b 2

def cross (a b : Vec) : Vec :=
  ![a 1 * b 2 - a 2 * b 1, a 2 * b 0 - a 0 * b 2, a 0 * b 1 - a 1 * b 0]

private theorem triple (a b c : Vec) :
    cross a (cross b c) = dot a c • b - dot a b • c := by
  funext i
  fin_cases i <;> simp [cross, dot] <;> ring

/-- Exact image of the tangent lattice, including attainment of every multiple. -/
theorem cross_image (E G w t : Vec) (he : dot E w = 1) (hg : dot G t = 1)
    (h : dot G E = 0) (p : Vec) :
    (∃ v, dot G v = 0 ∧ cross E v = p) ↔ ∃ n : ℤ, p = n • G := by
  constructor
  · rintro ⟨v, hv, rfl⟩
    have hz : cross G (cross E v) = 0 := by rw [triple, hv, h]; simp
    have ht : dot t G = 1 := by unfold dot at *; convert hg using 1; ring
    have ha := triple t G (cross E v)
    rw [hz, ht, one_smul, show cross t 0 = 0 by simp [cross]] at ha
    exact ⟨dot t (cross E v), (sub_eq_zero.mp ha.symm).symm⟩
  · rintro ⟨n, rfl⟩
    refine ⟨cross G (n • w), ?_, ?_⟩
    · simp [dot, cross]; ring
    · have h₁ : dot E G = 0 := by unfold dot at *; convert h using 1; ring
      have h₂ : dot E (n • w) = n := by
        simp [dot] at he ⊢
        linear_combination n * he
      rw [triple, h₁, h₂, zero_smul, sub_zero]

/-- Clear the denominators in the signed spread formula. Here a,b are the
first primitive Euler coordinates, c the last primitive gradient coordinate. -/
theorem signed_spacing (A B C r s u L H d g a b c x y n : ℤ)
    (ha : d*r*a = L*A) (hb : d*s*b = L*B) (hc : g*C*c = -u*H)
    (hz : a*y - b*x = n*c) :
    L*g*C*(r*B*x - s*A*y) = n*r*s*u*d*H := by
  linear_combination -g*C*d*r*s*hz + g*C*s*y*ha - g*C*r*x*hb - n*r*s*d*hc

/-- Integer version of the large-height cutoff for the rounding comparison. -/
theorem rounding_cutoff (n : ℕ) (hn : 15 ≤ n) : (2*n)^3 < 2^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ 2 n]
    have h₁ : 15*n ≤ n^2 := by nlinarith
    have h₂ : 15*n^2 ≤ n^3 := by nlinarith [Nat.mul_le_mul_right (n^2) hn]
    nlinarith

end Beal.TangentSpread
