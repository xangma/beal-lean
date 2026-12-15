module
public import QuarticSeptic
public import Mathlib.RingTheory.Valuation.Basic
public import Mathlib.Tactic.NormNum

/-! Dyadic descent on the direct curve at 127. -/
public section
namespace Beal.QuarticDyadic
variable {K : Type*} [Field K] {v : AddValuation K (WithTop ℤ)}
    {x y z : K} {i j k : ℤ}

def At (v : AddValuation K (WithTop ℤ)) (x : K) (i : ℤ) := v x = ↑i
def Ge (v : AddValuation K (WithTop ℤ)) (x : K) (i : ℤ) := ↑i ≤ v x

theorem At.ne (a : At v x i) : x ≠ 0 := by
  intro h
  simp [At,h] at a

theorem At.ge (a : At v x i) : Ge v x i := le_of_eq a.symm

theorem Ge.down (a : Ge v x i) (h : j ≤ i) : Ge v x j :=
  le_trans (WithTop.coe_le_coe.mpr h) a

theorem Ge.mul (a : Ge v x i) (b : Ge v y j) : Ge v (x*y) (i+j) := by
  unfold Ge
  rw [v.map_mul,WithTop.coe_add]
  exact add_le_add a b

theorem At.mul (a : At v x i) (b : At v y j) : At v (x*y) (i+j) := by
  unfold At at *
  rw [v.map_mul,a,b,WithTop.coe_add]

theorem At.inv (a : At v x i) : At v x⁻¹ (-i) := by
  have e := v.map_mul x x⁻¹
  rw [mul_inv_cancel₀ a.ne,v.map_one,show v x = ↑i from a] at e
  exact WithTop.add_left_cancel (WithTop.coe_ne_top (a := i)) (by rw [← e, ← WithTop.coe_add]; simp)

theorem At.div (a : At v x i) (b : At v y j) : At v (x/y) (i-j) := by
  rw [div_eq_mul_inv,sub_eq_add_neg]
  exact a.mul b.inv

theorem At.sq (a : At v x i) : At v (x^2) (i+i) := by
  rw [_root_.sq]
  exact a.mul a

theorem At.plus (a : At v x i) (b : Ge v y j) (h : i < j) : At v (x+y) i :=
  (v.map_add_eq_of_lt_left ((show v x = ↑i from a).trans_lt
    ((WithTop.coe_lt_coe.mpr h).trans_le b))).trans a

theorem At.minus (a : At v x i) (b : Ge v y j) (h : i < j) : At v (x-y) i :=
  (v.map_sub_eq_of_lt_left ((show v x = ↑i from a).trans_lt
    ((WithTop.coe_lt_coe.mpr h).trans_le b))).trans a

theorem Ge.sub (a : Ge v x i) (b : Ge v y i) : Ge v (x-y) i :=
  v.map_le_sub a b

theorem Ge.add (a : Ge v x i) (b : Ge v y i) : Ge v (x+y) i :=
  v.map_le_add a b

theorem At.le (a : At v x i) (b : Ge v x j) : j ≤ i :=
  WithTop.coe_le_coe.mp (b.trans_eq a)

theorem At.eq (a : At v x i) (b : At v x j) : i = j := le_antisymm (b.le a.ge) (a.le b.ge)

theorem cut (v : AddValuation K (WithTop ℤ)) (x : K) (i : ℤ) :
    Ge v x i ∨ ∃ j < i, At v x j := by
  cases h : v x with
  | top => left; simp [Ge,h]
  | coe j =>
    rcases le_or_gt i j with l | l
    · exact Or.inl ((show At v x j from h).ge.down l)
    · exact Or.inr ⟨j,l,h⟩

theorem At.neg (a : At v x i) : At v (-x) i := (v.map_neg x).trans a

theorem one (v : AddValuation K (WithTop ℤ)) : At v 1 0 := by simp [At]

theorem nat (v : AddValuation K (WithTop ℤ)) (n : ℕ) : Ge v (n : K) 0 := by
  induction n with
  | zero => simp [Ge]
  | succ n ih => rw [Nat.cast_succ]; exact ih.add (one v).ge

theorem oddUnit (h₂ : At v 2 7) (n : ℕ) : At v (1 + 2*(n : K)) 0 :=
  (one v).plus (h₂.ge.mul (nat v n)) (by decide)

