import Mathlib.Tactic

namespace Beal.OneRemainder

/-- Any bounded odd companion index r leaves a hyperbolic triple (d,2r,2). -/
theorem reciprocal {r d : ℕ} (hr : 3 ≤ r) (hd : 4 ≤ d) :
    12*(2*(2*r) + 2*d + d*(2*r)) ≤ 11*(d*(2*r)*2) := by
  nlinarith [Nat.mul_le_mul_left d hr, Nat.mul_le_mul_right r hd]

/-- Small square classes of disjoint odd targets when I is even. -/
theorem odd_pair (a b : ZMod 8) (ha : a = 1 ∨ a = 3) (hb : b = 1 ∨ b = 3)
    (h3 : ¬(a = 3 ∧ b = 3)) (hs : a+b = 0 ∨ a-b = 0) :
    a = 1 ∧ b = 1 ∧ a+b ≠ 0 := by
  revert a b
  decide

/-- Norm of Ax + √(δAB) y, retaining both signs. -/
theorem signed_norm {A B x y δ σ I : ℤ}
    (h : A*x^2 - δ*B*y^2 = σ*I) :
    (A*x)^2 - (δ*A*B)*y^2 = A*σ*I := by
  rw [mul_assoc A σ I, ← h]
  ring

/-- The trace and skew trace recovered from the two conjugate forms. -/
theorem conjugate_forms {R : Type*} [CommRing R] (u v : R) :
    (u+v)^2 - (u-v)^2 = 4*u*v := by ring

/-- Reconstruction from the coprime split factors with either height sign. -/
theorem split_forms (h j k : ℤ) :
    (h*(j+k))^2 - (h*(j-k))^2 = 4*h^2*j*k ∧
    (h*(j-k))^2 - (h*(j+k))^2 = -(4*h^2*j*k) := by
  constructor <;> ring

/-- A common rational prime of the parameter pair would divide both
integer traces to depth at least d. -/
theorem primitive_parameter {X y p d : ℕ} (hxy : Nat.Coprime X y)
    (hp : 2 ≤ p) (hd : 4 ≤ d) (hx : p^d ∣ 2*X) (hy : p^d ∣ 2*y) : False := by
  have h := Nat.dvd_gcd hx hy
  rw [Nat.gcd_mul_left, hxy.gcd_eq_one, mul_one] at h
  have hlo : 2^4 ≤ p^d :=
    Nat.le_trans (Nat.pow_le_pow_left hp 4)
      (Nat.pow_le_pow_right (by omega : 0 < p) hd)
  have hhi := Nat.le_of_dvd (by decide : 0 < 2) h
  omega

/-- The exact difference in the control is a whole e-th power. -/
theorem control (u v d a : ℕ) :
    let e := a+2
    let n := d*e
    4 * v^n * (2^a * u^n) = (2*(u*v)^d)^e := by
  dsimp only
  rw [mul_pow 2, ← pow_mul, mul_pow, pow_add 2 a 2]
  ring

#print axioms reciprocal
#print axioms odd_pair
#print axioms signed_norm
#print axioms conjugate_forms
#print axioms split_forms
#print axioms primitive_parameter
#print axioms control

end Beal.OneRemainder
