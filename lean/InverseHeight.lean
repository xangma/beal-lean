module
public import MixedContact
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Tactic.GCongr

/-! Inverse representatives and two consecutive integers.
The analytic inputs to the height transfer are explicit hypotheses.
See InverseHeight.md. -/
public section
namespace Beal.InverseHeight
open Finset

/-- All six choices including signs at the right-hand term. -/
theorem orientations {X Y H A B C a b c : ℤ}
    (h : X+Y=H) (hx : A ∣ X) (hy : B ∣ Y) (hh : C ∣ H)
    (ha : A ∣ a*H-1) (hb : B ∣ b*X+1) (hc : C ∣ c*X-1) :
    (A ∣ a*H-1 ∧ A ∣ a*Y-1) ∧
    (B ∣ (-b)*X-1 ∧ B ∣ (-b)*H-1) ∧
    (C ∣ c*X-1 ∧ C ∣ (-c)*Y-1) := by
  subst H
  refine ⟨⟨ha,?_⟩,⟨?_,?_⟩,⟨hc,?_⟩⟩
  · convert dvd_sub ha (dvd_mul_of_dvd_right hx a) using 1
    ring
  · convert dvd_neg.mpr hb using 1
    ring
  · convert dvd_neg.mpr (dvd_add hb (dvd_mul_of_dvd_right hy b)) using 1
    ring
  · convert dvd_sub hc (dvd_mul_of_dvd_right hh c) using 1
    ring

/-- The exact lifts from one Bézout pair. -/
theorem lifts {X Y H a b : ℤ} (h : X+Y=H) (e : a*Y-b*X=1) :
    a*H-1=(a+b)*X ∧ b*H+1=(a+b)*Y ∧
    (-a-b)*X-1= -a*H ∧ (a+b)*Y-1=b*H := by
  subst H
  refine ⟨?_,?_,?_,?_⟩
  all_goals first | linear_combination e | linear_combination -e

theorem translate {X Y a b : ℤ} (e : a*Y-b*X=1) (j : ℤ) :
    (a+j*X)*Y-(b+j*Y)*X=1 := by linear_combination e

/-- A centered full inverse at H forces centered lifts at X and Y.
This also covers unbalanced sums. -/
theorem centered {X Y H a b : ℤ} (hx : 2 < X) (hy : 2 < Y)
    (h : X+Y=H) (e : a*Y-b*X=1) (hc : 2*|a+b| ≤ H-1) :
    2*|a| < X ∧ 2*|b| < Y := by
  have hh : 0 < H := by omega
  have ⟨u,v,_⟩ := lifts h e
  have t (z Z : ℤ) (hz : 2 < Z) (hv : |z*H| ≤ |(a+b)*Z| + 1) :
      2*|z| < Z := by
    rw [abs_mul,abs_mul,abs_of_pos hh,abs_of_pos (show 0 < Z by omega)] at hv
    apply lt_of_mul_lt_mul_right _ hh.le
    linarith [mul_le_mul_of_nonneg_right hc (show 0 ≤ Z by omega)]
  constructor
  · apply t a X hx
    rw [← u]; cases le_total (a*H) 0 with
    | inl h1 => rw [abs_of_nonpos h1, abs_of_nonpos (by omega)]; omega
    | inr h1 => rw [abs_of_nonneg h1]; linarith [le_abs_self (a*H-1)]
  · apply t b Y hy
    rw [← v]
    have := abs_sub (b*H+1) 1
    simpa using this

