module

public import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic

/-! The 27 nonzero singular vectors of the six-dimensional minus-type space over
𝔽₂ carry 45 totally singular triples. A function on the points has zero sum on
every triple exactly when it is the restriction of a binary linear functional. -/

public section

namespace Beal.MiddleIncidence19

abbrev V := BitVec 6

private def quadraticValue (x : V) : Bool :=
  let b := x.getLsbD
  (b 0 && b 1) ^^ (b 2 && b 3) ^^ b 4 ^^ (b 4 && b 5) ^^ b 5

def singular (x : V) : Bool := x != 0 && !(quadraticValue x)

private def dotBits (x y : V) : ℕ → Bool
  | 0 => false
  | n+1 => dotBits x y n ^^ (x.getLsbD n && y.getLsbD n)

def dot (x y : V) : Bool := dotBits x y 6

/-- Every hyperplane contains at least eleven of the 27 singular points.
At 3 inertia fixes only three, so its fixed subspace has dimension at most four. -/
theorem hyperplaneSingularPoints : ∀ mask : V,
    11 ≤ (List.range 64).countP (fun i =>
      let x := BitVec.ofNat 6 i
      singular x && !(dot mask x)) := by
  decide +kernel

/-- Upper bounds for the number of negative degree-one signs on the fixed
point sets of sizes 3, 9 and 27, using one representative per orbit. -/
theorem fixedPointSignBounds : ∀ a : V,
    ([1, 4, 5] : List V).countP (dot a) ≤ 2 ∧
    ([1, 28, 29] : List V).countP (dot a) ≤ 2 ∧
    ([1, 2, 28, 29, 30, 44, 45, 46, 51] : List V).countP (dot a) ≤ 6 ∧
    (List.range 64).countP (fun i =>
      let x := BitVec.ofNat 6 i
      singular x && dot a x) ≤ 16 := by
  decide +kernel

def tripleSums (f : V → Bool) : Prop :=
  ∀ a b, singular a → singular b → singular (a ^^^ b) → f (a ^^^ b) = (f a ^^ f b)

private def seeds : List V := [1, 2, 4, 8, 19, 35]

private def steps : List (V × V) :=
  [(1,4), (1,8), (2,4), (2,8), (4,19), (4,35), (5,10), (8,19), (5,27), (2,30),
   (1,28), (8,35), (5,43), (2,46), (1,44), (19,45), (2,62), (1,60), (5,62),
   (8,59), (4,51)]

private def extend (known : List V) (p : V × V) : List V :=
  let (a,b) := p
  if a ∈ known ∧ b ∈ known ∧ singular a ∧ singular b ∧ singular (a ^^^ b) then
    (a ^^^ b) :: known
  else known

private theorem cover : ∀ x : V, singular x → x ∈ steps.foldl extend seeds := by decide +kernel

private theorem propagate {f g : V → Bool} (hf : tripleSums f) (hg : tripleSums g)
    (pairs : List (V × V)) (known : List V) (agree : ∀ v ∈ known, f v = g v) :
    ∀ v ∈ pairs.foldl extend known, f v = g v := by
  induction pairs generalizing known with
  | nil => exact agree
  | cons p tail ih =>
    apply ih
    rcases p with ⟨a,b⟩
    simp only [extend]
    split
    · rename_i h
      obtain ⟨ha,hb,hsa,hsb,hs⟩ := h
      intro v hv
      rcases List.mem_cons.mp hv with rfl | hm
      · rw [hf _ _ hsa hsb hs, hg _ _ hsa hsb hs, agree a ha, agree b hb]
      · exact agree v hm
    · exact agree

private theorem regroup (a b c d : Bool) : ((a ^^ b) ^^ (c ^^ d)) = ((a ^^ c) ^^ (b ^^ d)) := by
  cases a <;> cases b <;> cases c <;> cases d <;> rfl