/-- Odd order below twice the ramification index cannot be the
order of a square minus one, even after a deeper perturbation. -/
theorem oddDefect (h₂ : At v 2 7) (h : At v (x^2-1) i) (hi : i < 14) (ho : i%2 = 1) :
    False := by
  rw [show x^2-1 = (x-1)*((x-1)+2) by ring] at h
  rcases cut v (x-1) 7 with a | ⟨j,hj,a⟩
  · have := h.le (a.mul (a.add h₂.ge))
    omega
  · have := h.eq (a.mul (a.plus h₂.ge hj))
    omega

theorem nearUnit (h : Ge v (x-1) i) (hi : 0 < i) : At v x 0 := by
  simpa using (one v).plus h hi

theorem At.perturb (a : At v (x-1) i) (b : Ge v (y-1) j) (hi : 0 < i) (h : i < j) :
    At v (x*y-1) i := by
  rw [show x*y-1 = x-1+x*(y-1) by ring]
  exact a.plus ((nearUnit a.ge hi).ge.mul b) (by omega)

theorem nearProduct (a : Ge v (x-1) i) (b : Ge v (y-1) i) (hi : 0 < i) :
    Ge v (x*y-1) i := by
  rw [show x*y-1 = x-1+x*(y-1) by ring]
  exact a.add (((nearUnit a hi).ge.mul b).down (by omega))

theorem noSquare (h₂ : At v 2 7) (a : At v (x-1) i) (b : Ge v (y-1) j)
    (hi : 0 < i) (h : i < j) (hl : i < 14) (ho : i%2 = 1) (he : x*y=z^2) : False := by
  have d := a.perturb b hi h
  rw [he] at d
  exact oddDefect h₂ d hl ho

/-- Every nonempty product of the three normalized classes has
odd defect no greater than nine. -/
def NonzeroClass (a b c r : K) :=
  r = a ∨ r = b ∨ r = c ∨ r = a*b ∨ r = a*c ∨ r = b*c ∨ r = a*(b*c)

theorem separate {a b c r t : K} (h₂ : At v 2 7)
    (ha : At v (a-1) 5) (hb : At v (b-1) 7) (hc : At v (c-1) 9)
    (hr : NonzeroClass a b c r) (hx : Ge v (x-1) 10) (he : r*x=t^2) : False := by
  have hab := ha.perturb hb.ge (by decide) (by decide)
  have hac := ha.perturb hc.ge (by decide) (by decide)
  have hbc := hb.perturb hc.ge (by decide) (by decide)
  have habc := ha.perturb hbc.ge (by decide) (by decide)
  rcases hr with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact noSquare h₂ ha hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ hb hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ hc hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ hab hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ hac hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ hbc hx (by decide) (by decide) (by decide) (by decide) he
  · exact noSquare h₂ habc hx (by decide) (by decide) (by decide) (by decide) he

@[expose] def cubic (x : K) := x^3+14*x^2+49*x+49
def num (x : K) := (x^2-49)^2 - 4*(49*(14+2*x))

theorem doubling (x : K) :
    (3*x^2+28*x+49)^2-4*cubic x*(14+2*x) = num x := by
  unfold cubic num
  ring

theorem terminal {U Y : K} (h₂ : At v 2 7) (hU : Ge v (U-1) 5)
    (hx : At v (x-7) 1) (hy : U*cubic x = Y^2) : False := by
  let t := x-7
  have h : At v t 1 := hx
  have H : At v (cubic x-(1+t)^2) 3 := by
    have e : cubic x-(1+t)^2 = t^2*t+2*(710+195*t+17*t^2) := by
      dsimp [cubic,t]; ring
    have h0 : Ge v (710:K) 0 := by simpa using nat v 710
    have h1 : Ge v (195:K) 0 := by simpa using nat v 195
    have h2 : Ge v (17:K) 0 := by simpa using nat v 17
    rw [e]
    exact (h.sq.mul h).plus (h₂.ge.mul ((h0.add ((h1.mul h.ge).down (by decide))).add
      ((h2.mul h.sq.ge).down (by decide)))) (by decide)
  have hu := (one v).plus h.ge (by decide)
  have hh : At v (cubic x/(1+t)^2-1) 3 := by
    rw [div_sub_one hu.sq.ne]
    exact H.div hu.sq
  exact noSquare (z := Y/(1+t)) h₂ hh hU (by decide) (by decide) (by decide)
    (by decide) (by rw [div_pow,← hy]; ring)

