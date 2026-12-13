import Mathlib.Tactic

namespace Beal.MixedTwoDivision

/-- Translate the signed conic into the two signed mixed inputs. -/
theorem signs {R : Type*} [CommRing R] (U V I δ σ : R)
    (he : U - δ*V = σ*I) (hd : δ^2 = 1) :
    δ*σ*I + V = δ*U ∧ -σ*I + U = δ*V := by
  constructor
  · linear_combination -δ*he - V*hd
  · linear_combination he

/-- The minus sign on the radical ratio matters at the sum of squares. -/
theorem ratio {R : Type*} [Field R] (A B ρ δ : R)
    (ha : A ≠ 0) (he : ρ^2 = δ*A*B) (hd : δ^2 = 1) :
    (-ρ/A)^2*A = δ*B ∧ (-ρ/A)^3*A*ρ = -B^2 := by
  constructor
  · field_simp
    linear_combination he
  · have h : ρ^4 = A^2*B^2 := by
      rw [show ρ^4 = (ρ^2)^2 by ring, he, mul_pow, mul_pow, hd]
      ring
    field_simp
    linear_combination -h

/-- The two Cardano triples have the same indexing for all signs. -/
theorem paired_roots {R : Type*} [CommRing R]
    (A B a x y h δ σ ρ m u v : R)
    (hu : u^3 = -a*A*(A*x - ρ*y))
    (hv : v^3 = -a*A*(A*x + ρ*y))
    (hp : u*v = a*A*σ*h) (hm : m^2*A = δ*B)
    (hr : m^3*A*ρ = -B^2) :
    (u+v)^3 - 3*a*A*σ*h*(u+v) + 2*a*A^2*x = 0 ∧
    (m*(u-v))^3 + 3*a*B*δ*σ*h*(m*(u-v)) + 2*a*B^2*y = 0 := by
  constructor
  · linear_combination hu + hv + 3*(u+v)*hp
  · linear_combination m^3*hu - m^3*hv - 3*m^3*(u-v)*hp
        - 3*a*m*σ*h*(u-v)*hm + 2*a*y*hr

/-- Cleared discriminant of the monic cubic with square input b w². -/
theorem discriminant {R : Type*} [CommRing R] (a b h w : R) :
    -4*(3*a*b*h)^3 - 27*(2*a*b^2*w)^2 =
    -108*a^2*b^3*(a*h^3+b*w^2) := by ring

/-- Swapping conjugates and negating m preserves the paired labels. -/
theorem exchange {R : Type*} [CommRing R] (m u v : R) :
    v+u = u+v ∧ -m*(v-u) = m*(u-v) := by constructor <;> ring

/-- At a rational 2-isogeny the neighbor interchanges the square classes. -/
theorem neighbor {R : Type*} [CommRing R] (d c : R) :
    (-2*d)^2-4*(d^2-4*c) = 16*c := by ring

/-- A rational 2-point and quadratic field Q(√-3) give the indicated j. -/
theorem quadratic_j {R : Type*} [CommRing R] (u v c : R)
    (hc : 4*c = u^2 + 3*v^2) :
    u^2 - 4*c = -3*v^2 ∧
    256*(u^2-3*c)^3 * (3*v^2*(u^2+3*v^2)^2) =
      -64*(u^2-9*v^2)^3 * (c^2*(u^2-4*c)) := by
  constructor
  · linear_combination -hc
  · have he : 4*(u^2-3*c) = u^2-9*v^2 := by linear_combination -3*hc
    rw [← he, ← hc, show u^2-4*c = -3*v^2 by linear_combination -hc]
    ring

/-- Nontrivial real unit residue modulo nine for the last odd-cube field. -/
theorem real_unit {R : Type*} [CommRing R] (ρ : R) (hr : ρ^2 = 2) :
    (1+ρ)^8 = 577+408*ρ := by
  have h : (1+ρ)^2 = 3+2*ρ := by linear_combination hr
  have k : (1+ρ)^4 = 17+12*ρ := by
    rw [show 4 = 2*2 by decide, pow_mul, h]
    linear_combination 4*hr
  rw [show 8 = 4*2 by decide, pow_mul, k]
  linear_combination 144*hr

#print axioms signs
#print axioms ratio
#print axioms paired_roots
#print axioms discriminant
#print axioms exchange
#print axioms neighbor
#print axioms quadratic_j
#print axioms real_unit

end Beal.MixedTwoDivision
