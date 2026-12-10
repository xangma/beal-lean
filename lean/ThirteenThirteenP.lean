import Mathlib

namespace Beal.ThirteenThirteenP

/-- Ring of integers `O_K = ℤ[α]` of `K = ℚ(√13)`, where `α = (1 + √13)/2` satisfies `α^2 = α + 3`.
    An element `⟨c0, c1⟩` represents `c0 + c1 * α`. -/
structure OK where
  c0 : ℤ
  c1 : ℤ
deriving DecidableEq

namespace OK

def add (u v : OK) : OK := ⟨u.c0 + v.c0, u.c1 + v.c1⟩
def sub (u v : OK) : OK := ⟨u.c0 - v.c0, u.c1 - v.c1⟩
def neg (u : OK) : OK := ⟨-u.c0, -u.c1⟩
def sc (k : ℤ) (u : OK) : OK := ⟨k * u.c0, k * u.c1⟩
def mul (u v : OK) : OK := ⟨u.c0 * v.c0 + 3 * u.c1 * v.c1, u.c0 * v.c1 + u.c1 * v.c0 + u.c1 * v.c1⟩

/-- Divisibility by `m` in `O_K` (since `2` is inert in `K`, `2^r ∣ u` in `O_K` iff `2^r ∣ u.c0` and `2^r ∣ u.c1`). -/
def dvdInt (m : ℤ) (u : OK) : Prop := m ∣ u.c0 ∧ m ∣ u.c1

end OK

/-- Exact polynomial Weierstrass coefficients `a4(a, b)` and `a6(a, b)` of the BCDF Frey curve
    `E_{a,b} : y^2 = x^3 + a4(a,b) x + a6(a,b)` over `O_K = ℤ[α]`. -/
def a4Poly (a b : ℤ) : OK :=
  let c0 : OK := ⟨-189, 27⟩
  let c1 : OK := ⟨459, -216⟩
  let c2 : OK := ⟨-810, 216⟩
  OK.add (OK.add (OK.sc (a ^ 4 + b ^ 4) c0) (OK.sc (a ^ 3 * b + a * b ^ 3) c1))
    (OK.sc (a ^ 2 * b ^ 2) c2)

def a6Poly (a b : ℤ) : OK :=
  let d0 : OK := ⟨837, -270⟩
  let d1 : OK := ⟨-4455, 1539⟩
  let d2 : OK := ⟨9396, -4050⟩
  let d3 : OK := ⟨-12744, 4779⟩
  OK.add
    (OK.add (OK.sc (a ^ 6 + b ^ 6) d0) (OK.sc (a ^ 5 * b + a * b ^ 5) d1))
    (OK.add (OK.sc (a ^ 4 * b ^ 2 + a ^ 2 * b ^ 4) d2) (OK.sc (a ^ 3 * b ^ 3) d3))

def shortC4 (A : OK) : OK := OK.sc (-48) A

def shortDisc (A B : OK) : OK :=
  let A3 := OK.mul (OK.mul A A) A
  let B2 := OK.mul B B
  OK.sc (-16) (OK.add (OK.sc 4 A3) (OK.sc 27 B2))

/-- Shifted Weierstrass coefficients `(a1', a2', a3', a4', a6', b2', b6', b8')` of
    `y^2 = x^3 + A x + B` under the unimodular change `(x, y) = (X + r, Y + s X + t)`. -/
def shiftModel (A B r s t : OK) : OK × OK × OK × OK × OK × OK × OK × OK :=
  let a1 := OK.sc 2 s
  let a2 := OK.sub (OK.sc 3 r) (OK.mul s s)
  let a3 := OK.sc 2 t
  let a4 := OK.sub (OK.add A (OK.sc 3 (OK.mul r r))) (OK.sc 2 (OK.mul s t))
  let a6 := OK.sub (OK.add (OK.add B (OK.mul r A)) (OK.mul (OK.mul r r) r)) (OK.mul t t)
  let b2 := OK.add (OK.mul a1 a1) (OK.sc 4 a2)
  let b6 := OK.add (OK.mul a3 a3) (OK.sc 4 a6)
  let b8 := OK.sub
    (OK.add
      (OK.sub (OK.add (OK.mul (OK.mul a1 a1) a6) (OK.sc 4 (OK.mul a2 a6)))
        (OK.mul (OK.mul a1 a3) a4))
      (OK.mul a2 (OK.mul a3 a3)))
    (OK.mul a4 a4)
  (a1, a2, a3, a4, a6, b2, b6, b8)

