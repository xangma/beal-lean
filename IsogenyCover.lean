module

public import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic

/-! Branch cycles of the two covers parametrizing an invariant line in
the mod-11 factors of the (3,5,11) Frey family. A finite slope is x/y;
the point at infinity is `none`. The traces at zero are the two roots of
u²+u−1 in 𝔽₁₁. The common trace at infinity is −1. -/

public section

namespace Beal.IsogenyCover

abbrev F := ZMod 11
abbrev Line := Option F
abbrev LinePair := Line × Line
local instance : Fact (Nat.Prime 11) := ⟨by decide⟩

def atZero (u : F) : Line → Line
  | none => some 0
  | some z => if z+u = 0 then none else some (-(z+u)⁻¹)

def atOne (u : F) : Line → Line
  | none => none
  | some z => some (z-1-u)

def atInfinity : Line → Line
  | none => some 1
  | some z => if z = 0 then none else some (1-z⁻¹)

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

end Beal.IsogenyCover

#print axioms Beal.IsogenyCover.branchCycles
#print axioms Beal.IsogenyCover.pairedTransitivity
#print axioms Beal.IsogenyCover.genera
#print axioms Beal.IsogenyCover.humbertCoordinates
#print axioms Beal.IsogenyCover.gundlachCoordinates
