module
public import AbcPowerSlots
public import Mathlib.Tactic

/-! Direct scaled transfer and degree estimates for three powers. -/
public section
namespace Beal.AbcVanishing
open Real

@[expose] def logBudget : ℕ :=
  let k := 46200
  let q := 60 + k
  let e := 20*(q+2)
  let p := (q+2)*(22*147*513+40)
  let b := 2 + 147*11*513^2*11^2 + (147*513)*(7+30+10+4*17+4*e)
  let u := p+1+2*b
  let v := (200*(7+3*u)+200*513^2)*((84*513+94+2000)*530)
  120+2*k+v+1+p

private theorem prod {u v a b : ℕ} (h : u ≤ 2^a) (g : v ≤ 2^b) :
    u*v ≤ 2^(a+b) := by rw [pow_add]; exact Nat.mul_le_mul h g
private theorem raised {u a : ℕ} (h : u ≤ 2^a) (b : ℕ) :
    u^b ≤ 2^(a*b) := by rw [pow_mul]; exact Nat.pow_le_pow_left h _
private theorem inc {u a : ℕ} (h : u ≤ 2^a) :
    u+1 ≤ 2^(a+1) := by rw [pow_succ]; have := Nat.one_le_two_pow (n:=a); omega
private theorem bump {u a : ℕ} (h : u ≤ 2^a) :
    2*u+2 ≤ 2^(a+2) := by rw [pow_succ]; have := inc h; omega

set_option maxRecDepth 4096
set_option exponentiation.threshold 50000
set_option maxHeartbeats 800000

@[expose] def transfer (k : ℕ) :=
  let q := 2^60*k
  let e := (2*q+2)^20
  let p := (2*q+2)^(22*147*513+40)
  let b := 4*2^(147*11*513^2*11^2)*(128*513^3*11^2*(147*513)^4*e^4)^(147*513)
  let u := (p+1)*b^2
  let v := ((100*u^3)^200*3^(100*513^2))^((84*513+94+2000)*530)
  2^120*k^2*((v+1)*p)

theorem logarithms : Nat.log 2 513 + 2 = 11 ∧
    2*Nat.sqrt (Nat.log 2 (6*(147*513))+1)+3 = 11 := by decide +kernel

private theorem relax {x a b : ℕ} (h : x ≤ 2^a) (ha : a ≤ b) : x ≤ 2^b :=
  h.trans (Nat.pow_le_pow_right (by decide) ha)

theorem transferBound {k : ℕ} (hk : k ≤ 2^46200) :
    transfer k ≤ 2^logBudget := by
  unfold transfer
  have hq := prod (le_refl (2^60)) hk
  have he := raised (bump hq) 20
  have hp := raised (bump hq) (22*147*513+40)
  have hc := prod (prod (prod (show 128 ≤ 2^7 by decide)
    (show 513^3 ≤ 2^30 by decide)) (show 11^2 ≤ 2^10 by decide))
    (raised (show 147*513 ≤ 2^17 by decide) 4)
  have hb := prod (prod (show 4 ≤ 2^2 by decide) (le_refl (2^(147*11*513^2*11^2))))
    (raised (prod hc (raised he 4)) (147*513))
  have hu := prod (inc hp) (raised hb 2)
  have hv := raised (prod (raised (prod (show 100 ≤ 2^7 by decide) (raised hu 3)) 200)
    (raised (show 3 ≤ 2^2 by decide) (100*513^2))) ((84*513+94+2000)*530)
  have h := prod (prod (le_refl (2^120)) (raised hk 2)) (prod (inc hv) hp)
  exact relax (b := logBudget) h (by decide)


/-- Conditional final step. The written Witt argument excludes J above the
transfer threshold at J = 64 log H. B stays symbolic to avoid tower reduction. -/
theorem height {k B : ℕ} {H : ℝ} (hk : k ≤ 2^46200) (hb : B = logBudget)
    (obstruction : 2 ≤ log H → (transfer k : ℝ) ≤ 64*log H → False) :
    log H < (2:ℝ)^B := by
  have h : transfer k ≤ 2^B := hb.symm ▸ transferBound hk
  have hc : (transfer k : ℝ) ≤ (2:ℝ)^B := by exact_mod_cast h
  have hp : 1 ≤ (2:ℝ)^B := one_le_pow₀ (by norm_num)
  have hb' : 1 ≤ B := hb.symm ▸ (by decide : 1 ≤ logBudget)
  have h₂ : 2 ≤ (2:ℝ)^B := by
    simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) hb'
  by_contra! hn
  exact obstruction (h₂.trans hn) (hc.trans (by linarith))