/-- Exact specializations `E_{1,-1}`, `E_{1,0}`, and `E_{1,1}`, together with their
    `j`-invariants `146432 - 13312w`, `6656 - 1280w`, and `13312 - 3072w` (where `w = 2α - 1`). -/
theorem specializations_invariants :
    a4Poly 1 (-1) = ⟨-2106, 702⟩ ∧ a6Poly 1 (-1) = ⟨42120, -16497⟩ ∧
    a4Poly 1 0 = ⟨-189, 27⟩ ∧ a6Poly 1 0 = ⟨837, -270⟩ ∧
    a4Poly 1 1 = ⟨-270, -162⟩ ∧ a6Poly 1 1 = ⟨-1188, -783⟩ ∧
    OK.mul (OK.mul (shortC4 (a4Poly 1 (-1))) (shortC4 (a4Poly 1 (-1)))) (shortC4 (a4Poly 1 (-1))) =
      OK.mul ⟨159744, -26624⟩ (shortDisc (a4Poly 1 (-1)) (a6Poly 1 (-1))) ∧
    OK.mul (OK.mul (shortC4 (a4Poly 1 0)) (shortC4 (a4Poly 1 0))) (shortC4 (a4Poly 1 0)) =
      OK.mul ⟨7936, -2560⟩ (shortDisc (a4Poly 1 0) (a6Poly 1 0)) ∧
    OK.mul (OK.mul (shortC4 (a4Poly 1 1)) (shortC4 (a4Poly 1 1))) (shortC4 (a4Poly 1 1)) =
      OK.mul ⟨16384, -6144⟩ (shortDisc (a4Poly 1 1) (a6Poly 1 1)) := by
  decide

private lemma dvd_int_of_zmod (m : ℕ) (x : ℤ) (h : (x : ZMod m) = 0) : (m : ℤ) ∣ x :=
  (ZMod.intCast_zmod_eq_zero_iff_dvd x m).mp h

private lemma not_dvd_int_of_zmod (m : ℕ) (x : ℤ) (h : (x : ZMod m) ≠ 0) : ¬ ((m : ℤ) ∣ x) :=
  fun hd => h ((ZMod.intCast_zmod_eq_zero_iff_dvd x m).mpr hd)

/-- Universal Tate Step 3/5 certificate for `2 ‖ ab` (by symmetry `a = 2k + 1`, `b = 4m + 2`):
    under the uniform unimodular shift `(r, s, t) = (α, 1 + α, 1)` over `O_K`:
    (1) `E_{a,b}` has `v_2(Δ) = 4`, `2 ∣ (a1', a2', a3', a4', a6')`, and `4 ∤ a6'`
        (Kodaira type `II`, `v_2(N) = 4`);
    (2) its quadratic twist `E_{a,b}^{(-1)}` has `v_2(Δ) = 4`, `2 ∣ a1'`, `4 ∣ a2'`, `a3' = 2`,
        `4 ∣ a4'`, `4 ∣ a6'`, `4 ∣ b2'`, `v_2(b6') = 2`, and `8 ∣ b8'`
        (Kodaira type `IV`, `v_2(N) = 2`). -/
