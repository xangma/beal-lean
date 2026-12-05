import Std

namespace Beal.ShallowSquarePairs

-- Count affine points directly. The constant 4 represents 1/4 modulo 5.
private def traceFive (k j : Int) : Int := Id.run do
  let mut count : Int := 0
  for u in List.range 5 do
    let x : Int := u
    for v in List.range 5 do
      let y : Int := v
      if (y^2 - x*(x^2+k*x+4*j)) % 5 == 0 then
        count := count + 1
  return 5 - count

/-- The discriminant of the marked shallow model with J=4j and I+J=Ck². -/
theorem shallow_discriminant (c k j : Int) :
    16*(c*j)^2*((c*k)^2-4*c*j) = c^3*(c*k^2-4*j)*(4*j)^2 := by grind

/-- The normalized shallow model at 81 - 32 = 49 has a₅ = -2. -/
theorem reference_at_five : traceFive (-7) (-32) = -2 := by decide

/-- The two different odd-square targets with the same even difference. -/
theorem two_square_traces : ∀ k l : Fin 5,
    let v : Int := k.val
    let w : Int := l.val
    v % 5 ≠ 0 → w % 5 ≠ 0 → (v^2-w^2) % 5 ≠ 0 →
      (traceFive v (v^2-w^2), traceFive w (w^2-v^2)) =
        (if v^2 % 5 = 1 then (2,-2) else (-2,2)) := by decide

/-- For J=-32d¹⁰ and good reduction, the only residues matching the reference. -/
theorem surviving_residue : ∀ k d : Fin 5,
    let v : Int := k.val
    let j : Int := -32*(d.val : Int)^10
    j % 5 ≠ 0 → (v^2-j) % 5 ≠ 0 →
      (traceFive v j = -2 ↔ ((-j) % 5 = 2 ∧ v^2 % 5 = 4 ∧ (v^2-j) % 5 = 1)) := by
  decide

/-- Twice the two signed halves in the cubic average identity. -/
theorem cubic_average (i j : Int) :
    (i+j)*(i^2-i*j+j^2) = i^3+j^3 ∧
    4*(i^2-i*j+j^2) - (i+j)^2 = 3*(i-j)^2 := by constructor <;> grind

/-- Cubing in ℤ[√−2] produces the two coordinates used when the height is a cube. -/
theorem cubic_norm (f g : Int) :
    (f*(f^2-6*g^2))^2 + 2*(g*(3*f^2-2*g^2))^2 = (f^2+2*g^2)^3 := by grind

#print axioms shallow_discriminant
#print axioms reference_at_five
#print axioms two_square_traces
#print axioms surviving_residue
#print axioms cubic_average
#print axioms cubic_norm

end Beal.ShallowSquarePairs
