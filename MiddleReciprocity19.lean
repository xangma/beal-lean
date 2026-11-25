import Init

namespace MiddleReciprocity19

/-- The last nonzero bit indexes its pivot. Each reduction strictly lowers that bit. -/
def insertRow (pivots : Array Nat) (fuel row : Nat) : Array Nat :=
  match fuel with
  | 0 => pivots
  | n + 1 =>
    if row == 0 then pivots else
      let j := row.log2
      let p := pivots[j]!
      if p == 0 then pivots.set! j row else insertRow pivots n (row ^^^ p)

def binaryRank (width : Nat) (rows : List Nat) : Nat :=
  let pivots := rows.foldl (fun ps r => insertRow ps width r) (Array.replicate width 0)
  pivots.foldl (fun n r => if r == 0 then n else n + 1) 0

def oddBits : Nat → Nat → Bool
  | 0, _ => false
  | n + 1, x => if x == 0 then false else !(oddBits n (x &&& (x - 1)))

def dot (x y : Nat) : Bool := oddBits 93 (x &&& y)

def combine (rows : Array Nat) (indices : List Nat) : Nat :=
  indices.foldl (fun w j => w ^^^ rows[j]!) 0

def spans (fromRows toRows : Array Nat) (recipes : Array (List Nat)) : Bool :=
  recipes.size == toRows.size && (List.range toRows.size).all (fun i =>
    recipes[i]!.all (fun j => j < fromRows.size) && combine fromRows recipes[i]! == toRows[i]!)

/-- Each matrix spans the other. Distinct increasing leading bits certify independence. -/
def checkRank (width rank : Nat) (rows echelon : Array Nat)
    (forward backward : Array (List Nat)) : Bool :=
  echelon.size == rank &&
    (List.range rank).all (fun i =>
      let r := echelon[i]!
      0 < r && r < 2^width && (i == 0 || echelon[i-1]!.log2 < r.log2)) &&
    spans rows echelon forward && spans echelon rows backward

/-- Substitute the eight local Hilbert characters for the 66 dyadic coordinates. -/
def restrictDyadic (generators : Array Nat) (row : Nat) : Nat :=
  (List.range 8).foldl (fun w i => if dot row generators[i]! then w ||| (1 <<< i) else w)
    ((row >>> 66) <<< 8)

def annihilates (rows : List Nat) (v : Nat) : Bool := rows.all (fun r => !(dot r v))

/-- Each principal divisor recovers its unit row in the 587 columns and its local word.
    The low 93 bits of the solution give the substitution in each incidence relation. -/
def checkPrincipal (principal : Array (List Nat)) (localRows substitution : Array Nat) : Bool :=
  principal.size == 587 && localRows.size == 587 && substitution.size == 587 &&
    localRows.all (fun x => x < 2^93) &&
    (List.range 587).all (fun i =>
      principal[i]!.all (fun j => j < 587) &&
        combine substitution principal[i]! == ((1 <<< (93+i)) ||| localRows[i]!))

/-- Check every incidence relation and its restriction to the conditions at 2 and 3. -/
def checkSubspaces (smallPrimes : Array (List Nat)) (substitution localPrimes generators : Array Nat)
    (relations restricted at3 : Array Nat) (rational3 : List Nat) : Bool :=
  smallPrimes.size == 148 && localPrimes.size == 587 &&
    (List.range 587).all (fun i => localPrimes[i]! == substitution[i]! % 2^93) &&
    spans localPrimes relations smallPrimes && restricted.size == relations.size &&
    (List.range relations.size).all (fun i => restricted[i]! == restrictDyadic generators relations[i]!) &&
    at3 == restricted ++ rational3.toArray

/-- Compare the kernel after the tests at 2 and 3 with the visible line at 19−. -/
def checkLocal (localPrimes generators restricted at3 : Array Nat)
    (plusMask minusMask minusLine plusWitness : Nat)
    (basis3 probes : List Nat) (eta : Nat) : Bool := Id.run do
  let minusZero := basis3.filter (fun v => (v &&& minusMask) == 0)
  let frobenius := fun v => probes.map (fun j => dot (restrictDyadic generators localPrimes[j]!) v)
  return generators.size == 8 && generators.all (fun g => g < 2^66) &&
    binaryRank 66 generators.toList == 8 &&
    plusWitness < 2^35 && annihilates restricted.toList plusWitness && (plusWitness &&& plusMask) != 0 &&
    basis3.length == 3 && basis3.all (fun v => v < 2^35 && annihilates at3.toList v) &&
    binaryRank 35 basis3 == 3 && minusLine != 0 &&
    basis3.all (fun v => (v &&& plusMask) == 0 &&
      ((v &&& minusMask) == 0 || (v &&& minusMask) == minusLine)) &&
    basis3.any (fun v => (v &&& minusMask) == minusLine) &&
    minusZero.contains 64 && (minusZero.contains eta || minusZero.contains (eta ^^^ 64)) &&
    (eta &&& 255) != 0 && (eta &&& 255) != 64 && (eta &&& (511 <<< 8)) != 0 &&
    probes.all (fun j => j < 587) &&
    frobenius 64 == [false, false, false, true] && frobenius eta == [true, false, true, false]

end MiddleReciprocity19
