import Std

namespace Beal.FourthPowerSquareBranch

/-- Clear the denominator in the map to y² = x³ + 4. The signed input is q. -/
theorem mordell_four (n q z : Int) (h : z^2 = n^6 + 2*q^3) :
    (2*z)^2 = (2*q)^3 + 4*n^6 := by grind

/-- Clear the denominator in the map to y² = x³ + 16, with signed input t. -/
theorem mordell_sixteen (t m z : Int) (h : z^2 = 27*t^3 + 16*m^6) :
    z^2 = (3*t)^3 + 16*m^6 := by grind

/-- Reconstruct the three positive terms whenever the two extra powers exist. -/
theorem reconstruction (m n : Int) :
    (27*n^6-2*m^6)^2 + (6*(m*n)^2)^3 = (27*n^6+2*m^6)^2 := by grind

#print axioms mordell_four
#print axioms mordell_sixteen
#print axioms reconstruction

end Beal.FourthPowerSquareBranch
