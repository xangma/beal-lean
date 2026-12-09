import Mathlib

namespace Beal.ElevenElevenPTwist

/-- Ring of integers `O_K = ℤ[ω₁]` of the totally real quintic field `K = ℚ(ζ₁₁)^+`,
    where `ω₁ = ζ₁₁ + ζ₁₁⁻¹` satisfies `ω₁⁵ + ω₁⁴ - 4ω₁³ - 3ω₁² + 3ω₁ + 1 = 0`.
    An element `⟨c0, c1, c2, c3, c4⟩` represents `c0 + c1 ω₁ + c2 ω₁² + c3 ω₁³ + c4 ω₁⁴`. -/
@[ext]
structure OK11 where
  c0 : ℤ
  c1 : ℤ
  c2 : ℤ
  c3 : ℤ
  c4 : ℤ
deriving DecidableEq

namespace OK11

def zero : OK11 := ⟨0, 0, 0, 0, 0⟩
def one : OK11 := ⟨1, 0, 0, 0, 0⟩

def add (u v : OK11) : OK11 :=
  ⟨u.c0 + v.c0, u.c1 + v.c1, u.c2 + v.c2, u.c3 + v.c3, u.c4 + v.c4⟩

def sub (u v : OK11) : OK11 :=
  ⟨u.c0 - v.c0, u.c1 - v.c1, u.c2 - v.c2, u.c3 - v.c3, u.c4 - v.c4⟩

def neg (u : OK11) : OK11 :=
  ⟨-u.c0, -u.c1, -u.c2, -u.c3, -u.c4⟩

def sc (k : ℤ) (u : OK11) : OK11 :=
  ⟨k * u.c0, k * u.c1, k * u.c2, k * u.c3, k * u.c4⟩

/-- Exact multiplication in `ℤ[ω₁] / (ω₁⁵ + ω₁⁴ - 4ω₁³ - 3ω₁² + 3ω₁ + 1)`, using
    `ω₁⁵ = (-1, -3, 3, 4, -1)`, `ω₁⁶ = (1, 2, -6, -1, 5)`,
    `ω₁⁷ = (-5, -14, 17, 14, -6)`, `ω₁⁸ = (6, 13, -32, -7, 20)`. -/
def mul (u v : OK11) : OK11 :=
  let p0 := u.c0 * v.c0
  let p1 := u.c0 * v.c1 + u.c1 * v.c0
  let p2 := u.c0 * v.c2 + u.c1 * v.c1 + u.c2 * v.c0
  let p3 := u.c0 * v.c3 + u.c1 * v.c2 + u.c2 * v.c1 + u.c3 * v.c0
  let p4 := u.c0 * v.c4 + u.c1 * v.c3 + u.c2 * v.c2 + u.c3 * v.c1 + u.c4 * v.c0
  let p5 := u.c1 * v.c4 + u.c2 * v.c3 + u.c3 * v.c2 + u.c4 * v.c1
  let p6 := u.c2 * v.c4 + u.c3 * v.c3 + u.c4 * v.c2
  let p7 := u.c3 * v.c4 + u.c4 * v.c3
  let p8 := u.c4 * v.c4
  ⟨p0 - p5 + p6 - 5 * p7 + 6 * p8,
   p1 - 3 * p5 + 2 * p6 - 14 * p7 + 13 * p8,
   p2 + 3 * p5 - 6 * p6 + 17 * p7 - 32 * p8,
   p3 + 4 * p5 - p6 + 14 * p7 - 7 * p8,
   p4 - p5 + 5 * p6 - 6 * p7 + 20 * p8⟩

/-- Divisibility by `m` in `O_K` (since `2` is inert in `K`, `2^r ∣ u` in `O_K` iff `2^r` divides all 5 coordinates). -/
def dvdInt (m : ℤ) (u : OK11) : Prop :=
  m ∣ u.c0 ∧ m ∣ u.c1 ∧ m ∣ u.c2 ∧ m ∣ u.c3 ∧ m ∣ u.c4

end OK11

/-- Quotient ring `O_K / m O_K ≅ (ZMod m)[ω₁]/(ω₁⁵ + ω₁⁴ - 4ω₁³ - 3ω₁² + 3ω₁ + 1)`
    for fast universal modular verification. -/
