import Std

/-!
# Point counts at split and inert primes for the signature (3,5,11)

For a monic sextic over an odd finite field, the Frobenius trace is
−1 minus the sum of quadratic characters of its values. We compute this
trace modulo 11 over both 𝔽ₚ and 𝔽ₚ². If the two rank-two factors have
trace r and determinant p, the required sums of Frobenius eigenvalues
are 2r and 2r²−4p, respectively.
-/

namespace Beal.SplitPrimeSieve

/-- Coordinates of x, x³ and x⁶ in the basis 1, √d. -/
private structure Powers where
  x : Nat × Nat
  cube : Nat × Nat
  sixth : Nat × Nat

private def powers (p d : Nat) (x : Nat × Nat) : Powers :=
  let mul := fun (a b : Nat × Nat) =>
    ((a.1*b.1+d*a.2*b.2)%p, (a.1*b.2+a.2*b.1)%p)
  let cube := mul (mul x x) x
  ⟨x, cube, mul cube cube⟩

/-- Bit a records whether a is a nonzero square modulo p. -/
private def squareMask (p : Nat) : Nat :=
  (List.range' 1 (p-1)).foldl (fun bits y => bits ||| (1 <<< (y*y%p))) 0

private def character (squares a : Nat) : Nat :=
  if a = 0 then 0 else if squares.testBit a then 1 else 10

private def sextic (p a b : Nat) (v : Powers) : Nat × Nat :=
  ((v.sixth.1+10*b*v.cube.1+12*a*v.x.1+5*b*b)%p,
   (v.sixth.2+10*b*v.cube.2+12*a*v.x.2)%p)

/-- For two nonzero bases use s=B⁵/A³, with representative (s³,s²).
Scaling it by h=A²/B³ recovers (A,B). The bad parameter is s=−1.
On each axis take the least entry in each power coset. -/
private def representatives (p : Nat) : List (Nat × Nat) :=
  let units := List.range' 1 (p-1)
  let axis := fun (e : Nat) =>
    units.filter fun v => units.all fun h => v ≤ v*h^e%p
  let ordinary := (List.range' 1 (p-2)).map fun s => (s^3%p, s^2%p)
  ordinary ++ (axis 3).map (fun b => (0,b)) ++ (axis 5).map (fun a => (a,0))

private def excludesTraces (p d : Nat) (traceAtP : Option Nat) (traceAtPSquared : Nat) : Bool :=
  let squares := squareMask p
  let xs := List.range p
  let base := xs.map fun x => powers p d (x,0)
  -- Conjugates x±y√d give the same quadratic character of the norm.
  let half := (List.range' 1 ((p-1)/2)).flatMap fun y => xs.map fun x => powers p d (x,y)
  character squares d == 10 && (representatives p).all fun (a,b) => Id.run do
    let vals := base.map fun x => (sextic p a b x).1
    if let some expected := traceAtP then
      let first := 10 - (vals.foldl (fun n t => n + character squares t) 0)%11
      if first != expected then return true
    -- Each nonzero prime-field value is a square over the quadratic field.
    let baseSum := vals.countP (· != 0)
    let halfSum := half.foldl (fun n x =>
      let (u,v) := sextic p a b x
      let norm := (u*u+p-(d*v*v)%p)%p
      n + character squares norm) 0
    let second := 10 - (baseSum+2*halfSum)%11
    return second != traceAtPSquared

private def excludes (p d r : Nat) : Bool :=
  excludesTraces p d (some (2*r%11)) ((2*r*r+7*p)%11)

/-- At an inert prime p>5, Frobenius over the residue field of ℚ(√5)
has norm p². Its sign on the two quadratic character lines is −1.
The required total trace is therefore −2(p²+1) modulo 11. -/
private def excludesInert (p d : Nat) : Bool :=
  excludesTraces p d none ((20*(p*p+1))%11)

/-- Exact quadratic characters for traces over ℤ, before reducing at an exponent. -/
private def signedCharacter (squares a : Nat) : Int :=
  if a = 0 then 0 else if squares.testBit a then 1 else -1

/-- Test the trace pairs (−2,−2) and (−12,−12) at a fixed prime above 11.
The second character sum uses χ(z) = χ₁₁(N(z)) in 𝔽₁₁(√2). -/
private def uniformGcdsAtEleven : List (Nat × Nat) := Id.run do
  let xs := List.range 11
  let squares := squareMask 11
  let base := xs.map fun x => powers 11 2 (x,0)
  let quadratic := xs.flatMap fun y => xs.map fun x => powers 11 2 (x,y)
  let mut result := []
  for a in xs do
    for b in xs do
      if (a^3 + b^5) % 11 != 0 then
        let s := -1 - (base.map fun x => signedCharacter squares (sextic 11 a b x).1).sum
        let s₂ := -1 - (quadratic.map fun x =>
          let (u,v) := sextic 11 a b x
          signedCharacter squares ((u*u + 11 - 2*v*v%11)%11)).sum
        let twiceMiddle := s*s - s₂
        let product := twiceMiddle / 2 - 22
        let obstruction := fun (r : Int) => Nat.gcd (s-2*r).natAbs (product-r*r).natAbs
        -- A failed Newton divisibility gives an invalid pair in both columns.
        result := (if twiceMiddle % 2 == 0 then (obstruction (-2), obstruction (-12))
                   else (0,0)) :: result
  return result

set_option maxRecDepth 32768
set_option maxHeartbeats 4000000

/-- All 110 good residue pairs, with exact gcd support for the newform and
reducible traces. Neither column has any prime factor greater than 7. -/
theorem uniformPointCountsAtEleven :
    let counts := uniformGcdsAtEleven
    counts.length = 110 ∧
    ([1,3,4,5,8].map fun g => counts.countP (fun v => v.1 == g)) = [48,20,12,20,10] ∧
    ([1,4,5,7,24,28].map fun g => counts.countP (fun v => v.2 == g)) = [58,2,20,10,10,10] := by
  decide +kernel

private theorem at19 : excludes 19 2 2 := by decide +kernel
private theorem at29 : excludes 29 2 8 := by decide +kernel
private theorem at31 : excludes 31 3 10 := by decide +kernel
private theorem at41 : excludes 41 3 2 := by decide +kernel
private theorem at59 : excludes 59 2 5 := by decide +kernel
private theorem at61 : excludes 61 2 7 := by decide +kernel

/-- Good reduction at the coefficient prime would force two étale
Frobenius eigenvalues −1. For p=11 this requires traces −2 and 2 of
Frobenius and its square modulo 11. -/
theorem coefficientPrimePointCount : excludes 11 2 10 := by decide +kernel

theorem inertPrimePointCounts : excludesInert 7 3 ∧ excludesInert 13 2 ∧ excludesInert 23 5 := by
  decide +kernel

theorem splitPrimePointCounts :
    excludes 19 2 2 ∧ excludes 29 2 8 ∧ excludes 31 3 10 ∧
    excludes 41 3 2 ∧ excludes 59 2 5 ∧ excludes 61 2 7 :=
  ⟨at19, at29, at31, at41, at59, at61⟩

end Beal.SplitPrimeSieve

#print axioms Beal.SplitPrimeSieve.splitPrimePointCounts
#print axioms Beal.SplitPrimeSieve.coefficientPrimePointCount
#print axioms Beal.SplitPrimeSieve.inertPrimePointCounts
#print axioms Beal.SplitPrimeSieve.uniformPointCountsAtEleven