theorem seven (h₂ : At v 2 7) : At v 7 0 := by
  have h := oddUnit h₂ 3
  norm_num at h
  exact h

theorem fourteen (h₂ : At v 2 7) : At v 14 7 := by
  have h := h₂.mul (seven h₂)
  norm_num at h
  exact h

theorem four (h₂ : At v 2 7) : At v 4 14 := by
  have h := h₂.sq
  norm_num at h
  exact h

theorem fortynine (h₂ : At v 2 7) : At v 49 0 := by
  have h := (seven h₂).sq
  norm_num at h
  exact h

theorem neg_orders (h₂ : At v 2 7) (h : At v x i) (hi : i < 0) :
    At v (cubic x) (3*i) ∧ At v (num x) (4*i) := by
  have h49 := fortynine h₂
  have h14 := fourteen h₂
  constructor
  · unfold cubic
    rw [pow_succ,show 3*i=i+i+i by omega]
    exact (((h.sq.mul h).plus (h14.mul h.sq).ge (by omega)).plus
      (h49.mul h).ge (by omega)).plus h49.ge (by omega)
  · unfold num
    rw [add_comm (14 : K) (2*x),show 4*i=i+i+(i+i) by omega]
    exact (h.sq.minus h49.ge (by omega)).sq.minus ((four h₂).mul (h49.mul
      ((h₂.mul h).plus h14.ge (by omega)))).ge (by omega)

theorem integral_num (h₂ : At v 2 7) (h : Ge v x 0) : Ge v (num x) 0 ∧
    (At v (num x) 4 → At v (x-7) 1) := by
  have h49 := fortynine h₂
  have h7 := seven h₂
  have h14 := fourteen h₂
  have hrem : Ge v (4*(49*(14+2*x))) 14 :=
    (four h₂).ge.mul (h49.ge.mul ((h14.ge.down (by decide) : Ge v 14 0).add
      ((h₂.ge.mul h).down (by decide))))
  have he : num x = (x-7)^2*((x-7)+14)^2 - 4*(49*(14+2*x)) := by
    unfold num; ring
  have a := h.sub h7.ge
  rw [he]
  constructor
  · have b := a.add (h14.ge.down (by decide))
    rw [_root_.sq,_root_.sq]
    exact ((a.mul a).mul (b.mul b)).sub (hrem.down (by decide))
  · intro hn
    rcases cut v (x-7) 2 with hh | ⟨j,hj,hh⟩
    · have b := hh.add (h14.ge.down (by decide))
      rw [_root_.sq,_root_.sq] at hn
      have := hn.le (((hh.mul hh).mul (b.mul b)).sub (hrem.down (by decide)))
      omega
    · have heq := hn.eq ((hh.sq.mul (hh.plus h14.ge (by omega)).sq).minus hrem (by omega))
      rwa [show (1:ℤ) = j by omega]

/-- The number field inputs. P is the predicate on normalized abscissas
of affine global points, viewed inside the splitting field. The last
field is the Kummer alternative with the trivial class written as doubling. -/
structure Inputs (v : AddValuation K (WithTop ℤ)) (P : K → Prop) where
  U : K
  b : K
  c : K
  a₅ : K
  a₇ : K
  a₉ : K
  two : At v 2 7
  twist : Ge v (U-1) 5
  rootB : At v b 0
  rootC : At v c 0
  five : At v (a₅-1) 5
  seven : At v (a₇-1) 7
  nine : At v (a₉-1) 9
  integral : ∀ x, P x → Ge v x 0 → At v (cubic x) 0
  ordinate : ∀ x, P x → ∃ Y, U*cubic x = Y^2
  kummer : ∀ x, P x →
    (∃ y, P y ∧ x*(4*cubic y) = num y) ∨
    (∃ r t, NonzeroClass a₅ a₇ a₉ r ∧ r*((x-b)*(x-c)) = t^2)

variable {P : K → Prop}

