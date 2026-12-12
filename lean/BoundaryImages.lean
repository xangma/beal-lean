import Mathlib.Tactic

namespace Beal.BoundaryImages

/-- An isogeny of degree n from a rational curve would give an endomorphism
of degree twice a square on it. -/
theorem degree_obstruction (m n : ℕ) (hn : n ≠ 0) : m^2 ≠ 2*n^2 := by
  intro he
  have hf := congrArg (fun x : ℕ => x.factorization 2) he
  rw [Nat.factorization_mul (by decide : (2 : ℕ) ≠ 0) (pow_ne_zero 2 hn),
    Nat.factorization_pow, Nat.factorization_pow, Finsupp.add_apply,
    Finsupp.smul_apply, Finsupp.smul_apply, Nat.prime_two.factorization_self] at hf
  simp only [smul_eq_mul] at hf
  omega

/-- Discriminant and signed product for the original degree-two quotient. -/
theorem quartic {R : Type*} [CommRing R] (u t : R) :
    (4*u)^2 - 4*(2*(u^2+t)) = 8*(u^2-t) ∧
    16*(2*(u^2+t))^2*((4*u)^2 - 4*(2*(u^2+t))) =
      2^9*(u^2+t)^2*(u^2-t) := by
  constructor <;> ring

/-- Both signs use the same Cardano radicals at a square pair. -/
theorem cardano {R : Type*} [CommRing R] (a h x y u v : R)
    (hu : u^3 = a*(x+y)) (hv : v^3 = a*(x-y)) (hprod : u*v = a*h) :
    (-u+v)^3 + 3*a*h*(-u+v) + 2*a*y = 0 ∧
    (-u-v)^3 - 3*a*h*(-u-v) + 2*a*x = 0 := by
  constructor
  · linear_combination -hu + hv + 3*(u-v)*hprod
  · linear_combination -hu - hv - 3*(u+v)*hprod

/-- Both odd coordinates are coprime. At two the depth of x+y is either
one or k-1, where k is the depth of I. -/
theorem even_class (i k j : ℕ) (hi : i % 3 = k % 3)
    (hj : j = 1 ∨ j + 1 = k) : (i+j) % 3 = 0 ↔ k % 3 = 2 := by omega

/-- At an odd prime the depth of x+y is zero or the entire depth of I. -/
theorem odd_class (i k j : ℕ) (hi : i % 3 = k % 3)
    (hj : j = 0 ∨ j = k) : (i+j) % 3 = 0 ↔ k % 3 = 0 := by omega

/-- For the monic 3-division quartic at h=2n, the resolvent of
the pair-products and their sums of roots. -/
theorem resolvent {R : Type*} [CommRing R] (n w s t u v : R)
    (c₂ : u + v - s^2 = 12*n) (c₁ : s*(u-v) = 8*w)
    (c₀ : u*v = -12*n^2) (ht : u+v = t) :
    (t - 4*n)^3 = 64*(8*n^3 + w^2) := by
  have h : (u-v)^2 = t^2 + 48*n^2 := by
    linear_combination (u+v+t)*ht - 4*c₀
  have hs : s^2 = t - 12*n := by linear_combination ht - c₂
  have he : (t - 12*n)*(t^2 + 48*n^2) = (8*w)^2 := by
    rw [← hs, ← h, ← mul_pow, c₁]
  linear_combination he

/-- If 4 divides h, substituting twice a variable in the monic
3-division quartic gives a separable reduction after division by 16. -/
theorem scaled_division {R : Type*} [CommRing R] (a w h t : R) :
    (2*t)^4 + 6*a*(4*h)*(2*t)^2 + 8*a*w*(2*t) - 3*a^2*(4*h)^2 =
    16*(t^4 + 6*a*h*t^2 + a*w*t - 3*a^2*h^2) := by ring

/-- Lift the product congruence one digit once the integer root is 1
modulo the exponent. This also permits a signed root. -/
theorem lift_root (p : ℕ) (a : ℤ) (ha : (p : ℤ) ∣ a-1) :
    (p : ℤ)^2 ∣ a^p-1 := by
  obtain ⟨b,h⟩ := ha
  have step (n : ℕ) : (p : ℤ)^2 ∣ a^n-1-n*(p : ℤ)*b := by
    induction n with
    | zero => simp
    | succ n ih =>
      obtain ⟨t,ht⟩ := ih
      refine ⟨a*t+n*b^2, ?_⟩
      rw [pow_succ, Nat.cast_succ]
      linear_combination a*ht + (1+n*(p : ℤ)*b)*h
  obtain ⟨t,ht⟩ := step p
  exact ⟨t+b, by linear_combination ht⟩

#print axioms degree_obstruction
#print axioms quartic
#print axioms cardano
#print axioms even_class
#print axioms odd_class
#print axioms resolvent
#print axioms scaled_division
#print axioms lift_root

end Beal.BoundaryImages
