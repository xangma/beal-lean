import Mathlib.Tactic

namespace Beal.SquareBranchWitnesses

/-- The prime and its original multiplicity on a specified term. -/
def Witness (p n ℓ : ℕ) : Prop :=
  ℓ.Prime ∧ 5 ≤ ℓ ∧ ℓ ∣ n ∧ ¬ p ∣ n.factorization ℓ

/-- Choose a forward prime away from p and keep the reverse witness for that partner. -/
theorem choose_coprime_partner {p f g U V W : ℕ} (cop : V.Coprime W)
    (left : ∃ ℓ, Witness p V ℓ) (right : ∃ ℓ, Witness p W ℓ)
    (revV : ∃ q, Witness f U q) (revW : ∃ q, Witness g U q) :
    (∃ ℓ q, ℓ ≠ p ∧ Witness p V ℓ ∧ Witness f U q) ∨
    (∃ ℓ q, ℓ ≠ p ∧ Witness p W ℓ ∧ Witness g U q) := by
  obtain ⟨i, hi⟩ := left
  by_cases hip : i = p
  · obtain ⟨j, hj⟩ := right
    obtain ⟨q, hq⟩ := revW
    refine Or.inr ⟨j, q, ?_, hj, hq⟩
    intro hjp
    have hji : j = i := hjp.trans hip.symm
    have hd : i ∣ V.gcd W := Nat.dvd_gcd hi.2.2.1 (hji ▸ hj.2.2.1)
    have hone : i ∣ 1 := cop.gcd_eq_one ▸ hd
    have hle := Nat.le_of_dvd (by decide : 0 < 1) hone
    have hlo := hi.2.1
    omega
  · obtain ⟨q, hq⟩ := revV
    exact Or.inl ⟨i, q, hip, hi, hq⟩

/-- Below depth six an even term of label at least five has depth five
and base of 2-adic valuation one. Here δ is the 2-valuation of its square class. -/
theorem shallow_depth {e n δ h : ℕ} (he : 5 ≤ e) (hδ : δ ≤ 1) (hn : 0 < n)
    (hdepth : n = e * (δ + 2 * h)) (hsmall : n ≤ 5) :
    e = 5 ∧ n = 5 ∧ δ = 1 ∧ h = 0 := by
  have hd : e ∣ n := ⟨δ + 2 * h, hdepth⟩
  have hle := Nat.le_of_dvd hn hd
  have heq : e = 5 := by omega
  subst e
  omega

/-- If both cube roots are units at three, one signed combination has depth one. -/
theorem cube_halves_mod_nine : ∀ x y : ZMod 9, x^3 ≠ 0 → y^3 ≠ 0 →
    x^3 + 2*y^3 = 3 ∨ x^3 + 2*y^3 = -3 ∨ x^3 - 2*y^3 = 3 ∨ x^3 - 2*y^3 = -3 := by
  decide

/-- At depth five in square class six, retain the entire 3-factor on its owning half. -/
theorem quintic_half_square_classes (u v : ℤ) :
    8 * (3*u^2)^5 = 6 * (18*u^5)^2 ∧
    (3*v^2)^5 = 3 * (9*v^5)^2 := by
  constructor <;> ring

#print axioms choose_coprime_partner
#print axioms shallow_depth
#print axioms cube_halves_mod_nine
#print axioms quintic_half_square_classes

end Beal.SquareBranchWitnesses
