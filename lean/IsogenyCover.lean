module

public import Mathlib.Algebra.Field.ZMod
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic

/-! Branch cycles of the invariant-line covers for the (3,5,p) Frey family
at p=11, p=19 and p=31, and genus bounds for projective line covers and covers of
nonzero invariant covectors at p ≥ 13. A finite slope is x/y and infinity is `none`.
The traces at zero satisfy u²+u−1 = 0. In the Euler normalization the
traces at infinity are −1 on the plus system and +1 on the companion. -/

public section

namespace Beal.IsogenyCover

abbrev F := ZMod 11
abbrev Line := Option F
abbrev LinePair := Line × Line
local instance : Fact (Nat.Prime 11) := ⟨by decide⟩

def lineAtZero {k : Type} [Field k] [DecidableEq k] (u : k) : Option k → Option k
  | none => some 0
  | some z => if z+u = 0 then none else some (-(z+u)⁻¹)

def lineAtOne {k : Type} [Field k] (u : k) : Option k → Option k
  | none => none
  | some z => some (z-1-u)

def lineAtInfinity {k : Type} [Field k] [DecidableEq k] : Option k → Option k
  | none => some 1
  | some z => if z = 0 then none else some (1-z⁻¹)

abbrev atZero (u : F) : Line → Line := lineAtZero u
abbrev atOne (u : F) : Line → Line := lineAtOne u
abbrev atInfinity : Line → Line := lineAtInfinity

def fixed {α : Type} [Fintype α] [DecidableEq α] (f : α → α) : ℕ :=
  (Finset.univ.filter fun x => f x = x).card

theorem possibleTraces : ∀ u : F, u^2+u-1 = 0 ↔ u=3 ∨ u=7 := by decide +kernel

theorem branchCycles : ∀ u : F, u=3 ∨ u=7 →
    (∀ x : Line, atZero u (atOne u (atInfinity x)) = x) ∧
    (∀ x : Line, (atZero u)^[5] x = x ∧ (atOne u)^[11] x = x ∧ atInfinity^[3] x = x) ∧
    fixed (atZero u) = 2 ∧ fixed (atOne u) = 1 ∧ fixed atInfinity = 0 := by
  decide +kernel

def zeroPair (p : LinePair) : LinePair := (atZero 3 p.1, atZero 7 p.2)
def onePair (p : LinePair) : LinePair := (atOne 3 p.1, atOne 7 p.2)

-- Apply the word from left to right. It fixes ∞ in the first factor
-- and sends ∞ to 1 in the second.
def word (p : LinePair) : LinePair :=
  [zeroPair, zeroPair, onePair, zeroPair, onePair, onePair, zeroPair, zeroPair].foldl
    (fun x step => step x) p

theorem wordAtInfinity : word (none, none) = (none, some 1) := by decide +kernel

/-- Every entry is the image of (∞,∞) under positive words in the two
branch generators. The first twelve entries have first coordinate ∞. -/
def reached : List LinePair :=
  let start : LinePair := (none, none)
  let exponents := List.range 11
  let row := start :: exponents.map (fun n => onePair^[n] (word start))
  row ++ exponents.flatMap fun n => row.map fun p => onePair^[n] (zeroPair p)

def lineIndex : Line → ℕ
  | none => 11
  | some z => z.val

/-- A certified continuation of the twelve roots around s=0 and s=1.
The flag selects the sign of the real embedding of √5. -/
def sheetsAtZero (positive : Bool) : Fin 12 → Fin 12 :=
  if positive then ![0,1,5,6,3,4,2,10,9,7,11,8] else ![3,0,4,2,1,5,6,9,11,10,8,7]

def sheetsAtOne (positive : Bool) : Fin 12 → Fin 12 :=
  if positive then ![2,0,1,7,6,3,8,5,4,11,9,10] else ![2,0,1,8,5,7,3,4,6,11,9,10]

def sheetToLine (positive : Bool) (i : Fin 12) : Line :=
  let labels : Fin 12 → Fin 12 := if positive then ![6,2,10,3,4,5,9,8,7,1,11,0]
    else ![6,2,10,5,9,7,8,4,3,11,0,1]
  if labels i = 11 then none else some ((labels i).val : F)

/-- The same bijection intertwines both generators. Under s=t/(t-1)
the loop at s=1 acts by the order-three generator at t=∞. -/
theorem freySheetIdentification : ∀ (positive : Bool),
    (∀ z : Line, ∃ i : Fin 12, sheetToLine positive i = z) ∧
    (∀ i j : Fin 12, sheetToLine positive i = sheetToLine positive j → i = j) ∧
    (∀ i : Fin 12,
      sheetToLine positive (sheetsAtZero positive i) =
        atZero (if positive then 3 else 7) (sheetToLine positive i) ∧
      sheetToLine positive (sheetsAtOne positive i) = atInfinity (sheetToLine positive i)) := by
  decide +kernel

-- The 144 pairs have distinct indices 12i+j. Bit k is set exactly when
-- a word reaches the pair with index k.
def recordPair (bits : ℕ) (p : LinePair) : ℕ :=
  bits ||| (1 <<< (12*lineIndex p.1 + lineIndex p.2))

set_option maxRecDepth 8192 in
theorem pairedTransitivity : reached.foldl recordPair 0 = 2^144-1 := by decide +kernel

-- An element of prime order e on d sheets has f fixed points and
-- (d−f)/e other cycles. On ordered pairs the fixed counts multiply.
def cycles (d e f : ℕ) := f + (d-f)/e

theorem genera :
    (cycles 12 5 2, cycles 12 11 1, cycles 12 3 0) = (4,2,4) ∧
    (cycles 144 5 (2*2), cycles 144 11 (1*1), cycles 144 3 0) = (32,14,48) ∧
    (2*(2:ℤ)-2 = 12-4-2-4) ∧ (2*(26:ℤ)-2 = 144-32-14-48) := by decide

/-- For the projective line cover, Riemann–Hurwitz gives 2g−2 on q+1 sheets.
The semisimple generators fix their two eigenlines exactly when split. -/
def projectiveLineCanonicalDegree (p q : ℕ) : ℤ :=
  let d := q + 1
  let semisimple (r : ℕ) := cycles d r (if q % r = 1 then 2 else 0)
  (d : ℤ) - semisimple 5 - cycles d p 1 - semisimple 3

