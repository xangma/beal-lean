module
public import Mathlib.RingTheory.Nilpotent.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

/-! Quintic trace identities, the two-isogeny norm test and finite descent bounds.
See QuarticDescent.md for the geometric and local inputs. -/
public section
namespace Beal.QuarticDescent

section Algebra
variable {F : Type*} [Field F]

theorem rotation {W L M : F} (h : W*L^2 + M^2 = 4*W) (A B : F) :
    W*(L*A+M*B)^2 + (M*A-W*L*B)^2 = 4*W*(A^2+W*B^2) := by
  linear_combination (A^2+W*B^2)*h

/-- The square root of the omitted trace times the norm square root. -/
theorem quartic {t Z V u ρ W K : F} (ht : t ≠ 0)
    (hr : 2*t = u*ρ^2) (hk : K^2 = W*(4*Z-t^2))
    (hd : t^5 - 5*Z*t^3 + 5*Z^2*t = 2*V^2) :
    (4*W*V*u*ρ/t^3)^2 = u*(W^2 - 10*W*(K/t)^2 + 5*(K/t)^4) := by
  field_simp
  linear_combination -16*W^2*V^2*u*hr - 16*W^2*u*t*hd +
    5*u*t^2*(2*W*t^2-K^2-W*(4*Z-t^2))*hk

theorem elliptic {x v W u : F} (h : v^2 = u*(W^2 - 10*W*x^2 + 5*x^4)) :
    (5*u*x*v)^2 = (5*u*x^2)*((5*u*x^2)^2 - 10*(W*u)*(5*u*x^2) + 5*(W*u)^2) := by
  linear_combination 25*u^2*x^2*h

/-- Dual local points give Hilbert tests on the original curve. -/
theorem norm_identity {X w x z a b : F} (h : X*w^2 = X^2+a*X+b)
    (h' : x*z^2 = x^2-2*a*x+(a^2-4*b)) :
    x*(z^2-4*X) = (2*X+a-x)^2-X*(2*w)^2 := by
  linear_combination h' + 4*h

theorem torsion_norm {X w a b : F} (h : X*w^2 = X^2+a*X+b) :
    a^2-4*b = (2*X+a)^2-X*(2*w)^2 := by
  linear_combination 4*h

/-- Passing to the quadratic extension in the tangent calculation. -/
theorem tangent {A B w s : F} (h : A^2-w^2 = 5*B^2) (hs : s^2 = 5) :
    (A+w+s*B)^2 = 2*(A+s*B)*(A+w) := by
  linear_combination -h + B^2*hs

theorem pair_product {s : F} (hs : s^2 = 5) (t Z : F) :
    8*t^2 - 4*(5-s)*Z = (3+s)*(t^2-(5-2*s)*(4*Z-t^2)) := by
  linear_combination 2*(t^2-4*Z)*hs


/-- Projective version with t = u r² and N(t) = N(r)² on the curve. -/
theorem projective_quartic {t Z N u r W K : F} (ht : t ≠ 0) (hr : t = u*r^2)
    (hk : K^2 = W*(4*Z-t^2)) (hd : t^5 - 5*Z*t^3 + 5*Z^2*t = N^2) :
    (4*W*N/(r*t^2))^2 = u*(W^2 - 10*W*(K/t)^2 + 5*(K/t)^4) := by
  have h : r ≠ 0 := by
    intro hz
    simp [hz] at hr
    exact ht hr
  field_simp
  linear_combination (W^2*t^4-10*W*K^2*t^2+5*K^4)*hr - 16*W^2*hd +
    5*t*(2*W*t^2-K^2-W*(4*Z-t^2))*hk

/-- Explicit norm witness for every tested nonzero point when X is nonsquare. -/
theorem local_norm {X w x z a b : F} (h : X*w^2 = X^2+a*X+b)
    (h' : x*z^2 = x^2-2*a*x+(a^2-4*b)) (hn : z^2-4*X ≠ 0) :
    ∃ l m : F, x = l^2 - X*m^2 := by
  let A := 2*X+a-x
  refine ⟨(A*z-4*X*w)/(z^2-4*X), (2*w*z-2*A)/(z^2-4*X), ?_⟩
  field_simp
  unfold A
  linear_combination (z^2-4*X) * norm_identity h h'

/-- Four vanishing moments at four distinct slopes force the first
coefficient to vanish. Permute the slopes to handle the other three. -/
theorem jet {a b c d A B C D : F} (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d)
    (h0 : A+B+C+D = 0) (h1 : A*a+B*b+C*c+D*d = 0)
    (h2 : A*a^2+B*b^2+C*c^2+D*d^2 = 0)
    (h3 : A*a^3+B*b^3+C*c^3+D*d^3 = 0) : A = 0 := by
  have h : A*((a-b)*(a-c)*(a-d)) = 0 := by
    linear_combination h3 - (b+c+d)*h2 + (b*c+b*d+c*d)*h1 - b*c*d*h0
  exact (mul_eq_zero.mp h).resolve_right
    (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr hab) (sub_ne_zero.mpr hac))
      (sub_ne_zero.mpr had))

