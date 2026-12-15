module
public import InverseHeight
public import Mathlib.Data.Finset.Card
public import Mathlib.Tactic.FinCases

/-! Six shifts attached to a primitive sum. See SixShifts.md for the construction
of the exponent progressions and their use at the real place. -/
public section
namespace Beal.SixShifts
open Finset InverseHeight

/-- Two distinct integral multiples of squares with the same factor
are separated by at least the square root of the first. -/
theorem squareGap {d x y : ℕ} (hd : 0 < d) (hne : x ≠ y) :
    d*x^2 ≤ (d*x^2 - d*y^2 + (d*y^2 - d*x^2))^2 := by
  have h : d*x ≤ d*x^2 - d*y^2 + (d*y^2 - d*x^2) := by
    rcases lt_or_gt_of_ne hne with h|h
    · have h1 : x+x^2 ≤ y^2 := by nlinarith [Nat.pow_le_pow_left h 2]
      have := Nat.mul_le_mul_left d h1
      rw [mul_add] at this
      omega
    · have h1 : x+y^2 ≤ x^2 := by nlinarith [Nat.pow_le_pow_left h 2]
      have := Nat.mul_le_mul_left d h1
      rw [mul_add] at this
      omega
  calc
    d*x^2 ≤ d^2*x^2 := Nat.mul_le_mul_right _ (by nlinarith)
    _ = (d*x)^2 := (mul_pow d x 2).symm
    _ ≤ _ := Nat.pow_le_pow_left h 2