theorem smallProjectiveLineGenera :
    [(13,13^2), (17,17^2), (19,19), (23,23^2), (29,29), (31,31)].map
      (fun pq : ℕ × ℕ => projectiveLineCanonicalDegree pq.1 pq.2) =
    [33,59,4,112,7,6].map (fun g : ℤ => 2*g-2) := by decide

/-- Clearing the denominators in Riemann–Hurwitz bounds the genus at every
larger prime, for both split and inert coefficient primes. -/
theorem largeProjectiveLineGenus {p q g f₅ f₃ : ℤ} (hp : 37 ≤ p) (hq : p ≤ q)
    (h₅ : f₅ ≤ 2) (h₃ : f₃ ≤ 2)
    (hgenus : 15*p*(2*g-2) = (7*p-15)*q - p*(8+12*f₅+10*f₃)) : 8 ≤ g := by
  by_contra! hsmall
  have hdegree : 0 ≤ (7*p-15)*(q-p) := mul_nonneg (by omega) (by omega)
  have hfixed : 0 ≤ p*(44-12*f₅-10*f₃) := mul_nonneg (by omega) (by omega)
  have hupper : 0 ≤ p*(7-g) := mul_nonneg (by omega) (by omega)
  have hgap : 0 < p*(7*p-247) := mul_pos (by omega) (by omega)
  nlinarith only [hgenus, hdegree, hfixed, hupper, hgap]

/-- Riemann–Hurwitz for an orbit of d nonzero covectors. Inertia at 0 and ∞
acts freely with orders 5 and 3. At 1 it fixes f covectors, and the orbit
of its fixed direction contains at least p+1 distinct lines. -/
theorem covectorCoverGenus {p d f g : ℤ} (hp : 13 ≤ p) (hd : 0 < d)
    (hfixed : (p+1)*f ≤ d)
    (hgenus : 15*p*(2*g-2) = (7*p-15)*d - 15*(p-1)*f) : 2 ≤ g := by
  by_contra! hsmall
  have hnonpos : (p+1)*(15*p*(2*g-2)) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by omega)
      (mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega))
  rw [hgenus] at hnonpos
  have hdegree : 0 < p*(7*p-23)*d := mul_pos (mul_pos (by omega) (by omega)) hd
  have hfixedGap : 0 ≤ 15*(p-1)*(d-(p+1)*f) :=
    mul_nonneg (by omega) (sub_nonneg.mpr hfixed)
  nlinarith only [hnonpos, hdegree, hfixedGap]

/-- The two polynomial maps defining the plus quotient and its double cover. -/
theorem companionChebyshev (a b : ℚ) :
    a^3-3*a+2 = (a-1)^2*(a+2) ∧
    b^5-5*b^3+5*b+2 = (b+2)*(b^2-b-1)^2 := by
  constructor <;> ring

/-- The quotient by simultaneous negation has the reciprocal plus sextic. -/
theorem companionQuotient (t s w : ℚ) (h : w^2-(5+t*s^3)*w+5+3*s = 0) :
    (2*w-(5+t*s^3))^2 = t^2*s^6+10*t*s^3-12*s+5 := by
  linear_combination 4*h

/-- Summing the two square roots in the double cover gives the companion sextic. -/
theorem companionPrymEquation (t s w a b : ℚ)
    (hsum : a^2+b^2=t*(5+t*s^3)) (hprod : a*b=t*w) (hw : w^2=5+3*s) :
    27*(a+b)^2 = 27*t*(5+2*w)+t^2*(w^2-5)^3 := by
  rw [hw]
  linear_combination 27*hsum+54*hprod