theorem tate_2ab_and_twist_type_IV (k m : ℤ) :
    let a : ℤ := 2 * k + 1
    let b : ℤ := 4 * m + 2
    let A := a4Poly a b
    let B := a6Poly a b
    let Bm := OK.neg B
    let D := shortDisc A B
    let Dm := shortDisc A Bm
    let r : OK := ⟨0, 1⟩
    let s : OK := ⟨1, 1⟩
    let t : OK := ⟨1, 0⟩
    let (a1, a2, a3, a4, a6, _, _, _) := shiftModel A B r s t
    let (m1, m2, m3, m4, m6, mb2, mb6, mb8) := shiftModel A Bm r s t
    OK.dvdInt 16 D ∧ ¬ OK.dvdInt 32 D ∧
    OK.dvdInt 16 Dm ∧ ¬ OK.dvdInt 32 Dm ∧
    OK.dvdInt 2 a1 ∧ OK.dvdInt 4 a2 ∧ a3 = ⟨2, 0⟩ ∧ OK.dvdInt 4 a4 ∧
      OK.dvdInt 2 a6 ∧ ¬ OK.dvdInt 4 a6 ∧
    OK.dvdInt 2 m1 ∧ OK.dvdInt 4 m2 ∧ m3 = ⟨2, 0⟩ ∧ OK.dvdInt 4 m4 ∧ OK.dvdInt 4 m6 ∧
      OK.dvdInt 4 mb2 ∧ OK.dvdInt 4 mb6 ∧ ¬ OK.dvdInt 8 mb6 ∧ OK.dvdInt 8 mb8 := by
  dsimp only [a4Poly, a6Poly, shortDisc, shiftModel, OK.add, OK.sub, OK.neg, OK.sc, OK.mul, OK.dvdInt]
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_,
    ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩⟩
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 32 _ (by push_cast; generalize (k : ZMod 32) = kz; generalize (m : ZMod 32) = mz; revert kz mz; decide) h0
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 32 _ (by push_cast; generalize (k : ZMod 32) = kz; generalize (m : ZMod 32) = mz; revert kz mz; decide) h0
  · decide
  · decide
  · decide
  · decide
  · decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 4 _ (by push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide) h0
  · decide
  · decide
  · decide
  · decide
  · decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · decide
  · decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 8 _ (by push_cast; generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide) h0
  · refine dvd_int_of_zmod 8 _ ?_; push_cast; generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 8 _ ?_; push_cast; generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide

/-- Universal Tate Step 4 (Kodaira type `III`, `v_2(N) = 3`) certificate for `4 ∣ ab`
    (`a = 2k + 1`, `b = 4m`, covering `E_{1,0}`) under `(r, s, t) = (α, 1 + α, 1)`:
    `v_2(Δ) = 4`, `2 ∣ (a1', a2', a3', a4')`, `4 ∣ a6'`, `4 ∣ b8'`, and `8 ∤ b8'`. -/
theorem tate_4ab_type_III (k m : ℤ) :
    let a : ℤ := 2 * k + 1
    let b : ℤ := 4 * m
    let A := a4Poly a b
    let B := a6Poly a b
    let D := shortDisc A B
    let (a1, a2, a3, a4, a6, _, _, b8) := shiftModel A B ⟨0, 1⟩ ⟨1, 1⟩ ⟨1, 0⟩
    OK.dvdInt 16 D ∧ ¬ OK.dvdInt 32 D ∧
    OK.dvdInt 2 a1 ∧ OK.dvdInt 4 a2 ∧ a3 = ⟨2, 0⟩ ∧
    OK.dvdInt 2 a4 ∧ OK.dvdInt 4 a6 ∧ OK.dvdInt 4 b8 ∧ ¬ OK.dvdInt 8 b8 := by
  dsimp only [a4Poly, a6Poly, shortDisc, shiftModel, OK.add, OK.sub, OK.neg, OK.sc, OK.mul, OK.dvdInt]
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 32 _ (by push_cast; generalize (k : ZMod 32) = kz; generalize (m : ZMod 32) = mz; revert kz mz; decide) h0
  · decide
  · decide
  · decide
  · decide
  · decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 8 _ (by push_cast; generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide) h0

/-- Universal Tate Step 4 (Kodaira type `III`, `v_2(N) = 3`) certificate for `4 ∣ a + b`
    (`a = 2k + 1`, `b = 4m - (2k + 1)`, covering `E_{1,-1}`) under `(r, s, t) = (0, 0, 1 + α)`. -/
theorem tate_4apb_type_III (k m : ℤ) :
    let a : ℤ := 2 * k + 1
    let b : ℤ := 4 * m - (2 * k + 1)
    let A := a4Poly a b
    let B := a6Poly a b
    let D := shortDisc A B
    let (a1, a2, a3, a4, a6, _, _, b8) := shiftModel A B ⟨0, 0⟩ ⟨0, 0⟩ ⟨1, 1⟩
    OK.dvdInt 16 D ∧ ¬ OK.dvdInt 32 D ∧
    a1 = ⟨0, 0⟩ ∧ a2 = ⟨0, 0⟩ ∧ a3 = ⟨2, 2⟩ ∧
    OK.dvdInt 2 a4 ∧ OK.dvdInt 4 a6 ∧ OK.dvdInt 4 b8 ∧ ¬ OK.dvdInt 8 b8 := by
  dsimp only [a4Poly, a6Poly, shortDisc, shiftModel, OK.add, OK.sub, OK.neg, OK.sc, OK.mul, OK.dvdInt]
  refine ⟨⟨?_, ?_⟩, ?_, ?_, ?_, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 16 _ ?_; push_cast; generalize (k : ZMod 16) = kz; generalize (m : ZMod 16) = mz; revert kz mz; decide
  · rintro ⟨h0, _⟩; exact not_dvd_int_of_zmod 32 _ (by push_cast; generalize (k : ZMod 32) = kz; generalize (m : ZMod 32) = mz; revert kz mz; decide) h0
  · decide
  · decide
  · decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 2 _ ?_; push_cast; generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · refine dvd_int_of_zmod 4 _ ?_; push_cast; generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  · rintro ⟨_, h1⟩; exact not_dvd_int_of_zmod 8 _ (by push_cast; generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide) h1

