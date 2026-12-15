module
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Int.Order.Basic
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity
public import Mathlib.Algebra.Order.Ring.Abs

/-! Coefficient bounds with simultaneous divisibility at X, Y and X+Y.
The change of variables uses aX+bY=1. See ThreeContact.md. -/
public section
namespace Beal.ThreeContact

/-- Equality of two weighted degrees fixes the first root residue
when its label is coprime to the two other labels. Apply cyclically. -/
theorem fixedResidue {r s t i j k l : ℕ} (hrs : r.Coprime s) (hrt : r.Coprime t)
    (eq : i*(s*t)+r*k = j*(s*t)+r*l) : i ≡ j [MOD r] := by
  apply Nat.ModEq.cancel_right_of_coprime (hrs.mul_right hrt)
  change (i*(s*t)) % r = (j*(s*t)) % r
  simpa using congrArg (fun n => n % r) eq

/-- Combine the three independent divisibilities on each absolute coefficient. -/
theorem contacts {A B C w : ℕ} (hab : A.Coprime B) (hac : A.Coprime C)
    (hbc : B.Coprime C) (i : ℕ) :
    (A^i ∣ w ∧ B^i ∣ w ∧ C^i ∣ w) ↔ (A*B*C)^i ∣ w := by
  rw [mul_pow,mul_pow]
  constructor
  · rintro ⟨ha,hb,hc⟩
    exact ((hac.pow i i).mul_left (hbc.pow i i)).mul_dvd_of_dvd_of_dvd
      ((hab.pow i i).mul_dvd_of_dvd_of_dvd ha hb) hc
  · intro h
    have hab' := dvd_trans (dvd_mul_right (A^i*B^i) (C^i)) h
    exact ⟨dvd_trans (dvd_mul_right _ _) hab',dvd_trans (dvd_mul_left _ _) hab',
      dvd_trans (dvd_mul_left _ _) h⟩

