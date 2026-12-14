module
public import QuarticDescent
public import Mathlib.LinearAlgebra.Dimension.FreeAndStrongRankCondition
public import Mathlib.LinearAlgebra.Basis.VectorSpace

/-! Second descent and a comparison of two elliptic logarithms in the
ramified completion. See QuarticChabauty.md for the number field inputs. -/
public section
namespace Beal.QuarticChabauty

section Algebra
variable {F : Type*} [Field F]

/-- Twice the bilinear form on the conic, with d*e=5. -/
def polar (d e A B w C D v : F) :=
  2*d*A*C + 5*(A*D+C*B) + 2*e*B*D - 2*w*v

/-- Gram determinant on three isotropic vectors. -/
theorem gram {d e A B C D R S w v t : F} (he : d*e = 5)
    (hp : d*A^2 + 5*A*B + e*B^2 = w^2)
    (hq : d*C^2 + 5*C*D + e*D^2 = v^2)
    (hr : d*R^2 + 5*R*S + e*S^2 = t^2) :
    polar d e A B w C D v * polar d e A B w R S t * polar d e C D v R S t =
    5*(A*(D*t-S*v)-B*(C*t-R*v)+w*(C*S-D*R))^2 := by
  let a := d*A^2 + 5*A*B + e*B^2 - w^2
  let b := d*C^2 + 5*C*D + e*D^2 - v^2
  let c := d*R^2 + 5*R*S + e*S^2 - t^2
  let x := polar d e A B w C D v
  let y := polar d e A B w R S t
  let z := polar d e C D v R S t
  let Δ := A*(D*t-S*v)-B*(C*t-R*v)+w*(C*S-D*R)
  have h : x*y*z + 4*a*b*c - a*z^2 - b*y^2 - c*x^2 = (25-4*d*e)*Δ^2 := by
    unfold x y z a b c Δ polar
    ring
  have ha : a = 0 := sub_eq_zero.mpr hp
  have hb : b = 0 := sub_eq_zero.mpr hq
  have hc : c = 0 := sub_eq_zero.mpr hr
  rw [ha,hb,hc, mul_assoc 4 d e, he] at h
  change x*y*z = 5*Δ^2
  linear_combination h

/-- The two polar factors differ by a change of sign of v. -/
theorem conjugate_polar {d e A B C D w v : F} (he : d*e = 5)
    (hp : d*A^2 + 5*A*B + e*B^2 = w^2)
    (hq : d*C^2 + 5*C*D + e*D^2 = v^2) :
    polar d e A B w C D v * polar d e A B w C D (-v) = 5*(A*D-B*C)^2 := by
  unfold polar
  linear_combination 4*v^2*hp + 4*(d*A^2+5*A*B+e*B^2)*hq - 4*(A*D-B*C)^2*he

/-- Dual equation after clearing the two squared denominators. -/
theorem dual {d e a b c f w v D : F}
    (hp : d*(a^2)^2+5*a^2*(D*b^2)+e*(D*b^2)^2 = w^2)
    (hq : d*(c^2)^2+5*c^2*(D*f^2)+e*(D*f^2)^2 = v^2) :
    polar d e (a^2) (D*b^2) w (c^2) (D*f^2) v * (a*f+c*b)^2 +
    polar d e (a^2) (D*b^2) w (c^2) (D*f^2) (-v) * (a*f-c*b)^2 -
    10*D*(a^2*f^2-c^2*b^2)^2 = 4*(w*c*f-v*a*b)^2 := by
  unfold polar
  linear_combination 4*c^2*f^2*hp + 4*a^2*b^2*hq

theorem slope_difference {W L M π u z y : F} (h : W*L^2 + M^2 = 4*W)
    (hp : π ≠ 0) (hz : L+M*z ≠ 0) (hy : L+M*y ≠ 0) :
    let r := fun a => (M-W*L*a)/(π*(L+M*a))
    5*u*(r z)^2 - 5*u*(r y)^2 =
      (z-y)*(-20*u*W)*(r z+r y)/(π*(L+M*z)*(L+M*y)) := by
  intro r
  have hdiff : r z - r y = -4*W*(z-y)/(π*(L+M*z)*(L+M*y)) := by
    unfold r
    field_simp
    linear_combination (y-z)*h
  rw [show 5*u*(r z)^2 - 5*u*(r y)^2 = 5*u*(r z-r y)*(r z+r y) by ring, hdiff]
  ring

