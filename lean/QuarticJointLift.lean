module
public import QuarticKummer

/-! Joint comparison of the coverings and the tangent factors on the two
septic curves. Arithmetic interpretation is in QuarticJointLift.md. -/
public section
namespace Beal.QuarticJointLift
variable {F : Type*} [Field F]

theorem scales {u W d : F} (hd : d^3+d^2-2*d-1=0)
    (hm : 2-d ≠ 0) (hp : 2+d ≠ 0) :
    let a := (1-d-d^2)*(d^2+2*d-1)
    let e := -7*u/(2-d)
    let f := W*u/(2+d)
    4*e+7*u = -u*a^2 ∧ a^2*f = -W*e := by
  obtain ⟨hg,hh⟩ := QuarticKummer.constants d hd
  dsimp only
  rw [mul_pow,hg]
  constructor
  · field_simp
    linear_combination u*(2+d)*hh
  · field_simp
    linear_combination W*u*hh

theorem commonConic {X D u W e f a v z : F}
    (hu : u ≠ 0) (hw : W ≠ 0) (ha : a ≠ 0) (h7 : (7:F) ≠ 0)
    (h : 4*e+7*u = -u*a^2) (hf : a^2*f = -W*e) (he : z*v^2=X-e*D) :
    z*(v/a)^2 = -X/7-f*(-(4*X+7*u*D)/(7*W*u)) := by
  rw [div_pow,← mul_div_assoc,he]
  field_simp
  linear_combination X*W*h - (4*X+7*u*D)*hf

/-- The sign in the comparison is positive. -/
theorem rootDifference {e f b c a d u W : F} (hu : u ≠ 0)
    (he : 4*e+7*u = -u*a^2) (hf : a^2*f = -W*e)
    (hb : 4*b+7*u = -u*d^2) (hc : d^2*c = -W*b) :
    (a*d)^2*(c-f)=7*W*(b-e) := by
  apply mul_left_cancel₀ hu
  linear_combination -W*b*he + W*e*hb - u*d^2*hf + u*a^2*hc

theorem normEquation {z w e f v t X D : F} (hv : z*v^2=X-e*D)
    (ht : w*t^2=X-f*D) :
    (z*v)^2-z*w*t^2 = z*(f-e)*D := by
  linear_combination z*hv - z*ht

theorem normChange {c d a W : F} (hc : c ≠ 0) (ha : a ≠ 0) (h : a^2*d=7*W*c) :
    c*d*(a/c)^2=7*W ∧ (c/a)^2*(7*W)/c=d := by
  constructor
  · field_simp
    linear_combination h
  · field_simp
    linear_combination -h

theorem productNorm (δ a b c d : F) :
    (a*c+δ*b*d)^2-δ*(a*d+b*c)^2 = (a^2-δ*b^2)*(c^2-δ*d^2) := by ring

theorem tangentNorm {a b δ s : F} (ha : a^2-δ*b^2=s^2) :
    (a+s)^2-δ*b^2=2*(a+s)*s := by linear_combination ha

theorem splitTangent {a b δ s τ : F} (ha : a^2-δ*b^2=s^2) (ht : τ^2=δ) :
    2*(a+s)*(a+τ*b)=(a+τ*b+s)^2 := by
  linear_combination ha - b^2*ht

/-- The product of the two tangents agrees modulo squares with a
function of the conic coordinate and st. -/
theorem paired {a b c d δ s t : F}
    (ha : a^2-δ*b^2=s^2) (hc : c^2-δ*d^2=t^2) :
    (2*(a+s))*(2*(c+t))*(2*(a*c+δ*b*d+s*t)) =
      (2*((a+s)*(c+t)+δ*b*d))^2 := by
  linear_combination 4*(c^2-t^2)*ha + 4*δ*b^2*hc

theorem oddScale {W D C : F} (hw : W ≠ 0) (hd : D ≠ 0)
    (n : ℕ) : ∃ l y : F, W*(l^2*D)=C*y^(2*n+1) ∧ (C ≠ 0 → l ≠ 0) := by
  refine ⟨C*(W*D*C)^n,W*D*C,?_,?_⟩
  · rw [pow_succ _ (2*n), pow_mul]; ring
  · intro hc
    exact mul_ne_zero hc (pow_ne_zero _ (mul_ne_zero (mul_ne_zero hw hd) hc))

/-- The four square factors on either covering use the same conic.
The missing two coordinates over its quotient are recovered from the trace. -/
theorem traceModel {T J W Z u : F} (hw : W ≠ 0) (hu : u ≠ 0) (h7 : (7:F) ≠ 0)
    (hj : J^2=W*(4*Z-T^2)) :
    let X := -7*u*Z
    let D := T^2;
    -X/7=u*Z ∧ -(4*X+7*u*D)/(7*W*u)=(J/W)^2 := by
  dsimp only
  constructor
  · field_simp
  · rw [div_pow,hj]; field_simp; ring

theorem exceptionalSeven {u e a : F} (h : 4*e+7*u = -u*a^2) (h2 : (2:F) ≠ 0) :
    (-7*u/4)-e = u*(a/2)^2 := by
  have h4 : (4:F) ≠ 0 := by rw [show (4:F) = 2^2 by ring]; exact pow_ne_zero _ h2
  field_simp
  linear_combination -4*h

theorem projectiveRatio {X W u D D' l : F} (hx : X ≠ 0) (hl : l ≠ 0)
    (eq : 4*X+7*u*D+7*W*u*D'=0) :
    -7*u*W*(l^2*D')/(l^2*X) = 4+7*u*D/X := by
  field_simp
  linear_combination -eq

/-- In a split local quadratic algebra the two contributions depend only on
the product of the denominators, modulo squares. -/
theorem splitProduct {a b d f δ s t τ n n' m m' : F}
    (ht : τ^2=δ) (ha : a^2-δ*b^2=s^2) (hd : d^2-δ*f^2=t^2)
    (hn : m*(a+τ*b)=n) (hn' : m'*(d+τ*f)=n') :
    (2*(a+s))*(2*(d+t))*(n*n') =
      m*m'*((a+τ*b+s)*(d+τ*f+t))^2 := by
  rw [← hn, ← hn',mul_pow,← splitTangent ha ht,← splitTangent hd ht]
  ring

theorem jointObstruction {p q combined : F} (h : p*q = combined)
    (negative : combined ≠ 1) : p ≠ 1 ∨ q ≠ 1 := by
  by_cases hp : p=1
  · right
    intro hq
    exact negative (by rw [← h,hp,hq,one_mul])
  · exact Or.inl hp

#print axioms traceModel
#print axioms splitProduct
#print axioms commonConic
#print axioms rootDifference
#print axioms paired
end Beal.QuarticJointLift