/-- Difference from the local centre. The last factor reduces to 5 when
s reduces to zero, so the valuation of the difference is exact. -/
theorem centre_factor (s z z₀ : F) :
    let a := (1+s*z)*(1-s*z₀)
    let b := (1-s*z)*(1+s*z₀)
    a^5-b^5 = 2*s*(z-z₀)*(a^4+a^3*b+a^2*b^2+a*b^3+b^4) := by
  intro a b
  have h : 2*s*(z-z₀) = a-b := by unfold a b; ring
  rw [h]
  ring

/-- If the second chart dominated, twice an integral valuation would be odd. -/
theorem exclude_infinity (m n : ℤ) : 2*m ≠ 2*n+1 := by omega

end Algebra

#print axioms jet
#print axioms local_norm
#print axioms projective_quartic
#print axioms quartic
#print axioms elliptic
#print axioms norm_identity

/-- Binary inner product zero for masks of at most nine bits. -/
@[expose] def orthogonal (a b : ℕ) : Bool :=
  let x := a &&& b
  let y := x ^^^ (x >>> 8)
  let z := y ^^^ (y >>> 4)
  let w := z ^^^ (z >>> 2)
  (w ^^^ (w >>> 1)) % 2 == 0

@[expose] def survivors (n : ℕ) (rows : List ℕ) : List ℕ :=
  (List.range (2^n)).filter fun x => rows.all (orthogonal x)

@[expose] def sizes (n : ℕ) (a b : List ℕ) : ℕ × ℕ :=
  ((survivors n a).length, (survivors n b).length)

-- Original independent test rows from scripts/verify_quartic_descent.py.
set_option maxHeartbeats 4000000

theorem check_w7u0 :
    sizes 8 [47, 253, 173, 64, 96, 158] [7, 75, 64, 96, 218] = (4, 8) := by
  decide +kernel

theorem check_w31u0 :
    sizes 8 [133, 193, 27, 195, 32] [107, 183, 131, 32, 172] = (8, 8) := by
  decide +kernel

theorem check_w71u0 :
    sizes 8 [163, 241, 217, 227, 32, 126] [219, 243, 163, 32, 124] = (4, 8) := by
  decide +kernel

theorem check_w71u1 :
    sizes 8 [163, 241, 217, 227, 32, 124] [219, 243, 163, 32, 126] = (4, 8) := by
  decide +kernel

theorem check_w111u0 :
    sizes 9 [397, 207, 477, 64, 128, 224, 166] [209, 119, 64, 128, 224, 363] = (4, 8) := by
  decide +kernel


/-- Pass from the two Kummer image bounds to a rank bound using the
isogeny index formula. The formula is an explicit hypothesis. -/
theorem rank_bound {r h k H K R : ℕ} (index : 2^(r+2) = h*k)
    (left : h ≤ H) (right : k ≤ K) (limit : H*K = 2^(R+2)) : r ≤ R := by
  have hle : (2:ℕ)^(r+2) ≤ 2^(R+2) := by
    rw [index, ← limit]
    exact Nat.mul_le_mul left right
  have := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hle
  omega

/-- Sum the local Chabauty bounds assuming the disk inequalities and
the bound on the common zero divisor. -/
theorem disk_bound {disks budget : ℕ} (data : List (ℕ × ℕ))
    (hd : data.length ≤ disks) (hz : (data.map Prod.snd).sum ≤ budget)
    (hl : ∀ p ∈ data, p.1 ≤ 1 + p.2) :
    (data.map Prod.fst).sum ≤ disks + budget := by
  suffices (data.map Prod.fst).sum ≤ data.length + (data.map Prod.snd).sum from
    this.trans (Nat.add_le_add hd hz)
  clear hd hz
  induction data with
  | nil => simp
  | cons p ps ih =>
    have hp := hl p (by simp)
    have h := ih (fun q hq => hl q (List.mem_cons_of_mem _ hq))
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

#print axioms rank_bound
#print axioms disk_bound
#print axioms centre_factor
#print axioms check_w111u0

section Centres
variable {R : Type*} [CommRing R]

