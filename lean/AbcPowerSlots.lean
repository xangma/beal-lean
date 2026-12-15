module
public import Mathlib.NumberTheory.Harmonic.EulerMascheroni
public import Mathlib.Analysis.Complex.ExponentialBounds
public import Mathlib.Tactic

/-! Specialization of the numerical conditions of project 11 to three powers.
The external Witt polynomial and transfer theorems are used in the written proof. -/
public section
namespace Beal.AbcPowerSlots

/-- Store x^p as W U^d. The unused exponent and the cost of U together
are at most 3/512 of p once p is above the slot limit. -/
theorem slot {p : ℕ} (hp : 3 ≤ p) :
    ∃ d q e : ℕ, 1 ≤ d ∧ d ≤ 512 ∧ 1 ≤ q ∧ p = e + d*q ∧
    (p ≤ 512 → e+q = 1) ∧ (512 < p → 512*(e+q) ≤ 3*p) := by
  by_cases h : p ≤ 512
  · exact ⟨p,1,0,by omega,h,le_rfl,by simp,by simp,by omega⟩
  let q := (p + 511) / 512
  have hq : 2 ≤ q := by unfold q; omega
  have h1 : q ≤ p := by unfold q; omega
  have h2 : p < 513*q := by unfold q; omega
  have h3 : 512*(2*q-1) ≤ 3*p := by unfold q; omega
  refine ⟨p/q,q,p%q,Nat.div_pos h1 (by omega),?_,by omega,?_,by omega,?_⟩
  · have := (Nat.div_lt_iff_lt_mul (show 0 < q by omega)).mpr h2
    omega
  · rw [mul_comm, Nat.mod_add_div]
  · have := Nat.mod_lt p (show 0 < q by omega)
    omega

theorem split (x p d q e : ℕ) (he : p = e+d*q) :
    x^p = x^e * (x^q)^d := by rw [he, pow_add, mul_comm d q, pow_mul]

noncomputable def cost (p : ℕ) (x : ℝ) := if p ≤ 512 then x else 3/512

theorem sumCost (p q r : ℕ) (a b c : ℝ) (ha : a ≤ 1/3) (hb : b ≤ 1/3)
    (hc : c ≤ 1/3) (h : a+b+c ≤ 71/105) :
    cost p a + cost q b + cost r c ≤ 71/105 := by
  unfold cost
  split_ifs <;> linarith

/-- Stage zero after multiplying by 4. The shares are log X/log H and log Y/log H. -/
theorem stageZero (x y u v w : ℝ) (hx : x ≤ 1) (hy : y ≤ 1)
    (hu : u+v+w ≤ 71/105) :
    (x+y)*10000000000 + (23220000000 - 2*10000000000) + 1 ≤
      (x+y+1-(u+v+w))*10000000000 - 4*513^2*(x+y+1) := by linarith

/-- Stage one uses only Y ≥ H/2 and H ≥ 4. -/
theorem stageOne {y κ : ℝ} (hy : 1/2 ≤ y) (hk : 0 ≤ κ) :
    2*(2*κ+1) + 1 ≤ (3*κ+2)*(y+1) := by nlinarith

open Real