private theorem dotBits_add (u a b : V) (n : ℕ) :
    dotBits u (a ^^^ b) n = (dotBits u a n ^^ dotBits u b n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [dotBits, ih, BitVec.getLsbD_xor, Bool.and_xor_distrib_left]
    exact regroup _ _ _ _

private theorem dot_add (u a b : V) : dot u (a ^^^ b) = (dot u a ^^ dot u b) :=
  dotBits_add u a b 6

private theorem seedValues : ∀ a b c d e f : Bool, ∃ u : V,
    dot u 1 = a ∧ dot u 2 = b ∧ dot u 4 = c ∧ dot u 8 = d ∧ dot u 19 = e ∧ dot u 35 = f := by
  intro a b c d e f
  refine ⟨BitVec.ofBool (f ^^ a ^^ b) ++ BitVec.ofBool (e ^^ a ^^ b) ++
    BitVec.ofBool d ++ BitVec.ofBool c ++ BitVec.ofBool b ++ BitVec.ofBool a, ?_⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide +kernel

private theorem separates : ∀ u v : V, dot u 1 = dot v 1 → dot u 2 = dot v 2 →
    dot u 4 = dot v 4 → dot u 8 = dot v 8 → dot u 19 = dot v 19 → dot u 35 = dot v 35 → u = v := by
  decide +kernel

theorem incidenceKernel (f : V → Bool) :
    tripleSums f ↔ ∃! u : V, ∀ v, singular v → f v = dot u v := by
  constructor
  · intro hf
    obtain ⟨u,a,b,c,d,e,h⟩ := seedValues (f 1) (f 2) (f 4) (f 8) (f 19) (f 35)
    have onSeeds : ∀ x ∈ seeds, f x = dot u x := by
      intro x hx
      simp only [seeds, List.mem_cons, List.not_mem_nil, or_false] at hx
      rcases hx with rfl | rfl | rfl | rfl | rfl | rfl <;> symm <;> assumption
    have hu := propagate hf (fun x y _ _ _ => dot_add u x y) steps seeds onSeeds
    refine ⟨u, fun v hv => hu v (cover v hv), ?_⟩
    intro v hv
    apply separates <;> exact (hv _ (by decide)).symm.trans (onSeeds _ (by decide))
  · rintro ⟨u,h,_⟩ a b ha hb hab
    rw [h _ hab, h _ ha, h _ hb, dot_add]

/-- The second norm of the certified cubic-norm example has nonsquare residue. -/
theorem residualNormWitness : (93 * 4 * 105 * 60 * 156 * 78 : ZMod 181) = 130 ∧
    ¬ IsSquare (130 : ZMod 181) := by decide +kernel

/-- At 23 the columns are the nine prime ideals of the compact bitangent
field, ordered by polynomial degree and then by ascending coefficient tuple. -/
def evenOn (w mask : BitVec 9) : Bool :=
  !(List.range 9).foldl (fun parity i => parity ^^ (w.getLsbD i && mask.getLsbD i)) false

theorem frobeniusAtTwentyThree : ∀ w : BitVec 9,
    ([7,104,400,64,256,32,16,128,8,224,88,280,208,416,296].all (evenOn w) = true ↔
      w = 0 ∨ w = 3 ∨ w = 5 ∨ w = 6) := by decide +kernel

def fromColumns (a b c d e f x : V) : V :=
  (if x.getLsbD 0 then a else 0) ^^^ (if x.getLsbD 1 then b else 0) ^^^
  (if x.getLsbD 2 then c else 0) ^^^ (if x.getLsbD 3 then d else 0) ^^^
  (if x.getLsbD 4 then e else 0) ^^^ (if x.getLsbD 5 then f else 0)

def spreadRotation : V → V := fromColumns 29 44 23 35 53 26

def polar (x y : V) : Bool :=
  quadraticValue x ^^ quadraticValue y ^^ quadraticValue (x ^^^ y)

/-- On singular points, the coefficient of the residual incidence matrix
transpose times itself. Four residual triples pass through a point, so its
diagonal coefficient is zero. Distinct collinear points give a coefficient
of one exactly when their common triple is outside the spread. -/
def residualCoefficient (x y : V) : Bool :=
  singular (x ^^^ y) && y != spreadRotation x && y != spreadRotation (spreadRotation x)

/-- Pairs in a single spread block span the kernel of the cubic norm on the
point module. On such a pair the residual norm followed by its adjoint is
the pairing with the sum of the two points. -/
theorem residualAdjointOnPairs : ∀ a s : V, singular a → singular s →
    (residualCoefficient a s ^^ residualCoefficient (spreadRotation a) s) =
      polar (a ^^^ spreadRotation a) s := by
  decide +kernel

/-- The two column matrices generate the dyadic stabilizer. The rotation
commutes with both, satisfies T² + T + 1 = 0 and cycles the fixed bitangents. -/
theorem dyadicRotation :
    (∀ x : V, spreadRotation (spreadRotation x) = x ^^^ spreadRotation x ∧
      spreadRotation (fromColumns 1 2 60 4 36 20 x) = fromColumns 1 2 60 4 36 20 (spreadRotation x) ∧
      spreadRotation (fromColumns 1 43 60 45 13 25 x) = fromColumns 1 43 60 45 13 25 (spreadRotation x)) ∧
    spreadRotation 1 = 29 ∧ spreadRotation 29 = 28 ∧ spreadRotation 28 = 1 := by
  decide +kernel

/-- The Gram entry of incidence with all 45 triples, on singular points. -/
def integralIncidenceEntry (s t : V) : ℕ :=
  if s == t then 5 else if singular (s ^^^ t) then 1 else 0

def singularPoints : List V := ((List.range 64).map (BitVec.ofNat 6)).filter singular

set_option maxHeartbeats 10000000 in
/-- The integral point-by-triple Gram matrix satisfies C² = 6C + 5U,
where U is the all-ones matrix. -/
theorem integralIncidenceGram : ∀ s t : V, singular s → singular t →
    (singularPoints.map (fun u => integralIncidenceEntry s u * integralIncidenceEntry u t)).sum =
      6 * integralIncidenceEntry s t + 5 := by decide +kernel

end Beal.MiddleIncidence19

#print axioms Beal.MiddleIncidence19.incidenceKernel
#print axioms Beal.MiddleIncidence19.hyperplaneSingularPoints
#print axioms Beal.MiddleIncidence19.fixedPointSignBounds
#print axioms Beal.MiddleIncidence19.residualNormWitness
#print axioms Beal.MiddleIncidence19.frobeniusAtTwentyThree
#print axioms Beal.MiddleIncidence19.dyadicRotation
#print axioms Beal.MiddleIncidence19.residualAdjointOnPairs
#print axioms Beal.MiddleIncidence19.integralIncidenceGram