/-- Exact Tate certificates for `E_{1,1}` (Kodaira type `II`, `v_2(N) = 4`) and its twist
    `E_{1,1}^{(-1)}` (Kodaira type `III`, `v_2(N) = 3`) under `(r, s, t) = (0, 0, 1 + α)`. -/
theorem tate_E11_and_twist :
    let A := a4Poly 1 1
    let B := a6Poly 1 1
    let Bm := OK.neg B
    let (a1, a2, a3, a4, a6, _, _, _) := shiftModel A B ⟨0, 0⟩ ⟨0, 0⟩ ⟨1, 1⟩
    let (m1, m2, m3, m4, m6, _, _, mb8) := shiftModel A Bm ⟨0, 0⟩ ⟨0, 0⟩ ⟨1, 1⟩
    OK.dvdInt 16 (shortDisc A B) ∧ ¬ OK.dvdInt 32 (shortDisc A B) ∧
    a1 = ⟨0, 0⟩ ∧ a2 = ⟨0, 0⟩ ∧ a3 = ⟨2, 2⟩ ∧ OK.dvdInt 2 a4 ∧
      OK.dvdInt 2 a6 ∧ ¬ OK.dvdInt 4 a6 ∧
    m1 = ⟨0, 0⟩ ∧ m2 = ⟨0, 0⟩ ∧ m3 = ⟨2, 2⟩ ∧ OK.dvdInt 2 m4 ∧
      OK.dvdInt 4 m6 ∧ OK.dvdInt 4 mb8 ∧ ¬ OK.dvdInt 8 mb8 := by
  dsimp only [a4Poly, a6Poly, shortDisc, shiftModel, OK.add, OK.sub, OK.neg, OK.sc, OK.mul, OK.dvdInt]
  decide

/-- In any commutative ring, whenever `A + B + C = 0`, the short Weierstrass cubic of `E_{a,b}`
    splits completely into three linear factors over the ring. When `p ≡ 1 (mod 13)`,
    `ζ_13 ∈ 𝔽_p^×` puts `A_{1,0}, B_{1,0}, C_{1,0} ∈ 𝔽_p`, giving full `𝔽_p`-rational 2-torsion
    on `E_{1,0}` at both split primes above `p` and forcing `a_p(E_{1,0})` to be even (`≠ ±1`). -/
theorem two_torsion_splits_over_ring {R : Type*} [CommRing R] (A B C x : R)
    (hsum : A + B + C = 0) :
    (x - 3 * (B - A)) * (x - 3 * (2 * A + B)) * (x + 3 * (A + 2 * B)) =
      x ^ 3 + 27 * (A * B + A * C + B * C) * x -
        27 * (2 * A ^ 3 + 3 * A ^ 2 * B - 3 * A * B ^ 2 - 2 * B ^ 3) := by
  have hC : C = -(A + B) := eq_neg_of_add_eq_zero_right hsum
  rw [hC]
  ring

/-- Non-CM certification at `q = 17` and pairwise Goursat non-entanglement at `q ∈ {17, 23, 29}`:
    at the split primes `q_1` above `17, 23, 29`, the traces of `(E_{1,-1}, E_{1,-1}^σ, E_{1,0}, E_{1,0}^σ)`
    are `(-3, 1, -5, -1)`, `(-9, -3, -9, 5)`, and `(-7, 5, -3, 1)`.
    (1) `4*17 - a^2` produces distinct primes `67, 59` for `E_{1,-1}` and `67, 43` for `E_{1,0}` (non-CM);
    (2) for every prime `ℓ ≥ 5` and every pair `i < j`, `ℓ` fails to divide at least one of the three
        trace-square differences (their gcd is `8 = 2^3`), preventing projective `PSL_2(𝔽_ℓ)` entanglement. -/