theorem halve (I : Inputs v P) (hx : P x) (hxv : At v x i) (hi : i ≤ -10) :
    ∃ y, P y ∧ x*(4*cubic y) = num y := by
  rcases I.kummer x hx with h | ⟨r,t,hr,he⟩
  · exact h
  have unit (z : K) (hz : At v z 0) : Ge v ((x-z)/x-1) 10 := by
    rw [div_sub_one hxv.ne,show x-z-x = -z by ring]
    exact (hz.neg.div hxv).ge.down (by omega)
  exfalso
  apply separate I.two I.five I.seven I.nine hr
    (nearProduct (unit _ I.rootB) (unit _ I.rootC) (by decide)) (t := t/x)
  rw [div_pow,← he]
  ring

/-- No global point can start the recurrence at any depth 5 + 7n. -/
theorem noDeep (I : Inputs v P) (n : ℕ) (hx : P x)
    (hv : At v x (-10-14*(n:ℤ))) : False := by
  induction n generalizing x with
  | zero =>
    obtain ⟨y,hy,e⟩ := halve I hx hv (by omega)
    rcases cut v y 0 with h | ⟨j,hj,h⟩
    · have hn : At v (num y) 4 := by
        rw [← e]
        exact hv.mul ((four I.two).mul (I.integral y hy h))
      obtain ⟨Y,hY⟩ := I.ordinate y hy
      exact terminal I.two I.twist ((integral_num I.two h).2 hn) hY
    · obtain ⟨hf,hn⟩ := neg_orders I.two h hj
      rw [← e] at hn
      have := hn.eq (hv.mul ((four I.two).mul hf))
      omega
  | succ n ih =>
    obtain ⟨y,hy,e⟩ := halve I hx hv (by omega)
    rcases cut v y 0 with h | ⟨j,hj,h⟩
    · have hn := (integral_num I.two h).1
      rw [← e] at hn
      have := (hv.mul ((four I.two).mul (I.integral y hy h))).le hn
      omega
    · obtain ⟨hf,hn⟩ := neg_orders I.two h hj
      rw [← e] at hn
      have := hn.eq (hv.mul ((four I.two).mul hf))
      exact ih hy (by rwa [show -10-14*(n:ℤ) = j by omega])

/-- At depths six and seven the trace square condition fails. -/
theorem traceDepth {δ r A w s : K} (h₂ : At v 2 7)
    (hA : At v A (-37)) (hw : At v w 0) (ht : At v (1+128*A-w^2) 13)
    (hr : At v (r-1) 7 ∨ Ge v (r-1) 14)
    (hs : r*(1+δ*A) = s^2)
    (hi : 6 ≤ i) (hd : At v δ (7*i)) (h7 : i=7 → Ge v (δ-128) 56) :
    8 ≤ i := by
  by_contra! h
  rcases show i=6 ∨ i=7 by omega with h6 | hi7
  · subst i
    have hδ : At v ((1+δ*A)-1) 5 := by rw [add_sub_cancel_left]; exact hd.mul hA
    have hh : Ge v (r-1) 7 := hr.elim (fun a => a.ge) (fun a => a.down (by decide))
    exact noSquare h₂ hδ hh (by decide) (by decide) (by decide) (by decide)
      ((mul_comm _ _).trans hs)
  · have hδ : At v ((1+δ*A)/w^2-1) 13 := by
      rw [div_sub_one hw.sq.ne,
        show 1+δ*A-w^2=1+128*A-w^2+(δ-128)*A by ring]
      exact (ht.plus ((h7 hi7).mul hA.ge) (by decide)).div hw.sq
    have he : r*((1+δ*A)/w^2) = (s/w)^2 := by rw [div_pow,← hs,mul_div_assoc]
    rcases hr with hr | hr
    · exact noSquare h₂ hr hδ.ge (by decide) (by decide) (by decide) (by decide) he
    · exact noSquare h₂ hδ hr (by decide) (by decide) (by decide) (by decide)
        ((mul_comm _ _).trans he)

/-- Difference in normalized abscissas in the surviving disk. -/
def abscissa (T L δ : K) := -7*(δ^2-2*δ+128)/(T+δ*L)^2

