import Std

namespace Beal.SquareTargetLevels

variable {R : Type} [Lean.Grind.CommRing R]

/-- Discriminant and c₄ of the first Bennett–Skinner model with I+J=Cz². -/
theorem first_model_invariants (i j c z : R) (hs : i+j = c*z^2) :
    16*(c*j)^2*((2*c*z)^2-4*c*j) = 64*c^3*i*j^2 ∧
    (8*c*z)^2-48*c*j = 16*c*(4*i+j) := by
  have hi : i = c*z^2-j := by grind
  rw [hi]
  constructor <;> grind

/-- At an outside prime the companion's different odd label can be cancelled. -/
theorem companion_root_depth {p e v : Nat} (hc : p.Coprime (2*e)) :
    p ∣ (2*e)*v ↔ p ∣ v :=
  ⟨hc.dvd_of_dvd_mul_left, fun h => Nat.dvd_mul_left_of_dvd h _⟩

/-- Signed addition for the fixed-squarefree-part controls. -/
theorem fixed_square_class_sum (k : R) : (k-1)^2 + 4*k = (k+1)^2 := by grind

private theorem odd_square_residues (a : Nat) (h2 : a % 2 = 1) (h3 : a % 3 ≠ 0) :
    a^2 % 8 = 1 ∧ a^2 % 3 = 1 := by
  have t8 : ∀ x : Fin 8, x.val % 2 = 1 → x.val^2 % 8 = 1 := by decide
  have t3 : ∀ x : Fin 3, x.val ≠ 0 → x.val^2 % 3 = 1 := by decide
  constructor
  · rw [Nat.pow_mod]
    exact t8 ⟨a % 8, by omega⟩ (by change (a % 8) % 2 = 1; omega)
  · rw [Nat.pow_mod]
    exact t3 ⟨a % 3, by omega⟩ h3

/-- In all three height placements, 8|E and two odd squares prime to 3 force
    the even term to be a summand divisible by 3. -/
theorem signed_odd_squares_force_three (a c e : Nat)
    (ha2 : a % 2 = 1) (hc2 : c % 2 = 1) (ha3 : a % 3 ≠ 0) (hc3 : c % 3 ≠ 0)
    (he : 8 ∣ e) (hs : a^2+c^2=e ∨ a^2+e=c^2 ∨ c^2+e=a^2) :
    (a^2+e=c^2 ∨ c^2+e=a^2) ∧ 3 ∣ e := by
  obtain ⟨ha8, haa3⟩ := odd_square_residues a ha2 ha3
  obtain ⟨hc8, hcc3⟩ := odd_square_residues c hc2 hc3
  rcases hs with h | h | h <;> omega

#print axioms first_model_invariants
#print axioms companion_root_depth
#print axioms fixed_square_class_sum
#print axioms signed_odd_squares_force_three

end Beal.SquareTargetLevels
