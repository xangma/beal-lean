import Mathlib.Tactic.Ring

namespace Beal.SignedHalfCurves

variable {R : Type*} [CommRing R]

/-- Write T for the signed root difference. Its full depth is visible in both cubics. -/
theorem opposite_cubics (x a T : R) :
    x * (x-a) * (x+(T-a)) = x * (x-a)^2 + T*x*(x-a) ∧
    x * (x-a) * (x-(T-a)) = x^3-a^2*x - T*x*(x-a) := by
  constructor <;> ring

/-- Invariants on the good curve, with signed inputs a and b=a-T. -/
theorem opposite_c6 (a T : R) :
    -64*((a-T)-a)^3 - 288*a*(a-T)*((a-T)-a) =
      32*T*(3*a-2*T)*(3*a-T) := by ring

theorem discriminant_identity (a b : R) :
    (16*(a^2+a*b+b^2))^3 - (-32*(b-a)*(a+2*b)*(2*a+b))^2 =
      1728*(16*(a*b*(a+b))^2) := by ring

/-- The integral model after x=4X, y=8Y+4X, with denominators cleared. -/
theorem dyadic_model (x y a b : R) :
    (8*y+4*x)^2 - (4*x)*(4*x-a)*(4*x+b) =
      4*(16*(y^2+x*y-x^3)-4*(b-a-1)*x^2+a*b*x) := by ring

/-- The even half in the fixed-square-class control can always be made a cube. -/
theorem control_cube_depth (e : ℕ) (he : e % 3 ≠ 0) :
    ∃ j k : ℕ, (j = 1 ∨ j = 5) ∧ j*e = 2 + 3*k := by
  by_cases h : e % 3 = 2
  · exact ⟨1, e/3, Or.inl rfl, by omega⟩
  · exact ⟨5, 5*(e/3)+1, Or.inr rfl, by omega⟩

end Beal.SignedHalfCurves
