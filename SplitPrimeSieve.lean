import Std

/-!
# Point counts for the signatures (3,5,11) and (3,5,p)

For a monic sextic over an odd finite field, the Frobenius trace is
−1 minus the sum of quadratic characters of its values. We compute this
trace modulo 11 over both 𝔽ₚ and 𝔽ₚ². If the two rank-two factors have
trace r and determinant p, the required sums of Frobenius eigenvalues
are 2r and 2r²−4p, respectively.
For varying p the joint test at 31 and 61 uses exact Jacobian orders and
the trace of a character sum for the second Frey representation.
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

/-- Traces of the fixed fibres H_r, for r⁴ = 1 and r ≠ −1, reduced at p. -/
private def varyingPrimeTraces (p : Nat) : List Nat := Id.run do
  let xs := List.range p
  let squares := squareMask p
  let d := (xs.find? fun n => n != 0 && !squares.testBit n).getD 0
  let base := xs.map fun x => powers p d (x,0)
  let quadratic := (List.range' 1 ((p-1)/2)).flatMap fun y => xs.map fun x => powers p d (x,y)
  return ((List.range' 1 (p-2)).filter fun r => r^4%p == 1).map fun r => Id.run do
    let values := base.map fun v => (sextic p 1 r v).1
    let mut a : Int := -1
    if p%5 == 4 then
      a := a - (values.map (signedCharacter squares)).sum
    else
      a := a - (values.countP (· != 0) : Int) - 2*(quadratic.map fun v =>
        let (u,w) := sextic p 1 r v
        signedCharacter squares ((u*u+p-d*w*w%p)%p)).sum
    return (a % (p : Int)).toNat

private def sexticTraces (p d a b squares : Nat) (base quadratic : List Powers) : Int × Int :=
  let s := -1 - (base.map fun x => signedCharacter squares (sextic p a b x).1).sum
  let s₂ := -1 - (quadratic.map fun x =>
    let (u,v) := sextic p a b x
    signedCharacter squares ((u*u + p - d*v*v%p)%p)).sum
  (s, s₂)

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
        let (s,s₂) := sexticTraces 11 2 a b squares base quadratic
        let twiceMiddle := s*s - s₂
        let product := twiceMiddle / 2 - 22
        let obstruction := fun (r : Int) => Nat.gcd (s-2*r).natAbs (product-r*r).natAbs
        -- A failed Newton divisibility gives an invalid pair in both columns.
        result := (if twiceMiddle % 2 == 0 then (obstruction (-2), obstruction (-12))
                   else (0,0)) :: result
  return result

set_option maxRecDepth 32768
set_option maxHeartbeats 4000000

/-- The CM boundary fibre at A=0, B=1 distinguishes its two level-(135)
coefficient embeddings, including at exponent 19. -/
private def cmBoundaryTraces (p d : Nat) : Int × Int :=
  let xs := List.range p
  sexticTraces p d 0 1 (squareMask p) (xs.map fun x => powers p d (x,0))
    (xs.flatMap fun y => xs.map fun x => powers p d (x,y))

theorem cmBoundaryAtNineteenAndThirtyOne :
    cmBoundaryTraces 19 2 = (4,22) ∧ cmBoundaryTraces 31 3 = (-8,-2) := by
  decide +kernel

theorem cmBoundaryAtInertDivisors :
    cmBoundaryTraces 7 3 = (0,-14) ∧ cmBoundaryTraces 13 2 = (0,52) := by
  decide +kernel

/-- The elliptic CM trace is even, while its rational three-torsion and
the nonsplit toric sign would force its successor to be a multiple of 3p. -/
theorem noInertCMTrace (p a : Int) (hp : 2 < p)
    (lower : -(2*p) ≤ a) (upper : a ≤ 2*p) (even : a % 2 = 0)
    (multiple : (3*p) ∣ a+1) : False := by
  obtain ⟨k, hk⟩ := multiple
  have pos : 0 ≤ 3*p := by omega
  rcases Int.lt_trichotomy k 0 with h | h | h
  · have h' : k ≤ -1 := by omega
    have bnd := Int.mul_le_mul_of_nonneg_left h' pos
    omega
  · subst k
    omega
  · have h' : 1 ≤ k := by omega
    have bnd := Int.mul_le_mul_of_nonneg_left h' pos
    omega

/-- The first eligible prime in each of the ten classes fails its required trace. -/
theorem varyingPrimeFirstCases :
    [13,17,23,29,37,43,47,53,59,67].map varyingPrimeTraces =
      [[0,9,6],[6,12,11],[14],[12,14,19],[10,23,27],[31],[42],[42,6,36],[6],[39]] := by
  decide +kernel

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

/-- List (t,p,#J) whenever p ≥ 13, gcd(p,2310) = 1 and p² divides the
Jacobian order. This includes every prime p ≥ 13. The label q denotes ∞. -/
private def squareDivisorCandidates (q d : Nat) (twist : Bool := false) : List (Nat × Nat × Nat) :=
  let xs := List.range q
  let squares := squareMask q
  let base := xs.map fun x => powers q d (x,0)
  let half := (List.range' 1 ((q-1)/2)).flatMap fun y => xs.map fun x => powers q d (x,y)
  (representatives q).flatMap fun (a,b) => Id.run do
    let values := base.map fun x => (sextic q a b x).1
    let raw : Int := (q : Int) + 2 + (values.map (signedCharacter squares)).sum
    let n₁ := if twist then 2*(q+1 : Int)-raw else raw
    let halfSum := half.foldl (fun sum x =>
      let (u,v) := sextic q a b x
      sum + signedCharacter squares ((u*u+q-d*v*v%q)%q)) 0
    let n₂ : Int := (q*q : Nat) + 2 + (values.countP (· != 0) : Int) + 2*halfSum
    let order := ((n₁*n₁+n₂)/2-q).toNat
    let t := if a == 0 then q else (q-(b^5*(a^3%q)^(q-2))%q)%q
    return (List.range' 13 (order.sqrt+1-13)).filterMap fun p =>
      if p.gcd 2310 == 1 && order % (p*p) == 0 then some (t,p,order) else none

/-- The four good-reduction cases that survive the first representation. -/
theorem jointSquareDivisorCandidates :
    squareDivisorCandidates 31 3 = [(15,41,1681)] ∧
    squareDivisorCandidates 61 2 = [(33,17,4624), (28,59,3481), (27,37,5476)] := by
  decide +kernel

/-- The toric twist of the first curve is nonsquare at 19 and 41.
At 29 and 59 only five ordinary (parameter, exponent) pairs survive. -/
theorem additionalSquareDivisorCandidates :
    squareDivisorCandidates 19 2 true = [] ∧ squareDivisorCandidates 41 3 true = [] ∧
    squareDivisorCandidates 29 2 = [(19,31,961), (9,31,961)] ∧
    squareDivisorCandidates 59 2 = [(19,61,3721), (17,29,3364), (16,17,2601)] := by
  decide +kernel

/-- The two possible quadratic-twist Jacobian orders for the monic companion
sextic (w²−5)³ + (27/t)(2w+5). The quadratic extension has basis 1, √d. -/
private def companionOrders (q d t : Nat) : Nat × Nat := Id.run do
  let squares := squareMask q
  let xs := List.range q
  let mul := fun (a b : Nat × Nat) =>
    ((a.1*b.1+d*a.2*b.2)%q, (a.1*b.2+a.2*b.1)%q)
  let c := 27*t^(q-2)%q
  let value := fun (a b : Nat) =>
    let w₂ := mul (a,b) (a,b)
    let v := ((w₂.1+q-5)%q, w₂.2)
    let cube := mul (mul v v) v
    ((cube.1+c*(2*a+5))%q, (cube.2+2*c*b)%q)
  let base := xs.map fun a => (value a 0).1
  let off := (List.range' 1 ((q-1)/2)).flatMap fun b => xs.map fun a =>
    let (u,v) := value a b
    signedCharacter squares ((u*u+q-d*v*v%q)%q)
  let n₁ : Int := (q : Int)+2+(base.map (signedCharacter squares)).sum
  let n₂ : Int := (q*q : Nat)+2+(base.countP (· != 0) : Int)+2*off.sum
  let order := fun (n : Int) => ((n*n+n₂)/2-q).toNat
  let a := order n₁
  let b := order (2*(q+1 : Int)-n₁)
  return (min a b, max a b)

theorem companionOrderExclusion :
    let rows : List (Nat × Nat × Nat) := [(29,19,31),(29,9,31),(59,19,61),(59,17,29),(59,16,17)]
    rows.map (fun (q,t,_) => companionOrders q 2 t) =
      [(801,981),(821,941),(3595,3595),(3580,3580),(3131,4091)] ∧
    rows.all (fun (q,t,p) =>
      let (a,b) := companionOrders q 2 t
      a % (p*p) != 0 && b % (p*p) != 0) := by
  decide +kernel

/-- All seven plus candidates at the split prime 79 fail on both companion twists. -/
private def plusAt79 : List (Nat × Nat × Nat) :=
  [(75,23,4761), (41,17,7225), (34,19,5776), (32,73,5329),
   (31,17,4624), (30,71,5041), (26,89,7921)]

theorem jointOrderExclusionAt79 :
    squareDivisorCandidates 79 3 true = plusAt79 ∧
    plusAt79.map (fun (t,_,_) => companionOrders 79 3 t) =
      [(6039,6679), (4895,8095), (4624,8464), (4351,8831),
       (5696,6976), (6079,6719), (5839,6479)] ∧
    plusAt79.all (fun (t,p,_) =>
      let (a,b) := companionOrders 79 3 t
      a % (p*p) != 0 && b % (p*p) != 0) := by
  decide +kernel

/-- Ordinary parameters whose twisted plus trace over 𝔽₂₃² equals 2(1+23²) mod 19. -/
private def plusTraceCandidatesAt23 : List Nat :=
  let squares := squareMask 23
  let xs := List.range 23
  let field := xs.flatMap fun y => xs.map fun x => powers 23 5 (x,y)
  (List.range' 1 21).filterMap fun s =>
    let trace := 1 + (field.map fun w =>
      let (u,v) := sextic 23 (s^3%23) (s^2%23) w
      signedCharacter squares ((u*u+23-5*v*v%23)%23)).sum
    if trace % 19 == 15 then some (23-s) else none

/-- The two companion twist orders coincide over 𝔽₂₃, so the raw trace is zero
and the middle coefficient is the order minus (23²+1). The twisted trace over
𝔽₂₃² is twice that coefficient and fails the required congruence in both cases. -/
theorem jointTraceExclusionAt23 :
    let orders := plusTraceCandidatesAt23.map (companionOrders 23 5)
    plusTraceCandidatesAt23 = [18,17] ∧ orders = [(500,500),(560,560)] ∧
      orders.all (fun (a,b) => a == b && (2*((a : Int)-530))%19 != 15) := by
  decide +kernel

/-- Tr(τ τ̄) for the primitive degree-30 Euler character at a good parameter.
For d = 2, 3, 5, the sum over nontrivial d-th characters on a quotient
R(x)/R(y) is d−1 if it is a d-th power and −1 otherwise. -/
private def companionNormTrace (q t : Nat) : Int :=
  let u := t^(q-2)%q
  let xs := (List.range' 2 (q-2)).filter (· != u)
  let signatures := xs.map fun x =>
    let ratio := (x+q-u)*(x-1)^(q-2)%q
    let value := ratio^11*x^(q-2)%q
    (value^((q-1)/2)%q, value^((q-1)/3)%q, value^((q-1)/5)%q)
  let factor := fun (d a b : Nat) => if a == b then (d : Int)-1 else -1
  (signatures.map fun (a,b,c) => (signatures.map fun (x,y,z) =>
    factor 2 a x * factor 3 b y * factor 5 c z).sum).sum

/-- Each pair is (Tr(τ τ̄), required trace minus observed trace modulo p). -/
theorem jointCompanionTraceExclusion :
    ([(31,15,41), (61,33,17), (61,28,59), (61,27,37)] : List (Nat × Nat × Nat)).map
      (fun (q,t,p) =>
        let trace := companionNormTrace q t
        (trace, ((8*(q+1)^2 : Nat) - trace) % p)) =
    [(72,2), (32,1), (168,22), (128,25)] := by
  decide +kernel

/-- Exponents for which 5·3ᵘ is a pth power modulo a prime q ≡ 1 (mod p). -/
private def kummerExponents (p q : Nat) : List Nat :=
  let d := (q-1)/p
  let a := 3^d%q
  let b := 5^d%q
  (List.range' 1 (p-1)).filter fun u => a^u*b%q == 1

theorem commonKummerExponentAt419 :
    let primes := [7152331, 2891101, 6016841]
    primes.all (fun q => q % (5*419) == 1 &&
      (List.range' 2 (q.sqrt-1)).all (fun d => q%d != 0)) ∧
    primes.map (kummerExponents 419) = [[1], [2], []] := by
  decide +kernel

/-- The CM norm gives a prime where the unique exponent is a square modulo 31.
The polarized inertia condition requires the squareclass of 6/5. -/
theorem polarizedKummerExponentAt31 :
    let q := 15018571
    q = ((List.range 5).map fun i => 62^i).sum ∧ q % 465 = 1 ∧
      (List.range' 2 (q.sqrt-1)).all (fun d => q%d != 0) ∧
      kummerExponents 31 q = [19] ∧ 9^2 % 31 = 19 ∧
      ((List.range 31).all fun x => 5*x^2 % 31 != 6) := by
  decide +kernel

/-- For the field selected by A^22 = 571 mod 683 the two local unit
coordinates at 31 cannot have quadratic characters 0 and −1 when Q(A)=1. -/
theorem coupledCubicBaseAt31 :
    5^110 % 683 = 571 ∧ 3^22 % 683 = 5^(20*22) % 683 ∧
    (List.range 31).filter (fun u => (20*u+1)%31 == 0) = [17] ∧
    3^30 % 961 = 1+31*17 ∧ 5^30 % 961 = 1+31*9 ∧
    (List.range 31).all (fun a =>
      let b := 17*17+9
      let v := (b+36*a)^15%31
      let w := (b+36*(31-a))^15%31
      !((v == 0 && w == 30) || (w == 0 && v == 30))) ∧
    (6+23+2)%31 = 0 ∧ (6+23+31-2)^15%31 = 30 := by
  decide +kernel

end Beal.SplitPrimeSieve

#print axioms Beal.SplitPrimeSieve.splitPrimePointCounts
#print axioms Beal.SplitPrimeSieve.coefficientPrimePointCount
#print axioms Beal.SplitPrimeSieve.inertPrimePointCounts
#print axioms Beal.SplitPrimeSieve.uniformPointCountsAtEleven
#print axioms Beal.SplitPrimeSieve.cmBoundaryAtNineteenAndThirtyOne
#print axioms Beal.SplitPrimeSieve.cmBoundaryAtInertDivisors
#print axioms Beal.SplitPrimeSieve.noInertCMTrace
#print axioms Beal.SplitPrimeSieve.jointSquareDivisorCandidates
#print axioms Beal.SplitPrimeSieve.jointCompanionTraceExclusion
#print axioms Beal.SplitPrimeSieve.additionalSquareDivisorCandidates
#print axioms Beal.SplitPrimeSieve.companionOrderExclusion
#print axioms Beal.SplitPrimeSieve.jointOrderExclusionAt79
#print axioms Beal.SplitPrimeSieve.jointTraceExclusionAt23
#print axioms Beal.SplitPrimeSieve.commonKummerExponentAt419
#print axioms Beal.SplitPrimeSieve.polarizedKummerExponentAt31
#print axioms Beal.SplitPrimeSieve.coupledCubicBaseAt31