theorem variation {T L δ : K} (h₂ : At v 2 7) (hT : At v T 22) (hL : At v L (-15))
    (hi : 8 ≤ i) (hd : At v δ (7*i)) :
    At v (abscissa T L δ - abscissa T L 0) (7*i-37) := by
  have h128 : At v 128 49 := by
    have h := ((four h₂).sq.mul (four h₂)).mul h₂
    norm_num at h
    exact h
  have hu := hT.plus (hd.mul hL).ge (by omega)
  have h1 := hT.plus (h128.mul hL).ge (by decide)
  have h2 := (h128.mul hL.sq).minus hT.sq.ge (by decide)
  have h3 := (h₂.mul (hT.mul h1)).plus (hd.mul h2).ge (by omega)
  have h4 := ((seven h₂).mul (hd.mul h3)).div (hT.sq.mul hu.sq)
  rw [show abscissa T L δ - abscissa T L 0 =
    7*(δ*(2*(T*(T+128*L))+δ*(128*L^2-T^2)))/(T^2*(T+δ*L)^2) by
      simp only [abscissa,zero_mul,zero_pow,ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,
        add_zero]
      have := hT.ne
      have := hu.ne
      field_simp
      ring]
  convert h4 using 1
  omega

theorem central {T L : K} (h₂ : At v 2 7) (hT : At v T 22) :
    At v (abscissa T L 0) 5 := by
  have h128 := ((four h₂).sq.mul (four h₂)).mul h₂
  norm_num at h128
  simpa [abscissa] using ((seven h₂).neg.mul h128).div hT.sq

theorem integralCubicDiff (h₂ : At v 2 7) (hx : Ge v x 0) (hz : Ge v z 0)
    (hd : Ge v (x-z) i) : Ge v (cubic x-cubic z) i := by
  rw [show cubic x-cubic z = (x-z)*(x*x+x*z+z*z+14*(x+z)+49) by
        unfold cubic; ring]
  have h : Ge v (x*x+x*z+z*z+14*(x+z)+49) 0 :=
    ((((hx.mul hx).add (hx.mul hz)).add (hz.mul hz)).add
      (((fourteen h₂).ge.mul (hx.add hz)).down (by decide))).add (fortynine h₂).ge
  simpa using hd.mul h