/-- A repeated root of the companion sextic forces the branch parameter t=1. -/
theorem companionSexticSmooth {k : Type*} [Field k] [CharZero k] (t w : k)
    (h : t*(w^2-5)^3+27*(2*w+5)=0) (h' : 6*t*w*(w^2-5)^2+54=0) : t=1 := by
  have hn : w^2+3*w+1=0 := by
    linear_combination (w*h-(w^2-5)*h'/6)/45
  have hfactor : w*(w^2-5)^2 = -9 := by
    linear_combination (w^3-3*w^2-2*w+9)*hn
  linear_combination -(h'-6*t*hfactor)/54

theorem companionNodalSextic (w : ℚ) :
    (w^2-5)^3+27*(2*w+5) = (w^2+3*w+1)^2*(w^2-6*w+10) := by ring

/-- Removing the square scale from the primitive parameter gives an integral sextic. -/
theorem integralCompanionSextic (a b x t : ℚ) (hb : b ≠ 0) (ht : t ≠ 0)
    (hab : t*a^3 = -b^5) :
    b^6*(((x/b)^2-5)^3+27/t*(2*(x/b)+5)) =
      (x^2-5*b^2)^3-27*a^3*(2*x+5*b) := by
  field_simp
  linear_combination 27*(2*x+5*b)*hab

/-- The trace squared of the geometric word DU⁻¹ separates the projective
systems, even up to an automorphism of the residue field. The two traces at
infinity in the Euler normalization are −1 and +1. -/
theorem companionWordTrace {k : Type*} [Field k] (u : k) (hu : u^2+u-1=0)
    (h8 : (8 : k) ≠ 0) : (2*u+1)^2=5 ∧ (2*u-1)^2≠5 := by
  constructor
  · linear_combination 4*hu
  · intro h
    have he : (8:k)*u=0 := by linear_combination 4*hu-h
    have hz := (mul_eq_zero.mp he).resolve_left h8
    simp [hz] at hu

/-- Pacetti–Villagra Torcomian's Igusa invariants converted to the
weighted Igusa–Clebsch coordinates in Elkies–Kumar, Corollary 15. -/
theorem humbertCoordinates (t : ℚ) (ht : t ≠ 0) :
    let g : ℚ := -3/10
    let h := 27*(t-1)/(3125*t)
    let k := 8000*t^2
    let j₂ := -1200*t^2
    let j₄ := -480000*t^4
    let j₆ := 43520000*t^6+276480000*t^5
    let j₁₀ := 2388787200000*t^8*(t-1)^2
    8*j₂ = k*6*(4*g+1) ∧ 4*j₂^2-96*j₄ = k^2*9*g^2 ∧
    8*j₂^3-160*j₂*j₄-576*j₆ = k^3*9*(4*h+9*g^3+2*g^2) ∧
    4096*j₁₀ = k^5*4*h^2 := by
  dsimp
  constructor
  · ring
  constructor
  · ring
  constructor <;> field_simp [ht] <;> ring

/-- The chosen oriented Hilbert point is defined over ℚ(√5).
Milio–Robert (27) converts its Humbert coordinates to the two
symmetric Gundlach coordinates used in the public level-11 equation. -/
theorem gundlachCoordinates (t : ℚ) (ht : t ≠ 0) (ht₁ : t ≠ 1) :
    let s := t/(t-1)
    let x := 253125*s^2
    let y := 375*s
    let g : ℚ := -3/10
    let h := 27*(t-1)/(3125*t)
    g = -x/(6*y^2) ∧ x^2/y^5 = h ∧
    2*(6250*h^2-4500*g^2*h-1350*g*h-108*h-972*g^5-324*g^4-27*g^3) =
      5*(54/(125*t))^2 := by
  dsimp
  constructor
  · field_simp [ht, sub_ne_zero.mpr ht₁]
    ring
  constructor <;> field_simp [ht, sub_ne_zero.mpr ht₁] <;> ring

/-- The companion sextic t(w²−5)³+27(2w+5) in the same Humbert and
Gundlach coordinates as the plus curve. -/
theorem companionModuliCoordinates (t : ℚ) (ht : t ≠ 0) (ht₁ : t ≠ 1) :
    let s := t/(t-1)
    let x := 1800000*s*(s-1)
    let y := -(4000/3)*s
    let g := -27/(160*t)
    let h := -19683*(t-1)/(25600000*t^3)
    let k := 8000*t^2
    1200*t*(40*t-27) = k*6*(4*g+1) ∧
    16402500*t^2 = k^2*9*g^2 ∧
    360855000*t^3*(688*t-513) = k^3*9*(4*h+9*g^3+2*g^2) ∧
    77484097800000*t^4*(t-1)^2 = k^5*4*h^2 ∧
    g = -x/(6*y^2) ∧ x^2/y^5 = h ∧
    2*(6250*h^2-4500*g^2*h-1350*g*h-108*h-972*g^5-324*g^4-27*g^3) =
      5*(729*(128*t^2-99*t-27)/(512000*t^3))^2 := by
  dsimp
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> field_simp [ht, sub_ne_zero.mpr ht₁] <;> ring

local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

/-- On a fixed line with eigenvalues a,d the quotient character and its
determinant twist have these images in the cubic quotient of the scalars. -/
theorem levelNineteenCubicCharacters : ∀ a d : ZMod 19, a ≠ 0 → d ≠ 0 →
    ((a / d) / (a * d))^6 = d^6 ∧ ((a * d)^2 / d)^6 = (a / d)^12 := by
  decide +kernel

/-- The determinant correspondence on the six-dimensional Prym has square
19. This norm in the deck algebra rescales it to an involution. -/
theorem levelNineteenDeckNorm {R : Type*} [CommRing R] (u : R)
    (h : u^2 + u + 1 = 0) : (5 + 2*u) * (5 + 2*u^2) = 19 := by
  linear_combination (4*u + 6) * h

theorem levelNineteenDescentArithmetic :
    Nat.gcd 1729 2221 = 1 ∧ 663558 % 9 = 6 ∧ 32 % 19 = 13 ∧
    (6 * 16 : ZMod 19) = 1 ∧ (11 : ZMod 19)^6 = 1 := by decide

/-- For a prime away from 5 and 19, q is its residue field size in K.
Only the indicated two rational residue classes match the two possible
Frobenius actions at a prime divisor of the quintic base. -/
theorem levelNineteenQuinticPrimeSupport : ∀ r : Fin 95,
    let a := r.val
    let q := if a % 5 = 1 ∨ a % 5 = 4 then a else a^2
    ((q % 5 = 1 ∧ q % 19 = 1) ∨ (q % 5 = 4 ∧ q % 19 = 18)) ↔
      a = 1 ∨ a = 94 := by decide +kernel

/-- The two elementary unipotent groups generate every determinant-one matrix. -/
theorem detOneOfUnipotents {k : Type*} [Field k]
    (G : Submonoid (Matrix (Fin 2) (Fin 2) k))
    (hu : ∀ t : k, !![1,t;0,1] ∈ G) (hl : ∀ t : k, !![1,0;t,1] ∈ G)
    (a b c d : k) (hd : a*d-b*c = 1) : !![a,b;c,d] ∈ G := by
  have step (a b c d : k) (hc : c ≠ 0) (hd : a*d-b*c = 1) : !![a,b;c,d] ∈ G := by
    have eq : (!![1,(a-1)/c;0,1] : Matrix (Fin 2) (Fin 2) k) *
        !![1,0;c,1] * !![1,(d-1)/c;0,1] = !![a,b;c,d] := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> first | ring1 | linear_combination hd
    rw [← eq]
    exact G.mul_mem (G.mul_mem (hu _) (hl _)) (hu _)
  by_cases hc : c = 0
  · subst c
    have hn : d ≠ 0 := by intro hz; simp [hz] at hd
    have mem := step (a+b) b d d hn (by linear_combination hd)
    have eq : (!![a+b,b;d,d] : Matrix (Fin 2) (Fin 2) k) * !![1,0;-1,1] = !![a,b;0,d] := by
      ext i j
      fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
    rw [← eq]
    exact G.mul_mem mem (hl _)
  · exact step a b c d hc hd

/-- Evaluate a product of the four scalar generators at √5 = w modulo q. -/
def scalarSquareAt (q w : Nat) (d h t k : Fin 2) : Bool :=
  let invTwo := (q+1)/2
  let φ := (1+w)*invTwo % q
  let v := (q-19)^d.val * (q-3)^h.val * (3*w*(9+w)*invTwo)^t.val *
    ((q-3)*(1+5*φ))^k.val % q
  w*w % q == 5 && (List.range q).any (fun z => z*z % q == v)

/-- A scalar in the known four-dimensional group that is square in the six forced
cusp disks is the trivial global squareclass. The exponents refer to D,H,T,κ. -/
theorem levelNineteenPointScalar : ∀ d h t k : Fin 2,
    ([(29,11),(29,18),(41,13),(41,28),(79,20),(79,59)] : List (Nat × Nat)).all
      (fun (q,w) => scalarSquareAt q w d h t k) = true ↔
    d = 0 ∧ h = 0 ∧ t = 0 ∧ k = 0 := by decide +kernel

/-- Equal Frobenius scalars on a perfect dual pair have square q. -/
theorem pairedFrobeniusScalar {k : Type*} [Field k] {q e : k}
    (hq : q ≠ 0) (he : e = 1 ∨ e = q) (hpair : e^2 = q) : q = 1 := by
  rcases he with he | he
  · simpa [he] using hpair.symm
  · subst e
    have h : q * (q - 1) = 0 := by linear_combination hpair
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hq)

/-- Over the residue field, scaling the two quintic twists of the same
curve only requires a fifth root of the ratio of their linear coefficients. -/
theorem levelNineteenQuinticPrimeTwist {k : Type*} [Field k]
    (a x u : k) (h : 2*u^5 = -9*a^2) :
    (u*x)^6 - 54*a^3*(u*x) = u^6*(x^6 + 12*a*x) := by
  linear_combination -6*a*u*x*h

/-- Apply this in the unit group modulo B to transfer the fifth-power
condition from -9 A² / 2 to -9 C / 2 for an actual primitive solution. -/
theorem levelNineteenFifthPowerTransfer {G : Type*} [CommGroup G] (a c : G)
    (h : c^19 = a^3) : (c^4 / a)^5 = c / a^2 := by
  calc
    (c^4 / a)^5 = c^19 * c / (a^3 * a^2) := by
      rw [div_pow, ← pow_mul, ← pow_succ, ← pow_add]
    _ = c / a^2 := by rw [h, mul_div_mul_left_eq_div]

/-- The two elliptic components at a prime of the cubic base differ by
a sixth power, and both descend to the same rational j=0 curve. -/
theorem companionCubicBaseConstants {k : Type*} [CommRing k] (u : k)
    (h : u^2 - u - 1 = 0) :
    (u+2)^3*(5+2*(2*u-1)) = 25*u^6 ∧ (u+2)^3*(5-2*(2*u-1)) = 25 := by
  constructor
  · linear_combination (-25*u^4-25*u^3-46*u^2-44*u-24)*h
  · linear_combination (-4*u^2-21*u-31)*h

/-- At either coefficient prime over 19 the line cover is transitive:
the orbit of ∞ includes 0, and translation from 0 reaches every finite slope. -/
theorem levelNineteenBranchCycles :
    (∀ u : ZMod 19, u^2+u-1 = 0 ↔ u=4 ∨ u=14) ∧
    ∀ u : ZMod 19, u=4 ∨ u=14 →
      (∀ x : Option (ZMod 19), lineAtZero u (lineAtOne u (lineAtInfinity x)) = x ∧
        (lineAtZero u)^[5] x = x ∧ (lineAtOne u)^[19] x = x ∧ lineAtInfinity^[3] x = x) ∧
      fixed (lineAtZero u) = 0 ∧ fixed (lineAtOne u) = 1 ∧
      fixed (lineAtInfinity (k := ZMod 19)) = 2 ∧
      (∀ z : ZMod 19, ∃ n : Fin 19, (lineAtOne u)^[n.val] (lineAtZero u none) = some z) := by
  decide +kernel

theorem levelNineteenGenus :
    (cycles 20 5 0, cycles 20 19 1, cycles 20 3 2) = (4,2,8) ∧
    2*(4:ℤ)-2 = 20-4-2-8 := by decide

/-- The quadratic sign of the determinant of the representatives (x,1) and (1,0). -/
def signedLineEntry : Option (ZMod 19) → Option (ZMod 19) → ℤ
  | none, none => 0
  | none, some _ => 1
  | some _, none => -1
  | some x, some y => if x = y then 0 else if (x-y)^9 = 1 then 1 else -1

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- Acting twice by the square-determinant correspondence on differences of
the two sheets above each line gives minus nineteen times the identity. -/
theorem signedLineSquare : ∀ x y : Option (ZMod 19),
    (∑ z : Option (ZMod 19), signedLineEntry x z * signedLineEntry z y) =
      if x = y then -19 else 0 := by
  decide +kernel

/-- Signed-sheet transport across the branches at 1, infinity and 0
along the real circle, expressed on representatives before taking square scalars. -/
def realOvalTransport31 (u : ZMod 31) (v : ZMod 31 × ZMod 31) : ZMod 31 × ZMod 31 :=
  let atOne (z : ZMod 31 × ZMod 31) := (z.2-z.1, -z.1)
  let atInf (z : ZMod 31 × ZMod 31) := (z.1-(1+u)*z.2, z.2)
  let atZero (z : ZMod 31 × ZMod 31) := (-z.2, z.1+u*z.2)
  atZero^[3] (atInf^[16] (atOne^[2] v))

theorem levelThirtyOneRealOvalSigns :
    realOvalTransport31 18 (1,1) = (18,18) ∧ realOvalTransport31 18 (1,-1) = (19,-19) ∧
    realOvalTransport31 12 (1,1) = (12,12) ∧ realOvalTransport31 12 (1,-1) = (13,-13) ∧
    (18 : ZMod 31)^15 = 1 ∧ (19 : ZMod 31)^15 = 1 ∧
    (12 : ZMod 31)^15 = -1 ∧ (13 : ZMod 31)^15 = -1 := by decide +kernel

def scalar31At {p : ℕ} (w φ : ZMod p) (e : BitVec 4) : ZMod p :=
  let units : List (ZMod p) := [-3, -(φ+2), -31, φ*(6+w)]
  units.zipIdx.foldl (fun acc z => if e.getLsbD z.2 then acc*z.1 else acc) 1

/-- Of the sixteen scalar classes, only κ is positive at the first real place,
negative at the second, and nonsquare at the indicated places above 19 and 79. -/
theorem levelThirtyOneTorsionSquareclass : ∀ e : BitVec 4,
    (let positiveParity := (e.getLsbD 0 != e.getLsbD 1) != e.getLsbD 2
     positiveParity = false ∧ (positiveParity != e.getLsbD 3) = true ∧
       (scalar31At (9 : ZMod 19) 5 e)^9 = -1 ∧ (scalar31At (59 : ZMod 79) 30 e)^39 = -1) ↔
    e = 8 := by decide +kernel

/-- The quadratic character, extended by zero, for the determinant
correspondence on the signed lines at level 31. -/
def sign31 (x : ZMod 31) : ℤ :=
  if x = 0 then 0 else if x ^ 15 = 1 then 1 else -1

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem levelThirtyOneDeterminantSums :
    (∑ x : ZMod 31, sign31 x) = 0 ∧
    (∀ x : ZMod 31, sign31 (-x) = -sign31 x) ∧
    (∀ d : ZMod 31, (∑ x : ZMod 31, sign31 x * sign31 (x + d)) =
      if d = 0 then (30 : ℤ) else -1) := by
  decide +kernel

/-- Coefficients through degree 61 suffice for the genus-two Hasse–Witt
matrix. Each iteration multiplies by the Frey sextic, discarding higher terms. -/
def sexticPower31 (t : ZMod 31) : List (ZMod 31) :=
  (List.range 15).foldl (fun prev _ => (List.range 62).map (fun i =>
    t^2 * prev[i]?.getD 0 +
    (if 3 ≤ i then 10*t * prev[i-3]?.getD 0 else 0) +
    (if 5 ≤ i then -12 * prev[i-5]?.getD 0 else 0) +
    (if 6 ≤ i then 5 * prev[i-6]?.getD 0 else 0))) [1]

def hasse31 (t : ZMod 31) : List (ZMod 31) :=
  let f := sexticPower31 t
  [30,29,61,60].map fun i => f[i]?.getD 0

set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in
theorem levelThirtyOneOrdinarySigns :
    hasse31 2 = [16,0,0,10] ∧ hasse31 10 = [22,0,0,15] ∧
    sign31 16 = 1 ∧ sign31 10 = 1 ∧ sign31 22 = -1 ∧ sign31 15 = -1 := by
  decide +kernel

/-- The four free coefficients of X⁵+aX⁴+bX³+cX²+dX+1 over the binary field. -/
abbrev BinaryQuintic := ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2

/-- First three coefficients after the leading term of (X+1)² f f*. -/
def middleFrobeniusHead : BinaryQuintic → ZMod 2 × ZMod 2 × ZMod 2
  | (a,b,c,d) => (a+d, b+c+a*d+1, b+c+a*c+b*d+a+d)

def quinticLinearFactor : BinaryQuintic → Bool
  | (a,b,c,d) => decide (a+b+c+d = 0)

/-- The two possible quadratic divisors are (X+1)² and X²+X+1. -/
def quinticQuadraticFactor : BinaryQuintic → Bool
  | (a,b,c,d) => decide ((a+b+c+d = 0 ∧ 1+b+d = 0) ∨ (b+c = 0 ∧ 1+a+c+d = 0))

/-- At the two places above 19 neither degree one nor degree two can occur
on both quintics. Complementary divisors give the same result in degrees 4 and 3. -/
theorem levelThirtyOneMiddleFactorTest : ∀ f g : BinaryQuintic,
    let (u,v,w) := middleFrobeniusHead f
    let (i,j,k) := middleFrobeniusHead g
    (u+i, v+u*i+j, w+v*i+u*j+k) = (0,0,1) →
      (quinticLinearFactor f && quinticLinearFactor g) = false ∧
      (quinticQuadraticFactor f && quinticQuadraticFactor g) = false := by
  decide +kernel

/-- The first five signed fibre counts give the Prym trace at degree six by
Newton's identity. It decides which of the two residual Frobenii is scalar. -/
theorem levelThirtyOneDyadicFibres (a b : ℤ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (h : 6 * 424 = (-104 - 93*a - 186*b) + 6*(-114) + 17*62 + 39*27 + 106*(-2) + 255*6) :
    a = 1 ∧ b = 0 ∧ 4138 + 93*a + 186*b = 4231 := by
  omega

/-- Relative factorization of the pointed Prym polynomial under its integral
quadratic multiplication. The two cubic factors have different slopes at two. -/
theorem levelThirtyOneDyadicPrym {R : Type*} [CommRing R] (x u : R) (hu : u^2 - u + 8 = 0) :
    (x^2 + 3*x + 4)^2 * (x^3 + 7 + u) * (x^3 + 8 - u) =
      x^10 + 6*x^9 + 17*x^8 + 39*x^7 + 106*x^6 + 255*x^5 +
      424*x^4 + 624*x^3 + 1088*x^2 + 1536*x + 1024 := by
  linear_combination -(x^2 + 3*x + 4)^2 * hu

/-- The companion translation has the opposite trace for DU. Its fixed
counts together with those of the plus cover give genus 82 for their
connected degree-400 product over the parameter line. -/
theorem levelNineteenCompanionCycles :
    let U := fun (c : ZMod 19) (x : Option (ZMod 19)) => x.map (· + 1 - c)
    let W : Option (ZMod 19) → Option (ZMod 19)
      | none => some (-1)
      | some z => if z = 0 then none else some (-1-z⁻¹)
    (∀ c : ZMod 19, c=4 ∨ c=14 →
      (∀ x, lineAtZero c (U c (W x)) = x ∧ (U c)^[19] x = x ∧ W^[3] x = x) ∧
      fixed (U c) = 1 ∧ fixed W = 2) ∧
    (cycles 400 5 0, cycles 400 19 1, cycles 400 3 4) = (80,22,136) ∧
    2*(82:ℤ)-2 = 400-80-22-136 := by
  decide +kernel

-- Ordered root permutations from the certified loops in verify_cover19_monodromy.py.
def sheets19AtZero (pos : Bool) : Fin 20 → Fin 20 :=
  if pos then ![1,2,19,0,7,17,10,8,18,5,14,13,16,9,12,4,6,11,15,3]
  else ![2,0,19,1,10,11,4,8,5,15,9,14,13,16,7,6,18,12,17,3]

def sheets19AtOne (pos : Bool) : Fin 20 → Fin 20 :=
  if pos then ![19,0,16,4,17,15,5,12,10,7,11,8,9,13,14,6,18,3,2,1]
  else ![1,19,14,17,7,10,11,8,4,5,9,18,12,13,16,3,2,15,6,0]

def line19 (pos : Bool) (i : Fin 20) : Option (ZMod 19) :=
  let labels : Fin 20 → Fin 20 :=
    if pos then ![19,0,14,15,6,10,2,17,9,13,3,7,11,12,8,18,5,4,16,1]
    else ![0,19,4,5,13,3,2,17,11,9,7,10,12,8,15,14,6,16,18,1]
  if labels i = 19 then none else some ((labels i).val : ZMod 19)

theorem levelNineteenSheetIdentification : ∀ pos : Bool,
    (∀ x : Option (ZMod 19), ∃ i : Fin 20, line19 pos i = x) ∧
    (∀ i j : Fin 20, line19 pos i = line19 pos j → i = j) ∧
    (∀ i : Fin 20,
      line19 pos (sheets19AtZero pos i) = lineAtZero (if pos then 4 else 14) (line19 pos i) ∧
      line19 pos (sheets19AtOne pos i) = lineAtInfinity (line19 pos i)) := by
  decide +kernel

local instance : Fact (Nat.Prime 31) := ⟨by decide⟩

-- Ordered sheets and relabelings from the certified continuations in verify_cover31.py.

def sheets31AtZero (pos : Bool) : Fin 32 → Fin 32 :=
  if pos then ![24,26,8,14,7,22,5,11,21,9,10,19,6,3,16,2,20,4,15,17,13,18,23,12,25,1,0,31,29,27,28,30]
  else ![31,0,30,19,20,11,24,14,5,23,22,12,18,9,21,15,16,10,8,13,7,4,6,3,17,26,28,29,27,25,1,2]

def sheets31AtOne (pos : Bool) : Fin 32 → Fin 32 :=
  if pos then ![3,28,1,27,8,16,9,22,18,17,7,24,21,5,14,15,13,6,4,23,11,25,10,26,20,12,19,0,2,30,31,29]
  else ![30,29,3,28,1,10,17,13,24,11,18,14,6,22,9,20,26,12,5,19,25,21,7,16,27,15,23,8,2,4,31,0]

def sheets31Labels (pos : Bool) : Fin 32 → Fin 32 :=
  if pos then ![20,14,19,18,23,27,21,3,5,29,15,28,10,25,6,26,9,17,7,2,8,4,11,16,22,24,30,13,12,1,0,31]
  else ![31,19,18,13,12,11,17,28,2,10,15,4,29,22,24,27,23,21,3,26,9,6,8,7,16,25,5,30,20,14,1,0]

def line31 (pos : Bool) (i : Fin 32) : Option (ZMod 31) :=
  let n := sheets31Labels pos i
  if n = 31 then none else some (n.val : ZMod 31)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem levelThirtyOneSheetIdentification : ∀ pos : Bool,
    (∀ x : Option (ZMod 31), ∃ i : Fin 32, line31 pos i = x) ∧
    (∀ i j : Fin 32, line31 pos i = line31 pos j → i = j) ∧
    (∀ i : Fin 32,
      line31 pos (sheets31AtZero pos i) = lineAtZero (if pos then 18 else 12) (line31 pos i) ∧
      line31 pos (sheets31AtOne pos i) = lineAtInfinity (line31 pos i)) := by
  decide +kernel

/-- With e=(-1)^((A-1)/2), the toric sign at 31 forces e*A square.
The primitive power equation then restricts e*A to the three cube roots of unity. -/
theorem levelThirtyOneToricResidues : ∀ a b e : ZMod 31,
    a ≠ 0 → (e = 1 ∨ e = -1) → a^3+b^5=0 → (∃ z : ZMod 31, z^2=e*a) →
    (e*a = 1 ∨ e*a = 5 ∨ e*a = 25) ∧ b^5 = -e := by
  intro a b e ha he hp hz
  rcases he with rfl | rfl <;> revert ha hp hz <;> revert b a <;> decide +kernel

/-- Three global divisor digits and the normalized cusp tangent.
The columns use symmetric-divisor coordinates 0, 1, 2 and 5. -/
theorem levelThirtyOneCuspTangentMinors :
    (!![4,0,10,0; 3,3,8,9; 3,0,4,0; 0,0,0,10] : Matrix (Fin 4) (Fin 4) (ZMod 11)).det = 9 ∧
    (!![7,7,1,0; 7,4,3,0; 4,6,6,3; 0,0,0,10] : Matrix (Fin 4) (Fin 4) (ZMod 11)).det = 10 := by
  decide +kernel

/-- The first three Taylor coefficients at the width-19 cusp on the
three-dimensional space of pairs of cubics in `verify_cusps19.py`. -/
def levelNineteenCuspJets : Matrix (Fin 3) (Fin 3) (ZMod 1009) :=
  !![967,832,598; 772,158,346; 849,537,924]

theorem levelNineteenCuspJetKernel (v : Fin 3 → ZMod 1009)
    (h : levelNineteenCuspJets.mulVec v = 0) : v = 0 := by
  let B : Matrix (Fin 3) (Fin 3) (ZMod 1009) := !![151,820,934; 542,556,699; 932,509,723]
  have inverse : B * levelNineteenCuspJets = 1 := by decide +kernel
  calc
    v = (1 : Matrix (Fin 3) (Fin 3) (ZMod 1009)).mulVec v := (Matrix.one_mulVec v).symm
    _ = (B * levelNineteenCuspJets).mulVec v := by rw [inverse]
    _ = B.mulVec (levelNineteenCuspJets.mulVec v) := (Matrix.mulVec_mulVec v B _).symm
    _ = 0 := by rw [h, Matrix.mulVec_zero]

/-- The order of any torsion point divides the three good-reduction orders.
Once the cusp jets exclude 6P=0, this implies infinite order. -/
theorem levelNineteenCuspInfiniteOrder {G : Type*} [AddCommGroup G] (P : G)
    (jets : (6 : ℕ) • P ≠ 0)
    (reduction : IsOfFinAddOrder P →
      addOrderOf P ∣ 27720 ∧ addOrderOf P ∣ 13032 ∧ addOrderOf P ∣ 663558) :
    ¬ IsOfFinAddOrder P := by
  intro finite
  obtain ⟨h₁, h₂, h₃⟩ := reduction finite
  have bound := Nat.dvd_gcd (Nat.dvd_gcd h₁ h₂) h₃
  have value : Nat.gcd (Nat.gcd 27720 13032) 663558 = 6 := by decide
  exact jets (addOrderOf_dvd_iff_nsmul_eq_zero.mp (value ▸ bound))

/-- At level 31 the two reductions above 11 bound the global torsion order.
The canonical-section calculation shows that 32 times the cusp difference survives. -/
theorem levelThirtyOneCuspInfiniteOrder {G : Type*} [AddCommGroup G] (D : G)
    (sections : (32 : ℕ) • D ≠ 0)
    (reduction : IsOfFinAddOrder D →
      addOrderOf D ∣ 2108160 ∧ addOrderOf D ∣ 1527712) :
    ¬ IsOfFinAddOrder D := by
  intro finite
  obtain ⟨left, right⟩ := reduction finite
  have bound := Nat.dvd_gcd left right
  have value : Nat.gcd 2108160 1527712 = 32 := by decide
  exact sections (addOrderOf_dvd_iff_nsmul_eq_zero.mp (value ▸ bound))

/-- At the place where √5 reduces to 7, the columns are the first, second
and fourth coordinates of the normalized logarithms of D, H and a point
with leading cusp parameter u. -/
theorem levelNineteenCuspLogDet (u : ZMod 11) :
    (!![1,9,0; 3,1,0; 1,2,2*u] : Matrix (Fin 3) (Fin 3) (ZMod 11)).det = 3*u := by
  rw [Matrix.det_fin_three]
  revert u
  decide +kernel

/-- Any integral lift of the three columns has nonzero determinant. -/
theorem levelNineteenCuspLogIndependent {S : Type*} [CommRing S]
    (ρ : S →+* ZMod 11) (M : Matrix (Fin 3) (Fin 3) S)
    (u : ZMod 11) (hu : u ≠ 0) (h : ρ.mapMatrix M = !![1,9,0; 3,1,0; 1,2,2*u]) :
    M.det ≠ 0 := by
  intro hz
  have hm := ρ.map_det M
  rw [hz, map_zero, h, levelNineteenCuspLogDet] at hm
  exact (mul_ne_zero (by decide : (3 : ZMod 11) ≠ 0) hu) hm.symm

/-! At the unique dyadic prime of Q(√5), write units modulo 8 in the
basis (1,φ), with φ²=φ+1. The scalar test allows the squareclasses of
1 and 1+4φ. Bits index the seven global generators −1,φ,2,3,√5,4+φ,5−φ. -/

abbrev DyadicUnitPair := Fin 8 × Fin 8

def dyadicProduct (a b : DyadicUnitPair) : DyadicUnitPair :=
  (a.1*b.1+a.2*b.2, a.1*b.2+a.2*b.1+a.2*b.2)

def scalarUnitModEight (a : BitVec 7) : DyadicUnitPair :=
  let generators : List DyadicUnitPair := [(7,0),(0,1),(1,0),(3,0),(7,2),(4,1),(5,7)]
  generators.zipIdx.foldl (fun acc item =>
    if a.getLsbD item.2 then dyadicProduct acc item.1 else acc) (1,0)

def isSquareModEight (v : DyadicUnitPair) : Bool :=
  decide (∃ x : DyadicUnitPair, dyadicProduct x x = v)

def allowedDyadicScalar (a : BitVec 7) : Bool :=
  let v := scalarUnitModEight a
  !a.getLsbD 2 && (isSquareModEight v || isSquareModEight (dyadicProduct v (1,4)))

def knownLevelNineteenScalar (e : BitVec 3) : BitVec 7 :=
  (if e.getLsbD 0 then 97 else 0) ^^^ (if e.getLsbD 1 then 9 else 0) ^^^
    (if e.getLsbD 2 then 56 else 0)

/-- The allowed classes are the eight known combinations and their translates by κ. -/
theorem levelNineteenScalarCosets : ∀ a : BitVec 7,
    allowedDyadicScalar a = true ↔ ∃ e : BitVec 3,
      a = knownLevelNineteenScalar e ∨ a = knownLevelNineteenScalar e ^^^ 43 := by
  decide +kernel

/-- Evaluate the seven global generators at either prime over 11. -/
def scalarModEleven (a : BitVec 7) (φ : Fin 11) : Fin 11 :=
  let generators : List (Fin 11) := [-1, φ, 2, 3, 2*φ-1, 4+φ, 5-φ]
  generators.zipIdx.foldl (fun acc item =>
    if a.getLsbD item.2 then acc * item.1 else acc) 1

/-- Among the sixteen scalar candidates, exactly the combinations of D, T, κ
survive the two cusp conditions. The bit for H is zero. -/
theorem levelNineteenCuspScalarCosets : ∀ a : BitVec 7,
    (allowedDyadicScalar a = true ∧ IsSquare (scalarModEleven a 4) ∧
      IsSquare (scalarModEleven a 8)) ↔ ∃ e : BitVec 3, e.getLsbD 1 = false ∧
      (a = knownLevelNineteenScalar e ∨ a = knownLevelNineteenScalar e ^^^ 43) := by
  decide +kernel

/-- An alternating pairing vanishes if its radical and one translate cover the group. -/
theorem alternatingVanishesOnTwoCosets {G A : Type*} [AddCommGroup G] [AddCommGroup A]
    (b : G →+ G →+ A) (P : G → Prop) (g : G)
    (left : ∀ x, P x → ∀ y, b x y = 0) (right : ∀ y, P y → ∀ x, b x y = 0)
    (alt : ∀ x, b x x = 0) (cover : ∀ x, P x ∨ ∃ z, P z ∧ x = z+g) :
    ∀ x y, b x y = 0 := by
  intro x y
  rcases cover x with hx | ⟨u, hu, rfl⟩
  · exact left _ hx _
  rcases cover y with hy | ⟨v, hv, rfl⟩
  · exact right _ hy _
  simp [map_add, left _ hu, right _ hv, alt g]

/-- The dimension formula from the two isogeny sequences, with the known
boundary class in the right radical, has exactly one way to give dimension three. -/
theorem levelNineteenSharpSelmerBound {m r n : ℕ} (row : r ≤ 1) (boundary : r+1 ≤ m)
    (dimensions : n+2*r = m+3) : n = 3 ↔ m = 2 ∧ r = 1 := by omega

/-- At the split place above 29, the quartic section giving profile 101 at 23
has coefficients (1,27,5,24,6). Matching the two highest nonleading
coefficients of two monic quadratics leaves no choice of their linear and
constant coefficients that matches the remaining terms. -/
theorem levelNineteenPrymSectionAt29 : ∀ a b : ZMod 29,
    let c := 27 - a
    let d := 5 - b - a*c
    a*d + b*c ≠ 24 ∨ b*d ≠ 6 := by decide +kernel

/-- In F₄ with φ²=φ+1, multiplying x+yφ by φ gives y+(x+y)φ.
The last two coordinates of a cusp tangent are φλ and λ. Both
coordinates of a reduction image equal b+c(1+φ), for binary b,c. -/
theorem levelNineteenDyadicPrymSeparation : ∀ x y b c : ZMod 2,
    (y, x+y) = (b+c, c) → (x, y) = (b+c, c) →
    x = 0 ∧ y = 0 ∧ b = 0 ∧ c = 0 := by decide +kernel

/-! The level-11 rank certificate bounds the squareclass of the quintic
coordinate by (φ−1) times the products below. A solution reduces to one
of the two cusps at each of the two places above 19, 31 and 59. -/

abbrev Exponents := Fin 2 × Fin 2 × Fin 2

local instance : Fact (Nat.Prime 59) := ⟨by decide⟩

def classMatchesCusp {p : ℕ} [Fact p.Prime] (w : ZMod p) (e : Exponents) (ramified : Bool) :
    Bool := Id.run do
  let φ := (1+w)/2
  let value := (φ-1)*(-3*φ*(3+φ))^e.1.val*(3*w*(3+φ))^e.2.1.val*(-11)^e.2.2.val
  let cusp := if ramified then φ-1 else (-31-17*w)/110
  return value != 0 && cusp != 0 && (List.range p).any (fun y => (y : ZMod p)^2 == value*cusp)

def matchesEitherCusp {p : ℕ} [Fact p.Prime] (w : ZMod p) (e : Exponents) : Bool :=
  classMatchesCusp w e false || classMatchesCusp w e true

theorem sameCuspAboveNineteen : ∀ (e : Exponents) (a b : Bool),
    matchesEitherCusp (6 : ZMod 31) e → matchesEitherCusp (25 : ZMod 31) e →
    matchesEitherCusp (8 : ZMod 59) e → matchesEitherCusp (51 : ZMod 59) e →
    classMatchesCusp (9 : ZMod 19) e a → classMatchesCusp (10 : ZMod 19) e b →
    e.1 = 0 ∧ e.2.1 = 0 ∧ a = b := by decide +kernel

/-- The logarithm columns of the two cusp classes have independent
projections normal to each diagonal pair of cusp tangents. -/
theorem cuspTransversality : ∀ a b : ZMod 19,
    ((a+17*b = 12*(7*a+16*b) ∧ 13*a+9*b = 3*(4*a+15*b)) ∨
     (a+17*b = 6*(7*a+16*b) ∧ 13*a+9*b = 17*(4*a+15*b))) → a=0 ∧ b=0 := by
  decide +kernel

end Beal.IsogenyCover

#print axioms Beal.IsogenyCover.branchCycles
#print axioms Beal.IsogenyCover.pairedTransitivity
#print axioms Beal.IsogenyCover.freySheetIdentification
#print axioms Beal.IsogenyCover.genera
#print axioms Beal.IsogenyCover.smallProjectiveLineGenera
#print axioms Beal.IsogenyCover.largeProjectiveLineGenus
#print axioms Beal.IsogenyCover.covectorCoverGenus
#print axioms Beal.IsogenyCover.companionPrymEquation
#print axioms Beal.IsogenyCover.companionSexticSmooth
#print axioms Beal.IsogenyCover.integralCompanionSextic
#print axioms Beal.IsogenyCover.companionWordTrace
#print axioms Beal.IsogenyCover.levelNineteenBranchCycles
#print axioms Beal.IsogenyCover.levelNineteenGenus
#print axioms Beal.IsogenyCover.signedLineSquare
#print axioms Beal.IsogenyCover.levelThirtyOneDeterminantSums
#print axioms Beal.IsogenyCover.levelThirtyOneRealOvalSigns
#print axioms Beal.IsogenyCover.levelThirtyOneTorsionSquareclass
#print axioms Beal.IsogenyCover.levelThirtyOneOrdinarySigns
#print axioms Beal.IsogenyCover.levelThirtyOneMiddleFactorTest
#print axioms Beal.IsogenyCover.levelThirtyOneDyadicFibres
#print axioms Beal.IsogenyCover.levelThirtyOneDyadicPrym
#print axioms Beal.IsogenyCover.levelNineteenCubicCharacters
#print axioms Beal.IsogenyCover.levelNineteenDeckNorm
#print axioms Beal.IsogenyCover.levelNineteenDescentArithmetic
#print axioms Beal.IsogenyCover.levelNineteenQuinticPrimeSupport
#print axioms Beal.IsogenyCover.detOneOfUnipotents
#print axioms Beal.IsogenyCover.levelNineteenPointScalar
#print axioms Beal.IsogenyCover.pairedFrobeniusScalar
#print axioms Beal.IsogenyCover.levelNineteenQuinticPrimeTwist
#print axioms Beal.IsogenyCover.levelNineteenFifthPowerTransfer
#print axioms Beal.IsogenyCover.companionCubicBaseConstants
#print axioms Beal.IsogenyCover.levelNineteenCompanionCycles
#print axioms Beal.IsogenyCover.levelNineteenSheetIdentification
#print axioms Beal.IsogenyCover.levelNineteenCuspJetKernel
#print axioms Beal.IsogenyCover.levelNineteenCuspLogIndependent
#print axioms Beal.IsogenyCover.levelNineteenScalarCosets
#print axioms Beal.IsogenyCover.levelNineteenCuspScalarCosets
#print axioms Beal.IsogenyCover.alternatingVanishesOnTwoCosets
#print axioms Beal.IsogenyCover.levelNineteenSharpSelmerBound
#print axioms Beal.IsogenyCover.levelNineteenPrymSectionAt29
#print axioms Beal.IsogenyCover.levelNineteenDyadicPrymSeparation
#print axioms Beal.IsogenyCover.levelNineteenCuspInfiniteOrder
#print axioms Beal.IsogenyCover.levelThirtyOneCuspInfiniteOrder
#print axioms Beal.IsogenyCover.humbertCoordinates
#print axioms Beal.IsogenyCover.gundlachCoordinates
#print axioms Beal.IsogenyCover.companionModuliCoordinates
#print axioms Beal.IsogenyCover.sameCuspAboveNineteen
#print axioms Beal.IsogenyCover.cuspTransversality
