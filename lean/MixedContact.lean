module
public import ThreeContact
public import Mathlib.Tactic.Linarith
public import Mathlib.Algebra.Polynomial.Coeff
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.LinearCombination

/-! Mixed weights and transverse Taylor coefficients at a single power equality.
The coordinate ring argument and passage to finite jets are in MixedContact.md. -/
public section
namespace Beal.MixedContact

/-- The scaled equation has an integral transverse coordinate. Here
U,V,W are the three powered ratios to the original terms. -/
theorem transverse {K : Type*} [CommRing K] {X Y H a b U V W : K}
    (sum : X+Y=H) (bez : a*H+b*X=1) (eq : X*U+Y*V=H*W) :
    let q := a*(U-V)+b*(W-V)
    U-V=H*q ∧ W-V=X*q := by
  dsimp
  constructor
  · linear_combination -(U-V)*bez + b*eq - b*V*sum
  · linear_combination -(W-V)*bez - a*eq + a*V*sum

/-- Integral tangent detected with transverse coordinate one, via two Bézout pairs. -/
theorem direction (r s u X H a b m n : ℤ)
    (h : u*a+r*b=1) (g : s*m+r*u*n=1) :
    ∃ A B C : ℤ, r*A-s*B=H ∧ u*C-s*B=X := by
  let q := -H*u*a-X*r*b
  refine ⟨b*(H-X)-u*n*q,m*q,a*(X-H)-r*n*q,?_,?_⟩
  · unfold q
    linear_combination H*h + (H*u*a+X*r*b)*g
  · unfold q
    linear_combination X*h + (H*u*a+X*r*b)*g

/-- The linear polynomial in the three normalized roots has unit transverse slope. -/
theorem slope {a b H X r s u A B C : ℤ} (h : a*H+b*X=1)
    (hab : r*A-s*B=H) (hcb : u*C-s*B=X) :
    a*r*A-(a+b)*s*B+b*u*C=1 := by
  linear_combination a*hab + b*hcb + h

open Polynomial

