module
public import QuarticLocalPair
public import QuarticSecond
public import Mathlib.Tactic.NormNum

/-! Dyadic image ranks, compatibility of theta groups, and the paired
companion calculation. See QuarticCompanions.md. -/
public section
namespace Beal.QuarticCompanions

open QuarticSeptic

abbrev localCheck (x y : List ℕ) (d : ℕ) : Prop :=
  dimension 7 x = 0 ∧ dimension 7 y = 0 ∧ dimension 14 (x++y) = 7-d

-- Local rows checked against the exact cubic algebra in the companion replay.
theorem local0 : localCheck [1649152, 1305728, 623744, 1624576, 1055872, 820736, 1657472] [1579136, 1751680, 1702016, 729088, 1099904, 2001920, 758912] 1 := by decide +kernel

theorem local2 : localCheck [3326144, 3749056, 1161920, 2477760, 827584, 618688, 1288896] [3326144, 3749056, 1161920, 2477760, 827584, 618688, 1288896] 0 := by decide +kernel

theorem local4 : localCheck [1322112, 1236480, 783360, 1563776, 660480, 550016, 603776] [1236480, 1501312, 1830400, 603776, 1792640, 579200, 1382528] 1 := by decide +kernel

theorem local6 : localCheck [3473600, 3851456, 165056, 2232000, 38080, 2354880, 4134080] [3473600, 3851456, 165056, 2232000, 38080, 2354880, 4134080] 0 := by decide +kernel

section Theta
variable {F : Type*} [Field F]

/-- Product of sections at distinct roots, clearing the abscissa denominator. -/
theorem sections (x i j k : F) :
    (j-i)*(x-j)+(j-i)*(j-k) = (j-i)*(x-k) := by ring

theorem translate {x y i j k : F} (hx : x ≠ j)
    (h : y^2=(x-i)*(x-j)*(x-k)) :
    (y/(x-j))^2+i+j+k-x-j = j+(j-i)*(j-k)/(x-j) := by
  field_simp
  linear_combination h

def scale (w a b c : F) := 7*w/(a^2*b*c)

theorem thetaProduct {i j p q w a b c : F}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (h : (a*b)^2*(q-p)=7*w*(j-i)) :
    (q-p)*scale w c a b = scale w a b c*scale w b c a*(j-i) := by
  unfold scale
  field_simp
  linear_combination 7*w*h

theorem thetaSquare {i j k p q r w a b c : F}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (h : (a*b)^2*(q-p)=7*w*(j-i))
    (g : (a*c)^2*(r-p)=7*w*(k-i)) :
    (p-q)*(p-r)=(scale w a b c)^2*((i-j)*(i-k)) := by
  unfold scale
  field_simp
  linear_combination (a*c)^2*(r-p)*h + 7*w*(j-i)*g

theorem projective (t N : F) (h2 : (2:F) ≠ 0) :
    2*(N/2*t) = t*N := by field_simp

/-- Identity for the W=95 direction with s²=−95. -/
theorem direction95 (s : F) (hs : s^2= -95) :
    (13+3*s)*(1+s)^7 = 4^7*(13-3*s)*(529+s) := by
  ring_nf
  simp only [show (8:ℕ)=2*4 by decide, show (7:ℕ)=2*3+1 by decide,
    show (6:ℕ)=2*3 by decide, show (5:ℕ)=2*2+1 by decide,
    show (4:ℕ)=2*2 by decide, show (3:ℕ)=2+1 by decide,
    pow_add, pow_mul, hs]
  ring

end Theta

theorem relaxed95 : (23:ℕ)^4 + 95*1^2 = 6^7 ∧ ¬95 ∣ (1:ℕ) := by decide +kernel

/-- The two localization images annihilate one another. The dimension
of the annihilator of the first one in the dual quotient is δ−a. -/
theorem commonBound {e f i a b δ : ℕ} (he : e=i+a) (hf : f=i+b)
    (ha : a ≤ δ) (hb : b ≤ δ-a) (parity : (e+f)%2=δ%2) :
    a+b ≤ δ ∧ (δ-(a+b))%2=0 ∧ e+f ≤ 2*i+δ ∧
    (δ=1 → (e=i ∧ f=i+1) ∨ (f=i ∧ e=i+1)) := by omega

/-- In the matched basis at 95 the first two coordinates carry the
nontrivial alternating block and the last coordinate is the reference. -/
def signBit (x y : Fin 8) : ℕ :=
  ((x.val%2)*(y.val/2%2)+(x.val/2%2)*(y.val%2))%2

theorem detection95 : ∀ x : Fin 8,
    (∀ y : Fin 8, signBit x y=0) ↔ x.val=0 ∨ x.val=4 := by decide +kernel

theorem pair95 : signBit 1 2=1 ∧ ∀ y : Fin 8, signBit 4 y=0 := by decide +kernel

#print axioms thetaProduct
#print axioms thetaSquare
#print axioms local0
#print axioms detection95
end Beal.QuarticCompanions