@[expose] def Outside (S : Finset ℕ) (k x : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∉ S → k ∣ x.factorization p

theorem absorb {S : Finset ℕ} {k v x : ℕ} (hv : v ≠ 0) (hx : x ≠ 0)
    (h : Outside S k v) : Outside S k (v*x^k) := by
  intro p hp hs
  rw [Nat.factorization_mul hv (pow_ne_zero k hx), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul]
  exact dvd_add (h p hp hs) (dvd_mul_right _ _)

/-- Separate the square part, controlling the exact remaining coefficient. -/
theorem splitSquare {S : Finset ℕ} {V : ℕ} (hv : V ≠ 0) (h : Outside S 2 V) :
    ∃ D z : ℕ, V=D*z^2 ∧ D ∣ ∏ p ∈ S, p := by
  let f := fun p => V.factorization p
  let I := V.primeFactors.filter (fun p => ¬2 ∣ f p)
  refine ⟨∏ p ∈ I, p, ∏ p ∈ V.primeFactors, p^(f p / 2), ?_, ?_⟩
  · conv_lhs => rw [Nat.prod_primeFactors_pow_factorization hv]
    unfold I
    rw [Finset.prod_filter,← Finset.prod_pow,← Finset.prod_mul_distrib]
    apply Finset.prod_congr rfl
    intro p _
    have e : V.factorization p = f p % 2 + (f p / 2)*2 := by
      rw [mul_comm]; exact (Nat.mod_add_div (f p) 2).symm
    rw [e,pow_add,pow_mul]
    split
    · rw [show f p % 2 = 1 by omega,pow_one]
    · rw [show f p % 2 = 0 by omega,pow_zero]
  · apply Finset.prod_dvd_prod_of_subset
    intro p hp
    obtain ⟨h1,h2⟩ := Finset.mem_filter.mp hp
    exact by_contra fun hn => h2 (h p (Nat.mem_primeFactors.mp h1).1 hn)

def Adj (U V : ℕ) := U=V+1 ∨ V=U+1

/-- Convert an inverse against a divisor into the two positive neighbours. -/
theorem neighbors (v : ℤ) (T N : ℕ) (ht : 1 < T) (hv : v ≠ 0)
    (hn : (N:ℤ) ∣ v*T-1) :
    let U := v.natAbs*T
    let V := (v*T-1).natAbs
    T ≤ U ∧ 0 < V ∧ N ∣ V ∧ Adj U V := by
  dsimp only
  have e : (v*T).natAbs = v.natAbs*T := by rw [Int.natAbs_mul,Int.natAbs_natCast]
  have hu : T ≤ v.natAbs*T := by
    exact Nat.le_mul_of_pos_left T (by omega)
  have hd := Int.natAbs_dvd_natAbs.mpr hn
  rw [Int.natAbs_natCast] at hd
  unfold Adj
  rcases le_total (v*T) 0 with h | h <;> omega

/-- Numerical version of the quadratic superelliptic estimate.
Only this input uses the external height theorem. -/
def QuadraticEstimate (S : Finset ℕ) (Z : ℕ) : Prop :=
  ∀ U D z k : ℕ, 0 < U → 0 < D → D ∣ ∏ p ∈ S, p →
    3 ≤ k → Outside S k U → Adj U (D*z^2) → z ≤ Z

theorem height {S : Finset ℕ} {T N k x Z L : ℕ} {v : ℤ}
    (ht : 1 < T) (hx : T=x^k) (hk : 3 ≤ k) (hv : v ≠ 0)
    (hn : (N:ℤ) ∣ v*T-1) (hu : Outside S k v.natAbs)
    (hw : Outside S 2 (v*T-1).natAbs) (hl : 0 < ∏ p ∈ S, p)
    (hL : (∏ p ∈ S, p) ≤ L) (est : QuadraticEstimate S Z) :
    T ≤ L*Z^2+1 ∧ N ≤ L*Z^2 := by
  obtain ⟨h1,h2,h3,h4⟩ := neighbors v T N ht hv hn
  have he : Outside S k (v.natAbs*T) := by
    rw [hx]
    apply absorb (by omega) _ hu
    rintro rfl
    rw [zero_pow (by omega : k ≠ 0)] at hx
    omega
  obtain ⟨D,z,hz,hd⟩ := splitSquare h2.ne' hw
  rw [hz] at h2 h3 h4
  have hm := est _ _ _ _ (by omega) (Nat.pos_of_mul_pos_right h2) hd hk he h4
  have h5 : D*z^2 ≤ L*Z^2 := by
    have := (Nat.le_of_dvd hl hd).trans hL
    gcongr
  have := Nat.le_of_dvd h2 h3
  unfold Adj at h4
  omega

theorem largeSide {H T B : ℕ} (h : H ≤ 2*T) (t : T ≤ B+1) : H ≤ 2*(B+1) := by omega

/-- A small side still controls its own exponent, allowing a second application
of the signed gap estimate at the radical of the other term. -/
theorem smallSide {k x B : ℕ} (hx : 2 ≤ x) (h : x^k ≤ B+1) : k ≤ B := by
  have ht := Nat.lt_two_pow_self (n := k)
  have hu := Nat.pow_le_pow_left hx k
  omega


/-- When there are no primes of U outside S, choose exponent three
even if its original label was arbitrarily large. -/
theorem chooseExponent {S : Finset ℕ} {U k M : ℕ} (hk : 3 ≤ k) (hm : 3 ≤ M)
    (hu : Outside S k U)
    (bound : ∀ p : ℕ, p.Prime → p ∉ S → p ∣ U → k ≤ M) :
    ∃ m : ℕ, 3 ≤ m ∧ m ≤ M ∧ Outside S m U := by
  by_cases h : k ≤ M
  · exact ⟨k,hk,h,hu⟩
  refine ⟨3,le_rfl,hm,?_⟩
  intro p hp hs
  rw [Nat.factorization_eq_zero_of_not_dvd (fun hd => h (bound p hp hs hd))]
  exact dvd_zero _

/-- Compress the estimate from (2.9) into a single power of L.
The two support factors have already been bounded by L. -/
theorem budget {L s m : ℕ} (hl : 2 ≤ L) (hs : (12*s)^s ≤ L^6)
    (hm : m ≤ L^1501) (h3 : 3 ≤ m) :
    (12*s)^(112*m^3*s)*L^(76*m^2) ≤ L^(L^4513) := by
  have hi : 0 < L := by omega
  have hc : 6*(112*m^3)+76*m^2 ≤ L^4513 := by
    calc
      _ ≤ 748*m^3 := by
        have t := Nat.pow_le_pow_right (show 0 < m by omega) (show 2 ≤ 3 by decide)
        omega
      _ ≤ L^10*(L^1501)^3 := Nat.mul_le_mul
        (le_trans (show 748 ≤ 2^10 by decide) (Nat.pow_le_pow_left hl 10))
        (Nat.pow_le_pow_left hm 3)
      _ = L^4513 := by rw [← pow_mul, ← pow_add]
  rw [mul_comm (112*m^3) s, pow_mul]
  calc
    _ ≤ (L^6)^(112*m^3)*L^(76*m^2) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hs _)
    _ = L^(6*(112*m^3)+76*m^2) := by rw [← pow_mul,← pow_add]
    _ ≤ _ := Nat.pow_le_pow_right hi hc

