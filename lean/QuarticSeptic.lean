module
public import QuarticDescent

/-! The two elliptic maps on septic trace directions and the finite descent
matrices in QuarticSeptic.md. Number field and local inputs are supplied by
scripts/verify_quartic_septic.py. -/
public section
namespace Beal.QuarticSeptic
section Algebra
variable {F : Type*} [Field F]

@[expose] def direct (d x : F) := x^3+14*d*x^2+49*d^2*x+49*d^3
def reverse (d x : F) := x^3-6*d*x^2+5*d^2*x-d^3

/-- A common cubic splitting field for both models. -/
theorem roots {b : F} (h : b^3+b^2-2*b-1=0) (hm : 2-b ≠ 0) (hp : 2+b ≠ 0) (d : F) :
    direct d (-7*d/(2-b)) = 0 ∧ reverse d (d/(2+b)) = 0 := by
  unfold direct reverse
  constructor
  · field_simp
    linear_combination -49*d^3*h
  · field_simp
    linear_combination -d^3*h

theorem maps {t Z W K u r N : F} (ht : t ≠ 0) (hr : t = u*r^2)
    (hk : K^2 = W*(4*Z-t^2)) (hn : K ≠ 0)
    (hd : t^7-7*Z*t^5+14*Z^2*t^3-7*Z^3*t = N^2) :
    (7*u*N/(r*t^3))^2 = direct u (-7*u*Z/t^2) ∧
    (u*W^3*N/(r*K^3))^2 = reverse (W*u) (u*W^2*Z/K^2) := by
  have h : r ≠ 0 := by
    intro h
    simp [h] at hr
    exact ht hr
  have hq : N^2 = u*r^2*(t^6-7*Z*t^4+14*Z^2*t^2-7*Z^3) := by
    rw [← hr, ← hd]
    ring
  unfold direct reverse
  constructor
  · field_simp
    rw [hq]
    ring
  · field_simp
    rw [hq, show K^6 = (K^2)^3 by ring, show K^4 = (K^2)^2 by ring, hk]
    ring
end Algebra

/-- Cancel successive leading bits. Each retained row vanishes at all
previous pivot positions. -/
@[expose] def insertRow (pivots : List ℕ) (x : ℕ) : List ℕ :=
  let y := pivots.foldl (fun a b => min a (a ^^^ b)) x
  if y = 0 then pivots else pivots ++ [y]

@[expose] def dimension (n : ℕ) (rows : List ℕ) := n - (rows.foldl insertRow []).length

theorem descent15_0_0 : dimension 14
    [5987, 6601, 11969, 10055, 11055, 11893, 15221, 0, 4528, 15200, 10200, 1868, 7156, 6587, 4528, 4347, 9436, 8124, 667, 10756, 0, 13351, 0, 13163, 0, 0, 0, 0, 0] = 3 := by decide +kernel

theorem descent15_0_1 : dimension 14
    [5987, 6601, 11969, 10055, 11055, 11893, 15221, 0, 4528, 15200, 10200, 1868, 7156, 4421, 4528, 6149, 9436, 8124, 2661, 10756, 0, 15577, 0, 15253, 0, 0, 0, 0, 0] = 2 := by decide +kernel

theorem descent47_0_0 : dimension 16
    [31886, 1310, 9505, 59305, 27210, 31034, 64657, 41704, 860, 41704, 63508, 40504, 15568, 46789, 24452, 61285, 860, 24009, 36128, 53924, 11169, 0, 0, 0, 0, 0, 40053, 0, 0, 16384, 0, 32768, 0, 49152, 0] = 1 := by decide +kernel

theorem descent47_0_1 : dimension 16
    [31886, 1310, 9505, 59305, 27210, 31034, 64657, 41704, 860, 41704, 63508, 40504, 15568, 46789, 24452, 61285, 860, 24009, 36128, 53924, 11169, 0, 0, 0, 0, 0, 40053, 0, 0, 16384, 0, 32768, 0, 49152, 0] = 1 := by decide +kernel

theorem descent79_0_0 : dimension 14
    [8865, 8593, 15674, 13530, 3609, 1289, 2402, 14944, 5552, 12240, 10816, 8320, 1424, 9144, 12240, 2552, 12880, 12448, 4584, 0, 5552, 0, 0, 9186, 2714, 0, 0, 0, 0] = 1 := by decide +kernel

theorem descent79_0_1 : dimension 14
    [8865, 8593, 15674, 13530, 3609, 1289, 2402, 14944, 5552, 12240, 10816, 8320, 1424, 9144, 12240, 2552, 12880, 12448, 4584, 0, 5552, 0, 0, 9186, 2714, 0, 0, 0, 0] = 1 := by decide +kernel

theorem descent95_0_0 : dimension 16
    [37335, 9975, 62627, 59969, 29673, 47857, 35185, 36240, 36240, 20080, 44728, 37332, 36240, 25088, 60732, 684, 64695, 41440, 36267, 28660, 0, 0, 0, 24571, 0, 44079, 0, 0, 0, 65208, 57812, 65208, 57812, 0, 0] = 1 := by decide +kernel

theorem descent95_0_1 : dimension 16
    [37335, 9975, 62627, 59969, 29673, 47857, 35185, 36240, 36240, 20080, 44728, 37332, 36240, 34881, 60732, 59629, 47833, 41440, 8580, 28660, 0, 59969, 0, 62420, 0, 0, 0, 0, 0, 65208, 57812, 65208, 57812, 0, 0] = 2 := by decide +kernel

theorem descent95_3_0 : dimension 16
    [27321, 9975, 7249, 7555, 29673, 59731, 35185, 36240, 36240, 20080, 44728, 37332, 36240, 14912, 16659, 63171, 10400, 56931, 32383, 48216, 35927, 10179, 0, 0, 0, 0, 0, 0, 0, 49152, 0, 32768, 0, 16384, 0] = 3 := by decide +kernel

