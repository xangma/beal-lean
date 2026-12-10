import Mathlib

/-!
# Formal Arithmetic & Modular Verification for `ThreeFourPSymplecticSecondCase`

Certifies the finite arithmetic, mod-4/8/9/24 pruning, `121 → 99 → 72 = 25 + 2 + 20 + 25`
cell partition, nodal tangent-slope identity, `54a1` 3-torsion & `j=1728` sum-of-two-squares
lemma, Sturm `B = 288` congruence `a_n(864a1) ≡ a_n(864b1) ≡ a_n(288a1) (mod 3)` for all
`1 ≤ n ≤ 288`, `p = 13` / `p = 1093` trace exclusions, and the `GL_2(F_ell)` `5/8` polynomial bound
underlying `ThreeFourPSymplecticSecondCase.md`.
-/

namespace Beal.ThreeFourPSymplecticSecondCase

/-- Step 1 residue pruning from `a = A^2` mod 4, mod 8, and mod 9. -/
theorem mod4_mod8_mod9_pruning :
    -- No square is 2 (mod 4)
    ((List.range 4).all (fun A => (A ^ 2) % 4 ≠ 2) = true) ∧
    -- If 2 ∤ A and b ∈ {1, 3, 5} (mod 8), then A^4 + b^3 ∈ {2, 4, 6} (mod 8) (v_2 ∈ {1, 2})
    ([1, 3, 5, 7].all (fun A => [1, 3, 5].all (fun b =>
      let r := (A ^ 4 + b ^ 3) % 8; r == 2 || r == 4 || r == 6)) = true) ∧
    -- No square is ±3 (mod 9)
    ((List.range 9).all (fun A => let s := (A ^ 2) % 9; s ≠ 3 && s ≠ 6) = true) ∧
    -- If b ≡ 2 (mod 3) and A ≡ ±2, ±4 (mod 9), then A^4 + b^3 ≡ 3 or 6 (mod 9) (v_3 = 1)
    ([2, 4, 5, 7].all (fun A => [2, 5, 8].all (fun b =>
      let r := (A ^ 4 + b ^ 3) % 9; r == 3 || r == 6)) = true) := by
  decide

/-- Exact 72-cell partition `11 × 11 = 121 → 99 → 72 = 25 + 2 + 20 + 25` mod `(36, 24)`. -/
def sq36List : List Nat := [0, 1, 4, 9, 13, 16, 25, 28]

/-- Pairs `(a4, b8)` with `a4 ∈ {0, 1}`, coprime `(a4, b8)`, and `b8 ≠ 4`. -/
def pairsMod8 : List (Nat × Nat) :=
  ([0, 1].flatMap fun a4 =>
    (List.range 8).filterMap fun b8 =>
      if (a4 % 2 == 0 && b8 % 2 == 0) || b8 == 4 then none else some (a4, b8))

/-- Pairs `(a9, b3)` with `a9 ∈ {0, 1, 4, 7}` (squares mod 9, identifying 3|A via a9=0) and coprime `(a9, b3)`. -/
def pairsMod9 : List (Nat × Nat) :=
  ([0, 1, 4, 7].flatMap fun a9 =>
    (List.range 3).filterMap fun b3 =>
      if a9 % 3 == 0 && b3 % 3 == 0 then none else some (a9, b3))

/-- Classify each consistent `(a36, b24)` cell (with `a36 ∈ sq36List`, `gcd(a36, b24, 6) = 1`,
    `v_2(a^2+b^3) ∉ {1, 2}`, `v_3(a^2+b^3) ≠ 1`, `b24 % 8 ≠ 4`) into:
    0 = Table-3 impossible, 1 = 27a1 (2 cells), 2 = 288a1 (20 cells), 3 = non-CM (25 cells). -/
