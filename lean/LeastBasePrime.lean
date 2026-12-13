import Mathlib.Tactic

namespace Beal.LeastBasePrime

/-- The coefficient and place costs in log J, after the elementary
bounds for the three terms involving t. Lowercase w,p,z represent
log W, log P and log(log* P). -/
theorem exponent_cost (k t d w p z : ℝ)
    (hk : 3 ≤ k) (hd : 0 ≤ d)
    (ha : t * Real.log 4 ≤ 9/2*d)
    (hb : t * Real.log (10*k^2*t) ≤ 7*k*d)
    (hw : w ≤ (k-1)*d) (hp : p ≤ d) (hz : t*z ≤ 3*d) :
    12*k^2*t*Real.log 4 + 38*k*t*Real.log (10*k^2*t) + 12*k*w +
      k^2*p + 3*k*t*z ≤ 340*k^2*d := by
  have hk' : 0 ≤ k := by linarith
  linarith only [mul_le_mul_of_nonneg_left ha (sq_nonneg k),
    mul_le_mul_of_nonneg_left hb hk', mul_le_mul_of_nonneg_left hw hk',
    mul_le_mul_of_nonneg_left hp (sq_nonneg k),
    mul_le_mul_of_nonneg_left hz hk', mul_nonneg hk' hd, mul_nonneg (sq_nonneg k) hd]

/-- The height bound retains the second exponent m cubically. -/
theorem height_cost (k m t d w : ℝ)
    (hk : 3 ≤ k) (hm : 3 ≤ m) (hd : 0 ≤ d)
    (ht : t * Real.log (6*k*t) ≤ (3*k+2)*d)
    (hw : w ≤ (k-1)*d) (hl : Real.log (2*k) ≤ m^3*k^4*d) :
    Real.log (2*k) + 14*m^3*k^3*t*Real.log (6*k*t) + 8*m^2*k^3*w +
      3*m^2*k^2*d ≤ 56*m^3*k^4*d := by
  have hk' : 0 ≤ k := by linarith
  have hm' : 0 ≤ m := by linarith
  have h₁ : 0 ≤ (k-3)*m^3*k^3*d := by
    have : 0 ≤ k-3 := by linarith
    positivity
  have h₂ : 0 ≤ (m-3)*m^2*k^4*d := by
    have : 0 ≤ m-3 := by linarith
    positivity
  linarith only [hl, h₁, h₂, mul_le_mul_of_nonneg_left ht (show 0 ≤ m^3*k^3 by positivity),
    mul_le_mul_of_nonneg_left hw (show 0 ≤ m^2*k^3 by positivity),
    mul_le_mul_of_nonneg_right hk (show 0 ≤ m^2*k^2*d by positivity),
    show 0 ≤ m^2*k^2*d by positivity, show 0 ≤ m^3*k^4*d by positivity]

/-- Both companions contribute at most h/k to the log radical.
The selected support either absorbs half the log radical or bounds k. -/
theorem triple_rate (ρ h d k L : ℝ) (hr : 0 < ρ) (hr' : ρ ≤ 1)
    (hh : 0 < h) (hd : 0 ≤ d) (hk : 0 ≤ k)
    (hcomp : k*(ρ*h-d) ≤ 2*h) (small : L ≤ h) (cost : L ≤ 2048*k^2*d) :
    L*ρ^2 ≤ 32768*d := by
  by_cases hs : 2*d ≤ ρ*h
  · have h₁ : k*ρ ≤ 4 := by
      apply le_of_mul_le_mul_right _ hh
      linarith only [hcomp, mul_le_mul_of_nonneg_left hs hk]
    have h₂ := pow_le_pow_left₀ (by positivity) h₁ 2
    linarith only [mul_le_mul_of_nonneg_right cost (sq_nonneg ρ),
      mul_le_mul_of_nonneg_right h₂ hd]
  · linarith only [mul_le_mul_of_nonneg_right small (sq_nonneg ρ),
      mul_le_mul_of_nonneg_right hr' (show 0 ≤ h*ρ by positivity), hs, hd]

/-- Δ is the fraction of the log radical off its largest contributor.
The m-term contributes at least Δρh-d, giving a bound for both labels. -/
theorem spread_rate (ρ Δ h d k m L : ℝ)
    (hr : 0 < ρ) (hr' : ρ ≤ 1) (hδ : 0 < Δ) (hδ' : Δ ≤ 2/3)
    (hh : 0 < h) (hd : 0 ≤ d) (hk : 0 ≤ k) (hm : 0 ≤ m)
    (hcomp : k*(ρ*h-d) ≤ 2*h) (hother : m*(Δ*ρ*h-d) ≤ h)
    (small : L ≤ h) (cost : L ≤ 56*m^3*k^4*d) :
    L*Δ^3*ρ^7 ≤ 36288*d := by
  by_cases hs : 2*d ≤ Δ*ρ*h
  · have h₁ : k*ρ ≤ 3 := by
      apply le_of_mul_le_mul_right _ hh
      have hd' : 3*d ≤ ρ*h := by
        linarith only [mul_le_mul_of_nonneg_right hδ' (show 0 ≤ ρ*h by positivity), hs]
      linarith only [hcomp, mul_le_mul_of_nonneg_left hd' hk]
    have h₂ : m*Δ*ρ ≤ 2 := by
      apply le_of_mul_le_mul_right _ hh
      linarith only [hother, mul_le_mul_of_nonneg_left hs hm]
    calc
      _ ≤ (56*m^3*k^4*d)*Δ^3*ρ^7 := by gcongr
      _ = 56*(m*Δ*ρ)^3*(k*ρ)^4*d := by ring
      _ ≤ 56*(2:ℝ)^3*3^4*d := by gcongr
      _ = _ := by ring
  · have h₁ : Δ^2*ρ^6 ≤ (1:ℝ)^2*1^6 := by gcongr; linarith
    calc
      _ ≤ h*Δ^3*ρ^7 := by gcongr
      _ = Δ*ρ*h*(Δ^2*ρ^6) := by ring
      _ ≤ Δ*ρ*h*(1^2*1^6) := by gcongr
      _ ≤ _ := by linarith

#print axioms exponent_cost
#print axioms height_cost
#print axioms triple_rate
#print axioms spread_rate

end Beal.LeastBasePrime
