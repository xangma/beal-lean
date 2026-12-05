import Std

namespace Beal.CubicPairDetection

/-- Terms 0 and 1 are the stripped cubes, term 2 is the third term.
In the second slot 3 denotes absence of a multiple of three. -/
theorem owner_cases : ∀ (e : Fin 3) (t : Fin 4),
    (e.val ≠ 2 ∧ t.val ≠ e.val) ∨
    (e.val = 2 ∧ (t.val = 3 ∨ t.val = 2)) ∨
    (t.val < 2 ∧ ∃ w : Fin 2, w.val ≠ t.val ∧ w.val ≠ e.val ∧
      (e.val = 2 ∨ e.val = t.val)) := by decide

/-- For J = 27b and I = c³ − J, the change (x,y) = (9X,27Y)
divides the discriminant by 3¹². The last identity tests c₄ at primes of I. -/
theorem integral_model (c b : Int) :
    (27*b)^3*((3*c)^3-27*(27*b)) = 3^12*b^3*(c^3-27*b) ∧
    (3*c)^4-24*(3*c)*(27*b) = 3^4*(c^4-24*c*b) ∧
    c^4-24*c*b = c*(c^3-27*b)+3*c*b := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- Below eleven, no multiple of three is allowed and an even edge is at least ten. -/
private theorem small_edge {n : Nat} (h : 2 < n) (h3 : n % 3 ≠ 0)
    (h2 : n % 2 = 0 → 10 ≤ n) (hn : n < 11) :
    n = 5 ∨ n = 7 ∨ n = 10 := by omega

theorem ordered_edges {a b c : Nat} (ha : 2 < a) (hab : a < b) (hbc : b < c)
    (hac : a.Coprime c) (ha3 : a % 3 ≠ 0) (hb3 : b % 3 ≠ 0) (hc3 : c % 3 ≠ 0)
    (ha2 : a % 2 = 0 → 10 ≤ a) (hb2 : b % 2 = 0 → 10 ≤ b)
    (hc2 : c % 2 = 0 → 10 ≤ c) : 5 ≤ a ∧ 7 ≤ b ∧ 11 ≤ c := by
  have oa := small_edge ha ha3 ha2
  have ob := small_edge (Nat.lt_trans ha hab) hb3 hb2
  have oc := small_edge (Nat.lt_trans (Nat.lt_trans ha hab) hbc) hc3 hc2
  have hn : ¬ (a = 5 ∧ c = 10) := by
    rintro ⟨rfl, rfl⟩
    exact (by decide : ¬ Nat.Coprime 5 10) hac
  omega

/-- Clearing the reciprocal bound on the entire unbounded region. -/
theorem reciprocal_bound {a b c : Nat} (ha : 5 ≤ a) (hb : 7 ≤ b) (hc : 11 ≤ c) :
    385*(a+b+c) ≤ 23*a*b*c := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hb
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hc
  have h : 23*(5+i)*(7+j)*(11+k) = 385*((5+i)+(7+j)+(11+k)) +
    (1386*i+880*j+420*k+253*i*j+161*i*k+115*j*k+23*i*j*k) := by grind
  rw [h]
  omega

set_option exponentiation.threshold 400 in
theorem support_floor : (6 : Nat)^385 < (10^7)^(385-14*23) := by decide

#print axioms owner_cases
#print axioms integral_model
#print axioms ordered_edges
#print axioms reciprocal_bound
#print axioms support_floor

end Beal.CubicPairDetection
