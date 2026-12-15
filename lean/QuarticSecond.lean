module
public import QuarticSeptic
public import QuarticLogSeries

/-! The rank-three comparison on the septic direct curves.
See QuarticSecond.md for the local maps and descent inputs. -/
public section
namespace Beal.QuarticSecond
open QuarticSeptic IsUltrametricDist


/-- The worst loss in the integrated odd series now includes p = 5. -/
theorem loss {p : ℕ} (hp : 5 ≤ p) (n : ℕ) :
    4 * multiplicity p (n+3) ≤ n+2 := by
  have aux (k : ℕ) : 4*k+1 ≤ p^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ]
      nlinarith
  have h := (aux _).trans
    (Nat.le_of_dvd (by omega : 0 < n+3) (pow_multiplicity_dvd p (n+3)))
  omega

/-- For |s| = ρ² the logarithm and the parameter have the same first
residue after division by s. The invariant differential is integral and even. -/
theorem first_residue {K : Type*} [NormedField K] [CompleteSpace K] [IsUltrametricDist K]
    {p : ℕ} (hp : 5 ≤ p) {ρ : ℝ} (hr : 0 < ρ) (hl : ρ < 1)
    (hn : ∀ n : ℕ, ‖((n+3 : ℕ) : K)‖ = ρ^(4*multiplicity p (n+3)))
    {a : ℕ → K} (ha : ∀ n, ‖a n‖ ≤ 1) {t : K} (ht : ‖t‖ ≤ ρ^2) :
    let f := fun n : ℕ => a n * t^(n+3) / ((n+3 : ℕ) : K)
    Summable f ∧ ‖(t + ∑' n, f n) - t‖ ≤ ρ^4 := by
  intro f
  have hb (n : ℕ) : ‖f n‖ ≤ ρ^(n+4) := by
    dsimp [f]
    rw [norm_div,hn,div_le_iff₀ (pow_pos hr _),← pow_add,norm_mul,norm_pow]
    refine (mul_le_of_le_one_left (pow_nonneg (norm_nonneg _) _) (ha n)).trans
      ((pow_le_pow_left₀ (norm_nonneg _) ht _).trans ?_)
    rw [← pow_mul]
    exact pow_le_pow_of_le_one hr.le hl.le (by have := loss hp n; omega)
  constructor
  · apply Summable.of_norm_bounded (summable_geometric_of_lt_one hr.le hl)
    exact fun n => (hb n).trans (pow_le_pow_of_le_one hr.le hl.le (by omega))
  · rw [add_sub_cancel_left]
    exact norm_tsum_le_of_forall_le fun n =>
      (hb n).trans (pow_le_pow_of_le_one hr.le hl.le (by omega))

/-- Three ramified coordinates and a simple coordinate, with arbitrary
simple residues r,s,t for the three known points. -/
theorem independence {F : Type*} [Field F] {a b c d e f g h i r s t v x y z w : F}
    (det : a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g) ≠ 0)
    (hv : v ≠ 0) (h₁ : a*x+d*y+g*z = 0) (h₂ : b*x+e*y+h*z = 0)
    (h₃ : c*x+f*y+i*z = 0) (h₄ : r*x+s*y+t*z+v*w = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 ∧ w = 0 := by
  have hx : x = 0 := by
    apply (mul_eq_zero.mp _).resolve_left det
    linear_combination (e*i-f*h)*h₁ + (f*g-d*i)*h₂ + (d*h-e*g)*h₃
  have hy : y = 0 := by
    apply (mul_eq_zero.mp _).resolve_left det
    linear_combination (c*h-b*i)*h₁ + (a*i-c*g)*h₂ + (b*g-a*h)*h₃
  have hz : z = 0 := by
    apply (mul_eq_zero.mp _).resolve_left det
    linear_combination (b*f-c*e)*h₁ + (c*d-a*f)*h₂ + (a*e-b*d)*h₃
  simp only [hx,hy,hz,mul_zero,zero_add] at h₄
  exact ⟨hx,hy,hz,(mul_eq_zero.mp h₄).resolve_left hv⟩

theorem determinants :
    (2*(3*1-2*3)-4*(4*1-2*0)+0*(4*3-3*0) : ZMod 5) ≠ 0 ∧
    (12*(16*18-12*9)-18*(0*18-12*17)+11*(0*9-16*17) : ZMod 19) ≠ 0 := by
  decide +kernel

/-- The conic parametrisation kills the quadratic coefficient identically. -/
theorem conic {F : Type*} [CommRing F] (t r s l X Z : F) :
    let b := t*X+r*Z
    let q := r*X^2+2*s*X*Z+l*Z^2
    2*q*(t*(-2*b*X)+r*(-2*b*Z)) +
      r*(-2*b*X)^2+2*s*(-2*b*X)*(-2*b*Z)+l*(-2*b*Z)^2 = 0 := by
  dsimp only
  ring

set_option maxHeartbeats 2000000

/-- Fisher's covariant identity with denominators cleared.
Here A is 3G(1,0), the quadratic is 9H and the quartic is 3G. -/
theorem fisher {R : Type*} [CommRing R] (a b c d e t x z : R)
    (h : t^3-3*(12*a*e-3*b*d+c^2)*t+
      (72*a*c*e-27*a*d^2-27*b^2*e+9*b*c*d-2*c^3) = 0) :
    let A := 4*t*a+3*b^2-8*a*c
    let B := 2*t*b+2*(b*c-6*a*d)
    let C := 2*t*c+2*c^2-24*a*e-3*b*d+2*(12*a*e-3*b*d+c^2)-2*t^2
    (3*A*x^2+3*B*x*z+C*z^2)^2 = 9*A*(A*x^4+2*B*x^3*z+
      (4*t*c+4*c^2-48*a*e-6*b*d)*x^2*z^2+
      (4*t*d+4*(c*d-6*b*e))*x*z^3+(4*t*e+3*d^2-8*c*e)*z^4) := by
  dsimp only
  linear_combination (4*t*z^4-8*c*z^4-24*b*x*z^3-48*a*x^2*z^2)*h

/-- On a three-dimensional Selmer group in coordinates with the last
basis vector global, the sole off-diagonal entry controls the radical. -/
theorem radical {F : Type*} [Field F] (v x y : F) :
    (∀ a b : F, v*(x*b-y*a) = 0) ↔ v = 0 ∨ (x = 0 ∧ y = 0) := by
  constructor
  · intro h
    by_cases hv : v = 0
    · exact Or.inl hv
    · right
      constructor
      · simpa using (mul_eq_zero.mp (h 0 1)).resolve_left hv
      · simpa using (mul_eq_zero.mp (h 1 0)).resolve_left hv
  · rintro (rfl | ⟨rfl, rfl⟩) <;> simp

-- Common denominators cleared. The replay matches the six triples exactly.
theorem point15_0 {F : Type*} [Field F] (x : F) (hg : x^7 - 28*x^5 + 224*x^3 - 448*x + 224 = 0) :
    let X := 16*x^6 + 64*x^5 - 224*x^4 - 896*x^3 + 448*x^2 + 1568*x - 896
    let Y := -63*x^6 - 210*x^5 + 924*x^4 + 2912*x^3 - 2016*x^2 - 5376*x + 3248
    let D := -2*x^6 - 6*x^5 + 32*x^4 + 72*x^3 - 96*x^2 + 16
    16*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (328*x^11 + 1864*x^10 - 11528*x^9 - 75048*x^8 + 114016*x^7 + 952000*x^6 - 443184*x^5 - 4498368*x^4 + 2926784*x^3 + 7947520*x^2 - 10209024*x + 3211264) * hg

theorem point15_1 {F : Type*} [Field F] (x : F) (hg : x^7 - 28*x^5 + 224*x^3 - 448*x + 224 = 0) :
    let X := -75669*x^6 + 409618*x^5 + 1759912*x^4 - 7653800*x^3 - 6752592*x^2 + 23776368*x - 10497872
    let Y := -4472104*x^6 + 9355304*x^5 + 89516700*x^4 - 203521080*x^3 - 303489256*x^2 + 745642912*x - 307842416
    let D := -2662*x^6 - 7986*x^5 + 42592*x^4 + 95832*x^3 - 127776*x^2 + 21296
    21296*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (673852955506093*x^11 - 8682539857287538*x^10 + 10619824861372892*x^9 + 259598636913666072*x^8 - 921382123045677216*x^7 - 1562400084079587984*x^6 + 10939786663390743312*x^5 - 9670756234401245984*x^4 - 23473456421030340032*x^3 + 59960045734961670144*x^2 - 50018848423502210560*x + 14028812951001074688) * hg

theorem point15_2 {F : Type*} [Field F] (x : F) (hg : x^7 - 28*x^5 + 224*x^3 - 448*x + 224 = 0) :
    let X := 168674*x^6 + 172890*x^5 - 3054424*x^4 - 1115744*x^3 + 11132688*x^2 - 7842576*x + 1292816
    let Y := -218493*x^6 - 2963366*x^5 - 1083740*x^4 + 50324232*x^3 + 32182192*x^2 - 153256656*x + 70285040
    let D := -9826*x^6 - 29478*x^5 + 157216*x^4 + 353736*x^3 - 471648*x^2 + 78608
    78608*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (-1636612161426712*x^11 - 179377017493848*x^10 + 50487381376755384*x^9 - 32058499435788584*x^8 - 497108255019038752*x^7 + 687715953694991040*x^6 + 1218196955031760592*x^5 - 3220966590978021312*x^4 + 3475488006025285824*x^3 + 436100618690903040*x^2 - 3846639089205296384*x + 1713870981194258432) * hg

theorem point95_0 {F : Type*} [Field F] (x : F) (hg : x^7 - 112*x^5 + 3584*x^3 - 28672*x + 21952 = 0) :
    let X := 294944349924*x^6 - 1237794729864*x^5 - 27807398390268*x^4 + 116661792624888*x^3 + 565143215272440*x^2 - 2367859846910880*x + 1520652812348544
    let Y := -12486848563301*x^6 + 52528834813490*x^5 + 1177630506686438*x^4 - 4954147437044988*x^3 - 23916765905224864*x^2 + 100620462393015936*x - 65195866377599664
    let D := -136341053769*x^6 + 572010675096*x^5 + 12861950179876*x^4 - 53934803654704*x^3 - 261574678714552*x^2 + 1094927912251152*x - 701749328215600
    646620763152*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (-4074039189780108284576924761745403*x^11 + 51294288350868172200749920964001408*x^10 + 480663184812711587845463310963711264*x^9 - 8459598036367815554192820739943914152*x^8 - 2733087475469568286273141365798982752*x^7 + 445572778438462439219001547067943659952*x^6 - 1252867850953800601229713357543083074656*x^5 - 7299610756567125993865182334064544721536*x^4 + 35964792762222192416502846000757191153344*x^3 - 2665310075899829051835432466447175445248*x^2 - 137320599304326890855696048170051855590848*x + 99756963102496377198813624208983132162304) * hg

theorem point95_1 {F : Type*} [Field F] (x : F) (hg : x^7 - 112*x^5 + 3584*x^3 - 28672*x + 21952 = 0) :
    let X := 616*x^6 - 18830*x^5 - 3360*x^4 + 1821232*x^3 - 3941560*x^2 - 40333664*x + 104362944
    let Y := -132363*x^6 - 897582*x^5 + 17382456*x^4 + 88749780*x^3 - 712164432*x^2 - 2103205440*x + 8372268576
    let D := -1842*x^6 + 7728*x^5 + 173768*x^4 - 728672*x^3 - 3533936*x^2 + 14792736*x - 9480800
    8736*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (213380585768*x^11 - 482401365768*x^10 - 44817275087312*x^9 + 96790119687352*x^8 + 3584496996617824*x^7 - 7150640231300160*x^6 - 134367447084849216*x^5 + 239939773429140736*x^4 + 2293060550922334592*x^3 - 3694452438764411520*x^2 - 13151850463131269120*x + 22933082345050981376) * hg

theorem point95_2 {F : Type*} [Field F] (x : F) (hg : x^7 - 112*x^5 + 3584*x^3 - 28672*x + 21952 = 0) :
    let X := 85700*x^6 - 360248*x^5 - 8082620*x^4 + 33972288*x^3 + 164203648*x^2 - 689898048*x + 445992960
    let Y := -20908633*x^6 + 87951472*x^5 + 1971797296*x^4 - 8294288016*x^3 - 40046438768*x^2 + 168452916576*x - 109109601216
    let D := -3684*x^6 + 15456*x^5 + 347536*x^4 - 1457344*x^3 - 7067872*x^2 + 29585472*x - 18961600
    17472*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (-305165734503104*x^11 + 3850597772689920*x^10 + 35962566428612096*x^9 - 635430440408431360*x^8 - 191931850438733888*x^7 + 33469666013594677888*x^6 - 94785473109002959360*x^5 - 547313857760611042304*x^4 + 2713157022989849218048*x^3 - 230596122224170558464*x^2 - 10307574466404838117376*x + 7496809530289457545216) * hg

-- First variations of x/u after clearing a common denominator with y.
theorem jet15_0 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 2*x^2 + 2*x + 2 = 0) (hp : (5 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => 1052*x^6 + 3648*x^5 - 16800*x^4 - 58240*x^3 + 33600*x^2 + 116256*x - 68096
    let Y := -63*x^6 - 210*x^5 + 924*x^4 + 2912*x^3 - 2016*x^2 - 5376*x + 3248
    Z (x+t) - Z x = t*Y*(4*x + 2) := by
  dsimp only
  linear_combination t*(252*x^4 + 462*x^3 + 1608*x^2 + 100*x - 69300)*hc + t*(-2800*x^2 + 40672*x + 49672)*hp + ((15780*x^4 + 36480*x^3 - 100800*x^2 - 174720*x + 33600)*t^0+(21040*x^3 + 36480*x^2 - 67200*x - 58240)*t^1+(15780*x^2 + 18240*x - 16800)*t^2+(6312*x + 3648)*t^3+(1052)*t^4)*ht

theorem jet15_1 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 2*x^2 + 2*x + 2 = 0) (hp : (5 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => 5027*x^6 - 16808*x^5 - 105644*x^4 + 337568*x^3 + 364672*x^2 - 1154384*x + 466928
    let Y := -4472104*x^6 + 9355304*x^5 + 89516700*x^4 - 203521080*x^3 - 303489256*x^2 + 745642912*x - 307842416
    Z (x+t) - Z x = t*Y*(2*x^2 + 3*x + 4) := by
  dsimp only
  linear_combination t*(8944208*x^5 - 23182712*x^4 - 160733888*x^3 + 451045790*x^2 + 325132532*x - 998045180)*hc + t*(7491908*x^2 - 142497952*x + 645261128)*hp + ((75405*x^4 - 168080*x^3 - 633864*x^2 + 1012704*x + 364672)*t^0+(100540*x^3 - 168080*x^2 - 422576*x + 337568)*t^1+(75405*x^2 - 84040*x - 105644)*t^2+(30162*x - 16808)*t^3+(5027)*t^4)*ht

theorem jet15_2 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 2*x^2 + 2*x + 2 = 0) (hp : (5 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => 1530*x^6 - 6800*x^5 - 21352*x^4 - 14280*x^3 + 222768*x^2 + 660688*x - 748272
    let Y := -218493*x^6 - 2963366*x^5 - 1083740*x^4 + 50324232*x^3 + 32182192*x^2 - 153256656*x + 70285040
    Z (x+t) - Z x = t*Y*(x^2 + 3*x) := by
  dsimp only
  linear_combination t*(218493*x^5 + 3181859*x^4 + 3173134*x^3 - 60210804*x^2 - 75477266*x + 321654544)*hc + t*(3501828*x^2 - 140552828*x - 128529680)*hp + ((22950*x^4 - 68000*x^3 - 128112*x^2 - 42840*x + 222768)*t^0+(30600*x^3 - 68000*x^2 - 85408*x - 14280)*t^1+(22950*x^2 - 34000*x - 21352)*t^2+(9180*x - 6800)*t^3+(1530)*t^4)*ht

theorem jet95_0 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 4*x^2 + 6*x + 12 = 0) (hp : (19 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => -52190082*x^6 - 208315968*x^5 + 2610437256*x^4 + 12833472288*x^3 - 25153531032*x^2 - 109208757504*x - 61277599488
    let Y := -1783835509043*x^6 + 7504119259070*x^5 + 168232929526634*x^4 - 707735348149284*x^3 - 3416680843603552*x^2 + 14374351770430848*x - 9313695196799952
    Z (x+t) - Z x = t*Y*(11*x^2 + 18*x + 12) := by
  dsimp only
  linear_combination t*(19622190599473*x^5 - 128925035084888*x^4 - 1566263348605004*x^3 + 11469983671649048*x^2 + 13368675176479224*x - 191624222222886096)*hc + t*(22808292510188640*x^2 + 51814498589985936*x + 126908152622498688)*hp + ((-782851230*x^4 - 2083159680*x^3 + 15662623536*x^2 + 38500416864*x - 25153531032)*t^0+(-1043801640*x^3 - 2083159680*x^2 + 10441749024*x + 12833472288)*t^1+(-782851230*x^2 - 1041579840*x + 2610437256)*t^2+(-313140492*x - 208315968)*t^3+(-52190082)*t^4)*ht

theorem jet95_1 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 4*x^2 + 6*x + 12 = 0) (hp : (19 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => -54*x^6 - 98*x^5 + 5620*x^4 + 8232*x^3 - 163688*x^2 - 167104*x + 1214080
    let Y := -18909*x^6 - 128226*x^5 + 2483208*x^4 + 12678540*x^3 - 101737776*x^2 - 300457920*x + 1196038368
    Z (x+t) - Z x = t*Y*(12*x^2 + 16*x) := by
  dsimp only
  linear_combination t*(226908*x^5 + 933624*x^4 - 32842824*x^3 - 68827476*x^2 + 1479159542*x + 123762512)*hc + t*(-952062452*x^2 - 1980496360*x - 78174592)*hp + ((-810*x^4 - 980*x^3 + 33720*x^2 + 24696*x - 163688)*t^0+(-1080*x^3 - 980*x^2 + 22480*x + 8232)*t^1+(-810*x^2 - 490*x + 5620)*t^2+(-324*x - 98)*t^3+(-54)*t^4)*ht

theorem jet95_2 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 + 4*x^2 + 6*x + 12 = 0) (hp : (19 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => -2626*x^6 - 6972*x^5 + 274932*x^4 + 731472*x^3 - 7401408*x^2 - 19772480*x + 21115136
    let Y := -20908633*x^6 + 87951472*x^5 + 1971797296*x^4 - 8294288016*x^3 - 40046438768*x^2 + 168452916576*x - 109109601216
    Z (x+t) - Z x = t*Y*(18*x^2 + 9*x + 17) := by
  dsimp only
  linear_combination t*(376355394*x^5 - 2900370375*x^4 - 26585118679*x^3 + 249282250082*x^2 - 40849942678*x - 3544002859088)*hc + t*(660969069348*x^2 + 1045920447000*x + 2335940934592)*hp + ((-39390*x^4 - 69720*x^3 + 1649592*x^2 + 2194416*x - 7401408)*t^0+(-52520*x^3 - 69720*x^2 + 1099728*x + 731472)*t^1+(-39390*x^2 - 34860*x + 274932)*t^2+(-15756*x - 6972)*t^3+(-2626)*t^4)*ht

theorem point127_0 {F : Type*} [Field F] (x : F) (hg : x^7 - 28*x^5 + 224*x^3 - 448*x + 252 = 0) :
    let X := 7511738885*x^6 - 30037349678*x^5 - 90217701140*x^4 + 360755435684*x^3 + 240069092984*x^2 - 959969373300*x + 473390888992
    let Y := -25697685168725416*x^6 + 102757879050397900*x^5 + 308635072998025214*x^4 - 1234145616370114980*x^3 - 821277210099623060*x^2 + 3284058609488014750*x - 1619471901732967814
    let D := -686133*x^6 + 2743648*x^5 + 8240634*x^4 - 32951820*x^3 - 21928474*x^2 + 87684552*x - 43239782
    2*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination (-423317189766579844684108943447*x^11 + 5078182293638437290509845840624*x^10 - 16906707996771314744759067793182*x^9 - 13714961458501868316474304671852*x^8 + 129311272280728231692438109037718*x^7 + 187649999569640104741995765943992*x^6 - 567012123319654261781335410109398*x^5 - 5399530870650299684572716854058692*x^4 + 11133431040273132943048248089653864*x^3 + 19805348571117731490126281044305424*x^2 - 45604932139836590392845599796637320*x + 20394554380959625472227816915117208) * hg

theorem jet127_0 {R : Type*} [CommRing R] (x t : R)
    (hc : x^3 - 125*x^2 + 4056*x - 17280 = 0) (hp : (127 : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => -7*x^6 + 28*x^5 + 84*x^4 - 336*x^3 - 224*x^2 + 896*x - 448
    let Y := -25697685168725416*x^6 + 102757879050397900*x^5 + 308635072998025214*x^4 - 1234145616370114980*x^3 - 821277210099623060*x^2 + 3284058609488014750*x - 1619471901732967814
    Z (x+t) - Z x = t*Y*(24*x^2 + 121*x) := by
  dsimp only
  linear_combination t*(616744444049409984*x^5 + 77736286314382473736*x^4 + 7195679379116351570860*x^3 + 594811163742542559116388*x^2 + 46509171975907050239164580*x + 3525433777076895009606000168)*hc + t*(2065483127175592517683237094*x^2 - 106263629195939025438736091606*x + 479681068251092486346391203968)*hp + ((-105*x^4 + 280*x^3 + 504*x^2 - 1008*x - 224)*t^0+(-140*x^3 + 280*x^2 + 336*x - 336)*t^1+(-105*x^2 + 140*x + 84)*t^2+(-42*x + 28)*t^3+(-7)*t^4)*ht

theorem split_values :
    (24*5^2+121*5 : ZMod 127) = 62 ∧
    (24*48^2+121*48 : ZMod 127) = 17 ∧
    (24*72^2+121*72 : ZMod 127) = 32 := by decide +kernel

#print axioms split_values
#print axioms jet127_0
#print axioms order_127
#print axioms jet15_2
#print axioms jet95_2
#print axioms order_five
#print axioms first_residue
#print axioms independence
#print axioms determinants
#print axioms conic
#print axioms fisher
#print axioms radical
#print axioms point15_2
#print axioms point95_2
end Beal.QuarticSecond