/-- Coefficient of s in (C+D*s)(1+s*z)^5 for s² = -W. -/
def imag (W C D z : R) : R :=
  D*(1-10*W*z^2+5*W^2*z^4) + C*(5*z-10*W*z^3+W^2*z^5)

theorem imag_expansion {s W : R} (hs : s^2 = -W) (C D z : R) :
    (C+D*s)*(1+s*z)^5 - (C-D*s)*(1-s*z)^5 = 2*s*imag W C D z := by
  unfold imag
  linear_combination 2*s*(10*C*z^3+10*D*z^2+(C*z^5+5*D*z^4)*(s^2-W))*hs

theorem deep_power {p W a : ℕ} (hp : p ∣ W) (ha : 503 ≤ a) (d : ℕ) :
    p^251 ∣ W^((a-1)/2)*d^a := by
  apply dvd_mul_of_dvd_left
  exact (pow_dvd_pow_of_dvd hp 251).trans (pow_dvd_pow W (by omega))

theorem unique_centre {n : ℕ} {W C D z y : R}
    (hz : imag W C D z = 0) (hy : imag W C D y = 0)
    (hn : W^n = 0) (hu : IsUnit (5*C)) : z = y := by
  let H := D*(-10*(z+y)+5*W*(z^3+z^2*y+z*y^2+y^3)) +
    C*(-10*(z^2+z*y+y^2)+W*(z^4+z^3*y+z^2*y^2+z*y^3+y^4))
  have hnil : IsNilpotent (W*H) := ⟨n, by rw [mul_pow, hn, zero_mul]⟩
  have h := hnil.isUnit_add_right_of_commute hu (Commute.all _ _)
  apply h.mul_left_inj.mp
  unfold H
  unfold imag at hz hy
  linear_combination hz - hy

end Centres

theorem unit_product {n a b : ℕ} (h : Nat.Coprime (a*b) n) :
    IsUnit ((a : ZMod n)*b) := by
  rw [← Nat.cast_mul, ZMod.isUnit_iff_coprime]
  exact h

def centre7 : ℕ :=
  54105452590471515336715966671256432179095289951359384767168119816622795121537036340227854032212952418746432386802338868155751202756164913478284084085540097220668288717417975389867283632878006362250753559665628382

theorem unique7 (z : ZMod (7^251)) (hz : imag 7 3 (-1) z = 0) :
    z = centre7 := by
  apply unique_centre (n := 251) hz
  · decide +kernel
  · decide +kernel
  · apply unit_product (a := 5) (b := 3)
    decide +kernel

def centre31 : ℕ :=
  117757739644287652564911532194675369422149911134766547114177776173198505716099555569580497177115188355444032269831112491802344986958467151706458136256539406647340483583172448240883849178279541627793284239099305560347460525033199913756845898268090419644030800772800597863960091721722632227816202126964278495253108960384348943425739043818779448269287867763086782290682709970086

theorem unique31 (z : ZMod (31^251)) (hz : imag 31 97 (-15) z = 0) :
    z = centre31 := by
  apply unique_centre (n := 251) hz
  · decide +kernel
  · decide +kernel
  · apply unit_product (a := 5) (b := 97)
    decide +kernel

def centre71 : ℕ :=
  152214397192633603253858052438786910250331909239705819085264545551511449287466425141118812581233027783779628669763804605478507627349348938425916592893695487074061218326554381514186537554620904350113760720785887508611324332787615234246530257861333219511815205095380545297135643973871683735827805184685763788043305696417988367643771796708647409371198300340549471561912805221248925374348599409244056415703831222379020740894148318269272379568922676618442884598732468550

theorem unique71 (z : ZMod (71^251)) (hz : imag 71 2761495 (-374661) z = 0) :
    z = centre71 := by
  apply unique_centre (n := 251) hz
  · decide +kernel
  · decide +kernel
  · apply unit_product (a := 5) (b := 2761495)
    decide +kernel

def centre111 : ℕ :=
  2668492654995832858179745746326296509647267691558178737208461132233264709565993849426165886220919116432017717867947553180510793532054233768535327480237362873899829773557401758174122193808105996303451754110032948320850540718075142840249959347845613991615720221066478334034408525883061307569163359259966190293993070360564967934113536671793560006512601220184868487179792789635883206823219035412131

theorem unique111 (z : ZMod (37^251)) (hz : imag 111 106097 (-7305) z = 0) :
    z = centre111 := by
  apply unique_centre (n := 251) hz
  · decide +kernel
  · decide +kernel
  · apply unit_product (a := 5) (b := 106097)
    decide +kernel

#print axioms imag_expansion
#print axioms deep_power
#print axioms unique71
end Beal.QuarticDescent