set_option exponentiation.threshold 1600 in
/-- The two number-theoretic inputs after specializing to a quadratic.
The first is used only if some prime outside S divides U. -/
theorem quadratic {L s : ℕ} {S : Finset ℕ} (hl : 2 ≤ L) (hs : (12*s)^s ≤ L^6)
    (exponent : ∀ U D z k : ℕ, 0 < U → 0 < D → D ∣ ∏ p ∈ S, p →
       3 ≤ k → Outside S k U → Adj U (D*z^2) →
       ∀ p : ℕ, p.Prime → p ∉ S → p ∣ U → k ≤ L^1501)
    (size : ∀ U D z m : ℕ, 0 < U → 0 < D → D ∣ ∏ p ∈ S, p →
       3 ≤ m → Outside S m U → Adj U (D*z^2) →
       z ≤ 3^((12*s)^(112*m^3*s)*L^(76*m^2))) :
    QuadraticEstimate S (3^(L^(L^4513))) := by
  intro U D z k hu hd hs' hk h op
  have hm : 3 ≤ L^1501 := by
    have t := Nat.pow_le_pow_right (show 0 < L by omega) (show 2 ≤ 1501 by decide)
    exact (show 3 ≤ L^2 from le_trans (by decide : 3 ≤ 2^2) (Nat.pow_le_pow_left hl 2)).trans t
  obtain ⟨m,h3,hm',h'⟩ := chooseExponent hk hm h (exponent U D z k hu hd hs' hk h op)
  exact (size U D z m hu hd hs' h3 h' op).trans
    (Nat.pow_le_pow_right (by decide) (budget hl hs hm' h3))

/-- Uniform contrapositive for any proposed finite set of primes.
A witness lies on the inverse itself or occurs to odd order in the neighbour. -/
theorem escape {S : Finset ℕ} {H T N k x Z L : ℕ} {v : ℤ}
    (ht : 1 < T) (hx : T=x^k) (hk : 3 ≤ k) (hv : v ≠ 0)
    (hn : (N:ℤ) ∣ v*T-1) (hl : 0 < ∏ p ∈ S, p)
    (hL : (∏ p ∈ S, p) ≤ L) (est : QuadraticEstimate S Z)
    (big : H ≤ 2*T) (high : 2*(L*Z^2+1) < H) :
    ∃ p : ℕ, p.Prime ∧ p ∉ S ∧
      (¬ k ∣ v.natAbs.factorization p ∨ ¬ 2 ∣ (v*T-1).natAbs.factorization p) := by
  by_contra! no
  have hu : Outside S k v.natAbs := fun p hp hs => (no p hp hs).1
  have hw : Outside S 2 (v*T-1).natAbs := fun p hp hs => (no p hp hs).2
  exact (not_le.mpr high) (largeSide big (height ht hx hk hv hn hu hw hl hL est).1)


/-- The small-side step uses the signed gap bound only with an exponent
and the radical of its companion simultaneously bounded by B. -/
theorem allSides {S : Finset ℕ} {H T N k x Z L : ℕ} {v : ℤ} {G : ℕ → ℕ}
    (ht : 1 < T) (hx : T=x^k) (hk : 3 ≤ k) (hb : 2 ≤ x) (hv : v ≠ 0)
    (hn : (N:ℤ) ∣ v*T-1) (hu : Outside S k v.natAbs)
    (hw : Outside S 2 (v*T-1).natAbs) (hl : 0 < ∏ p ∈ S, p)
    (hL : (∏ p ∈ S, p) ≤ L) (est : QuadraticEstimate S Z)
    (gap : ∀ B, k ≤ B → N ≤ B → H ≤ G B) : H ≤ G (L*Z^2) := by
  obtain ⟨t,n⟩ := height ht hx hk hv hn hu hw hl hL est
  rw [hx] at t
  exact gap _ (smallSide hb t) n

/-- Construct the pair of exact lifts from any full right inverse. -/
theorem fromRight {X Y H c : ℤ} (h : X+Y=H) (hc : H ∣ c*X-1) :
    ∃ a b : ℤ, a*Y-b*X=1 ∧ c= -a-b := by
  obtain ⟨j,hj⟩ := hc
  refine ⟨-j,j-c,?_,by ring⟩
  linear_combination hj - j*h

theorem stable {X Y H a b c : ℤ} (h : X+Y=H)
    (hc : c= -a-b) (e : a*Y-b*X=1) :
    X ∣ a*H-1 ∧ Y ∣ b*X+1 ∧ H ∣ c*X-1 := by
  obtain ⟨u,_,w,_⟩ := lifts h e
  rw [hc,u,w,show b*X+1=a*Y by omega]
  exact ⟨dvd_mul_left _ _,dvd_mul_left _ _,dvd_mul_left _ _⟩

#print axioms allSides
#print axioms fromRight

#print axioms quadratic
#print axioms escape

#print axioms height
#print axioms centered
end Beal.InverseHeight
