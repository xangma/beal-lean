import Mathlib.Tactic

namespace Beal.BinomialFactorOrders

/-- Affine commutator. Conjugating a translation by an inversion
negates the shift, so its commutator is translation by -2b. -/
theorem inversion_commutator {R : Type*} [CommRing R] (a b x : R) :
    a - ((a - (x-b)) + b) = x - 2*b := by ring

/-- At the characteristic, k v(t-1)=d-k after the binomial step.
The integral lower bound d ≥ k+1 permits a uniform charge. -/
theorem characteristic_depth (d k v : ℝ)
    (hd : k+1 ≤ d) (hk : 0 < k) (hv : k*v = d-k) :
    d ≤ k*(k+1)*v := by
  linarith only [congrArg (fun x : ℝ => (k+1)*x) hv,
    mul_le_mul_of_nonneg_left hd hk.le]

/-- Bound the conjugate-product error. x is the ratio |α|/V;
y lies between 1 and the absolute value of the factor ratio. -/
theorem conjugate_error (x y : ℝ) (hx : 0 ≤ x) (hsmall : x ≤ 1/4)
    (hl : 1-x ≤ y*(1+x)) (hu : y*(1-x) ≤ 1+x) : |y-1| ≤ 4*x := by
  have h₁ : 0 < 1-x := by linarith
  have h₂ : 0 < 1+x := by linarith
  rw [abs_le]
  constructor
  · apply le_of_mul_le_mul_right _ h₂
    nlinarith
  · apply le_of_mul_le_mul_right _ h₁
    nlinarith

/-- Normalize both contributions by the same height. n=log N, o=log Nₒ,
h=log H and L=log 2. f and b are finite and archimedean contributions. -/
theorem mass_budget (h n o k m L f b : ℝ)
    (hk : 3 ≤ k) (hm : 5 ≤ m) (hL : 0 ≤ L) (hb : 0 ≤ b)
    (hfinite : n-o ≤ k*(k+1)*f) (hinfty : h-n-(2*k+1)*L ≤ k^2*b)
    (hheight : m*k*(f+b) ≤ (m+2)*k*L+2*h) :
    m*(h-o) ≤ 2*(k+1)*h + 3*m*k^2*L := by
  have hm' : 0 ≤ m := by linarith
  have hk' : 0 ≤ k := by linarith
  have hz : 0 ≤ 2*k^2-3*k-1 := by nlinarith
  have hc : m*(2*k+1)+(m+2)*k*(k+1) ≤ 3*m*k^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hm) hz]
  have he : h-o ≤ k*(k+1)*(f+b)+(2*k+1)*L := by
    linarith only [hinfty, hfinite, mul_nonneg hk' hb]
  linarith only [mul_le_mul_of_nonneg_left he hm',
    mul_le_mul_of_nonneg_left hheight (show 0 ≤ k+1 by linarith),
    mul_le_mul_of_nonneg_right hc hL]

/-- The third power gives h ≥ m log 2. -/
theorem order_mass (h o k m L : ℝ)
    (hk : 3 ≤ k) (hh : 0 ≤ h) (hbase : m*L ≤ h)
    (hcost : m*(h-o) ≤ 2*(k+1)*h + 3*m*k^2*L) :
    (m-4*k^2)*h ≤ m*o := by
  have hc : 2*(k+1) ≤ k^2 := by nlinarith
  linarith only [hcost, mul_le_mul_of_nonneg_right hc hh,
    mul_le_mul_of_nonneg_left hbase (sq_nonneg k)]

/-- Conversion of a sublinear log share to the double logarithm.
The height input is the signed superelliptic estimate. -/
theorem share_cutoff (k m h o θ d B : ℝ)
    (hm : 0 ≤ m) (hh : 0 < h) (hd : 0 ≤ d) (ht : θ ≤ 1)
    (hshare : o ≤ θ*h) (hord : (m-4*k^2)*h ≤ m*o)
    (hcost : B ≤ 56*m^3*k^4*d) :
    m*(1-θ) ≤ 4*k^2 ∧ B*(1-θ)^3 ≤ 3584*k^10*d := by
  have ht' := sub_nonneg.mpr ht
  have he : m*(1-θ) ≤ 4*k^2 := by
    apply le_of_mul_le_mul_right _ hh
    linarith only [hord, mul_le_mul_of_nonneg_left hshare hm]
  refine ⟨he, ?_⟩
  calc
    B*(1-θ)^3 ≤ (56*m^3*k^4*d)*(1-θ)^3 := by gcongr
    _ = 56*(m*(1-θ))^3*k^4*d := by ring
    _ ≤ 56*(4*k^2)^3*k^4*d := by gcongr
    _ = _ := by ring

#print axioms inversion_commutator
#print axioms characteristic_depth
#print axioms conjugate_error
#print axioms mass_budget
#print axioms order_mass
#print axioms share_cutoff

end Beal.BinomialFactorOrders