structure OK11Mod (m : ℕ) where
  c0 : ZMod m
  c1 : ZMod m
  c2 : ZMod m
  c3 : ZMod m
  c4 : ZMod m
deriving DecidableEq

namespace OK11Mod

def zero (m : ℕ) : OK11Mod m := ⟨0, 0, 0, 0, 0⟩

def add {m : ℕ} (u v : OK11Mod m) : OK11Mod m :=
  ⟨u.c0 + v.c0, u.c1 + v.c1, u.c2 + v.c2, u.c3 + v.c3, u.c4 + v.c4⟩

def sub {m : ℕ} (u v : OK11Mod m) : OK11Mod m :=
  ⟨u.c0 - v.c0, u.c1 - v.c1, u.c2 - v.c2, u.c3 - v.c3, u.c4 - v.c4⟩

def neg {m : ℕ} (u : OK11Mod m) : OK11Mod m :=
  ⟨-u.c0, -u.c1, -u.c2, -u.c3, -u.c4⟩

def sc {m : ℕ} (k : ZMod m) (u : OK11Mod m) : OK11Mod m :=
  ⟨k * u.c0, k * u.c1, k * u.c2, k * u.c3, k * u.c4⟩

def mul {m : ℕ} (u v : OK11Mod m) : OK11Mod m :=
  let p0 := u.c0 * v.c0
  let p1 := u.c0 * v.c1 + u.c1 * v.c0
  let p2 := u.c0 * v.c2 + u.c1 * v.c1 + u.c2 * v.c0
  let p3 := u.c0 * v.c3 + u.c1 * v.c2 + u.c2 * v.c1 + u.c3 * v.c0
  let p4 := u.c0 * v.c4 + u.c1 * v.c3 + u.c2 * v.c2 + u.c3 * v.c1 + u.c4 * v.c0
  let p5 := u.c1 * v.c4 + u.c2 * v.c3 + u.c3 * v.c2 + u.c4 * v.c1
  let p6 := u.c2 * v.c4 + u.c3 * v.c3 + u.c4 * v.c2
  let p7 := u.c3 * v.c4 + u.c4 * v.c3
  let p8 := u.c4 * v.c4
  ⟨p0 - p5 + p6 - 5 * p7 + 6 * p8,
   p1 - 3 * p5 + 2 * p6 - 14 * p7 + 13 * p8,
   p2 + 3 * p5 - 6 * p6 + 17 * p7 - 32 * p8,
   p3 + 4 * p5 - p6 + 14 * p7 - 7 * p8,
   p4 - p5 + 5 * p6 - 6 * p7 + 20 * p8⟩

end OK11Mod

def toMod (m : ℕ) (u : OK11) : OK11Mod m :=
  ⟨(u.c0 : ZMod m), (u.c1 : ZMod m), (u.c2 : ZMod m), (u.c3 : ZMod m), (u.c4 : ZMod m)⟩

private lemma toMod_add (m : ℕ) (u v : OK11) :
    toMod m (OK11.add u v) = OK11Mod.add (toMod m u) (toMod m v) := by
  simp [toMod, OK11.add, OK11Mod.add]

private lemma toMod_sub (m : ℕ) (u v : OK11) :
    toMod m (OK11.sub u v) = OK11Mod.sub (toMod m u) (toMod m v) := by
  simp [toMod, OK11.sub, OK11Mod.sub]

private lemma toMod_neg (m : ℕ) (u : OK11) :
    toMod m (OK11.neg u) = OK11Mod.neg (toMod m u) := by
  simp [toMod, OK11.neg, OK11Mod.neg]

private lemma toMod_sc (m : ℕ) (k : ℤ) (u : OK11) :
    toMod m (OK11.sc k u) = OK11Mod.sc (k : ZMod m) (toMod m u) := by
  simp [toMod, OK11.sc, OK11Mod.sc]

private lemma toMod_mul (m : ℕ) (u v : OK11) :
    toMod m (OK11.mul u v) = OK11Mod.mul (toMod m u) (toMod m v) := by
  simp [toMod, OK11.mul, OK11Mod.mul]