theorem chooseChord {Y : K} (h₂ : At v 2 7) (hY : At v Y 0)
    (h : Ge v (y^2-Y^2) 15) : At v (y+Y) 7 ∨ At v (y-Y) 7 := by
  have a := h₂.mul hY
  rcases cut v (y-Y) 8 with h₁ | ⟨j,hj,h₁⟩
  · left
    rw [show y+Y=2*Y+(y-Y) by ring]
    exact a.plus h₁ (by decide)
  rcases cut v (y+Y) 8 with h₂' | ⟨k,hk,h₂'⟩
  · right
    rw [show y-Y= -(2*Y)+(y+Y) by ring]
    exact a.neg.plus h₂' (by decide)
  rw [show y^2-Y^2=(y-Y)*(y+Y) by ring] at h
  have := (h₁.mul h₂').le h
  omega

def chord (U x z w : K) := w^2/(U*(x-z)^2) - (14+x+z)

/-- A global point on the trace line with a different slope in the
surviving disk would give an abscissa forbidden by noDeep. -/
theorem disk (I : Inputs v P) {Y : K}
    (hi : 8 ≤ i) (hd : At v (x-z) (7*i-37))
    (hz : At v z 5) (hY : At v Y 0) (hy : I.U*cubic x = y^2)
    (h0 : I.U*cubic z = Y^2)
    (hp : P (chord I.U x z (y+Y))) (hm : P (chord I.U x z (y-Y))) : False := by
  have hx : Ge v x 0 := by
    rw [show x=x-z+z by ring]
    exact (hd.ge.down (by omega) : Ge v (x-z) 0).add (hz.ge.down (by decide))
  have hu := nearUnit I.twist (by decide)
  have diff : Ge v (y^2-Y^2) 15 := by
    rw [← hy,← h0,← mul_sub]
    exact (hu.ge.mul (integralCubicDiff I.two hx (hz.ge.down (by decide)) hd.ge)).down
      (by omega)
  have finish (w : K) (hw : At v w 7) (h : P (chord I.U x z w)) : False := by
    apply noDeep I (i-7).toNat h
    have hlow : Ge v (14+x+z) 0 := (((fourteen I.two).ge.down (by decide)).add hx).add
      (hz.ge.down (by decide))
    have hc := (hw.sq.div (hu.mul hd.sq)).minus hlow (by omega)
    unfold chord
    convert hc using 1
    omega
  rcases chooseChord I.two hY diff with h | h
  · exact finish _ h hp
  · exact finish _ h hm

/-- Extract the disk from the unscaled trace. The integer orders of
rational numbers are multiples of seven in this field. -/
theorem traceOrders {T L B S : K} (hT : At v T 22) (hL : At v L (-15))
    (hb : B = 0 ∨ ∃ m : ℤ, At v B (7*m))
    (hs : At v S (7*i)) (ht : At v (L*S+T*B) 1) :
    At v B (-21) ∧ 6 ≤ i+3 ∧ At v (S/B) (7*(i+3)) := by
  have a := hL.mul hs
  rcases hb with h | ⟨m,h⟩
  · rw [h,mul_zero,add_zero] at ht
    have := ht.eq a
    omega
  have b := hT.mul h
  rcases lt_or_ge (-15+7*i) (22+7*m) with hlt | hge
  · have := ht.eq (a.plus b.ge hlt)
    omega
  rw [add_comm] at ht
  have he := ht.eq (b.plus a.ge (by omega))
  refine ⟨by rwa [show (-21:ℤ) = 7*m by omega], by omega, ?_⟩
  rw [show 7*(i+3)=7*i-7*m by omega]
  exact hs.div h

theorem reference {s : K} (h : s^2 = -127) :
    (1+s)^3*(s-1)^7 = 128^3*(s-1)*(1-s)^3 := by
  rw [show (1+s)^3*(s-1)^7 = (1-s^2)^3*(s-1)*(1-s)^3 by ring,h]
  ring

/-- Inputs on the trace line from the global elliptic maps. -/
structure Trace (v : AddValuation K (WithTop ℤ)) (P : K → Prop) extends Inputs v P where
  L : K
  T : K
  u : K
  w : K
  Y : K
  lOrder : At v L (-15)
  tOrder : At v T 22
  wOrder : At v w 0
  offset : At v (1+128*(L/T)-w^2) 13
  refSquare : ∃ r₀, -T = u*r₀^2
  refOrd : At v Y 0
  refPt : U*cubic (abscissa T L 0) = Y^2

/-- The trace and curve conditions force S=A₁+B₁ to vanish. The three
rationality inputs use only divisibility of rational orders by seven
and the residue of an odd rational unit. -/
theorem onlyDirection (D : Trace v P) (S B : K)
    (hb : B = 0 ∨ ∃ m : ℤ, At v B (7*m))
    (hs : S = 0 ∨ ∃ m : ℤ, At v S (7*m))
    (hu : At v B (-21) → At v (-8*B-1) 7 ∨ Ge v (-8*B-1) 14)
    (hδ : At v (S/B) 49 → Ge v (S/B-128) 56)
    (ht : At v (D.L*S+D.T*B) 1)
    (htr : ∃ r, 2*(D.L*S+D.T*B) = D.u*r^2)
    (hcurve : let X := abscissa D.T D.L (S/B)
              let X₀ := abscissa D.T D.L 0
              X ≠ X₀ → ∃ y, D.U*cubic X = y^2 ∧
                P (chord D.U X X₀ (y+D.Y)) ∧ P (chord D.U X X₀ (y-D.Y))) :
    S = 0 := by
  rcases hs with hs | ⟨m,hs⟩
  · exact hs
  exfalso
  obtain ⟨hB,hi,hd⟩ := traceOrders D.tOrder D.lOrder hb hs ht
  obtain ⟨r₀,e₀⟩ := D.refSquare
  obtain ⟨r,e⟩ := htr
  have ht0 := D.tOrder.ne
  have hB0 := hB.ne
  have hne : r₀ ≠ 0 := by
    intro h
    simp [h,ht0] at e₀
  have he : -8*B*(1+S/B*(D.L/D.T)) = (2*r/r₀)^2 := by
    field_simp
    linear_combination 4*r^2*e₀ - 4*r₀^2*e
  have hi8 := traceDepth D.two (D.lOrder.div D.tOrder) D.wOrder D.offset
    (hu hB) he hi hd (fun h => hδ (by rwa [show (49:ℤ) = 7*(m+3) by omega]))
  have hv := variation D.two D.tOrder D.lOrder hi8 hd
  obtain ⟨y,hy,hp,hm⟩ := hcurve (sub_ne_zero.mp hv.ne)
  exact disk D.toInputs hi8 hv (central D.two D.tOrder) D.refOrd hy D.refPt hp hm

#print axioms onlyDirection
#print axioms reference
#print axioms doubling

/-- A square x−e gives three conjugate roots a,b,c. Their symmetric
functions give a line through the point above x, tangent above x+p.
The translated cubic and the square of the line differ by Z*(Z-p)^2. -/
theorem tangent (a b c Z : K) :
    let s := a+b+c
    let p := a*b+b*c+c*a
    let t := a*b*c
    (Z+a^2)*(Z+b^2)*(Z+c^2) - (t-s*Z)^2 = Z*(Z-p)^2 := by
  dsimp only
  ring

/-- Extraction of the Kummer alternative from the three factors of
the cubic when the first factor has square class r. -/
theorem conjugates {X u a b c r t Y : K}
    (hu : u ≠ 0) (ht : t ≠ 0) (ha : u*(X-a) = r*t^2)
    (hy : Y^2 = u^3*(X-a)*(X-b)*(X-c)) :
    r*((X-b)*(X-c)) = (Y/(u*t))^2 := by
  field_simp
  linear_combination -u^2*(X-b)*(X-c)*ha - hy

theorem primitive {V Y Z : ℕ} (hc : Nat.Coprime V (127*Y))
    (he : V^4+127*Y^2 = Z^7) (h : V^2 = Y) :
    V = 1 ∧ Y = 1 ∧ Z = 2 := by
  have hv : V ∣ 127*Y := ⟨127*V, by rw [← h]; ring⟩
  have hd := Nat.dvd_gcd (dvd_refl V) hv
  rw [hc.gcd_eq_one] at hd
  have e := Nat.eq_one_of_dvd_one hd
  subst V
  norm_num at h
  subst Y
  have hz : Z^7 = 2^7 := by norm_num at he ⊢; exact he.symm
  have hz' := Nat.pow_left_injective (by decide : 7 ≠ 0) hz
  exact ⟨rfl,rfl,hz'⟩

#print axioms tangent
#print axioms conjugates
#print axioms primitive

/-- Coordinate certificate for the number-field replay. The basis is
ξ^j e^k in blocks of seven. Clearing denominators adds shift to the order.
At coordinate j the numerator must be divisible by
2^max(0,⌈(d+shift−2j)/7⌉). -/
def lower (cs : List ℕ) (shift : ℕ) (d : ℤ) : Bool :=
  cs.zipIdx.all fun (n,l) =>
    let need := (d + shift - 2*((l%7:ℕ):ℤ) + 6).toNat / 7
    n % 2^need == 0

def exactOrder (cs : List ℕ) (shift : ℕ) (d : ℤ) : Bool :=
  lower cs shift d && !(lower cs shift (d+1))

-- ξ, π, L, T, u, U−1, offset, x₀, y₀ and three Selmer differences.
theorem orders :
    exactOrder [0,1,0,0,0,0,0] 0 (2) = true ∧
    exactOrder [0,0,0,0,1,0,0] 7 (1) = true ∧
    exactOrder [0,0,0,1,0,0,0] 21 (-15) = true ∧
    exactOrder [0,0,0,8,12,0,0] 0 (22) = true ∧
    exactOrder [2,0,2,0,2,0,3] 7 (0) = true ∧
    exactOrder [0,0,0,0,2,0,1] 7 (5) = true ∧
    exactOrder [0,0,0,2,0,2,2] 0 (13) = true ∧
    exactOrder [0,0,0,0,0,2,1] 7 (5) = true ∧
    exactOrder [1,1,0,0,1,0,0] 0 (0) = true ∧
    exactOrder [0,0,0,0,0,2,3,0,0,0,0,2,2,1,0,0,0,0,2,2,0] 7 (5) = true ∧
    exactOrder [0,2,2,2,2,2,1,0,2,2,2,0,3,2,0,0,0,0,0,0,2] 0 (9) = true ∧
    exactOrder [0,2,2,0,1,3,0,2,2,0,2,2,0,3,2,2,2,2,1,3,1] 0 (7) = true := by
  decide +kernel

#print axioms orders
end Beal.QuarticDyadic