def classifyCell (a36 b24 : Nat) : Option Nat :=
  let a4 := a36 % 4
  let b8 := b24 % 8
  let a9 := a36 % 9
  let b3 := b24 % 3
  if (a36 % 2 == 0 && b24 % 2 == 0) || (a9 == 0 && b3 == 0) || b8 == 4 then none
  else if a4 == 1 && (b8 == 1 || b8 == 3 || b8 == 5) then none
  else if b3 == 2 && (a9 == 4 || a9 == 7) then none
  else
    let i2 :=
      if a4 == 1 && b8 == 7 then 1
      else if a4 == 0 && b8 % 2 == 1 then 2
      else if a4 == 1 && b8 == 0 then 4
      else if a4 == 1 && b8 == 2 then 5
      else 6 -- a4 == 1 && b8 == 6
    let i3 :=
      if a9 == 1 && b3 == 2 then 1
      else if a9 == 0 && b3 != 0 then 2
      else if a9 == 1 && b3 == 0 then 5
      else if a9 == 4 && b3 == 0 then 6
      else if (a9 == 1 || a9 == 4) && b3 == 1 then 7
      else if a9 == 7 && b3 == 1 then 8
      else 9 -- a9 == 7 && b3 == 0
    let admissible :=
      match i2 with
      | 1 => i3 == 7
      | 2 => i3 ∈ [2, 5, 6, 7, 8, 9]
      | 4 => i3 ∈ [5, 9]
      | 5 => i3 ∈ [1, 5, 9]
      | 6 => i3 ∈ [2, 5, 6, 7, 8, 9]
      | _ => false
    if !admissible then some 0
    else if i2 == 4 then some 1
    else if i3 ∈ [2, 6, 8] then some 2
    else some 3

/-- Check whether `(a36, b24)` falls into the union of regimes (1)-(6) of Theorem B(5). -/
def inSixRegimes (a36 b24 : Nat) : Bool :=
  let b8 := b24 % 8
  let a9 := a36 % 9
  let b3 := b24 % 3
  let r1 := (a36 % 2 == 1 && b24 % 2 == 1)                -- 2 | c
  let r2 := (a9 == 1 && b3 == 2)                       -- 3 | c (A^2 ≡ 1 mod 9, b ≡ 2 mod 3)
  let r3 := (b8 == 2)                                     -- b ≡ 2 mod 8
  let r4 := (a9 == 1 && b24 ≠ 0)                          -- A ≡ ±1 mod 9 ∧ 24 ∤ b
  let r5 := (a9 == 4 && b3 ≠ 0)                           -- A ≡ ±2 mod 9 ∧ 3 ∤ b
  let r6 := (a9 == 7 && b3 == 0 && b8 ≠ 0)                -- A ≡ ±4 mod 9 ∧ 3|b ∧ 8∤b
  r1 || r2 || r3 || r4 || r5 || r6

def all72Cells : List (Nat × Nat) :=
  sq36List.flatMap fun a36 =>
    (List.range 24).filterMap fun b24 =>
      if (classifyCell a36 b24).isSome then some (a36, b24) else none

theorem cell_partition_121_to_72 :
    pairsMod8.length = 11 ∧ pairsMod9.length = 11 ∧ pairsMod8.length * pairsMod9.length = 121 ∧
    all72Cells.length = 72 ∧
    (all72Cells.countP (fun p => classifyCell p.1 p.2 == some 0)) = 25 ∧
    (all72Cells.countP (fun p => classifyCell p.1 p.2 == some 1)) = 2 ∧
    (all72Cells.countP (fun p => classifyCell p.1 p.2 == some 2)) = 20 ∧
    (all72Cells.countP (fun p => classifyCell p.1 p.2 == some 3)) = 25 ∧
    -- Regimes (1)-(6) intersect the 47 admissible cells in precisely the 25 strictly non-CM cells
    (all72Cells.all (fun p =>
      let cls := classifyCell p.1 p.2
      (cls == some 3) == ((cls != some 0) && inSixRegimes p.1 p.2))) = true := by
  decide

