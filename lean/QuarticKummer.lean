module
public import QuarticSeptic
public import Mathlib.Algebra.Order.Ring.Basic

/-! Root factors and local models for the two septic quotients. -/
public section
namespace Beal.QuarticKummer
variable {F : Type*} [Field F]

theorem pair (b c ζ η : F) (h : ζ*η = 1) :
    (ζ*b+η*c)*(η*b+ζ*c) = (b+c)^2-(2-(ζ^2+η^2))*(b*c) := by
  linear_combination (b^2+c^2)*h

theorem constants (d : F) (hd : d^3+d^2-2*d-1=0) :
    (1-d-d^2)^2 = 2+d ∧ (2-d)*(d^2+2*d-1)^2 = 7 := by
  constructor
  · linear_combination (d+1)*hd
  · linear_combination ((2-d)*(d+3)-1)*hd

/-- T is the unscaled trace. S is r_i r_{-i} and V is u_i u_{-i}.
Both multipliers of u V are explicit squares in the cubic splitting field. -/
theorem both {d T Z W J u V S : F}
    (hd : d^3+d^2-2*d-1=0) (hm : 2-d ≠ 0) (hp : 2+d ≠ 0)
    (h2 : (2:F) ≠ 0) (ht : T ≠ 0) (hh : 4*Z-T^2 ≠ 0)
    (hj : J^2 = W*(4*Z-T^2))
    (hpair : 4*(T^2-(2-d)*Z) = V*S^2) :
    -7*u*Z/T^2 - (-7*u/(2-d)) =
      u*V*((d^2+2*d-1)*S/(2*T))^2 ∧
    W*u*Z/(4*Z-T^2) - W*u/(2+d) =
      u*V*(J*S/(2*(1-d-d^2)*(4*Z-T^2)))^2 := by
  obtain ⟨hg,hk⟩ := constants d hd
  have hn : 1-d-d^2 ≠ 0 := by
    intro h
    rw [h,zero_pow (by decide)] at hg
    exact hp hg.symm
  constructor
  · field_simp
    linear_combination -u*V*S^2*hk + 7*u*hpair
  · rw [div_pow, mul_pow J, mul_pow _ (4*Z-T^2), mul_pow (2:F), hg, hj]
    generalize he : 4*Z-T^2 = H at hh ⊢
    field_simp
    rw [← he]
    linear_combination W*u*hpair

/-- Solve simultaneously for the two split components at a local place.
Use v=b/β^k and w=cβ^k in the ground field. -/
theorem splitModel {s : F} (h2 : (2:F) ≠ 0) (hs : s ≠ 0) (v w : F) :
    ∃ A B : F, A+s*B=v ∧ A-s*B=w := by
  refine ⟨(v+w)/2,(v-w)/(2*s),?_,?_⟩ <;> field_simp <;> ring

theorem dyadic {π : F} (hπ : π^7=2) (hne : π ≠ 0) (q : F) :
    2*(π+q/π) = π^8*(1+q/π^2) := by
  rw [pow_succ π 7,hπ]
  field_simp

/-- From one local trace direction construct points on both curves,
with the same prescribed root-factor class. The norm is that of 2T. -/
theorem realize {d T Z W J u V S r N : F}
    (hd : d^3+d^2-2*d-1=0) (hm : 2-d ≠ 0) (hp : 2+d ≠ 0)
    (h2 : (2:F) ≠ 0) (ht : T ≠ 0) (hh : 4*Z-T^2 ≠ 0)
    (hj : J^2 = W*(4*Z-T^2)) (hn : J ≠ 0)
    (hpair : 4*(T^2-(2-d)*Z) = V*S^2) (hr : 2*T = u*r^2)
    (hN : (2*T)^7-7*(4*Z)*(2*T)^5+14*(4*Z)^2*(2*T)^3-7*(4*Z)^3*(2*T) = N^2) :
    let x := -7*u*Z/T^2
    let y := W*u*Z/(4*Z-T^2)
    (∃ a b : F, a^2 = QuarticSeptic.direct u x ∧ b^2 = QuarticSeptic.reverse (W*u) y) ∧
    ∃ a b : F, x-(-7*u/(2-d)) = u*V*a^2 ∧ y-W*u/(2+d) = u*V*b^2 := by
  have hk : (2*J)^2 = W*(4*(4*Z)-(2*T)^2) := by linear_combination 4*hj
  have he := QuarticSeptic.maps (mul_ne_zero h2 ht) hr hk (mul_ne_zero h2 hn) hN
  have hx : -7*u*(4*Z)/(2*T)^2 = -7*u*Z/T^2 := by field_simp; ring
  have hw : W ≠ 0 := by
    intro e
    rw [e,zero_mul] at hj
    exact (pow_ne_zero 2 hn) hj
  have hy : u*W^2*(4*Z)/(2*J)^2 = W*u*Z/(4*Z-T^2) := by
    rw [mul_pow,hj]
    field_simp; ring
  rw [hx,hy] at he
  exact ⟨⟨_,_,he⟩,⟨_,_,both hd hm hp h2 ht hh hj hpair⟩⟩

theorem norm (u a b c d e f : F) :
    (u*a*b)*(u*c*d)*(u*e*f) = u^2*(u*a*b*c*d*e*f) := by ring

/-- Any two coprime power conditions of the indicated degrees on just
one nonzero element can be combined, with the original representatives. -/
theorem combine {W C H : F} (hc : C ≠ 0) (hh : H ≠ 0) (n : ℕ) :
    ((∃ y, H = W*y^2) ∧ (∃ z, H = C*z^(2*n+1))) ↔
    ∃ h, H = W^(2*n+1)/C^(2*n) * h^(2*(2*n+1)) := by
  constructor
  · rintro ⟨⟨y,hy⟩,⟨z,hz⟩⟩
    have hzn : z ≠ 0 := by
      intro e
      simp [e] at hz
      exact hh hz
    refine ⟨y/z^n, ?_⟩
    rw [div_pow, ← pow_mul, show n*(2*(2*n+1))=(2*n+1)*(2*n) by ring,
      pow_mul z, pow_mul y]
    field_simp
    rw [← mul_pow, ← hy, mul_assoc, ← mul_pow, ← hz, pow_succ, mul_comm H]
  · rintro ⟨h,e⟩
    constructor
    · refine ⟨(W/C)^n*h^(2*n+1), ?_⟩
      rw [e,mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm n 2,
        Nat.mul_comm (2*n+1) 2,div_pow,pow_succ W]
      ring
    · refine ⟨(W/C)*h^2, ?_⟩
      rw [e,mul_pow, ← pow_mul,div_pow,pow_succ C]
      field_simp

theorem negative [LinearOrder F] [IsStrictOrderedRing F] {u a b : F} (hu : u < 0) (ha : a < 0) (hb : b < 0) (w : F) :
    u*(a*b) ≠ w^2 :=
  ne_of_lt ((mul_neg_of_neg_of_pos hu (mul_pos_of_neg_of_neg ha hb)).trans_le (sq_nonneg w))

#print axioms realize
#print axioms both
#print axioms combine
end Beal.QuarticKummer