/-- Denominator in the chord formula for the difference of two points. -/
theorem chord {x y X Y a b : F}
    (hp : y^2 = x^3+a*x^2+b*x) (hg : Y^2 = X^3+a*X^2+b*X) :
    (y+Y)^2-(x+X+a)*(x-X)^2 =
    4*Y^2+2*(3*X^2+2*a*X+b)*(x-X) + (x+3*X+a)*(x-X)^2 - (y-Y)^2 := by
  linear_combination 2*hp - 2*hg


/-- Homogeneous form of the elliptic duplication numerator. -/
theorem duplication {x y a b : F} (h : y^2 = x^3 + a*x^2 + b*x) :
    (3*x^2+2*a*x+b)^2 - 4*y^2*(a+2*x) = (x^2-b)^2 := by
  linear_combination -4*(a+2*x)*h

/-- Product of the abscissas of a sum and a difference, with the
fourth power of the input difference cleared. -/
theorem addition {x y X Y a b : F}
    (hp : y^2 = x^3+a*x^2+b*x) (hg : Y^2 = X^3+a*X^2+b*X) :
    ((y+Y)^2-(x+X+a)*(x-X)^2)*((y-Y)^2-(x+X+a)*(x-X)^2) =
    (x*X-b)^2*(x-X)^2 := by
  let T := (x+X+a)*(x-X)^2
  have h : ((y+Y)^2-T)*((y-Y)^2-T) = (y^2+Y^2-T)^2-4*y^2*Y^2 := by ring
  change ((y+Y)^2-T)*((y-Y)^2-T) = _
  rw [h, hp, hg]
  unfold T
  ring

end Algebra

#print axioms gram
#print axioms conjugate_polar
#print axioms dual
#print axioms slope_difference
#print axioms chord

/-- Apply this to the rational span of the global formal logarithms.
No saturation or choice of a generator of the integral group is needed. -/
theorem log_ratio {K : Type*} [Field K] [Algebra ℚ K] (S : Submodule ℚ K)
    [Module.Finite ℚ S] (hr : Module.finrank ℚ S ≤ 1)
    {x y : K} (hx : x ∈ S) (hy : y ∈ S) (hne : y ≠ 0) :
    ∃ c : ℚ, x = algebraMap ℚ K c * y := by
  obtain ⟨v, h⟩ := finrank_le_one_iff.mp hr
  obtain ⟨a, ha⟩ := h ⟨x,hx⟩
  obtain ⟨b, hb⟩ := h ⟨y,hy⟩
  have hb0 : b ≠ 0 := by
    intro h0
    rw [h0, zero_smul] at hb
    exact hne (congrArg Subtype.val hb.symm)
  refine ⟨a/b, ?_⟩
  rw [← Algebra.smul_def]
  have he : (⟨x,hx⟩ : S) = (a/b) • (⟨y,hy⟩ : S) := by
    rw [← ha, ← hb, smul_smul, div_mul_cancel₀ _ hb0]
  exact congrArg Subtype.val he

#print axioms log_ratio
#print axioms addition
#print axioms duplication

/-- First order terms in the chord calculation modulo the square of the
maximal ideal. Here l, m, h include the slope difference as a factor. -/
theorem first_order {R : Type*} [CommRing R] {l m h : R}
    (hl : l^2 = 0) (hm : m^2 = 0) (hh : h^2 = 0)
    (hlm : l*m = 0) (hlh : l*h = 0) (hmh : m*h = 0) :
    (2+m-l)^2 = 4*(1+m)^4*(1+h)*(1-l-3*m-h) := by
  have e : (1+m)^4 = 1+4*m := by linear_combination (m^2+4*m+6)*hm
  rw [e]
  have f : (1+4*m)*(1+h) = 1+4*m+h := by linear_combination 4*hmh
  rw [mul_assoc 4, f]
  linear_combination hl + 49*hm + 4*hh + 14*hlm + 4*hlh + 28*hmh

/-- Each coordinate tuple represents a cubic polynomial in the local
power basis. The three reduction vectors represent powers 4, 5, 6. -/
structure V where
  a : ℕ
  b : ℕ
  c : ℕ
  d : ℕ
deriving DecidableEq

structure Chart where
  p : ℕ
  r4 : V
  r5 : V
  r6 : V