theorem harmonicBound : 9*log 2 + 0.56 ≤ (harmonic 512 : ℝ) := by
  have h := eulerMascheroniSeq_lt_eulerMascheroniSeq' 31 512
  have h₁ : (4027/1000 : ℚ) < harmonic 31 := by
    simp only [harmonic, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num
  have h₂ : (4027/1000 : ℝ) < (harmonic 31 : ℝ) := by
    have hr : ((4027/1000:ℚ) : ℝ) < (harmonic 31 : ℝ) := Rat.cast_lt.mpr h₁
    push_cast at hr
    exact hr
  simp only [eulerMascheroniSeq, eulerMascheroniSeq', show ¬(512:ℕ) = 0 by decide, ↓reduceIte] at h
  rw [show ((31 : ℕ) : ℝ)+1 = 2^5 by norm_num,
      show ((512 : ℕ) : ℝ) = 2^9 by norm_num, log_pow, log_pow] at h
  push_cast at h
  linarith [Real.log_two_lt_d9]

theorem tailBound {y : ℝ} (hy : 0 < y) (he : y^8 = 1/2) :
    y^28 ≤ 0.0884 ∧ -log (1-y) ≤ 18/5 * log 2 := by
  have hy' : y ≤ 0.9171 := by
    by_contra! h
    have : (0.9171:ℝ)^8 < y^8 := by gcongr
    linarith
  constructor
  · have h : y^28 = (y^8)^3*y^4 := by ring
    rw [h, he]
    have h4 : y^4 ≤ (0.7072:ℝ) := by nlinarith [sq_nonneg (y^4-0.7072)]
    linarith
  · have h : (2:ℝ)^18 * (1-y)^5 ≥ 1 := by
      have h' : (0.0829:ℝ)^5 ≤ (1-y)^5 := by gcongr; linarith
      linarith
    have h' := log_nonneg h
    rw [log_mul (by norm_num) (pow_ne_zero 5 (by linarith)),
      log_pow, log_pow] at h'
    push_cast at h'
    linarith

/-- The dimension inequality w111917 at q=3, m=512, i=t, D=100t. -/
theorem volume {t T : ℝ} (ht : 100000000 ≤ t) (hT : T * log 2 = 8*t) :
    3*(100*t+t) + 3*(512 * exp (-(100*t)/T) *
      (-T * log (1-exp (-t/T)) + T/t)) ≤
        232.2*t + (T*(harmonic 512 : ℝ) - 2) := by
  have h2 := Real.log_two_gt_d9
  have h3 := Real.log_two_lt_d9
  have hp : 0 < T := pos_of_mul_pos_left (by linarith : 0 < T * log 2) (by linarith)
  let y := exp (-t/T)
  have h8 : y^8 = 1/2 := by
    unfold y
    rw [← exp_nat_mul, show ((8 : ℕ) : ℝ)*(-t/T) = -log 2 by
      push_cast; field_simp; linarith, exp_neg, exp_log (by norm_num), one_div]
  have h100 : 512 * exp (-(100*t)/T) = y^28 := by
    have e : exp (-(100*t)/T) = y^100 := by
      unfold y
      rw [← exp_nat_mul]; congr 1; push_cast; ring
    rw [e, show y^100 = (y^8)^9*y^28 by ring, h8]
    ring
  have hb := tailBound (show 0 < y from exp_pos _) h8
  have hu : T/t ≤ 12 := by
    rw [div_le_iff₀ (by linarith : 0 < t)]
    nlinarith
  have hl : -T * log (1-y) ≤ 28.8*t := by
    linarith [mul_le_mul_of_nonneg_left hb.2 hp.le]
  have hm : 78.45*t ≤ T * (harmonic 512 : ℝ) := by
    nlinarith [mul_le_mul_of_nonneg_left harmonicBound hp.le]
  rw [h100]
  change 3*(100*t+t) + 3*(y^28 * (-T * log (1-y) + T/t)) ≤ _
  have h := mul_le_mul_of_nonneg_left (add_le_add hl hu) (show 0 ≤ y^28 by positivity)
  linarith [mul_le_mul_of_nonneg_right hb.1 (show 0 ≤ 28.8*t+12 by linarith)]


/-- Base-two exponent bounds for the nested integer parameters.
In order these bound k, 1000 k^8, E, the polynomial height parameter,
the lifting cost, the argument of L and finally B. -/
@[expose] def logBudget : ℕ :=
  let k := 46200
  let q := 11 + 8*k
  let e := 20*(q+2)
  let p := (q+2)*(22*560*513+40)
  let b := 2 + 560*11*513^2*11^2 + (560*513)*(7+30+10+4*19+4*e)
  let u := p+1+2*b
  let v := (200*(7+3*u)+200*513^2)*((84*513+94+2000)*530)
  2*(14+8*k+v+1+p+1)

theorem budget :
    2*513+2 ≤ 2^11 ∧ 23220000001 ≤ 2^35 ∧
    11+35+10*1024+35*1024+3 ≤ 46200 ∧
    6*560*513 < 2^21 ∧ 2*Nat.sqrt 21+3 = 11 ∧
    560*513 ≤ 2^19 ∧ logBudget = 566650160705141222176432 ∧ logBudget + 1 < 2^79 := by decide +kernel

/-- Compare the same transfer formula with eight and with all 1541 variables. -/
theorem lowerCosts :
    let L := 2*8*34*1024*22*70*513*600*84*513*530
    2^75 < L*8 ∧ 2^82 < L*1541 := by decide +kernel

/-- The auxiliary k dominates the specialized relation degrees and both stages. -/
theorem kBounds (κ : ℕ) :
    let k := 514^3 * (23220000000+1) + 4*κ+2
    513 ≤ k ∧ 512*10000000000 ≤ k ∧ 3*κ+2 ≤ k := by
  dsimp
  omega


/-- Symbolic base-two bounds. Avoid normalizing any of the large powers. -/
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

theorem auxiliaryK {N κ : ℕ} (hN : N = 23220000000)
    (hκ : κ = (2*513+2)*N*(1024).factorial*(N+1)^1024) :
    514^3*(N+1)+4*κ+2 ≤ 2^46200 := by
  have hm : N+1 ≤ 2^35 := by omega
  have hf : (1024).factorial ≤ 2^(10*1024) :=
    (Nat.factorial_le_pow 1024).trans (raised (by decide : 1024 ≤ 2^10) _)
  have hc : κ ≤ 2^46126 := by
    rw [hκ]
    have h := prod (prod (prod (by decide : 2*513+2 ≤ 2^11)
      (show N ≤ 2^35 by omega)) hf) (raised hm 1024)
    exact h.trans (Nat.pow_le_pow_right (by decide) (by decide))
  have hy : 514^3*(N+1) ≤ 2^63 :=
    prod (by decide : 514^3 ≤ 2^28) hm
  have hl : 2^46129 ≤ (2:ℕ)^46200 := Nat.pow_le_pow_right (by decide) (by decide)
  have h0 : 2^64 ≤ (2:ℕ)^46126 := Nat.pow_le_pow_right (by decide) (by decide)
  rw [show 46129 = 46126 + 3 by decide, pow_add] at hl
  omega

/-- The integer transfer formula of project 11 with n=513, a=8, s=2.
The small integer logarithm and square root in the formula are evaluated separately. -/
@[expose] def transfer (k : ℕ) :=
  let q := 1000*k^8
  let e := (2*q+2)^20
  let p := (2*q+2)^(22*560*513+40)
  let b := 4*2^(560*11*513^2*11^2)*(128*513^3*11^2*(560*513)^4*e^4)^(560*513)
  let u := (p+1)*b^2
  let v := ((100*u^3)^200*3^(100*513^2))^((84*513+94+2000)*530)
  (10^4*k^8*((v+1)*p+1))^2

theorem logarithms : Nat.log 2 513 + 2 = 11 ∧
    2*Nat.sqrt (Nat.log 2 (6*(560*513))+1)+3 = 11 := by decide +kernel

private theorem relax {x a b : ℕ} (h : x ≤ 2^a) (ha : a ≤ b) : x ≤ 2^b :=
  h.trans (Nat.pow_le_pow_right (by decide) ha)

theorem transferBound {k : ℕ} (hk : k ≤ 2^46200) :
    transfer k ≤ 2^logBudget := by
  unfold transfer
  have hq := prod (show 1000 ≤ 2^11 by decide) (raised hk 8)
  have he := raised (bump hq) 20
  have hp := raised (bump hq) (22*560*513+40)
  have hc := prod (prod (prod (show 128 ≤ 2^7 by decide)
    (show 513^3 ≤ 2^30 by decide)) (show 11^2 ≤ 2^10 by decide))
    (raised (show 560*513 ≤ 2^19 by decide) 4)
  have hb := prod (prod (show 4 ≤ 2^2 by decide) (le_refl (2^(560*11*513^2*11^2))))
    (raised (prod hc (raised he 4)) (560*513))
  have hu := prod (inc hp) (raised hb 2)
  have hv := raised (prod (raised (prod (show 100 ≤ 2^7 by decide) (raised hu 3)) 200)
    (raised (show 3 ≤ 2^2 by decide) (100*513^2))) ((84*513+94+2000)*530)
  have h := raised (prod (prod (show 10^4 ≤ 2^14 by decide) (raised hk 8))
    (inc (prod (inc hv) hp))) 2
  exact relax (b := logBudget) h (by decide)


/-- Conditional final step. The written Witt argument excludes J above the
transfer threshold at J = 4 log H. B stays symbolic to avoid tower reduction. -/
theorem height {k B : ℕ} {H : ℝ} (hk : k ≤ 2^46200) (hb : B = logBudget)
    (obstruction : 2 ≤ log H → (transfer k : ℝ) ≤ 4*log H → False) :
    log H < (2:ℝ)^B := by
  have h : transfer k ≤ 2^B := hb.symm ▸ transferBound hk
  have hc : (transfer k : ℝ) ≤ (2:ℝ)^B := by exact_mod_cast h
  have hp : 1 ≤ (2:ℝ)^B := one_le_pow₀ (by norm_num)
  have hb' : 1 ≤ B := hb.symm ▸ (by decide : 1 ≤ logBudget)
  have h₂ : 2 ≤ (2:ℝ)^B := by
    simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) hb'
  by_contra! hn
  exact obstruction (h₂.trans hn) (hc.trans (by linarith))

#print axioms slot
#print axioms volume
#print axioms budget
#print axioms auxiliaryK
#print axioms transferBound
#print axioms height
end Beal.AbcPowerSlots