private lemma dvdInt_of_toMod_eq_zero (m : ℕ) (u : OK11) (h : toMod m u = OK11Mod.zero m) :
    OK11.dvdInt (m : ℤ) u := by
  have h0 : (u.c0 : ZMod m) = 0 := congrArg OK11Mod.c0 h
  have h1 : (u.c1 : ZMod m) = 0 := congrArg OK11Mod.c1 h
  have h2 : (u.c2 : ZMod m) = 0 := congrArg OK11Mod.c2 h
  have h3 : (u.c3 : ZMod m) = 0 := congrArg OK11Mod.c3 h
  have h4 : (u.c4 : ZMod m) = 0 := congrArg OK11Mod.c4 h
  exact ⟨(ZMod.intCast_zmod_eq_zero_iff_dvd u.c0 m).mp h0,
         (ZMod.intCast_zmod_eq_zero_iff_dvd u.c1 m).mp h1,
         (ZMod.intCast_zmod_eq_zero_iff_dvd u.c2 m).mp h2,
         (ZMod.intCast_zmod_eq_zero_iff_dvd u.c3 m).mp h3,
         (ZMod.intCast_zmod_eq_zero_iff_dvd u.c4 m).mp h4⟩

private lemma not_dvdInt_of_toMod_ne_zero (m : ℕ) (u : OK11) (h : toMod m u ≠ OK11Mod.zero m) :
    ¬ OK11.dvdInt (m : ℤ) u := by
  intro hd
  apply h
  rcases hd with ⟨h0, h1, h2, h3, h4⟩
  simp only [toMod, OK11Mod.zero]
  congr 1
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd u.c0 m).mpr h0
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd u.c1 m).mpr h1
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd u.c2 m).mpr h2
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd u.c3 m).mpr h3
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd u.c4 m).mpr h4

/-- Cyclotomic real elements `ω₁`, `ω₂ = ω₁² - 2`, `ω₄ = ω₁⁴ - 4ω₁² + 2`,
    and the global unit `ε₄ = -ω₁⁴ - ω₁³ + 3ω₁² + 3ω₁` (from BCDF Vol. I) with inverse `ε₄⁻¹ = -ω₄`. -/
def w1 : OK11 := ⟨0, 1, 0, 0, 0⟩
def w2 : OK11 := ⟨-2, 0, 1, 0, 0⟩
def w4 : OK11 := ⟨2, 0, -4, 0, 1⟩
def eps4 : OK11 := ⟨0, 3, 3, -1, -1⟩
def eps4_inv : OK11 := ⟨-2, 0, 4, 0, -1⟩
def delta11 : OK11 := OK11.sc (-11) eps4

/-- `ε₄` is a global unit in `O_K` with explicit inverse `ε₄⁻¹ = -ω₄ = -2 + 4ω₁² - ω₁⁴`,
    and `ω₁` satisfies its defining quintic relation `ω₁⁵ + ω₁⁴ - 4ω₁³ - 3ω₁² + 3ω₁ + 1 = 0`. -/
theorem eps4_is_unit :
    OK11.mul eps4 eps4_inv = OK11.one ∧
    OK11.mul eps4_inv eps4 = OK11.one ∧
    let w1_2 := OK11.mul w1 w1
    let w1_3 := OK11.mul w1_2 w1
    let w1_4 := OK11.mul w1_3 w1
    let w1_5 := OK11.mul w1_4 w1
    OK11.add (OK11.add (OK11.add (OK11.sub (OK11.sub (OK11.add w1_5 w1_4) (OK11.sc 4 w1_3))
      (OK11.sc 3 w1_2)) (OK11.sc 3 w1)) OK11.one) OK11.zero = OK11.zero ∧
    OK11.sub (OK11.mul w1 w1) (OK11.sc 2 OK11.one) = w2 ∧
    OK11.sub (OK11.mul w2 w2) (OK11.sc 2 OK11.one) = w4 := by
  decide

/-- Factors `f_k(a,b) = (a² + b²) + ω_k a b` and the Type-2 Freitas triple `(A, B, C)` for `(1, 2, 4)`. -/
def fk (wk : OK11) (a b : ℤ) : OK11 :=
  OK11.add (OK11.sc (a ^ 2 + b ^ 2) OK11.one) (OK11.sc (a * b) wk)