theorem budget : logBudget = 10603537275271177900005 ∧ logBudget + 1 < 2^74 := by decide +kernel


/-- The same quotient and remainder work for every test. -/
theorem sharedDivision {q L b P : ℕ} (hp : 0 < P) (h : q^b ≤ P) :
    ∃ a c : ℕ, a < P ∧ c ≤ q^L ∧ a + P*c = q^(L+b) := by
  refine ⟨_,_,Nat.mod_lt _ hp,?_, Nat.mod_add_div _ _⟩
  apply Nat.le_of_mul_le_mul_left _ hp
  exact (Nat.mul_div_le _ _).trans (by rw [pow_add, mul_comm P]; gcongr)

open MvPolynomial
variable {σ R : Type} [CommRing R]

/-- Split unity with bounded coefficients. Here z and t are the Frobenius
images of the scale and one test. The factor d contains all other tests.
The residual polynomial r is itself the image of a defining relation. -/
theorem splitUnity (wt : MvPolynomial σ R → ℕ)
    (hzero : wt 0 = 0) (hone : wt 1 = 0)
    (hadd : ∀ a b, wt (a+b) ≤ max (wt a) (wt b))
    (hmul : ∀ a b, wt (a*b) ≤ wt a + wt b)
    (z t c d r : MvPolynomial σ R) (h : z*c+t*d+r = 1)
    (D : ℕ) (hc : wt c ≤ D) (hd : wt d ≤ D)
    (hz : wt (z*c) ≤ D) (ht : wt (t*d) ≤ D) (i j : ℕ) :
    ∃ A B E : MvPolynomial σ R, z^i*A+t^j*B+r*E = 1 ∧
      wt A ≤ D*(i+j) ∧ wt B ≤ D*(i+j) ∧ wt E ≤ D*(i+j) := by
  induction i generalizing j with
  | zero => exact ⟨1,0,0,by simp,by simp [hone],by simp [hzero],by simp [hzero]⟩
  | succ i ih =>
    induction j with
    | zero => exact ⟨0,1,0,by simp,by simp [hzero],by simp [hone],by simp [hzero]⟩
    | succ j jh =>
      obtain ⟨a,b,e,h₁,ha,hb,he⟩ := ih (j+1)
      obtain ⟨u,v,w,h₂,hu,hv,hw⟩ := jh
      refine ⟨c*a+t*d*u,z*c*b+d*v,z*c*e+t*d*w+1,?_,?_,?_,?_⟩
      · rw [pow_succ, pow_succ]
        rw [pow_succ] at h₁ h₂
        linear_combination z*c*h₁ + t*d*h₂ + h
      · apply (hadd _ _).trans
        apply max_le <;> apply (hmul _ _).trans <;>
          simp only [Nat.mul_add, Nat.mul_succ] at * <;> omega
      · apply (hadd _ _).trans
        apply max_le <;> apply (hmul _ _).trans <;>
          simp only [Nat.mul_add, Nat.mul_succ] at * <;> omega
      · apply (hadd _ _).trans
        refine max_le ((hadd _ _).trans ?_) (by simp [hone])
        apply max_le <;> apply (hmul _ _).trans <;>
          simp only [Nat.mul_add, Nat.mul_succ] at * <;> omega

theorem clearance {d Γ : ℝ} (hg : 0 ≤ Γ) (hd : d ≤ 10000*Γ) :
    2^40*Γ+d+512*d ≤ (2^40+5140000)*Γ := by linarith

theorem price {k l Γ : ℝ} (hk : 1 ≤ k) (hg : 0 ≤ Γ)
    (hl : l ≤ (2^40+5140000)*Γ+1) :
    l*(1+1/2^40)/2^40 + 64/(2^60*k) ≤ (1+1/100000)*Γ+1 := by
  have he : 64/(2^60*k) ≤ (64:ℝ)/2^60 := by
    gcongr
    exact le_mul_of_one_le_right (by norm_num) hk
  linarith

theorem stageZero (x y u v w : ℝ) (h0 : 0 ≤ x) (hx : x ≤ 1) (hy : y ≤ 1)
    (hu : u+v+w ≤ 71/105) :
    (1+1/100000)*((max x (1/10000)+y)*10000000000 + (23220000000 - 2*10000000000)) + 1 ≤
      (x+y+1-(u+v+w))*10000000000 - 4*513^2*(x+y+1) := by
  rcases le_total x (1/10000) with h|h
  · rw [max_eq_right h]
    -- In the arithmetic application x is nonnegative.
    linarith
  · rw [max_eq_left h]
    linarith