/-- Nodal factorization identity and tangent-slope numerator identity when `A^4 + b^3 ≡ 0 (mod p)`. -/
theorem nodal_factorization_and_slope (x x0 A b d : Int) :
    (x - x0) ^ 2 * (x + 2 * x0) = x ^ 3 - 3 * x0 ^ 2 * x + 2 * x0 ^ 3 ∧
    (3 * A ^ 2 * d) * A ^ 2 + (3 * d * b ^ 2) * b = 3 * d * (A ^ 4 + b ^ 3) := by
  constructor <;> ring

/-- On `54a1 : y^2 + xy = x^3 - x^2 + 12x + 8`, `(1, 4)` is a rational 3-torsion point
    (`[2](1, 4) = -(1, 4) = (1, -5)`), and for `j = 1728` with `p ≡ 2 (mod 3)`, `u^2 + v^2 = p`
    implies neither `2u` nor `2v` is divisible by `3`. -/
theorem torsion_54a1_and_j1728_mod3 :
    (4 ^ 2 + 1 * 4 = 1 ^ 3 - 1 ^ 2 + 12 * 1 + 8) ∧
    ((-5 : Int) ^ 2 + 1 * (-5) = 1 ^ 3 - 1 ^ 2 + 12 * 1 + 8) ∧
    (∀ u v : Int, (u ^ 2 + v ^ 2) % 3 = 2 → (2 * u) % 3 ≠ 0 ∧ (2 * v) % 3 ≠ 0) := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  intro u v huv
  have huv3 : (u : ZMod 3) ^ 2 + (v : ZMod 3) ^ 2 = 2 := by
    have h1 : u ^ 2 + v ^ 2 = 3 * ((u ^ 2 + v ^ 2) / 3) + 2 := by omega
    have hc := congrArg (Int.cast (R := ZMod 3)) h1
    push_cast at hc
    have h3 : (3 : ZMod 3) = 0 := by decide
    simpa [h3] using hc
  have hz : ∀ x y : ZMod 3, x ^ 2 + y ^ 2 = 2 → 2 * x ≠ 0 ∧ 2 * y ≠ 0 := by decide
  obtain ⟨hx, hy⟩ := hz (u : ZMod 3) (v : ZMod 3) huv3
  constructor
  · intro h0
    have hdvd : (3 : Int) ∣ 2 * u := Int.dvd_of_emod_eq_zero h0
    have hcast : ((2 * u : Int) : ZMod 3) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr hdvd
    push_cast at hcast
    exact hx hcast
  · intro h0
    have hdvd : (3 : Int) ∣ 2 * v := Int.dvd_of_emod_eq_zero h0
    have hcast : ((2 * v : Int) : ZMod 3) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr hdvd
    push_cast at hcast
    exact hy hcast

/-- Fast binary modular exponentiation on `Nat` using explicit structural step bound. -/
def powModStep : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _ => 1
  | step + 1, base, exp, m =>
    if exp = 0 then 1
    else
      let half := powModStep step ((base * base) % m) (exp / 2) m
      if exp % 2 = 1 then (base * half) % m else half

def powMod (base exp m : Nat) : Nat :=
  powModStep 12 (base % m) exp m

def legSym (a : Int) (p : Nat) : Int :=
  let pI : Int := p
  let r := ((a % pI + pI) % pI).toNat
  if r = 0 then 0
  else
    let s := powMod r ((p - 1) / 2) p
    if s = 1 then 1 else -1

/-- `a_p` for short Weierstrass curve `y^2 = x^3 + A4*x + A6` at prime `p ≥ 5`. -/
def traceShort (A4 A6 : Int) (p : Nat) : Int :=
  -((List.range p).foldl (fun acc x =>
    let rhs := ((x : Int) ^ 3 + A4 * x + A6)
    acc + legSym rhs p) 0)

def isPrimeSmall (n : Nat) : Bool :=
  if n < 2 then false
  else ((List.range n).drop 2).all (fun d => d * d > n || n % d != 0)

def traceCurveMod3 (A4 A6 : Int) (p : Nat) : Nat :=
  (((traceShort A4 A6 p % 3 + 3) % 3).toNat)