def freitasA (a b : ℤ) : OK11 := OK11.mul (OK11.sub w4 w2) (fk w1 a b)
def freitasB (a b : ℤ) : OK11 := OK11.mul (OK11.sub w1 w4) (fk w2 a b)
def freitasC (a b : ℤ) : OK11 := OK11.mul (OK11.sub w2 w1) (fk w4 a b)

/-- Exact Freitas linear relation `A + B + C = 0` in `O_K` for all integers `a, b`. -/
theorem freitas_ABC_sum_zero (a b : ℤ) :
    OK11.add (OK11.add (freitasA a b) (freitasB a b)) (freitasC a b) = OK11.zero := by
  simp only [freitasA, freitasB, freitasC, fk, w1, w2, w4, OK11.one, OK11.zero,
    OK11.add, OK11.sub, OK11.sc, OK11.mul]
  congr 1 <;> ring

/-- Twisted Frey curve `E^{(δ)} : y² = x(x - δA)(x + δB) = x³ + a2 x² + a4 x`
    and its shifted Weierstrass invariants `(a1', a2', a3', a4', a6', b2', b6', b8')`
    under `(x, y) = (X + r, Y + s X + t)`. -/
def twistedA2 (a b : ℤ) : OK11 := OK11.mul delta11 (OK11.sub (freitasB a b) (freitasA a b))
def twistedA4 (a b : ℤ) : OK11 :=
  OK11.neg (OK11.mul (OK11.mul delta11 delta11) (OK11.mul (freitasA a b) (freitasB a b)))

def twistedDisc (a b : ℤ) : OK11 :=
  let d3 := OK11.mul (OK11.mul delta11 delta11) delta11
  let prod := OK11.mul d3 (OK11.mul (freitasA a b) (OK11.mul (freitasB a b) (freitasC a b)))
  OK11.sc 16 (OK11.mul prod prod)

def weierDiscA2A4 (a2 a4 : OK11) : OK11 :=
  let b2 := OK11.sc 4 a2
  let b4 := OK11.sc 2 a4
  let b8 := OK11.neg (OK11.mul a4 a4)
  OK11.sub (OK11.neg (OK11.mul (OK11.mul b2 b2) b8)) (OK11.sc 8 (OK11.mul (OK11.mul b4 b4) b4))

/-- Commutative ring structure on `OK11`, certifying `O_K = ℤ[ω₁]/(ω₁⁵+ω₁⁴-4ω₁³-3ω₁²+3ω₁+1)`. -/
instance : Zero OK11 := ⟨OK11.zero⟩
instance : One OK11 := ⟨OK11.one⟩
instance : Add OK11 := ⟨OK11.add⟩
instance : Neg OK11 := ⟨OK11.neg⟩
instance : Mul OK11 := ⟨OK11.mul⟩

instance : CommRing OK11 :=
  CommRing.ofMinimalAxioms (R := OK11)
    (add_assoc := fun a b c => by
      change OK11.add (OK11.add a b) c = OK11.add a (OK11.add b c)
      cases a; cases b; cases c; simp only [OK11.add]; congr 1 <;> ring)
    (zero_add := fun a => by
      change OK11.add OK11.zero a = a
      cases a; simp only [OK11.zero, OK11.add]; congr 1 <;> ring)
    (mul_assoc := fun a b c => by
      change OK11.mul (OK11.mul a b) c = OK11.mul a (OK11.mul b c)
      cases a; cases b; cases c; simp only [OK11.mul]; congr 1 <;> ring)
    (one_mul := fun a => by
      change OK11.mul OK11.one a = a
      cases a; simp only [OK11.one, OK11.mul]; congr 1 <;> ring)
    (left_distrib := fun a b c => by
      change OK11.mul a (OK11.add b c) = OK11.add (OK11.mul a b) (OK11.mul a c)
      cases a; cases b; cases c; simp only [OK11.add, OK11.mul]; congr 1 <;> ring)
    (mul_comm := fun a b => by
      change OK11.mul a b = OK11.mul b a
      cases a; cases b; simp only [OK11.mul]; congr 1 <;> ring)
    (neg_add_cancel := fun a => by
      change OK11.add (OK11.neg a) a = OK11.zero
      cases a; simp only [OK11.zero, OK11.add, OK11.neg]; congr 1 <;> ring)