namespace V
def modN (x : V) (m : ℕ) : V := ⟨x.a%m,x.b%m,x.c%m,x.d%m⟩
def divN (x : V) (m : ℕ) : V := ⟨x.a/m,x.b/m,x.c/m,x.d/m⟩
def scale (x : V) (k : ℕ) : V := ⟨x.a*k,x.b*k,x.c*k,x.d*k⟩
def plus (x y : V) : V := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d⟩
def minus (x y : V) (m : ℕ) := (x.plus (y.scale (m-1))).modN m
end V

def mul (r : Chart) (x y : V) : V :=
  let lo : V := ⟨x.a*y.a, x.a*y.b+x.b*y.a, x.a*y.c+x.b*y.b+x.c*y.a,
    x.a*y.d+x.b*y.c+x.c*y.b+x.d*y.a⟩
  let t := lo.plus (r.r4.scale (x.b*y.d+x.c*y.c+x.d*y.b))
  let u := t.plus (r.r5.scale (x.c*y.d+x.d*y.c))
  (u.plus (r.r6.scale (x.d*y.d))).modN (r.p^2)

/-- Projective x-coordinate doubling and differential addition. -/
def dbl (r : Chart) (D : V) (P : V × V) : V × V :=
  let x := mul r P.1 P.1
  let z := (mul r (mul r D D) (mul r P.2 P.2)).scale 5
  let t := mul r P.1 P.2
  let a := x.minus z (r.p^2)
  (mul r a a, mul r (t.scale 4) ((x.plus z).minus ((mul r D t).scale 10) (r.p^2)))

def addX (r : Chart) (D x : V) (P Q : V × V) : V × V :=
  let a := (mul r P.1 Q.1).minus
    ((mul r (mul r D D) (mul r P.2 Q.2)).scale 5) (r.p^2)
  let b := (mul r P.1 Q.2).minus (mul r Q.1 P.2) (r.p^2)
  (mul r a a, mul r x (mul r b b))

def ladder (r : Chart) (D x : V) (bits : List Bool) : V × V :=
  let P : V × V := (x,⟨1,0,0,0⟩)
  let step := fun (s : (V × V) × (V × V)) (b : Bool) =>
    let a := addX r D x s.1 s.2
    if b then (a,dbl r D s.2) else (dbl r D s.1,a)
  (bits.foldl step (P,dbl r D P)).1

def zeroV : V := ⟨0,0,0,0⟩

/-- In the local ring mod p the maximal ideal has square zero. Check
the two valuations, the unit quotient B, and independence modulo constants. -/
def verify (r : Chart) (D x A H B C : V) (bits : List Bool) : Bool :=
  let p := r.p
  let (s,t) := ladder r D x bits
  let z := t.divN p
  (mul r s s).modN p != zeroV && t.modN p == zeroV &&
    (mul r z z).modN p != zeroV && (mul r B z).modN p == (mul r A s).modN p &&
    (mul r B H).modN p == C &&
    (List.range p).all fun i => (B.b+C.b*i)%p != 0 || (B.c+C.c*i)%p != 0

set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

theorem local7 : verify
    ⟨7, ⟨5,16,18,10⟩, ⟨1,18,0,20⟩, ⟨2,27,35,4⟩⟩
    ⟨23,15,39,45⟩ ⟨5,23,21,39⟩ ⟨2,6,6,1⟩ ⟨1,2,2,2⟩
    ⟨4,2,6,3⟩ ⟨4,1,1,1⟩ [true,true,true,false] = true := by
  decide +kernel

theorem local111 : verify
    ⟨37, ⟨114,239,423,103⟩, ⟨790,89,0,80⟩, ⟨906,744,1073,26⟩⟩
    ⟨726,533,153,1139⟩ ⟨844,474,852,649⟩ ⟨8,32,5,28⟩ ⟨15,22,25,14⟩
    ⟨33,2,22,5⟩ ⟨13,24,34,22⟩ [false,true,false,false,true,false] = true := by
  decide +kernel

#print axioms first_order
#print axioms local7
#print axioms local111

-- Coordinates multiplied by the common denominator, as in the replay.
theorem point7 {F : Type*} [Field F] (x : F) (hg : x^5 - 20*x^3 + 80*x + 48 = 0) :
    let X := -105*x^4 - 301*x^3 + 1246*x^2 + 3528*x + 1708
    let Y := -3654*x^4 - 10528*x^3 + 43064*x^2 + 124208*x + 61936
    let D := -7*x^4 - 7*x^3 + 98*x^2 + 56*x - 28
    4*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (411600*x^7 + 4884320*x^6 + 13061440*x^5 - 48146224*x^4 - 251594224*x^3 - 174377280*x^2 + 271721856*x + 198709504) * hg

