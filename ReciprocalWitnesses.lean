import Std

namespace Beal.ReciprocalWitnesses

/-- The input lists the primes above three on one term and their valuations. -/
def gcdAway (p : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (q, v) :: rest =>
    if q = p then gcdAway p rest else Nat.gcd v (gcdAway p rest)

theorem dvd_gcdAway (p d : Nat) (support : List (Nat × Nat)) :
    d ∣ gcdAway p support ↔ ∀ a ∈ support, a.1 ≠ p → d ∣ a.2 := by
  induction support with
  | nil => simp [gcdAway]
  | cons a rest ih =>
    obtain ⟨q,v⟩ := a
    by_cases h : q = p <;> simp [gcdAway, h, Nat.dvd_gcd_iff, ih]

/-- One member of a pair with positive gcd at most two detects the labels
    of both companions. The third term's label is k. -/
theorem detects_both_on_a_pair {a b i j k : Nat} (hg : 0 < a.gcd b)
    (hs : a.gcd b ≤ 2) (hi : 3 ≤ i) (hj : 3 ≤ j) (hk : 3 ≤ k)
    (hia : i ∣ a) (hjb : j ∣ b) :
    (¬ j ∣ a) ∧ (¬ k ∣ a) ∨ (¬ i ∣ b) ∧ (¬ k ∣ b) := by
  have separate (d : Nat) (hd : 3 ≤ d) (ha : d ∣ a) (hb : d ∣ b) : False := by
    have lower := Nat.le_of_dvd hg (Nat.dvd_gcd ha hb)
    omega
  by_cases hka : k ∣ a
  · exact Or.inr ⟨fun hib => separate i hi hia hib, fun hkb => separate k hk hka hkb⟩
  · exact Or.inl ⟨fun hja => separate j hj hja hjb, hka⟩

/-- The two Fermat quotients of the actual coefficient primes, reduced modulo p. -/
def fermatQuotient (p s : Nat) : Nat := ((s ^ (p - 1) - 1) / p) % p

theorem residual_depths_five : ∀ a b : Fin 5,
    (fermatQuotient 5 2 * a.val + fermatQuotient 5 3 * b.val) % 5 = 0 ↔
      b.val = (2 * a.val) % 5 := by decide

theorem residual_depths_seven : ∀ a b : Fin 7,
    (fermatQuotient 7 2 * a.val + fermatQuotient 7 3 * b.val) % 7 = 0 ↔
      b.val = (2 * a.val) % 7 := by decide

set_option exponentiation.threshold 400 in
/-- Exact endpoint comparisons from the label and height bounds. -/
theorem radical_endpoints :
    (10 : Nat)^7 < 2^24 ∧ 210^3 < 10^8 ∧ 78^132 < 10^259 ∧
    42^35 < 2^320 ∧ 6^35 * 5^28 < 2^160 ∧ 6^5 * 5^4 < 22^5 ∧
    154^21 < 2^160 ∧ 242^5 < 5^18 ∧ 12^4 < 5 * 11^4 ∧
    30^2 < 10^3 ∧ 45^4 < 10^7 := by decide

/-- The only residue choices in the signed p-th power equations. -/
theorem coefficient_count : (5-1)^2 + (7-1)^2 = 52 := by decide

#print axioms dvd_gcdAway
#print axioms detects_both_on_a_pair
#print axioms residual_depths_five
#print axioms residual_depths_seven
#print axioms radical_endpoints
#print axioms coefficient_count

end Beal.ReciprocalWitnesses