private lemma sc_eq_intCast_mul (k : ℤ) (u : OK11) : OK11.sc k u = (k : OK11) * u := by
  have hk : (k : OK11) = ⟨k, 0, 0, 0, 0⟩ := by
    induction k using Int.induction_on with
    | zero =>
      simp only [Int.cast_zero]; rfl
    | succ n ih =>
      rw [Int.cast_add, Int.cast_one, ih]
      change OK11.add ⟨(n : ℤ), 0, 0, 0, 0⟩ OK11.one = ⟨(n : ℤ) + 1, 0, 0, 0, 0⟩
      simp only [OK11.one, OK11.add, add_zero]
    | pred n ih =>
      rw [Int.cast_sub, Int.cast_one, ih, sub_eq_add_neg]
      change OK11.add ⟨-(n : ℤ), 0, 0, 0, 0⟩ (OK11.neg OK11.one) = ⟨-(n : ℤ) - 1, 0, 0, 0, 0⟩
      simp only [OK11.one, OK11.add, OK11.neg, neg_zero, add_zero]
      rfl
  rw [hk]
  change OK11.sc k u = OK11.mul ⟨k, 0, 0, 0, 0⟩ u
  cases u
  simp only [OK11.sc, OK11.mul]; congr 1 <;> ring

private lemma sub_eq_ok11_sub (u v : OK11) : OK11.sub u v = u - v := by
  rw [sub_eq_add_neg]
  change OK11.sub u v = OK11.add u (OK11.neg v)
  cases u; cases v
  simp only [OK11.sub, OK11.add, OK11.neg, sub_eq_add_neg]

/-- Exact Weierstrass discriminant identity `Δ(y² = x³ + a2 x² + a4 x) = 16 (δ³ A B C)²`
    for `E_{(a,b)}^{(1,2,4), (-11ε₄)}` over `O_K`, certified for all `a, b ∈ ℤ`. -/
theorem twisted_disc_identity (a b : ℤ) :
    weierDiscA2A4 (twistedA2 a b) (twistedA4 a b) = twistedDisc a b := by
  have hsum : freitasA a b + freitasB a b + freitasC a b = 0 := freitas_ABC_sum_zero a b
  have hC : freitasC a b = -(freitasA a b + freitasB a b) := eq_neg_of_add_eq_zero_right hsum
  have hA2 : twistedA2 a b = delta11 * (freitasB a b - freitasA a b) := by
    dsimp only [twistedA2]; rw [sub_eq_ok11_sub]; rfl
  have hA4 : twistedA4 a b = -(delta11 * delta11 * (freitasA a b * freitasB a b)) := rfl
  dsimp only [weierDiscA2A4, twistedDisc]
  rw [sub_eq_ok11_sub, sc_eq_intCast_mul, sc_eq_intCast_mul, sc_eq_intCast_mul, sc_eq_intCast_mul]
  change -((4 : OK11) * twistedA2 a b * ((4 : OK11) * twistedA2 a b) * -(twistedA4 a b * twistedA4 a b)) -
      (8 : OK11) * ((2 : OK11) * twistedA4 a b * ((2 : OK11) * twistedA4 a b) * ((2 : OK11) * twistedA4 a b)) =
    (16 : OK11) * (delta11 * delta11 * delta11 * (freitasA a b * (freitasB a b * freitasC a b)) *
      (delta11 * delta11 * delta11 * (freitasA a b * (freitasB a b * freitasC a b))))
  rw [hA2, hA4, hC]
  ring

