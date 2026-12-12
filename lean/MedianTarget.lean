import Mathlib.Tactic

namespace Beal.MedianTarget

/-- c₄ and c₆ of the signed quartic model with h=h₊. -/
theorem invariants {R : Type*} [CommRing R] (u h : R) :
    let A := 4*u
    let C := 2*h
    16*(A^2-3*C) = 16*(16*u^2-6*h) ∧
    -(4*A)^3+36*(4*A)*(2*C) = 256*u*(9*h-16*u^2) := by
  dsimp only
  constructor <;> ring

/-- Either local norm factor can be the shallow one. -/
theorem norm_depths (a b k : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hs : a+b = k) (hmin : min a b = 1) :
    (a = 1 ∧ b = k-1) ∨ (b = 1 ∧ a = k-1) := by omega

/-- The three valuations of j in the mixed, shallow quartic and deep
quartic models. The hypotheses encode a label r and the actual 2-depth. -/
theorem dyadic_poles (r k : ℤ) (hr : 16 < r) (hk : r ≤ k) (hd : r ∣ k) :
    let m := 3*4 - (6+k)
    let a := 3*6 - (9+k+1)
    let b := 3*8 - (9+k+(k-1))
    m < 0 ∧ a < 0 ∧ b < 0 ∧ ¬ r ∣ m ∧ ¬ r ∣ a ∧ ¬ r ∣ b := by
  dsimp only
  have aux (i : ℤ) (hi : 0 < i) (hlt : i ≤ 8) : ¬ r ∣ i-k := by
    intro h
    have := Int.le_of_dvd hi (show r ∣ i by simpa using dvd_add h hd)
    omega
  refine ⟨by omega, by omega, by omega, ?_, ?_, ?_⟩
  · convert aux 6 (by decide) (by decide) using 2
    ring
  · convert aux 8 (by decide) (by decide) using 2
    ring
  · intro h
    have h16 : r ∣ 16 := by
      have := dvd_add h (dvd_mul_of_dvd_right hd (2:ℤ))
      convert this using 1
      ring
    exact (not_le_of_gt hr) (Int.le_of_dvd (by decide : (0:ℤ) < 16) h16)

/-- Two small trace owners and two terms each cheap in some coefficient
position force two bounded labels, even if the pairs differ. -/
theorem median_cover (T C B : Fin 3 → Prop)
    (h : ∀ i j, i ≠ j → T i → C j → B i)
    (ht : ∃ i j, i ≠ j ∧ T i ∧ T j)
    (hc : ∃ i j, i ≠ j ∧ C i ∧ C j) :
    ∃ i j, i ≠ j ∧ B i ∧ B j := by
  obtain ⟨i, j, hij, hi, hj⟩ := ht
  obtain ⟨m, n, hmn, hm, hn⟩ := hc
  have step (a : Fin 3) (ha : T a) : B a := by
    by_cases ham : a = m
    · exact h a n (ham ▸ hmn) ha hn
    · exact h a m ham ha hm
  exact ⟨i,j,hij,step i hi,step j hj⟩

/-- If all three terms avoid 5, a difference of two nonzero squares
modulo 5 cannot be a square class 1 or 6. -/
theorem mod_five (a b c : ZMod 5) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    a^2-b^2 ≠ c^2 := by
  revert a b c
  decide

/-- Exact addition and primitive normalization for the local control. -/
theorem control (k : ℕ) (hk : 0 < k) (he : 2 ∣ k) :
    (k-1)^2 + 4*k = (k+1)^2 ∧ (k-1).Coprime (k+1) := by
  constructor
  · obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
    rw [Nat.succ_eq_add_one, Nat.add_sub_cancel]
    ring
  · rw [Nat.coprime_iff_gcd_eq_one]
    have h := Nat.gcd_dvd_left (k-1) (k+1)
    have h' := Nat.gcd_dvd_right (k-1) (k+1)
    have h2 : Nat.gcd (k-1) (k+1) ∣ 2 := by
      simpa [show k+1-(k-1)=2 by omega] using Nat.dvd_sub h' h
    rcases (Nat.dvd_prime Nat.prime_two).mp h2 with g | g
    · exact g
    · rw [g] at h
      omega

#print axioms invariants
#print axioms norm_depths
#print axioms dyadic_poles
#print axioms median_cover
#print axioms mod_five
#print axioms control

end Beal.MedianTarget