theorem blockContent {S D w i : ℕ} (h : S ∣ D) (hi : 0 < i) :
    (S ∣ w ∧ D^i ∣ w) ↔ D^i ∣ w := by
  exact ⟨And.right, fun e => ⟨h.trans ((dvd_pow_self _ hi.ne').trans e), e⟩⟩

theorem coordinates (X Y a b U V : ℤ) (h : a*X+b*Y=1) :
    b*(Y*U-X*V)+X*(a*U+b*V)=U ∧
    -a*(Y*U-X*V)+Y*(a*U+b*V)=V ∧
    (b-a)*(Y*U-X*V)+(X+Y)*(a*U+b*V)=U+V := by
  have e : b*(Y*U-X*V)+X*(a*U+b*V)=(a*X+b*Y)*U := by ring
  have f : -a*(Y*U-X*V)+Y*(a*U+b*V)=(a*X+b*Y)*V := by ring
  rw [h,one_mul] at e f
  refine ⟨e, f, ?_⟩
  calc
    _ = (a*X+b*Y)*(U+V) := by ring
    _ = U+V := by rw [h,one_mul]

theorem chart (X Y a b T : ℤ) (h : a*X+b*Y=1) :
    Y*(X*(T+1))-X*(Y*T)=X*Y ∧ a*(X*(T+1))+b*(Y*T)=T+a*X := by
  constructor
  · ring
  · calc
      _ = (a*X+b*Y)*T+a*X := by ring
      _ = _ := by rw [h,one_mul]

/-- Integer combinations of the initial k rows of a triangular table. -/
def combination (M : ℕ → ℕ → ℤ) (k : ℕ) (c : ℕ → ℤ) (j : ℕ) :=
  ∑ i ∈ Finset.range k, c i * M i j

variable {M : ℕ → ℕ → ℤ}

theorem nextRow (k : ℕ) (c : ℕ → ℤ) (j : ℕ) :
    combination M (k+1) c j = combination M k c j + c k * M k j :=
  Finset.sum_range_succ _ _

theorem above (tri : ∀ i j, i < j → M i j = 0) {k j : ℕ} (h : k ≤ j) (c : ℕ → ℤ) :
    combination M k c j = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  rw [tri i j (lt_of_lt_of_le (Finset.mem_range.mp hi) h), mul_zero]

theorem leading (tri : ∀ i j, i < j → M i j = 0) (k : ℕ) (c : ℕ → ℤ) :
    combination M (k+1) c k = c k * M k k := by
  rw [nextRow, above tri le_rfl, zero_add]

/-- Cancel lower coefficients in descending order with Euclidean division.
This works for arbitrary entries strictly below the diagonal. -/
theorem reduce (tri : ∀ i j, i < j → M i j = 0) (k : ℕ)
    (pos : ∀ i < k, 0 < M i i) (v : ℕ → ℤ) :
    ∃ c, (∀ j < k, 0 ≤ v j + combination M k c j ∧
      v j + combination M k c j < M j j) := by
  induction k generalizing v with
  | zero => exact ⟨fun _ => 0, fun j h => by omega⟩
  | succ k ih =>
    let q := -(v k / M k k)
    obtain ⟨c,hc⟩ := ih (fun i hi => pos i (by omega)) (fun i => v i + q*M k i)
    let b := fun i => if i = k then q else c i
    have eq (j : ℕ) : v j + combination M (k+1) b j =
        v j + q*M k j + combination M k c j := by
      rw [nextRow]
      have e : combination M k b j = combination M k c j := by
        apply Finset.sum_congr rfl
        intro i hi
        simp [b,ne_of_lt (Finset.mem_range.mp hi)]
      rw [e,show b k = q by simp [b]]
      ring
    refine ⟨b, fun j hj => ?_⟩
    rw [eq]
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with h | rfl
    · exact hc _ h
    · rw [above tri le_rfl, add_zero, show v j + q*M j j = v j % M j j by
        rw [Int.emod_def]; unfold q; ring]
      exact ⟨Int.emod_nonneg _ (pos j hj).ne', Int.emod_lt_of_pos _ (pos j hj)⟩

/-- Row i is the coefficient list of (XY)^(n-i) D^i (T+aX)^i. -/
def weight (P D : ℤ) (n i : ℕ) := P^(n-i)*D^i

def table (P D z : ℤ) (n i j : ℕ) :=
  weight P D n i * (i.choose j : ℤ) * z^(i-j)

theorem triangular (P D z : ℤ) (n i j : ℕ) (h : i < j) :
    table P D z n i j = 0 := by simp [table,Nat.choose_eq_zero_of_lt h]

theorem diagonal (P D z : ℤ) (n i : ℕ) : table P D z n i i = weight P D n i := by
  simp [table]

theorem monotone {P D : ℤ} (hp : 0 < P) (hd : P ≤ D) {n i j : ℕ}
    (hi : i ≤ j) (hj : j ≤ n) : weight P D n i ≤ weight P D n j := by
  have hD : 0 < D := hp.trans_le hd
  unfold weight
  rw [show n-i = (n-j)+(j-i) by omega,pow_add,mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  calc
    _ ≤ D^(j-i)*D^i := mul_le_mul_of_nonneg_right
      (pow_le_pow_left₀ hp.le hd _) (by positivity)
    _ = D^j := by rw [← pow_add,Nat.sub_add_cancel hi]

/-- Integer elimination attains the diagonal if the preceding entries
are no larger. No ordering between those preceding entries is required. -/
theorem optimal (tri : ∀ i j, i < j → M i j = 0)
    (pos : ∀ i, 0 < M i i) (k : ℕ) (bound : ∀ i < k, M i i ≤ M k k) :
    (∀ c : ℕ → ℤ, c k ≠ 0 → M k k ≤ |combination M (k+1) c k|) ∧
    ∃ c : ℕ → ℤ, c k = 1 ∧ ∀ j, |combination M (k+1) c j| ≤ M k k := by
  constructor
  · intro c hc
    rw [leading tri,abs_mul,abs_of_pos (pos k)]
    exact le_mul_of_one_le_left (pos k).le (Int.one_le_abs hc)
  · obtain ⟨c,hc⟩ := reduce tri k (fun i _ => pos i) (M k)
    let b := fun i => if i = k then (1 : ℤ) else c i
    refine ⟨b, by simp [b], fun j => ?_⟩
    have e : combination M k b j = combination M k c j := by
      apply Finset.sum_congr rfl
      intro i hi
      simp [b,ne_of_lt (Finset.mem_range.mp hi)]
    rw [nextRow,e,show b k = 1 by simp [b],one_mul,add_comm]
    rcases lt_trichotomy j k with h | rfl | h
    · rw [abs_of_nonneg (hc j h).1]
      exact (hc j h).2.le.trans (bound j h)
    · rw [above tri le_rfl,add_zero,abs_of_pos (pos _)]
    · rw [above tri h.le,add_zero,tri k j h,abs_zero]
      exact (pos k).le

/-- Exact least coefficient maximum at each degree k in the given chart. -/
theorem sharp {P D : ℤ} (hp : 0 < P) (hd : P ≤ D) (z : ℤ) {n k : ℕ} (hk : k ≤ n) :
    let M := table P D z n
    (∀ c : ℕ → ℤ, c k ≠ 0 → weight P D n k ≤ |combination M (k+1) c k|) ∧
    ∃ c : ℕ → ℤ, c k = 1 ∧ ∀ j, |combination M (k+1) c j| ≤ weight P D n k := by
  dsimp only
  rw [← diagonal P D z n k]
  apply optimal (triangular P D z n)
  · intro i
    have hD := hp.trans_le hd
    rw [diagonal]
    unfold weight
    positivity
  · intro i h
    rw [diagonal,diagonal]
    exact monotone hp hd h.le hk

/-- In a fixed root residue block, the content S changes only row zero. -/
def block (P D z S : ℤ) (n i j : ℕ) :=
  (if i = 0 then S else 1) * table P D z n i j

theorem rootSharp {P D S : ℤ} (hp : 0 < P) (hd : P ≤ D) (hs : 0 < S)
    (z : ℤ) {n k : ℕ} (hk : k ≤ n) (hk' : 0 < k) (cross : S*P^k ≤ D^k) :
    let M := block P D z S n
    (∀ c : ℕ → ℤ, c k ≠ 0 → weight P D n k ≤ |combination M (k+1) c k|) ∧
    ∃ c : ℕ → ℤ, c k = 1 ∧ ∀ j, |combination M (k+1) c j| ≤ weight P D n k := by
  have e (i : ℕ) : block P D z S n i i =
      (if i = 0 then S else 1) * weight P D n i := by rw [block,diagonal]
  have ek : block P D z S n k k = weight P D n k := by simp [e,Nat.ne_of_gt hk']
  dsimp only
  rw [← ek]
  apply optimal
  · intro i j hij
    rw [block,triangular _ _ _ _ _ _ hij,mul_zero]
  · intro i
    have hD := hp.trans_le hd
    rw [e]
    unfold weight
    split <;> positivity
  · intro i hi
    rw [ek,e]
    split
    · subst i
      simp only [weight, Nat.sub_zero, pow_zero, mul_one]
      calc
        _ = P^(n-k)*(S*P^k) := by rw [← mul_assoc, mul_comm _ S, mul_assoc, ← pow_add,
            Nat.sub_add_cancel hk]
        _ ≤ _ := mul_le_mul_of_nonneg_left cross (by positivity)
    · rw [one_mul]
      exact monotone hp hd hi.le hk

/-- Once R^105 < H^71, the cost ratio H/R has seventh power above H². -/
theorem seventh {R H : ℕ} (hR : R^105 < H^71) : R^7 < H^5 := by
  by_contra! h
  have pos : 0 < H := by
    by_contra! hz
    simp [show H = 0 by omega] at hR
  have e := Nat.pow_le_pow_left h 15
  rw [← pow_mul,← pow_mul] at e
  exact hR.not_ge ((Nat.pow_le_pow_right pos (show 71 ≤ 5*15 by decide)).trans e)

/-- D R = P H, P = X Y. The bound on S is automatic for root blocks. -/
theorem crossing {P D S R H : ℕ} (hr : 0 < R)
    (hd : D*R = P*H) (hs : S ≤ D) (hP : P ≤ H^2)
    (hR : R^105 < H^71) : S*P^8 ≤ D^8 := by
  have h : P^8 ≤ D^7 := by
    apply Nat.le_of_mul_le_mul_right _ (pow_pos hr 7)
    calc
      _ = P^7*(P*R^7) := by ring
      _ ≤ P^7*(H^2*H^5) := Nat.mul_le_mul_left _ (Nat.mul_le_mul hP (seventh hR).le)
      _ = (P*H)^7 := by ring
      _ = D^7*R^7 := by rw [← hd,mul_pow]
  exact (Nat.mul_le_mul hs h).trans_eq (by ring)

#print axioms sharp
#print axioms rootSharp
#print axioms crossing
end Beal.ThreeContact