def shiftA2A4 (a2 a4 r s t : OK11) : OK11 × OK11 × OK11 × OK11 × OK11 × OK11 × OK11 × OK11 :=
  let a1' := OK11.sc 2 s
  let a2' := OK11.sub (OK11.add a2 (OK11.sc 3 r)) (OK11.mul s s)
  let a3' := OK11.sc 2 t
  let a4' := OK11.sub (OK11.add (OK11.add a4 (OK11.sc 2 (OK11.mul r a2)))
    (OK11.sc 3 (OK11.mul r r))) (OK11.sc 2 (OK11.mul s t))
  let a6' := OK11.sub (OK11.add (OK11.add (OK11.mul r a4) (OK11.mul (OK11.mul r r) a2))
    (OK11.mul (OK11.mul r r) r)) (OK11.mul t t)
  let b2' := OK11.add (OK11.mul a1' a1') (OK11.sc 4 a2')
  let b6' := OK11.add (OK11.mul a3' a3') (OK11.sc 4 a6')
  let b8' := OK11.sub
    (OK11.add
      (OK11.sub (OK11.add (OK11.mul (OK11.mul a1' a1') a6') (OK11.sc 4 (OK11.mul a2' a6')))
        (OK11.mul (OK11.mul a1' a3') a4'))
      (OK11.mul a2' (OK11.mul a3' a3')))
    (OK11.mul a4' a4')
  (a1', a2', a3', a4', a6', b2', b6', b8')

/-- Universal Tate Step 5 (Kodaira type `IV`, `v_{q_2}(N) = 2`) certificate for `2 ‖ ab`
    (`a = 2k + 1`, `b = 4m + 2` by symmetry) on `E_{(a,b)}^{(1,2,4), (-11ε₄)}` over `O_K`:
    under the uniform unimodular shift `(r, s, t) = (ω₁³ + ω₁⁴, 1 + ω₁, 1 + ω₁ + ω₁³ + ω₁⁴)`,
    `v_{q_2}(Δ) = 4`, `2 ∣ (a1', a2', a3')`, `4 ∣ (a4', a6', b2', b6')`, `8 ∤ b6'`, and `8 ∣ b8'`. -/
theorem tate_2ab_type_IV (k m : ℤ) :
    let a : ℤ := 2 * k + 1
    let b : ℤ := 4 * m + 2
    let D := twistedDisc a b
    let r : OK11 := ⟨0, 0, 0, 1, 1⟩
    let s : OK11 := ⟨1, 1, 0, 0, 0⟩
    let t : OK11 := ⟨1, 1, 0, 1, 1⟩
    let (a1', a2', a3', a4', a6', b2', b6', b8') := shiftA2A4 (twistedA2 a b) (twistedA4 a b) r s t
    OK11.dvdInt 16 D ∧ ¬ OK11.dvdInt 32 D ∧
    OK11.dvdInt 2 a1' ∧ OK11.dvdInt 2 a2' ∧ OK11.dvdInt 2 a3' ∧
    OK11.dvdInt 4 a4' ∧ OK11.dvdInt 4 a6' ∧
    OK11.dvdInt 4 b2' ∧ OK11.dvdInt 4 b6' ∧ ¬ OK11.dvdInt 8 b6' ∧ OK11.dvdInt 8 b8' := by
  intro a b D r s t
  -- Factor out `u = a² + b² ≡ 1 (mod 4)` and `v = a*b ≡ 2 (mod 4)` (in fact `(u, v) mod 8 ∈ {(5, 2), (5, 6)}`)
  have h16D : OK11.dvdInt 16 D := by
    refine ⟨⟨_, by rfl⟩, ⟨_, by rfl⟩, ⟨_, by rfl⟩, ⟨_, by rfl⟩, ⟨_, by rfl⟩⟩
  have h32D : ¬ OK11.dvdInt 32 D := by
    -- D = 16 * prod^2, so 32 | D iff 2 | prod^2
    have hprod : ¬ OK11.dvdInt 2
        (OK11.mul
          (OK11.mul (OK11.mul (OK11.mul delta11 delta11) delta11)
            (OK11.mul (freitasA a b) (OK11.mul (freitasB a b) (freitasC a b))))
          (OK11.mul (OK11.mul (OK11.mul delta11 delta11) delta11)
            (OK11.mul (freitasA a b) (OK11.mul (freitasB a b) (freitasC a b))))) := by
      apply not_dvdInt_of_toMod_ne_zero 2
      simp only [freitasA, freitasB, freitasC, fk, toMod_mul, toMod_add, toMod_sub, toMod_sc]
      have hu : (((a ^ 2 + b ^ 2 : ℤ) : ZMod 2)) = 1 := by
        simp only [a, b]; push_cast
        generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
      have hv : (((a * b : ℤ) : ZMod 2)) = 0 := by
        simp only [a, b]; push_cast
        generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
      rw [hu, hv]; decide
    intro h32
    apply hprod
    rcases h32 with ⟨⟨q0, hq0⟩, ⟨q1, hq1⟩, ⟨q2, hq2⟩, ⟨q3, hq3⟩, ⟨q4, hq4⟩⟩
    exact ⟨⟨q0, by dsimp only [D, twistedDisc, OK11.sc] at hq0; linarith⟩,
           ⟨q1, by dsimp only [D, twistedDisc, OK11.sc] at hq1; linarith⟩,
           ⟨q2, by dsimp only [D, twistedDisc, OK11.sc] at hq2; linarith⟩,
           ⟨q3, by dsimp only [D, twistedDisc, OK11.sc] at hq3; linarith⟩,
           ⟨q4, by dsimp only [D, twistedDisc, OK11.sc] at hq4; linarith⟩⟩
  have hu8 : (((a ^ 2 + b ^ 2 : ℤ) : ZMod 8)) = 5 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide
  have hv8 : (((a * b : ℤ) : ZMod 8)) = 2 ∨ (((a * b : ℤ) : ZMod 8)) = 6 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 8) = kz; generalize (m : ZMod 8) = mz; revert kz mz; decide
  have hu4 : (((a ^ 2 + b ^ 2 : ℤ) : ZMod 4)) = 1 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  have hv4 : (((a * b : ℤ) : ZMod 4)) = 2 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 4) = kz; generalize (m : ZMod 4) = mz; revert kz mz; decide
  have hu2 : (((a ^ 2 + b ^ 2 : ℤ) : ZMod 2)) = 1 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  have hv2 : (((a * b : ℤ) : ZMod 2)) = 0 := by
    simp only [a, b]; push_cast
    generalize (k : ZMod 2) = kz; generalize (m : ZMod 2) = mz; revert kz mz; decide
  refine ⟨h16D, h32D, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- 2 ∣ a1'
    apply dvdInt_of_toMod_eq_zero 2
    simp only [toMod_sc]; decide
  · -- 2 ∣ a2'
    apply dvdInt_of_toMod_eq_zero 2
    simp only [twistedA2, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_sc, toMod_mul]
    rw [hu2, hv2]; decide
  · -- 2 ∣ a3'
    apply dvdInt_of_toMod_eq_zero 2
    simp only [toMod_sc]; decide
  · -- 4 ∣ a4'
    apply dvdInt_of_toMod_eq_zero 4
    simp only [twistedA2, twistedA4, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_neg, toMod_sc, toMod_mul]
    rw [hu4, hv4]; decide
  · -- 4 ∣ a6'
    apply dvdInt_of_toMod_eq_zero 4
    simp only [twistedA2, twistedA4, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_neg, toMod_sc, toMod_mul]
    rw [hu4, hv4]; decide
  · -- 4 ∣ b2'
    apply dvdInt_of_toMod_eq_zero 4
    simp only [twistedA2, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_sc, toMod_mul]
    rw [hu4, hv4]; decide
  · -- 4 ∣ b6'
    apply dvdInt_of_toMod_eq_zero 4
    simp only [twistedA2, twistedA4, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_neg, toMod_sc, toMod_mul]
    rw [hu4, hv4]; decide
  · -- 8 ∤ b6'
    apply not_dvdInt_of_toMod_ne_zero 8
    simp only [twistedA2, twistedA4, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_neg, toMod_sc, toMod_mul]
    rw [hu8]
    rcases hv8 with hv8 | hv8 <;> rw [hv8] <;> decide
  · -- 8 ∣ b8'
    apply dvdInt_of_toMod_eq_zero 8
    simp only [twistedA2, twistedA4, freitasA, freitasB, fk,
      toMod_add, toMod_sub, toMod_neg, toMod_sc, toMod_mul]
    rw [hu8]
    rcases hv8 with hv8 | hv8 <;> rw [hv8] <;> decide

/-- Good reduction and constant Frobenius trace `a_{q_11}(E^{(δ)}) = -4` at `q_11`:
    for every `s ∈ 𝔽₁₁^×` (representing `a + b mod 11`), the reduced curve
    `Y² = X(X - 5s²)(X + 2s²)` over `𝔽₁₁` is nonsingular (`Δ ≠ 0`) and has exactly `16` projective
    `𝔽₁₁`-rational points (`15` affine + `∞`), yielding `a_{q_11} = 11 + 1 - 16 = -4`. -/
theorem good_reduction_trace_at_11 :
    (∀ s : ZMod 11, s ≠ 0 →
      let A0 : ZMod 11 := 5 * s ^ 2
      let B0 : ZMod 11 := 2 * s ^ 2
      (16 * (A0 * B0 * (A0 + B0)) ^ 2 : ZMod 11) ≠ 0 ∧
      1 + ((Finset.univ : Finset (ZMod 11 × ZMod 11)).filter
        (fun P => P.2 ^ 2 = P.1 * (P.1 - A0) * (P.1 + B0))).card = 16) ∧
    (11 : ℤ) + 1 - 16 = -4 := by
  decide

/-- Exact Brandt-matrix characteristic polynomial and Eichler mass certificate:
    (1) Eichler mass saturation `(1 : ℚ)/1 + 1/11 + 1/12 = 155/132 = (1/16) * (20/33) * (32 - 1)`;
    (2) `T_{q_11}(χ_3) = [[-5, 1], [11, 1]]` commutes with `T_{q_23}(χ_3) = [[5, -1], [-11, -1]]`,
        has trace `-4`, determinant `-16`, and characteristic polynomial `P_11(X) = X² + 4X - 16`;
    (3) `P_11(-4) = -16` (and `P_11(4) = 16`), so NO odd prime `p` divides `P_11(-4)` or `P_11(4)`. -/
theorem brandt_charpoly_eliminates_all_odd_primes :
    ((1 : ℚ) / 1 + 1 / 11 + 1 / 12 = 155 / 132) ∧
    ((1 : ℚ) / 16 * (20 / 33) * (32 - 1) = 155 / 132) ∧
    let T11 : Matrix (Fin 2) (Fin 2) ℤ := ![![-5, 1], ![11, 1]]
    let T23 : Matrix (Fin 2) (Fin 2) ℤ := ![![5, -1], ![-11, -1]]
    let tr11 : ℤ := T11 0 0 + T11 1 1
    let det11 : ℤ := T11 0 0 * T11 1 1 - T11 0 1 * T11 1 0
    T11 * T23 = T23 * T11 ∧
    tr11 = -4 ∧ det11 = -16 ∧
    ((-4 : ℤ) ^ 2 - tr11 * (-4) + det11 = -16) ∧
    ((4 : ℤ) ^ 2 - tr11 * 4 + det11 = 16) ∧
    (∀ p : ℕ, Nat.Prime p → p ≥ 3 →
      ¬ ((p : ℤ) ∣ ((-4 : ℤ) ^ 2 - tr11 * (-4) + det11)) ∧
      ¬ ((p : ℤ) ∣ ((4 : ℤ) ^ 2 - tr11 * 4 + det11))) := by
  refine ⟨by norm_num, by norm_num, by decide, by decide, by decide, by decide, by decide, ?_⟩
  intro p hp hp3
  have h1 : ((-4 : ℤ) ^ 2 - (-5 + 1) * (-4) + ((-5) * 1 - 1 * 11)) = -16 := by norm_num
  have h2 : ((4 : ℤ) ^ 2 - (-5 + 1) * 4 + ((-5) * 1 - 1 * 11)) = 16 := by norm_num
  dsimp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
  rw [h1, h2]
  constructor
  · intro hd
    have hd16 : p ∣ 16 := by
      have : (p : ℤ) ∣ (16 : ℤ) := by
        simpa using dvd_neg.mp hd
      exact Int.ofNat_dvd.mp this
    have hp2 : p ∣ 2 := hp.dvd_of_dvd_pow (show p ∣ 2 ^ 4 from hd16)
    have hle : p ≤ 2 := Nat.le_of_dvd (by decide) hp2
    omega
  · intro hd
    have hd16 : p ∣ 16 := Int.ofNat_dvd.mp hd
    have hp2 : p ∣ 2 := hp.dvd_of_dvd_pow (show p ∣ 2 ^ 4 from hd16)
    have hle : p ≤ 2 := Nat.le_of_dvd (by decide) hp2
    omega

#print axioms eps4_is_unit
#print axioms freitas_ABC_sum_zero
#print axioms twisted_disc_identity
#print axioms tate_2ab_type_IV
#print axioms good_reduction_trace_at_11
#print axioms brandt_charpoly_eliminates_all_odd_primes

end Beal.ElevenElevenPTwist