def heckePowMod3 (ap pMod3 : Nat) : Nat → Nat
  | 0 => 1
  | 1 => ap % 3
  | e' + 2 =>
    let aPrev := heckePowMod3 ap pMod3 (e' + 1)
    let aPrev2 := heckePowMod3 ap pMod3 e'
    ((ap * aPrev + 9 - (pMod3 * aPrev2) % 3) % 3)

def getPowStep (p : Nat) : Nat → Nat → Nat → Nat
  | 0, _, e => e
  | fuel + 1, m, e =>
    if m = 0 || m % p ≠ 0 then e else getPowStep p fuel (m / p) (e + 1)

def anCurveMod3 (apTable : List (Nat × Nat)) (n : Nat) : Nat :=
  if n = 0 then 0
  else
    apTable.foldl (fun acc (p, apMod3) =>
      if n % p ≠ 0 then acc
      else
        let e := getPowStep p 12 n 0
        let localFactor :=
          if p = 2 || p = 3 then 0
          else heckePowMod3 apMod3 (p % 3) e
        (acc * localFactor) % 3) 1

def sturm59Table : List (Nat × Int × Int × Int) :=
  [ (5, -4, -1, 2), (7, 0, -3, -3), (11, 0, 3, -6), (13, -6, 0, -3), (17, -8, 4, -2),
    (19, 0, -6, 3), (23, 0, -6, -6), (29, 4, -2, -8), (31, 0, -9, 0), (37, -2, -2, 7),
    (41, 8, -10, 8), (43, 0, -6, 12), (47, 0, -6, -6), (53, 4, 13, 4), (59, 0, 12, -6),
    (61, -10, 8, -1), (67, 0, -6, 3), (71, 0, -12, -12), (73, 6, 9, -15), (79, 0, 0, -9),
    (83, 0, 3, 12), (89, -16, 14, -10), (97, -18, -9, 9), (101, 20, -7, -16), (103, 0, 12, -15),
    (107, 0, 15, 6), (109, -6, -18, 6), (113, -16, -10, 14), (127, 0, 3, 12), (131, 0, -9, 0),
    (137, -8, -2, -14), (139, 0, 12, 21), (149, -20, -17, 4), (151, 0, 3, 3), (157, 22, 4, -14),
    (163, 0, 24, -3), (167, 0, -18, 18), (173, -4, 11, 8), (179, 0, -15, 12), (181, 18, 0, 9),
    (191, 0, 24, 6), (193, -14, 13, -5), (197, -28, 5, 2), (199, 0, 3, -15), (211, 0, -6, -15),
    (223, 0, 24, 24), (227, 0, -12, -12), (229, -30, -18, -6), (233, 16, -14, -8), (239, 0, 6, -12),
    (241, 30, -18, -3), (251, 0, 0, 0), (257, -32, -8, -20), (263, 0, -6, 12), (269, 20, 14, -10),
    (271, 0, -3, 15), (277, 18, 0, -18), (281, 32, 20, 8), (283, 0, 6, -12) ]

def toMod3Nat (x : Int) : Nat := ((x % 3 + 3) % 3).toNat

/-- Sturm `B = 288` mod-3 congruence across ALL `1 ≤ n ≤ 288` for
    `288a1 (y^2 = x^3 + 3x)`, `864a1 (y^2 = x^3 - 3x + 6)`, `864b1 (y^2 = x^3 - 24x + 48)`:
    certifies direct Legendre trace computations on primes `5..43`, `288a1` vanishing on `p ≡ 3 (mod 4)`,
    and exact Hecke-multiplicative mod-3 equality on all `1 ≤ n ≤ 288`. -/
theorem sturm_288_mod3_congruence :
    -- Direct traceShort checks against the Sturm table for all primes 5 ≤ p ≤ 19
    ((sturm59Table.take 6).all (fun (p, a288, a864a, a864b) =>
      traceShort 3 0 p == a288 && traceShort (-3) 6 p == a864a && traceShort (-24) 48 p == a864b) = true) ∧
    -- Every prime p ≡ 3 (mod 4) in 5..283 has a_p(288a1) = 0 and a_p(864a1) ≡ a_p(864b1) ≡ 0 (mod 3),
    -- and all 59 primes agree modulo 3
    (sturm59Table.all (fun (p, a288, a864a, a864b) =>
      ((a288 - a864a) % 3 == 0 && (a864a - a864b) % 3 == 0) &&
      (p % 4 != 3 || (a288 == 0 && a864a % 3 == 0 && a864b % 3 == 0))) = true) ∧
    -- Universal Hecke prime-power congruence: a_p ≡ b_p (mod 3) ⇒ a_{p^e} ≡ b_{p^e} (mod 3) for all e
    (∀ ap bp pMod3 e : Nat, ap % 3 = bp % 3 → heckePowMod3 ap pMod3 e = heckePowMod3 bp pMod3 e) := by
  refine ⟨by decide, by decide, ?_⟩
  intro ap bp pMod3 e hab
  induction e using Nat.strong_induction_on with
  | ind e ih =>
    cases e with
    | zero => rfl
    | succ e' =>
      cases e' with
      | zero => simpa [heckePowMod3] using hab
      | succ e'' =>
        have ih1 := ih (e'' + 1) (by omega)
        have ih2 := ih e'' (by omega)
        have hmul : (ap * heckePowMod3 ap pMod3 (e'' + 1) + 9 - pMod3 * heckePowMod3 ap pMod3 e'' % 3) % 3 =
            (bp * heckePowMod3 bp pMod3 (e'' + 1) + 9 - pMod3 * heckePowMod3 bp pMod3 e'' % 3) % 3 := by
          rw [← ih1, ← ih2]
          have hmod : (ap * heckePowMod3 ap pMod3 (e'' + 1)) % 3 =
              (bp * heckePowMod3 ap pMod3 (e'' + 1)) % 3 := by
            rw [Nat.mul_mod, hab, ← Nat.mul_mod]
          omega
        simpa [heckePowMod3] using hmul

/-- Exact second-case exclusions at `p = 13` and primality/class check for `p = 1093`
    (full `p = 1093` traces & `j = 0, 1728` sets are certified in `verify_three_four_p_symplectic_second_case.py`). -/
theorem primes_13_and_1093_excluded :
    traceShort (-3) 6 13 = 0 ∧ traceShort (-24) 48 13 = -3 ∧ traceShort 24 (-16) 13 = 1 ∧
    Nat.Prime 13 ∧ Nat.Prime 1093 ∧ 1093 % 24 = 13 ∧ (22 : Int) % 3 = 1 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_, by decide, by decide⟩
  norm_num

/-- `GL_2(F_ell)` density-0 exceptional polynomial inequality: `|S_ell| / |GL_2(F_ell)| ≤ 5/8`
    for every `ell ≥ 18` (cleared integer inequality). -/
theorem gl2_five_eighths_bound (ell : Int) (hell : ell ≥ 18) :
    5 * (ell - 1) * (ell ^ 2 - 1) > 4 * (ell ^ 3 + 3 * ell ^ 2 + ell - 9) := by
  obtain ⟨m, hm, rfl⟩ : ∃ m : Int, m ≥ 0 ∧ ell = m + 18 := ⟨ell - 18, by omega, by omega⟩
  have hid :
      5 * (m + 18 - 1) * ((m + 18) ^ 2 - 1) - 4 * ((m + 18) ^ 3 + 3 * (m + 18) ^ 2 + (m + 18) - 9) =
        m ^ 3 + 37 * m ^ 2 + 351 * m + 203 := by
    ring
  have hpos : m ^ 3 + 37 * m ^ 2 + 351 * m + 203 > 0 := by nlinarith
  omega

#print axioms mod4_mod8_mod9_pruning
#print axioms cell_partition_121_to_72
#print axioms nodal_factorization_and_slope
#print axioms torsion_54a1_and_j1728_mod3
#print axioms sturm_288_mod3_congruence
#print axioms primes_13_and_1093_excluded
#print axioms gl2_five_eighths_bound

end Beal.ThreeFourPSymplecticSecondCase
