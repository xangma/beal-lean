import Std

/-!
Exact finite search in positive bases up to B, exponents from L through H inclusive.
Example on len:

    ssh len '/opt/lean/bin/lean -j1 --stdin --run /dev/stdin 256 3 1024' < Search.lean
-/

namespace BealSearch

structure Power where
  value : Nat
  base : Nat
  exponent : Nat
  deriving Inhabited, Repr

private def byValue (a b : Power) : Bool := a.value < b.value

private def distinctPowers (maxBase lo hi : Nat) : Array Power := Id.run do
  let mut raw := #[]
  for base in [1:maxBase + 1] do
    let mut value := base ^ lo
    for exponent in [lo:hi + 1] do
      raw := raw.push ⟨value, base, exponent⟩
      value := value * base
  let mut powers : Array Power := #[]
  for p in raw.qsort byValue do
    if powers.back?.all (fun prev => prev.value != p.value) then
      powers := powers.push p
  return powers

structure Result where
  powers : Nat
  candidatePairs : Nat := 0
  equalities : Nat := 0
  primitive : Nat := 0
  firstWitness : Option (Power × Power × Power) := none
  deriving Repr

/-- Count each equality of power *values* once, allowing equal summands. For positive
exponents a base and its power have the same prime divisors, so one representation
per value also suffices for the test of primitivity. -/
def search (maxBase lo hi : Nat) : Result := Id.run do
  let powers := distinctPowers maxBase lo hi
  let mut result : Result := { powers := powers.size }
  let mut first := 0
  for i in [:powers.size] do
    let target := powers[i]!
    -- The larger summand b satisfies target ≤ 2*b and b < target.
    while first < i && 2 * powers[first]!.value < target.value do
      first := first + 1
    result := { result with candidatePairs := result.candidatePairs + (i - first) }
    for j in [first:i] do
      let b := powers[j]!
      let key : Power := ⟨target.value - b.value, 0, 0⟩
      if let some a := powers.binSearch key byValue 0 j then
        result := { result with equalities := result.equalities + 1 }
        if (a.base.gcd b.base).gcd target.base == 1 then
          result := { result with
            primitive := result.primitive + 1
            firstWitness := result.firstWitness.orElse fun _ => some (a, b, target) }
  return result

end BealSearch

def main (args : List String) : IO UInt32 := do
  let [some maxBase, some lo, some hi] := args.map String.toNat?
    | IO.eprintln "Usage: MAX_BASE MIN_EXPONENT MAX_EXPONENT"; return 2
  if maxBase == 0 || lo == 0 || lo > hi then
    IO.eprintln "Expected a positive base bound and a nonempty range of positive exponents."
    return 2
  IO.println (repr (BealSearch.search maxBase lo hi))
  return 0
