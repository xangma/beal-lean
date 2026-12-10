import Std

namespace Beal.ForcedFreyDivisor

/-- All signed reductions of the fifth-power row, including zero coordinates. -/
theorem calibration : ∀ a b c : Fin 11,
    a ^ 5 + 125 * b ^ 5 = 18 * c ^ 5 → a = 0 := by decide

/-- Counts affine points on the exact reference curve; the point at infinity is extra. -/
theorem calibration_affine_count :
    ((List.finRange 11).flatMap (fun x => (List.finRange 11).filter
      (fun y => y ^ 2 == x * (x - 3) * (x - 128)))).length = 11 := by decide

/-- The two possible removed-prime traces at 11 are both nonzero in characteristic five. -/
theorem calibration_trace : (12 : Fin 5) ≠ 0 ∧ (-12 : Fin 5) ≠ 0 := by decide

end Beal.ForcedFreyDivisor