theorem point111 {F : Type*} [Field F] (x : F) (hg : x^5 - 80*x^3 + 1280*x + 1948 = 0) :
    let X := 35742*x^4 - 284271*x^3 - 579642*x^2 + 4599951*x + 8648787
    let Y := -138122850*x^4 + 1102597410*x^3 + 2244959460*x^2 - 17917227060*x - 33691241700
    let D := 222*x^4 + 1443*x^3 - 7326*x^2 - 51171*x - 64935
    15*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (-42832846230048*x^7 + 1062738062663472*x^6 - 10168242982803792*x^5 + 57897053114437440*x^4 - 108253635625396980*x^3 - 1045814638841314344*x^2 + 3211663387723214796*x + 8383367258743374864) * hg

/-- A necessary scalar congruence contradicts independence of the
two nonconstant columns over the prime field. -/
theorem scalar_obstruction {F : Type*} [Field F] {a b c d : F}
    (h : a*d ≠ b*c) (z : F) (h₁ : a+c*z = 0) (h₂ : b+d*z = 0) : False := by
  apply h
  linear_combination d*h₁ - c*h₂

/-- The sign masks in a row multiply by XOR. A nonzero result excludes
the class and its translate by the class of the two-torsion point. -/
def remaining (n : ℕ) (rows : List ℕ) (torsion : ℕ)
    (tests : List (ℕ × List ℕ)) : List ℕ :=
  (QuarticDescent.survivors n rows).filter fun x =>
    tests.all fun (d, values) =>
      (x != d && x != (d ^^^ torsion)) || values.foldl (· ^^^ ·) 0 == 0

theorem second7 :
    remaining 8 [7,75,64,96,218] 131
      [(14,[6,3,3,0]),(19,[5,3,3,0]),(29,[3,0,0,0])] = [0,131] := by
  decide +kernel

theorem second111 :
    remaining 9 [209,119,64,128,224,363] 262
      [(14,[0,3,5,0,0]),(23,[3,6,0,0,0]),(25,[3,5,5,0,0])] = [0,262] := by
  decide +kernel

#print axioms second7
#print axioms second111

/-- The rank-one index bound after the second descent. -/
theorem rank_one {r h k : ℕ} (index : 2^(r+2) = h*k)
    (hh : h ≤ 4) (hk : k ≤ 2) : r ≤ 1 :=
  QuarticDescent.rank_bound index hh hk (by decide)

/-- The two possible primitive ratios both require a square equal to five. -/
theorem no_ratio {V Y b : ℕ} (h : 5*Y = b*V^2)
    (cop : Nat.Coprime V Y) (hb : b = 1 ∨ b = 3) : False := by
  have dv : V^2 ∣ 5 := (cop.pow_left 2).dvd_of_dvd_mul_right
    (show V^2 ∣ 5*Y by rw [h]; exact dvd_mul_left _ _)
  have hv : V^2 ≤ 5 := Nat.le_of_dvd (by decide) dv
  have hv' : V < 3 := by
    by_contra! hge
    have h9 : 3^2 ≤ V^2 := Nat.pow_le_pow_left hge 2
    omega
  have hsmall : V = 0 ∨ V = 1 ∨ V = 2 := by omega
  rcases hsmall with rfl | rfl | rfl <;> rcases hb with rfl | rfl <;> norm_num at dv <;> norm_num at h
  omega

theorem ratio7 {F : Type*} [Field F] {s : F} (hs : s^2 = -7) :
    (3-s)*(1-s)^5 = 128*(5-s) := by
  linear_combination (s^4 - 8*s^3 + 18*s^2 + 16*s - 91)*hs

theorem ratio111 {F : Type*} [Field F] {s : F} (hs : s^2 = -111) :
    (106097-7305*s)*(5-3*s)^5 = 137438953472*(5-3*s) := by
  linear_combination (1775115*s^4 - 40574196*s^3 + 67117410*s^2 + 3705399756*s - 6187956885)*hs

#print axioms point7
#print axioms point111
#print axioms no_ratio

end Beal.QuarticChabauty
