module
public import QuarticJointLift
public import Mathlib.Tactic.Linarith
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Fintype.Card

/-! Arithmetic for comparing the two local images. The valuation
and Kummer interpretations are in QuarticLocalPair.md. -/
public section
namespace Beal.QuarticLocalPair

section Cubic
variable {F : Type*} [Field F]

def f (x : F) := x^3+14*x^2+49*x+49

theorem normalization (u x : F) :
    QuarticSeptic.direct u (u*x)=u^3*f x := by
  unfold f QuarticSeptic.direct
  ring

theorem squareRatio {x u W : F} (hu : u ≠ 0) (hw : W ≠ 0)
    (h7 : (7:F) ≠ 0) :
    -(4*(u*x)+7*u)/(7*W*u) = -(1+4*x/7)/W := by
  field_simp
  ring

theorem expansion (l : F) :
    f (1+l) = 113+80*l+17*l^2+l^3 := by unfold f; ring

theorem localSquare {l k w : F} (hp : (k+(1+l))^2=(1+w)*f (1+l)) :
    k^2+2*(1+l)*k = 112+78*l+16*l^2+l^3+w*f (1+l) := by
  rw [expansion] at hp ⊢
  linear_combination hp

theorem translate {x z y t U X : F} (hp : y^2=U*f x) (hq : t^2=U*f z)
    (h : U*(x-z)^2*(X+14+x+z)=(y-t)^2) :
    U*(x-z)^2*X =
    U*(z*x^2+(z^2+28*z+49)*x+49*z+98)-2*y*t := by
  unfold f at hp hq
  linear_combination h + hp + hq

theorem abscissaDifference {l m y t U : F} (hp : y^2=U*f (1+l))
    (hq : t^2=U*f (1+m)) :
    (y-t)*(y+t)=U*(l-m)*(80+17*(l+m)+l^2+l*m+m^2) := by
  rw [expansion] at hp hq
  linear_combination hp - hq

theorem rootDifference {a b u w : F} (ha : 2-a ≠ 0) (hb : 2-b ≠ 0)
    (hc : 2+a ≠ 0) (hd : 2+b ≠ 0) :
    (-7*u/(2-a)-(-7*u/(2-b)))*(2-a)*(2-b)= -7*u*(a-b) ∧
    (w*u/(2+a)-w*u/(2+b))*(2+a)*(2+b)= -w*u*(a-b) := by
  constructor <;> field_simp <;> ring

end Cubic

/-- Possible low valuations of k²+2(1+l)k. The zero case has valuation
at least 14 and can use any order ≥ 14 in this predicate. -/
def lowSquare (a : ℕ) := a < 14 → ∃ b : ℕ, a=2*b

theorem nonsquare (a : ℕ) (h : a=3 ∨ a=5 ∨ a=9 ∨ a=11) :
    ¬lowSquare a := by
  intro e
  obtain ⟨b,hb⟩ := e (by omega)
  omega

/-- For z=0,4 and the indicated orders of l, the order of the
error before cancellation at orders 2 and 5. -/
theorem lowOrders (r w : ℕ) (hr : r=1 ∨ r=3 ∨ r=4) (hw : 12 ≤ w) :
    ¬lowSquare (min 28 (min (7+r) (min (16+2*r) (min (3*r) w)))) := by
  apply nonsquare
  omega

theorem oddClasses (r : ℕ) (hr : 1 ≤ r) :
    ¬lowSquare (min 28 (min (7+r) (min (16+2*r) (min (3*r) 5)))) := by
  apply nonsquare
  omega

/-- If the sum of two unit ordinates has order r, the difference has
order r below 7, strictly more than 7 at 7 and exactly 7 above 7. -/
def compatible (r b : ℕ) :=
  (r < 7 → b=r) ∧ (r=7 → 7 < b) ∧ (7 < r → b=7)

/-- The order of the cubic divided difference in a common residue class
cannot equal the order required by a unit abscissa of P−Q. -/
theorem chord (r b : ℕ)
    (h : (r=4 ∧ 4<b) ∨ (4<r ∧ b=4) ∨ (r=7 ∧ b=7) ∨ (7<r ∧ 7<b)) :
    ¬compatible r b := by
  unfold compatible
  omega

theorem lastDigits (α β ε κ : ℕ) (hb : β ≤ 1)
    (e : κ % 2 = (α+ε)%2) (e' : κ % 2 = β%2) :
    β = (α+ε)%2 := by omega

/-- A common subspace cut out by a localization into a space with at most
2^d obstruction values. The supplied map labels cosets injectively. -/
theorem loss {Q T : Type*} [Fintype Q] [Fintype T] (g : Q → T)
    (hg : Function.Injective g) {n d : ℕ} (hQ : Fintype.card Q=2^n)
    (hT : Fintype.card T ≤ 2^d) : n ≤ d := by
  have h := Fintype.card_le_of_injective g hg
  rw [hQ] at h
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (h.trans hT)

/-- A one-dimensional space over F₂ has just zero and its generator. -/
theorem noCompanion {V : Type*} [Zero V] (z : V)
    (h : ∀ v : V, v=0 ∨ v=z) (P Q : V → V → ℤ)
    (pz : P z 0=1) (qz : Q z 0=1) (pp : P z z=1) (qq : Q z z=1) :
    ∀ v, P z v * Q z v=1 := by
  intro v
  rcases h v with rfl | rfl <;> simp_all

#print axioms translate
#print axioms chord
#print axioms loss
end Beal.QuarticLocalPair
