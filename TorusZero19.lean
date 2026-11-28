import Init

/-! Integer polynomial certificate for the paired-zero inequality in TorusClass19.md.
Coefficients are in ascending order of the variable u on each quarter of [0,1]. -/
namespace Beal.TorusZero19

private abbrev Poly := List Int

private def add : Poly → Poly → Poly
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: add p q

private def scale (a : Int) (p : Poly) : Poly := p.map (a * ·)
private def sub (p q : Poly) : Poly := add p (scale (-1) q)

private def mul : Poly → Poly → Poly
  | [], _ => []
  | a :: p, q => add (scale a q) (0 :: mul p q)

private def pow (p : Poly) : Nat → Poly
  | 0 => [1]
  | k+1 => mul p (pow p k)

/-- First four real power numerators for a scaled complex number whose real
part is a and squared modulus is b. -/
private def moments (a b : Poly) : List Poly :=
  let twice := scale 2 a
  let m₂ := sub (mul twice a) b
  let m₃ := sub (mul twice m₂) (mul b a)
  let m₄ := sub (mul twice m₃) (mul b m₂)
  [a, m₂, m₃, m₄]

private def certificate (j : Nat) : Poly :=
  -- x=t/s. The reflected real part is 3t/a and squared modulus is t/a.
  let t : Poly := [j, j+1]
  let s : Poly := [4, 4]
  let a := add s (scale 8 t)
  let b := add s (scale 3 t)
  let as' := mul a s
  let other := mul (sub s t) b
  let n := sub as' other
  let d := add as' other
  let trunc := ([1,3,5,7,9,11,13,15] : List Nat).foldl (fun acc (m : Nat) =>
    add acc (scale (Int.ofNat (45045 / m)) (mul (pow n m) (pow d (15-m))))) []
  let w := moments t (mul t s)
  let v := moments (scale 3 t) (mul t a)
  let weights : List Int := [480,176,33,132] -- 528 times the coefficients of P
  let rhs := (List.range 4).foldl (fun acc i =>
    let l := mul w[i]! (mul (pow s (3-i)) (pow a 4))
    let r := mul v[i]! (mul (pow a (3-i)) (pow s 4))
    add acc (scale weights[i]! (add l r))) []
  sub (scale 528 (mul trunc (mul (pow s 4) (pow a 4))))
      (scale 45045 (mul (pow d 15) rhs))

set_option maxRecDepth 16384 in
set_option maxHeartbeats 2000000 in
theorem pairedZeroQuarterCoefficients :
    (List.range 4).all (fun j =>
      let p := certificate j
      p.length == 39 && p.all (fun a => decide (0 ≤ a))) = true := by
  decide +kernel

end Beal.TorusZero19