/-- Work with polynomial representatives to any desired finite precision. -/
theorem first {R : ℤ} (i : ℕ) (f : ℤ[X]) (k : ℕ) :
    (C (R^i) * (X^i * f)).coeff k =
      if i ≤ k then R^i * f.coeff (k-i) else 0 := by
  rw [coeff_C_mul, coeff_X_pow_mul']
  split <;> simp

/-- A common leading order i in the blocks forces R^i in every coefficient,
even after arbitrary cancellation. -/
theorem divisibility {ι : Type*} (s : Finset ι) (f : ι → ℤ[X]) (R : ℤ) (i k : ℕ) :
    R^i ∣ (∑ j ∈ s, C (R^i) * (X^i * f j)).coeff k := by
  rw [finsetSum_coeff]
  apply Finset.dvd_sum
  intro j _
  rw [first]
  split
  · exact dvd_mul_right _ _
  · exact dvd_zero _

theorem cancelled {ι : Type*} (s : Finset ι) (f : ι → ℤ[X]) {R : ℤ} (hr : R ≠ 0)
    (i : ℕ) (h : (∑ j ∈ s, C (R^i) * (X^i * f j)).coeff i = 0) :
    ∑ j ∈ s, (f j).coeff 0 = 0 := by
  rw [finsetSum_coeff] at h
  simp only [first, le_refl, ite_true, Nat.sub_self, ← Finset.mul_sum] at h
  exact (mul_eq_zero.mp h).resolve_left (pow_ne_zero i hr)

/-- Product of the two transverse factors, stripping off D^n.
The factors t and g have constant coefficient one. -/
theorem attain (R : ℤ) (i m : ℕ) (t g : ℤ[X])
    (ht : t.coeff 0 = 1) (hg : g.coeff 0 = 1) :
    let f := (C R * X * t)^i * (X*g)^m
    (∀ j < i+m, f.coeff j = 0) ∧ f.coeff (i+m) = R^i := by
  have eq : (C R * X * t)^i * (X*g)^m = C (R^i) * (X^(i+m) * (t^i*g^m)) := by
    rw [map_pow,pow_add]; ring
  dsimp only
  rw [eq]
  constructor
  · intro j hj
    rw [coeff_C_mul,coeff_X_pow_mul',ite_eq_right (not_le.mpr hj),mul_zero]
  · rw [coeff_C_mul,coeff_X_pow_mul',ite_eq_left le_rfl,Nat.sub_self]
    change constantCoeff t = 1 at ht
    change constantCoeff g = 1 at hg
    change _ * constantCoeff (t^i * g^m) = _
    rw [map_mul, map_pow, map_pow, ht, hg, one_pow, one_pow, one_mul, mul_one]

theorem price {ι : Type*} [DecidableEq ι] (s : Finset ι) (a cost : ι → ℤ)
    {p : ℤ} (hp : 0 < p) (bound : ∀ i ∈ s, p*|a i| ≤ cost i)
    {j : ι} (hj : j ∈ s) (hne : a j ≠ 0) (hz : ∑ i ∈ s, a i = 0) :
    2*p ≤ ∑ i ∈ s, cost i := by
  have e : ∑ i ∈ s.erase j, a i = -a j := by
    have := s.add_sum_erase a hj
    omega
  have hh := Finset.abs_sum_le_sum_abs a (s.erase j)
  rw [e, abs_neg] at hh
  have h : 2 ≤ ∑ i ∈ s, |a i| := by
    rw [← s.add_sum_erase (fun i => |a i|) hj]
    have := Int.one_le_abs hne
    omega
  calc
    2*p = p*2 := mul_comm _ _
    _ ≤ p * ∑ i ∈ s, |a i| := mul_le_mul_of_nonneg_left h hp.le
    _ = ∑ i ∈ s, p*|a i| := Finset.mul_sum _ _ _
    _ ≤ _ := Finset.sum_le_sum bound

theorem exchange {P D H R : ℤ} (eq : D*R=P*H) (i l m : ℕ) :
    (P^i*D^(l+m))*R^m = (P^(i+m)*D^l)*H^m := by
  rw [pow_add,pow_add]
  calc
    _ = P^i*D^l*(D*R)^m := by ring
    _ = _ := by rw [eq]; ring

/- If the first m moments cancel, each side has at least m terms,
counting repetitions. Shift the weights so that one side contains zero. -/
section Moments

def mom (l : List ℤ) (i : ℕ) := (l.map fun x => x^(i+1)).sum

def elem : List ℤ → ℕ → ℤ
  | [], 0 => 1
  | [], _+1 => 0
  | _::l, 0 => elem l 0
  | x::l, k+1 => elem l (k+1) - x * elem l k

def conv (e p : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n+1 => p 0 * e n + conv e (fun i => p (i+1)) n

theorem convCons (l : List ℤ) (x : ℤ) (p : ℕ → ℤ) (n : ℕ) :
    conv (elem (x::l)) p (n+1) =
      conv (elem l) p (n+1) - x * conv (elem l) p n := by
  induction n generalizing p with
  | zero => simp [conv,elem]
  | succ n ih =>
    rw [conv, elem, ih]
    simp only [conv]
    ring

theorem convMom (e : ℕ → ℤ) (x : ℤ) (l : List ℤ) (n : ℕ) :
    conv e (mom (x::l)) (n+1) =
      conv e (mom l) (n+1) + x*(e n + conv e (mom (x::l)) n - conv e (mom l) n) := by
  have step (p q : ℕ → ℤ) (z : ℤ) (hp : ∀ i, p i = q i + z*x^i) (k : ℕ) :
      conv e (fun i => p (i+1)) k - conv e (fun i => q (i+1)) k =
      x*(conv e p k - conv e q k) := by
    induction k generalizing p q z with
    | zero => simp [conv]
    | succ k ih =>
      have h := ih (fun i => p (i+1)) (fun i => q (i+1)) (z*x)
        (fun i => by rw [hp,pow_succ]; ring)
      simp only [conv] at *
      rw [hp 1,hp 0]
      linear_combination h
  have h := step (mom (x::l)) (mom l) x (fun i => by simp [mom,pow_succ]; ring) n
  rw [conv, conv,
      show mom (x::l) 0 = x + mom l 0 by simp [mom]]
  linear_combination h

theorem newton (l : List ℤ) (n : ℕ) :
    conv (elem l) (mom l) n = -(n : ℤ)*elem l n := by
  induction l generalizing n with
  | nil =>
    have zero (k : ℕ) : conv (elem []) (fun _ => 0) k = 0 := by
      induction k <;> simp_all [conv]
    rw [show mom [] = fun _ => 0 by ext; simp [mom],zero]
    cases n <;> simp [elem]
  | cons x l ih =>
    cases n with
    | zero => simp [conv]
    | succ n =>
      rw [convCons,convMom,ih,elem]
      push_cast
      linear_combination -x * ih n

theorem elemUnique {l r : List ℤ} (m : ℕ) (h : ∀ i, i+1 < m → mom l i = mom r i)
    (k : ℕ) (hk : k < m) : elem l k = elem r k := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    cases k with
    | zero =>
      have e (a : List ℤ) : elem a 0 = 1 := by induction a <;> simp_all [elem]
      rw [e,e]
    | succ k =>
      have aux (p q : ℕ → ℤ) (n : ℕ) (hn : n ≤ k+1) (he : ∀ i < n, p i = q i) :
          conv (elem l) p n = conv (elem r) q n := by
        induction n generalizing p q with
        | zero => rfl
        | succ n iha =>
          rw [conv,conv,he 0 (by omega),ih n (by omega) (by omega),
            iha _ _ (by omega) (fun i hi => he (i+1) (by omega))]
      have t := aux (mom l) (mom r) (k+1) le_rfl (fun i hi => h i (by omega))
      rw [newton,newton] at t
      exact mul_left_cancel₀ (by omega) t

theorem lastZero (l : List ℤ) : elem l l.length = 0 ↔ 0 ∈ l := by
  have vanish (a : List ℤ) (n : ℕ) (hn : a.length < n) : elem a n = 0 := by
    induction a generalizing n with
    | nil => cases n <;> simp_all [elem]
    | cons x a ih =>
      simp only [List.length_cons] at hn
      cases n with
      | zero => omega
      | succ n => rw [elem,ih _ (by omega),ih _ (by omega)]; ring
  induction l with
  | nil => simp [elem]
  | cons x l ih =>
    rw [List.length_cons,elem,vanish _ _ (by omega)]
    simp [ih,eq_comm (a := x)]

theorem momentPrice {l r : List ℤ} (m : ℕ) (h : ∀ i, i+1 < m → mom l i = mom r i)
    (eq : l.length = r.length) (hl : 0 ∈ l) (hr : 0 ∉ r) :
    2*m ≤ l.length+r.length := by
  by_contra! hn
  have e := elemUnique m h l.length (by omega)
  rw [(lastZero _).mpr hl,eq] at e
  exact hr ((lastZero _).mp e.symm)

end Moments

/-- Substitution of the normalized transverse parameter into a basis monomial. -/
theorem normalize {K : Type*} [CommRing K] {P D H R : K} (e : P*H=D*R)
    (t G : K) (i m j : ℕ) :
    D^m*(P*H*t)^i*G^j = D^(m+i)*R^i*t^i*G^j := by
  rw [e,pow_add]
  ring

/-- The cancelled blocks cost at least twice the preceding chart step. -/
theorem tradeoff {ι : Type*} [DecidableEq ι] (s : Finset ι) (f : ι → ℤ[X])
    (cost : ι → ℤ) {p R : ℤ} (hp : 0 < p) (hr : R ≠ 0) (i k : ℕ)
    (bound : ∀ j ∈ s, p*|(f j).coeff 0| ≤ cost j) {j : ι} (hj : j ∈ s)
    (hne : (f j).coeff 0 ≠ 0)
    (hz : (∑ j ∈ s, C (R^i)*(X^i * f j)).coeff i = 0) :
    R^i ∣ (∑ j ∈ s, C (R^i)*(X^i * f j)).coeff k ∧ 2*p ≤ ∑ j ∈ s, cost j :=
  ⟨divisibility s f R i k,
   price s (fun j => (f j).coeff 0) cost hp bound hj hne (cancelled s f hr i hz)⟩

/-- Translate the moment bound into the height cost compared with
the order-k homogeneous minimum. Here n=i+m+l and k=i+m. -/
theorem momentExchange {L Q : List ℤ} (m : ℕ)
    (h : ∀ j, j+1 < m → mom L j = mom Q j) (eq : L.length = Q.length)
    (hl : 0 ∈ L) (hq : 0 ∉ Q) {D R H P B : ℤ}
    (hd : 0 ≤ D) (hp : 0 ≤ P) (hr : 0 ≤ R) (e : D*R=P*H) (i l : ℕ)
    (cost : ((L.length + Q.length : ℕ) : ℤ)*(P^i*D^(l+m)) ≤ B) :
    (2*m : ℤ)*(P^(i+m)*D^l)*H^m ≤ B*R^m := by
  have hm : (2*m : ℤ) ≤ ((L.length + Q.length : ℕ) : ℤ) := by
    exact_mod_cast momentPrice m h eq hl hq
  rw [mul_assoc,← exchange e i l m,← mul_assoc]
  exact mul_le_mul_of_nonneg_right
    ((mul_le_mul_of_nonneg_right hm (by positivity)).trans cost) (by positivity)

section Inverses
/-- Residue equations for a pure transverse derivative. -/
def slopeValue (H X q a b c : ℤ) := a*(H-q)-b*q+c*(X-q)

theorem residueTest {H X q a b c J A B C : ℤ}
    (ha : A ∣ X) (hb : B ∣ H-X) (hc : C ∣ H)
    (qa : A ∣ q) (qb : B ∣ q-H) (qc : C ∣ q) :
    (A ∣ J-slopeValue H X q a b c ↔ A ∣ J-a*H) ∧
    (B ∣ J-slopeValue H X q a b c ↔ B ∣ J+b*X) ∧
    (C ∣ J-slopeValue H X q a b c ↔ C ∣ J-c*X) := by
  have shift (p t v : ℤ) (e : p ∣ t-v) : p ∣ t ↔ p ∣ v := by
    constructor
    · intro f
      simpa using dvd_sub f e
    · intro f
      simpa using dvd_add e f
  unfold slopeValue
  refine ⟨shift _ _ _ ?_,shift _ _ _ ?_,shift _ _ _ ?_⟩
  · convert dvd_sub (dvd_mul_of_dvd_right qa (a+b+c)) (dvd_mul_of_dvd_right ha c) using 1
    ring
  · convert dvd_add (dvd_mul_of_dvd_right qb (a+b+c)) (dvd_mul_of_dvd_right hb (b+c)) using 1
    ring
  · convert dvd_sub (dvd_mul_of_dvd_right qc (a+b+c)) (dvd_mul_of_dvd_right hc a) using 1
    ring

/-- The direct root pair (r−1,1) has total derivative r at 1. -/
theorem rootPair {r : ℕ} (hr : 1 ≤ r) (A : ℤ) :
    ((r-1 : ℕ) : ℤ)*A + A = (r : ℤ)*A := by
  rw [Nat.cast_sub hr]; push_cast; ring

theorem correctSlope (H X q a b c R m t : ℤ)
    (h : 1 - slopeValue H X q a b c = R*m) :
    a*(t+H)+b*t+c*(t+X)-(a+b+c)*(t+q)+m*R = 1 := by
  unfold slopeValue at h
  linear_combination -h

theorem inverseBudget {H X q a b c R m P D M : ℤ} (hX : 0 ≤ X) (hH : X ≤ H)
    (hq : 0 ≤ q) (hu : q ≤ H) (hr : 0 < R) (hp : 0 < P) (hD : P*H=D*R)
    (hd : 0 < D) (hM : 1 ≤ M) (ha : |a| ≤ M) (hb : |b| ≤ M) (hc : |c| ≤ M)
    (hm : 1 - slopeValue H X q a b c = R*m) :
    4*D*(|a|+|b|+|c|)+2*D*|a+b+c|+P*|m| ≤ 22*D*M := by
  have term (x y : ℤ) (hx : |x| ≤ M) (hy : |y| ≤ H) : |x*y| ≤ M*H := by
    rw [abs_mul]
    exact mul_le_mul hx hy (abs_nonneg _) (by omega)
  have ta := term _ _ ha (show |H-q| ≤ H from abs_le.mpr (by omega))
  have tb := term _ _ hb (show |q| ≤ H from abs_le.mpr (by omega))
  have tc := term _ _ hc (show |X-q| ≤ H from abs_le.mpr (by omega))
  have aux : R*|m| ≤ 1+3*(M*H) := by
    rw [← abs_of_pos hr,← abs_mul,← hm]
    unfold slopeValue
    rw [abs_le] at ta tb tc ⊢
    omega
  have corr : P*|m| ≤ 4*D*M := by
    apply le_of_mul_le_mul_left _ hr
    have one : P ≤ D*R*M := by
      rw [← hD]
      have hh : 1 ≤ H := by
        have hd' : 0 < D*R := by positivity
        rw [← hD] at hd'
        exact (pos_of_mul_pos_right hd' hp.le)
      exact (le_mul_of_one_le_right hp.le hh).trans
        (le_mul_of_one_le_right (by positivity) hM)
    calc
      _ = P*(R*|m|) := by ring
      _ ≤ P*(1+3*(M*H)) := mul_le_mul_of_nonneg_left aux hp.le
      _ = P + 3*((P*H)*M) := by ring
      _ ≤ R*(4*D*M) := by rw [hD]; linarith
  have habc : |a+b+c| ≤ 3*M :=
    (abs_add_le _ _).trans (by have := abs_add_le a b; omega)
  have t1 := mul_le_mul_of_nonneg_left (show |a|+|b|+|c| ≤ 3*M by omega) hd.le
  have t2 := mul_le_mul_of_nonneg_left habc hd.le
  linarith

/-- Centre each residual exponent around half a label, using zero total mass. -/
theorem halfMass {ι : Type*} (s : Finset ι) (b i : ι → ℤ) {r h : ℤ}
    (hr : 0 < r) (hi : ∀ j ∈ s, 0 ≤ i j ∧ i j ≤ r)
    (hz : ∑ j ∈ s, b j = 0) (he : ∑ j ∈ s, b j*i j = r*h) :
    2*|h| ≤ ∑ j ∈ s, |b j| := by
  have e : ∑ j ∈ s, b j*(2*i j-r) = r*(2*h) := by
    calc
      _ = ∑ j ∈ s, (2*(b j*i j)-b j*r) := by
        apply Finset.sum_congr rfl
        intros; ring
      _ = _ := by rw [Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.sum_mul,he,hz]; ring
  apply le_of_mul_le_mul_left _ hr
  calc
    _ = |∑ j ∈ s, b j*(2*i j-r)| := by
      rw [e, abs_mul, abs_mul, abs_of_pos hr, abs_of_pos (by decide : (0:ℤ)<2)]
    _ ≤ _ := Finset.abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro j hj
      rw [abs_mul, mul_comm r]
      exact mul_le_mul_of_nonneg_left (abs_le.mpr (by have := hi j hj; omega)) (abs_nonneg _)

theorem radialSlope (H X q a b c t v : ℤ) :
    a*(t+v*H)+b*t+c*(t+v*X)-(a+b+c)*(t+v*q) = v*slopeValue H X q a b c := by
  unfold slopeValue
  ring

theorem changeQ {A X H D a k Y P R : ℤ} (hp : X*Y=P)
    (hr : P*H=D*R) (ha : A=D*a+k*Y) : A*X*H = D*(a*X*H+k*R) := by
  rw [ha]
  linear_combination k*H*hp + k*hr

/-- A layer has two residual monomials per nonempty sign group.
The last summand includes the constants from empty groups. -/
def layerCost (p n : ℤ) :=
  (if p=0 then 0 else 2) + (if n=0 then 0 else 2) +
  |(if p=0 then 2 else 0) - (if n=0 then 2 else 0) + p-n|

theorem layerBounds {p n : ℤ} (hp : 0 ≤ p) (hn : 0 ≤ n) (hs : p+n ≤ 3) :
    layerCost p n ≤ 5 ∧ layerCost p n + |p-n| ≤ 6 := by
  unfold layerCost
  simp only [abs_eq_max_neg]
  split_ifs <;> omega

theorem layerSum {ι : Type*} (s : Finset ι) (p n : ι → ℤ)
    (hp : ∀ j ∈ s, 0 ≤ p j) (hn : ∀ j ∈ s, 0 ≤ n j) (hs : ∀ j ∈ s, p j+n j ≤ 3) :
    let cost := ∑ j ∈ s, layerCost (p j) (n j)
    cost ≤ 5*(s.card : ℤ) ∧ cost + |∑ j ∈ s, (p j-n j)| ≤ 6*(s.card : ℤ) := by
  dsimp only
  have h j hj := layerBounds (hp j hj) (hn j hj) (hs j hj)
  have a := Finset.sum_le_sum (s := s) (fun j hj => (h j hj).1)
  have b := Finset.sum_le_sum (s := s) (fun j hj => (h j hj).2)
  rw [Finset.sum_add_distrib] at b
  simp only [Finset.sum_const,nsmul_eq_mul] at a b
  have := Finset.abs_sum_le_sum_abs (fun j => p j-n j) s
  omega

theorem jointChart {H X q a b c R m P D : ℤ} (hD : P*H=D*R)
    (hm : 1 - slopeValue H X q a b c = R*m) :
    H*(m*P) - D*((a+b+c)*q) = D*(1-a*H-c*X) := by
  unfold slopeValue at hm
  linear_combination m*hD - D*hm

/-- Cost in units of D^n, clearing the denominator H. -/
theorem seven {H X a c J M cost : ℤ} (hx : 0 ≤ X) (hh : X < H)
    (ha : |a| ≤ M) (hc : |c| ≤ M) (hm : 1 ≤ M)
    (h5 : cost ≤ 5*M) (h6 : cost+|J| ≤ 6*M) :
    H*cost + max (H*|J|) |1-a*H-c*X| ≤ H*(7*M) := by
  have h : 0 ≤ H := by omega
  have h1 : 1 ≤ M*(H-X) := one_le_mul_of_one_le_of_one_le hm (by omega)
  have h2 : |a*H| ≤ M*H := by
    rw [abs_mul,abs_of_nonneg h]
    exact mul_le_mul_of_nonneg_right ha h
  have h3 : |c*X| ≤ M*X := by
    rw [abs_mul,abs_of_nonneg hx]
    exact mul_le_mul_of_nonneg_right hc hx
  have h4 : |1-a*H-c*X| ≤ 2*(M*H) := by
    rw [mul_sub] at h1
    rw [abs_le] at h2 h3 ⊢
    omega
  rw [add_max]
  apply max_le
  · rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (by omega) h
  · linarith [mul_le_mul_of_nonneg_left h5 h]

#print axioms seven
#print axioms layerSum
#print axioms jointChart
end Inverses

#print axioms halfMass
#print axioms inverseBudget
#print axioms tradeoff
#print axioms momentExchange
#print axioms momentPrice
#print axioms transverse
#print axioms attain
#print axioms price
end Beal.MixedContact