/-- A long enough run of shifted geometric terms has a prime of odd
valuation off any finite set S. The two branches cover offsets ±1. -/
theorem oddWitness {S : Finset ℕ} {P : ℕ} (hp : P=∏ p ∈ S, p) (hP : 0<P)
    (f : ℕ → ℕ) (hf : ∀ i, 0 < f i)
    (step : ∀ i j, i < j → j ≤ P → ∃ q : ℕ, 1<q ∧ q^4 < f i ∧
      (f j+q^2=q^2*f i+1 ∨ f j+1=q^2*f i+q^2)) :
    ∃ i ≤ P, ∃ p : ℕ, p.Prime ∧ p ∉ S ∧ ¬ 2 ∣ (f i).factorization p := by
  by_contra! no
  have rep (i : ℕ) : ∃ d z : ℕ, d ≤ P ∧ (i ≤ P → f i=d*z^2) := by
    by_cases hi : i ≤ P
    · obtain ⟨d,z,e,h⟩ := splitSquare (hf i).ne' (S:=S) (no i hi)
      rw [← hp] at h
      exact ⟨d,z,Nat.le_of_dvd hP h, fun _ => e⟩
    · exact ⟨0,0,Nat.zero_le _,fun h => False.elim (hi h)⟩
  choose d z h using rep
  have pos (i : ℕ) (hi : i ≤ P) : 0 < d i := by
    have := hf i
    rw [(h i).2 hi] at this
    exact Nat.pos_of_mul_pos_right this
  have dup : ∃ i j, i < j ∧ j ≤ P ∧ d i=d j := by
    let inj (i : ℕ) := ((d i)-1)
    have maps : Set.MapsTo inj ↑(range (P+1)) ↑(range P) := by
      intro i _
      exact mem_range.mpr (by unfold inj; have := (h i).1; omega)
    obtain ⟨i,hi,j,hj,ne,e⟩ := exists_ne_map_eq_of_card_lt_of_maps_to
      (show #(range P) < #(range (P+1)) by simp) maps
    simp only [mem_range] at hi hj
    unfold inj at e
    have := pos i (by omega)
    have := pos j (by omega)
    rcases lt_or_gt_of_ne ne with lt|lt
    · exact ⟨i,j,lt,by omega,by omega⟩
    · exact ⟨j,i,lt,by omega,by omega⟩
  obtain ⟨i,j,hij,hj,e⟩ := dup
  obtain ⟨q,hq,lt,st⟩ := step i j hij hj
  have eq : d i*(q*z i)^2=q^2*f i := by rw [(h i).2 (by omega)]; ring
  have eq' : d i*z j^2=f j := by rw [e,← (h j).2 hj]
  have hq2 : 1 < q^2 := by nlinarith
  have ne : q*z i ≠ z j := by
    intro a
    rw [a,eq'] at eq
    omega
  have g := squareGap (pos i (by omega)) ne
  rw [eq,eq'] at g
  have le : q^2*f i - f j + (f j-q^2*f i) ≤ q^2 := by omega
  have le' := g.trans (Nat.pow_le_pow_left le 2)
  rw [← pow_mul] at le'
  exact (not_le.mpr lt) ((Nat.le_mul_of_pos_left _ (by omega : 0 < q^2)).trans le')

/-- A geometric progression with either shift supplies the required window. -/
theorem geometric {S : Finset ℕ} {P A b : ℕ} (hp : P=∏ p ∈ S, p) (hP : 0<P)
    (hb : 1 < b) (ha : (b^P)^4+1 < A)
    (f : ℕ → ℕ) (hf : (∀ i, f i+1 = A*(b^i)^2) ∨ (∀ i, f i=A*(b^i)^2+1)) :
    ∃ i ≤ P, ∃ p : ℕ, p.Prime ∧ p ∉ S ∧ ¬ 2 ∣ (f i).factorization p := by
  have lb (i : ℕ) : (b^P)^4 < f i := by
    have e : A ≤ A*(b^i)^2 := Nat.le_mul_of_pos_right _ (by positivity)
    rcases hf with h|h <;> have := h i <;> omega
  apply oddWitness hp hP f (fun i => (Nat.zero_le _).trans_lt (lb i))
  intro i j hij hj
  refine ⟨b^(j-i),one_lt_pow₀ hb (by omega),?_,?_⟩
  · exact (Nat.pow_le_pow_left (Nat.pow_le_pow_right (by omega) (by omega)) 4).trans_lt (lb i)
  · have e : A*(b^j)^2=(b^(j-i))^2*(A*(b^i)^2) := by
      rw [← mul_assoc, mul_comm _ A, mul_assoc, ← mul_pow, ← pow_add, Nat.sub_add_cancel hij.le]
    rcases hf with h|h
    · right
      rw [← h,← h] at e
      rw [mul_add,mul_one] at e
      omega
    · left
      rw [h,h,e,mul_add,mul_one]
      omega

/-- At any prime away from a coefficient difference, two shifts in the
same powered variable cannot both vanish. -/
theorem sameTerm {F : Type*} [Field F] {v w T : F} (h : v*T=1) (g : w*T=1) :
    v=w := by
  have t : T ≠ 0 := by intro e; rw [e,mul_zero] at h; exact zero_ne_one h
  exact mul_right_cancel₀ t (h.trans g.symm)

/-- A cycle of three hits forces the reciprocal relation. -/
theorem cycle {F : Type*} [Field F] {a b c X Y H : F}
    (h : X+Y=H) (ha : a*Y=1) (hb : -b*H=1) (hc : c*X=1) :
    a*b+b*c+c*a=0 := by
  linear_combination a*b*c*h - b*c*ha - a*c*hb - a*b*hc

/-- Two hits in one row force the omitted term to vanish. -/
theorem row {F : Type*} [Field F] {v T U : F} (h : v*T=1) (g : v*U=1) :
    T-U=0 := by
  have t : v ≠ 0 := by intro e; rw [e,zero_mul] at h; exact zero_ne_one h
  exact sub_eq_zero.mpr (mul_left_cancel₀ t (h.trans g.symm))

/-- The six full lifts occur in three pairs of consecutive products.
The product of the six signed shifts is a negative square. -/
theorem full {X Y H a b c : ℤ} (h : X+Y=H) (e : a*Y-b*X=1) (hc : c= -a-b) :
    (a*H-1)*(a*Y-1)*(-b*H-1)*(-b*X-1)*(c*X-1)*(-c*Y-1)
      = -(a*b*c*X*Y*H)^2 := by
  subst c
  obtain ⟨u,v,w,t⟩ := lifts h e
  rw [u,show a*Y-1=b*X by omega,show -b*H-1= -((a+b)*Y) by linear_combination -v,
    show -b*X-1= -(a*Y) by linear_combination e,w,show -(-a-b)*Y-1=b*H by linear_combination t]
  ring


/-- If three distinct columns are hit at one prime, either a pair of
coefficients coincides in a column, or the reciprocal sum is zero. -/
theorem threeColumns {F : Type*} [Field F] {X Y H a b c : F}
    (h : X+Y=H)
    (x : -b*X=1 ∨ c*X=1) (y : a*Y=1 ∨ -c*Y=1) (z : a*H=1 ∨ -b*H=1) :
    (a+b)*(b+c)*(c+a)*(a*b+b*c+c*a)=0 := by
  have atX (e : a*Y=1) (f : a*H=1) : X=0 := by
    have := row f e
    linear_combination this + h
  have atY (e : -b*X=1) (f : -b*H=1) : Y=0 := by
    have := row f e
    linear_combination this + h
  have atH (e : c*X=1) (f : -c*Y=1) : H=0 := by
    have := row e (show c*(-Y)=1 by linear_combination f)
    linear_combination this - h
  rcases x with x|x <;> rcases y with y|y <;> rcases z with z|z
  · simp [atX y z] at x
  · simp [atY x z] at y
  · have g : a*b+b*c+c*a=0 := by
      linear_combination -a*b*c*h - a*c*x - a*b*y - b*c*z
    rw [g,mul_zero]
  · simp [atY x z] at y
  · simp [atX y z] at x
  · rw [cycle h y z x, mul_zero]
  · simp [atH x y] at z
  · simp [atH x y] at z

/-- A column can contribute at most one shift unless the coefficient
difference is zero. -/
theorem column {F : Type*} [Field F] [DecidableEq F] {v w T : F} (h : v ≠ w) :
    (if v*T=1 then 1 else 0 : ℕ) + (if w*T=1 then 1 else 0) ≤ 1 := by
  split_ifs with a b
  · exact (h (sameTerm a b)).elim
  all_goals decide

theorem sixHits {F : Type*} [Field F] [DecidableEq F] {X Y H a b c : F}
    (h : X+Y=H) (good : (a+b)*(b+c)*(c+a)*(a*b+b*c+c*a)≠0) :
    let hit : F → F → ℕ := fun v t => if v*t=1 then 1 else 0
    (hit (-b) X + hit c X) + (hit a Y + hit (-c) Y) + (hit a H + hit (-b) H) ≤ 2 := by
  have bx := column (T:=X) (v:= -b) (w:=c) (by
    intro e; apply good; rw [← e]; ring)
  have ay := column (T:=Y) (v:=a) (w:= -c) (by
    intro e; apply good; rw [e]; ring)
  have ah := column (T:=H) (v:=a) (w:= -b) (by
    intro e; apply good; rw [e]; ring)
  have bad : ¬ ((-b*X=1 ∨ c*X=1) ∧ (a*Y=1 ∨ -c*Y=1) ∧ (a*H=1 ∨ -b*H=1)) :=
    fun t => good (threeColumns h t.1 t.2.1 t.2.2)
  push Not at bad
  dsimp only
  by_cases x : -b*X=1 ∨ c*X=1
  · by_cases y : a*Y=1 ∨ -c*Y=1
    · have g := bad x y
      simp only [ite_eq_right g.1,ite_eq_right g.2]; omega
    · push Not at y
      simp only [ite_eq_right y.1,ite_eq_right y.2]; omega
  · push Not at x
    simp only [ite_eq_right x.1,ite_eq_right x.2]; omega

/-- An incidence count for arbitrary witness sets. -/
theorem threePrimes {ι : Type*} (s : Finset ι) (hit : ι → Fin 6 → ℕ)
    (few : ∀ p ∈ s, ∑ i, hit p i ≤ 2) (cover : ∀ i, 1 ≤ ∑ p ∈ s, hit p i) :
    3 ≤ s.card := by
  have a := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => cover i)
  have b := Finset.sum_le_sum few
  rw [Finset.sum_comm] at a
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at a b
  omega

/-- The fixed small residues used in the construction. -/
theorem seeds :
    19^13 % 59 = 57 ∧ 2^9 % 19 = 18 ∧ 59^9 % 19 = 18 ∧
    19^29 % 59 = 1 ∧ 2^29 % 59 = 58 ∧
    (1:ℤ)*1+1*(-29)+(-29)*1 = -57 := by decide +kernel

/-- Lift a signed congruence at an odd prime using an odd multiple
of the exponent. -/
theorem oddPower {F : Type*} [CommRing F] {x : F} {e : ℕ} (h : x^e = -1)
    (k : ℕ) : x^(e*(2*k+1))= -1 := by
  rw [pow_mul,h,pow_succ,pow_mul]
  simp

/-- Congruence at the additional right prime, with the variable residue
in the second base chosen before applying Dirichlet. -/
theorem rightPrime {F : Type*} [CommRing F] {A B Q : F} (h : B*Q= -A)
    (k : ℕ) : A^(2*k+1)+B^(2*k+1)*Q^(2*k+1)=0 := by
  rw [← mul_pow,h,pow_succ (-A),pow_mul,neg_sq,← pow_mul,pow_succ A]
  ring

/-- Each choice of two shifted forms in a column has nonzero determinant
at primes above 30 for the specified coefficients. -/
theorem determinants : (1:ℤ)-(-1)=2 ∧ (1:ℤ)-29= -28 ∧ (-1:ℤ)-(-29)=28 := by decide


/-- Squaring advances by exactly one dyadic digit. -/
theorem dyadicStep (m : ℕ) (x : ℤ) :
    ∃ y : ℤ, (1+2^(m+3)*(2*x+1))^2=1+2^(m+1+3)*(2*y+1) := by
  refine ⟨x+2^(m+1)*(2*x+1)^2,?_⟩
  ring

theorem nine (k m : ℕ) :
    ∃ z : ℤ, ((9:ℤ)^(2*k+1))^(2^m)=1+2^(m+3)*(2*z+1) := by
  induction m with
  | zero =>
    rw [pow_zero,pow_one,Nat.zero_add]
    induction k with
    | zero => exact ⟨0,by norm_num⟩
    | succ k ih =>
      obtain ⟨z,e⟩ := ih
      refine ⟨81*z+45,?_⟩
      rw [show 2*(k+1)+1=2*k+1+2 by omega, pow_add, e]; ring
  | succ m ih =>
    obtain ⟨z,e⟩ := ih
    rw [pow_succ 2 m, pow_mul, e]
    exact dyadicStep m z

/-- Match two odd units which agree modulo eight by multiplying the first
by a power of 9 raised to any prescribed odd exponent. -/
theorem matchTwo {u v : ℤ} (hu : Odd u) (h : 8 ∣ v-u) (k m : ℕ) :
    ∃ j : ℕ, (2:ℤ)^(m+3) ∣ v-u*(9^(2*k+1))^j := by
  induction m with
  | zero => exact ⟨0,by simpa using h⟩
  | succ m ih =>
    obtain ⟨j,q,e⟩ := ih
    rcases Int.even_or_odd q with ⟨x,hx⟩|⟨x,hx⟩
    · refine ⟨j,x,?_⟩
      rw [e,hx]; ring
    · obtain ⟨t,ht⟩ := nine k m
      have odd : Odd (u*(9^(2*k+1))^j*(2*t+1)) :=
        (hu.mul (((show Odd (9:ℤ) from ⟨4,rfl⟩).pow).pow)).mul ⟨t,rfl⟩
      obtain ⟨y,hy⟩ := odd
      refine ⟨j+2^m,x-y,?_⟩
      rw [pow_add _ j,ht]
      linear_combination e + (2:ℤ)^(m+3)*hx - (2:ℤ)^(m+3)*hy

/-- Two congruences at the third term, with the required sign change. -/
theorem transfer {m X Y H : ℤ} (h : m ∣ H-X-Y) (h0 : m ∣ H) (e : m ∣ 29*X+1) :
    m ∣ 29*Y-1 := by
  convert dvd_sub (dvd_mul_of_dvd_right (dvd_sub h0 h) (29:ℤ)) e using 1
  ring

#print axioms matchTwo

#print axioms sixHits
#print axioms threePrimes
#print axioms rightPrime

#print axioms geometric
#print axioms full
end Beal.SixShifts
