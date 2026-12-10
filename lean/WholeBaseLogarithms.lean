import Std

namespace Beal.WholeBaseLogarithms

/-- In a cyclic image, killing both coprime powers kills the generator. -/
theorem order_from_coprime_powers {t g i j a b : Int}
    (bezout : a*i + b*j = 1) (hi : t ∣ g*i) (hj : t ∣ g*j) : t ∣ g := by
  obtain ⟨x, hx⟩ := hi
  obtain ⟨y, hy⟩ := hj
  refine ⟨a*x + b*y, ?_⟩
  calc
    g = g*(a*i + b*j) := by rw [bezout, Int.mul_one]
    _ = a*(g*i) + b*(g*j) := by grind
    _ = t*(a*x + b*y) := by rw [hx, hy]; grind

/-- On residue exponents a monomial change can lose at most its determinant. -/
theorem index_on_residue_exponents {t g a b c d x y : Int}
    (first : t ∣ g*(a*x + b*y)) (second : t ∣ g*(c*x + d*y)) :
    t ∣ (a*d - b*c)*g*x ∧ t ∣ (a*d - b*c)*g*y := by
  obtain ⟨v, hv⟩ := first
  obtain ⟨w, hw⟩ := second
  constructor
  · refine ⟨d*v - b*w, ?_⟩
    calc
      (a*d-b*c)*g*x = d*(g*(a*x+b*y))-b*(g*(c*x+d*y)) := by grind
      _ = t*(d*v-b*w) := by rw [hv, hw]; grind
  · refine ⟨a*w - c*v, ?_⟩
    calc
      (a*d-b*c)*g*y = a*(g*(c*x+d*y))-c*(g*(a*x+b*y)) := by grind
      _ = t*(a*w-c*v) := by rw [hv, hw]; grind

#print axioms order_from_coprime_powers
#print axioms index_on_residue_exponents

end Beal.WholeBaseLogarithms