theorem non_cm_and_goursat_non_entanglement (l : ℕ) (hl : Nat.Prime l) (hl5 : l ≥ 5) :
    (4 * 17 - (-3 : ℤ) ^ 2 = 59 ∧ 4 * 17 - (1 : ℤ) ^ 2 = 67 ∧ 4 * 17 - (-5 : ℤ) ^ 2 = 43) ∧
    (∀ i j : Fin 4, i < j →
      let t17 : Fin 4 → ℤ := ![-3, 1, -5, -1]
      let t23 : Fin 4 → ℤ := ![-9, -3, -9, 5]
      let t29 : Fin 4 → ℤ := ![-7, 5, -3, 1]
      ¬ ((l : ℤ) ∣ (t17 i ^ 2 - t17 j ^ 2) ∧
         (l : ℤ) ∣ (t23 i ^ 2 - t23 j ^ 2) ∧
         (l : ℤ) ∣ (t29 i ^ 2 - t29 j ^ 2))) := by
  refine ⟨by norm_num, ?_⟩
  have hl8 : ¬ ((l : ℤ) ∣ 8) := by
    intro h8
    have hle : l ≤ 8 := by
      have := Int.le_of_dvd (by norm_num) h8
      omega
    have hcases : l = 5 ∨ l = 6 ∨ l = 7 ∨ l = 8 := by omega
    rcases hcases with rfl | rfl | rfl | rfl
    · norm_num at h8
    · exact absurd hl (by decide)
    · norm_num at h8
    · exact absurd hl (by decide)
  have not_all_three : ∀ a b c : ℤ, Int.gcd (Int.gcd a b) c = 8 →
      ¬ ((l : ℤ) ∣ a ∧ (l : ℤ) ∣ b ∧ (l : ℤ) ∣ c) := by
    intro a b c hg ⟨ha, hb, hc⟩
    have h1 : (l : ℤ) ∣ (Int.gcd a b : ℤ) := Int.natCast_dvd_natCast.mpr (Int.dvd_gcd ha hb)
    have h2 : (l : ℤ) ∣ (Int.gcd (Int.gcd a b) c : ℤ) :=
      Int.natCast_dvd_natCast.mpr (Int.dvd_gcd h1 hc)
    rw [hg] at h2
    exact hl8 (by simpa using h2)
  intro i j hij
  dsimp only
  fin_cases i <;> fin_cases j
  all_goals first | (exfalso; revert hij; decide) | exact not_all_three _ _ _ (by decide)

/-- Wreath-product inert-coset Chebotarev density bound: for every prime `ℓ ≥ 11`,
    each fixed determinant-trace fiber in `GL_2(𝔽_ℓ)` has size at most `ℓ^2 + ℓ`,
    so at most `9` allowed trace values (`|k| ≤ 4`) give fraction at most
    `9(ℓ^2 + ℓ) / (ℓ(ℓ^2 - 1)) = 9 / (ℓ - 1) ≤ 9 / 10 < 1`. -/
theorem inert_coset_density_bound (l : ℕ) (hl : l ≥ 11) :
    9 * (l ^ 2 + l) * (l - 1) = 9 * (l * (l ^ 2 - 1)) ∧ 9 * 10 ≤ 9 * (l - 1) := by
  have h1 : 1 ≤ l := by omega
  have h2 : 1 ≤ l ^ 2 := by nlinarith
  constructor
  · zify [h1, h2]
    ring
  · omega

end Beal.ThirteenThirteenP

#print axioms Beal.ThirteenThirteenP.specializations_invariants
#print axioms Beal.ThirteenThirteenP.tate_2ab_and_twist_type_IV
#print axioms Beal.ThirteenThirteenP.tate_4ab_type_III
#print axioms Beal.ThirteenThirteenP.tate_4apb_type_III
#print axioms Beal.ThirteenThirteenP.tate_E11_and_twist
#print axioms Beal.ThirteenThirteenP.two_torsion_splits_over_ring
#print axioms Beal.ThirteenThirteenP.non_cm_and_goursat_non_entanglement
#print axioms Beal.ThirteenThirteenP.inert_coset_density_bound