theorem stageOne {y κ : ℝ} (hy : 1/2 ≤ y) (hk : 1034 ≤ κ) :
    (1+1/100000)*(2*(2*κ+1)) + 1 ≤ (3*κ+2)*(y+1) := by nlinarith

theorem degrees {k : ℕ} (hk : 1 ≤ k) :
    let M := 2^40
    let S := 4096*M*k
    let K := 2^60*k
    (513*M+512)*k + (M+512)*k ≤ S ∧
    2*S + 6*(S+k) ≤ K := by dsimp; omega

/-- Linear dependence on Q suffices, even after accounting for the auxiliary prime. -/
theorem primeCost {J q Q k T : ℝ} (hj : T ≤ J) (ht : T = 2^120*k^2*Q)
    (hl : log T ≤ 2^75) (hk : 1 ≤ k) (hQ : 1 ≤ Q)
    (hp : 2 ≤ q) (hq : q ≤ 2*J^10) :
    k^2*Q*log q ≤ J/64 := by
  have hT : 0 < T := by rw [ht]; positivity
  have hJ : 0 < J := by linarith
  have h₁ := log_le_sub_one_of_pos (div_pos hJ hT)
  rw [log_div hJ.ne' hT.ne'] at h₁
  have h₂ := log_le_log (by linarith : 0 < q) hq
  rw [log_mul (by norm_num) (by positivity), log_pow] at h₂
  push_cast at h₂
  have h₃ : log q ≤ 2^80*(J/T) := by
    linarith [(one_le_div hT).mpr hj, log_two_lt_d9]
  rw [← mul_div_assoc, le_div_iff₀ hT] at h₃
  rw [ht] at h₃
  linarith


/-- Span of generators with bounded cofactors. The integer-valued weight in
the application gives Witt coordinate a weight ℓ^a (before normalization). -/
noncomputable def bounded (G : Set (MvPolynomial σ R)) (wt : MvPolynomial σ R → ℕ) (N : ℕ) :=
  Submodule.span R {f | ∃ g ∈ G, ∃ a, wt a ≤ N ∧ f = g*a}

/-- Cancel z^i inside a filtered span. L is the normalization factor ℓ^m.
The coefficient bound uses the same filtration throughout. -/
theorem cancelScale (G : Set (MvPolynomial σ R)) (wt : MvPolynomial σ R → ℕ)
    (hzero : wt 0 = 0) (hone : wt 1 = 0)
    (hadd : ∀ a b, wt (a+b) ≤ max (wt a) (wt b))
    (hmul : ∀ a b, wt (a*b) ≤ wt a + wt b)
    (L N i j : ℕ)
    (z t c d r f : MvPolynomial σ R) (h : z*c+t*d+r = 1)
    (hc : wt c ≤ 6*L) (hd : wt d ≤ 6*L)
    (hz : wt (z*c) ≤ 6*L) (ht : wt (t*d) ≤ 6*L)
    (hr : r ∈ G) (hj : t^j ∈ G) (hf : wt f ≤ N)
    (hs : z^i*f ∈ bounded G wt N) :
    f ∈ bounded G wt (N + 6*L*(i+j)) := by
  obtain ⟨A,B,E,he,ha,hb,hE⟩ := splitUnity wt hzero hone hadd hmul z t c d r h (6*L) hc hd hz ht i j
  let W := bounded G wt (N + 6*L*(i+j))
  have term (a b g : MvPolynomial σ R) (hg : g ∈ G) (h₁ : wt a ≤ N)
      (h₂ : wt b ≤ 6*L*(i+j)) : g*(a*b) ∈ W := by
    apply Submodule.subset_span
    exact ⟨g,hg,a*b,(hmul a b).trans
      (Nat.add_le_add h₁ h₂),rfl⟩
  have lift (x : MvPolynomial σ R) (hx : x ∈ bounded G wt N) : x*A ∈ W := by
    unfold bounded at hx
    induction hx using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨g,hg,a,h₁,rfl⟩ := hx
      rw [mul_assoc]
      exact term _ _ _ hg h₁ ha
    | zero => simp
    | add x y _ _ h₁ h₂ => rw [add_mul]; exact W.add_mem h₁ h₂
    | smul a x _ h₁ => rw [smul_mul_assoc]; exact W.smul_mem a h₁
  have eq : f = z^i*f*A + t^j*(f*B) + r*(f*E) := by
    linear_combination -f*he
  rw [eq]
  exact W.add_mem (W.add_mem (lift _ hs) (term _ _ _ hj hf hb)) (term _ _ _ hr hf hE)

#print axioms splitUnity
#print axioms cancelScale
#print axioms primeCost
#print axioms transferBound
#print axioms height
end Beal.AbcVanishing