theorem descent95_3_1 : dimension 16
    [27321, 9975, 7249, 7555, 29673, 59731, 35185, 36240, 36240, 20080, 44728, 37332, 36240, 14912, 16659, 63171, 10400, 56931, 32383, 48216, 35927, 10179, 0, 0, 0, 0, 0, 0, 0, 49152, 0, 32768, 0, 16384, 0] = 3 := by decide +kernel

theorem descent127_0_0 : dimension 14
    [4407, 1411, 11898, 11590, 14331, 11211, 6514, 12400, 1948, 14316, 2352, 9836, 4480, 160, 9932, 128, 15964, 12326, 14614, 14188, 0, 0, 3834, 6320, 0, 0, 0, 0, 0] = 3 := by decide +kernel

theorem descent127_0_1 : dimension 16
    [20791, 50563, 61050, 11590, 14331, 11211, 6514, 45168, 1948, 47084, 2352, 42604, 4480, 49312, 26316, 128, 48732, 28710, 30998, 46956, 0, 0, 52986, 6320, 0, 0, 0, 0, 0, 31189, 51071, 31189, 51071, 0, 0] = 3 := by decide +kernel

section Local
variable {F : Type*} [Field F]

/-- The two factors in the change of abscissa. The second vanishes at
the simple place and is a unit at a common nontrivial seventh root. -/
theorem change (h k : F) :
    -7*h*(k+1)^2 - (-7*k)*(h+1)^2 = 7*(h-k)*(h*k-1) := by ring

theorem seventh (h k : F) :
    h^7-k^7 = (h-k)*(h^6+h^5*k+h^4*k^2+h^3*k^3+h^2*k^4+h*k^5+k^6) := by ring

/-- First-order expansion with an arbitrary exponent in the dual numbers. -/
theorem first {F : Type*} [CommRing F] {s : F} (hs : s^2 = 0) (a : F) (n : ℕ) :
    (1+a*s)^n = 1+n*a*s := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,ih,Nat.cast_succ]
    linear_combination (n:F)*a^2*hs

theorem central [CharZero F] : ((7:F)/8)^2 = direct 1 (-7/4) := by
  unfold direct
  norm_num

/-- Clear the factors of two using
x' = 4x, y' = 8y (with no translation of x'). -/
theorem scaled (x : F) :
    64*direct 1 x = (4*x)^3+56*(4*x)^2+784*(4*x)+3136 := by
  unfold direct
  ring

end Local

/-- Valuations of nonzero logarithms of P and G at two places. The
integer k is the p-order of their common rational multiplier up to sign.
The odd order follows from the rational ratio with the difference.
At the ramified place log(P) agrees through order two with an unramified
element. In both places the sign used to take the difference is arbitrary. -/
theorem two_places {r g j l k : ℤ}
    (hr : r = g + 2*k) (hs : j = l + k)
    (hodd : ∃ i : ℤ, r = 1 + 2*i)
    (hnear : r ≥ 3 ∨ ∃ n : ℤ, r = 2*n)
    (hd : (r = 1 ∧ 1 ≤ g) ∨ (g = 1 ∧ 1 ≤ r) ∨ (r = g ∧ r ≤ 1))
    (hj : j ≤ 1) (hl : 1 ≤ l ∨ j = l) : False := by
  obtain ⟨i,hi⟩ := hodd
  rcases hnear with h | ⟨n, h⟩ <;> omega

/-- Jacobian coordinates on the integral model through (-7,7).
Binary doubling and addition of this fixed affine point. -/
structure Point where
  x : ℕ
  y : ℕ
  z : ℕ

def step (m : ℕ) (P : Point) (add : Bool) : Point :=
  let sub := fun a b : ℕ => (a+m-b%m)%m
  let z := P.z^2%m
  let t := if add then ((m-7)*z)%m else P.x
  let h := if add then sub t P.x else (2*P.y)%m
  let s := if add then sub (7*P.z*z) P.y else
    (3*P.x^2+112*P.x*z+784*z^2)%m
  let x := sub (s*s) (h*h*(P.x+t+56*z))
  let y := sub (s*sub (P.x*h*h) x) (h^3*P.y)
  ⟨x,y,(h*P.z)%m⟩

def orderTest (p n v : ℕ) (bits : List Bool) : Bool :=
  let m := p^3
  let P := bits.foldl (fun R bit =>
    let S := step m R false
    if bit then step m S true else S) (Point.mk (m-7) 7 1)
  bits.foldl (fun a bit => 2*a+bit.toNat) 1 == n &&
    P.x%p != 0 && P.y%p != 0 && P.z%p^v == 0 && P.z%p^(v+1) != 0

theorem order_five : orderTest 5 7 1 [true,true] = true := by decide +kernel

theorem order_127 : orderTest 127 120 1 [true,true,true,false,false,false] = true := by
  decide +kernel

theorem central_orders :
    orderTest 47 43 1 [false,true,false,true,true] = true ∧
    orderTest 79 79 1 [false,false,true,true,true,true] = true ∧
    orderTest 19 19 2 [false,false,true,true] = true := by decide +kernel

theorem offsets :
    (2*3*1*9 : ℕ)%47 ≠ (7*9)%47 ∧
    (2*3*1*7 : ℕ)%79 ≠ (7*7)%79 ∧
    (2*1*3*1 : ℕ)%19 ≠ 0 := by decide +kernel

#print axioms first
#print axioms roots
#print axioms maps
#print axioms descent127_0_1
#print axioms two_places
#print axioms central_orders
end Beal.QuarticSeptic
