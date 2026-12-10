import Std

namespace Beal.SquarePairDetection

/-- Clear the reciprocal inequality off the only two exceptional edge triples. -/
theorem seven_times_edge_sum {a b c : Nat} (ha : 3 ≤ a) (hab : a < b) (hbc : b < c)
    (hac : a.Coprime c) (hbc' : b.Coprime c)
    (h5 : ¬ (a = 3 ∧ b = 4 ∧ c = 5)) (h7 : ¬ (a = 3 ∧ b = 4 ∧ c = 7)) :
    7 * (a + b + c) ≤ a * b * c := by
  by_cases ha3 : a = 3
  · subst a
    by_cases hb4 : b = 4
    · subst b
      have hc5 : c ≠ 5 := fun h => h5 ⟨rfl, rfl, h⟩
      have hc7 : c ≠ 7 := fun h => h7 ⟨rfl, rfl, h⟩
      have hc6 : c ≠ 6 := fun h => (by decide : ¬ Nat.Coprime 3 6) (h ▸ hac)
      have hc8 : c ≠ 8 := fun h => (by decide : ¬ Nat.Coprime 4 8) (h ▸ hbc')
      have hc9 : c ≠ 9 := fun h => (by decide : ¬ Nat.Coprime 3 9) (h ▸ hac)
      omega
    · have hb : 5 ≤ b := by omega
      have hc6 : c ≠ 6 := fun h => (by decide : ¬ Nat.Coprime 3 6) (h ▸ hac)
      have hc : 7 ≤ c := by omega
      obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hb
      obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hc
      have h : 3 * (5+j) * (7+k) =
          7 * (3+(5+j)+(7+k)) + 14*j + 8*k + 3*j*k := by grind
      omega
  · have ha4 : 4 ≤ a := by omega
    have hb : 5 ≤ b := by omega
    have hc : 6 ≤ c := by omega
    obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le ha4
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hb
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hc
    have h : (4+i)*(5+j)*(6+k) = 7*((4+i)+(5+j)+(6+k)) +
        (15 + 23*i + 17*j + 13*k + 6*i*j + 5*i*k + 4*j*k + i*j*k) := by grind
    omega

/-- 1/20 + 1/15 + 1/(12s) ≤ 9/70 < 1/7 at s ≥ 7. -/
theorem twelfth_power_gain (s : Nat) (hs : 7 ≤ s) :
    70 * (7*s + 5) ≤ 9 * (60*s) ∧ 9 * 7 < 70 := by omega

/-- The support floor exceeds the constant in R^7 < 6^7 H. -/
theorem sixth_power_floor : (6 : Nat)^7 < 10^7 := by decide

-- Index and cusp counts for X₀(N), using primitive ordered residue pairs
-- modulo the free scalar action of the units, and the cusp divisor formula.
private def phi (n : Nat) : Nat :=
  ((List.range n).filter (fun a => a.Coprime n)).length

private def modularCounts (n : Nat) : Nat × Nat × Nat × Nat := Id.run do
  let residues := List.range n
  let pairs := (residues.map (fun a =>
    (residues.filter (fun b => (a.gcd b).Coprime n)).length)).sum
  let divisors := ((List.range n).map (· + 1)).filter (fun d => n % d == 0)
  let cusps := (divisors.map (fun d => phi (d.gcd (n/d)))).sum
  let e2 := (residues.filter (fun x => (x^2 + 1) % n == 0)).length
  let e3 := (residues.filter (fun x => (x^2 + x + 1) % n == 0)).length
  return (pairs / phi n, cusps, e2, e3)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 4000000 in
theorem small_modular_curves :
    [6, 8, 12, 18, 24, 36, 72].map modularCounts =
      [(12,4,0,0), (12,4,0,0), (24,6,0,0), (36,8,0,0),
       (48,8,0,0), (72,12,0,0), (144,16,0,0)] := by decide

#print axioms seven_times_edge_sum
#print axioms twelfth_power_gain
#print axioms sixth_power_floor
#print axioms small_modular_curves

end Beal.SquarePairDetection
