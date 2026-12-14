module
public import QuarticDescent
public import QuarticSupport
public import Mathlib.LinearAlgebra.Matrix.Adjugate

/-! Rank-three elliptic Chabauty for W = 31, 71.
The local field, descent and analytic inputs are described in QuarticRankThree.md.
The finite certificates are reproduced by scripts/verify_quartic_rank_three.py. -/
public section
namespace Beal.QuarticRankThree

/-- The rational function defining the local parameter on the quartic. -/
theorem change {K : Type*} [Field K] {L N : K} (h : L^2-N^2=4) (s z t : K) :
    (N+s*L*z)*(L+s*N*t)-(N+s*L*t)*(L+s*N*z) = 4*s*(z-t) := by
  linear_combination s*(z-t)*h

/-- The square root used to choose the analytic branch. -/
theorem branch {K : Type*} [Field K] {u v r : K}
    (h : v^2 = 5*u*((5*u*r^2)^2+10*u*(5*u*r^2)+5*u^2)) :
    (r*v)^2 = (5*u*r^2)*((5*u*r^2)^2+10*u*(5*u*r^2)+5*u^2) := by
  linear_combination r^2*h

/-- Divided differences for a quadratic approximation with a remainder
whose divided differences are multiples of p. -/
theorem unique_zero {K : Type*} [CommRing K] [IsDomain K] {p b c t e : K}
    (hb : ¬p ∣ b) (ht : p ∣ t)
    (h : b*t+c*t^2+p*t*e = 0) : t = 0 := by
  have h' : t*(b+(c*t+p*e)) = 0 := by linear_combination h
  apply (mul_eq_zero.mp h').resolve_right
  intro hz
  apply hb
  rw [eq_neg_of_add_eq_zero_left hz]
  exact dvd_neg.mpr (dvd_add (dvd_mul_of_dvd_right ht c) (dvd_mul_right p e))

/-- One further dyadic symbol on the first isogeny. -/
theorem index_le_three {r h k : ℕ} (hi : 2^(r+2) = h*k) (hh : h ≤ 4) (hk : k ≤ 8) :
    r ≤ 3 := QuarticDescent.rank_bound hi hh hk (by decide)

-- Arithmetic in (ℤ/p³)[s]/(s²+p), represented by a+b*s.
structure Pair where
  a : ℕ
  b : ℕ
deriving DecidableEq

def pairAdd (p : ℕ) (x y : Pair) : Pair :=
  ⟨(x.a+y.a)%p^3, (x.b+y.b)%p^3⟩
def pairSub (p : ℕ) (x y : Pair) : Pair :=
  ⟨(x.a+p^3-y.a)%p^3, (x.b+p^3-y.b)%p^3⟩
def pairMul (p : ℕ) (x y : Pair) : Pair :=
  ⟨(x.a*y.a+(p^3-p)*x.b*y.b)%p^3, (x.a*y.b+x.b*y.a)%p^3⟩

structure Point where
  x : Pair
  y : Pair
  z : Pair

/-- Jacobian coordinates. When adding a fixed affine point B the input
h,m represent the denominator and numerator of the slope with Z removed. -/
def step (p : ℕ) (a b : Pair) (P : Point) (B : Option Point) : Point :=
  let add := pairAdd p
  let sub := pairSub p
  let mul := pairMul p
  let sq := fun x => mul x x
  let z := sq P.z
  let x' := match B with
    | none => P.x
    | some Q => mul Q.x z
  let h := match B with
    | none => add P.y P.y
    | some _ => sub x' P.x
  let m := match B with
    | none =>
      let az := mul a z
      -- a=10u, b=5u².
      add (mul P.x (add (mul ⟨3,0⟩ P.x) (add az az))) (mul (sq z) b)
    | some Q => sub (mul Q.y (mul z P.z)) P.y
  let xx := sub (sq m) (mul (sq h) (add (add P.x x') (mul a z)))
  let yy := sub (mul m (sub (mul (sq h) P.x) xx)) (mul (mul (sq h) h) P.y)
  ⟨xx,yy,mul h P.z⟩

/-- Check [n]P and the formal logarithm divided by n*s modulo p².
The displayed log uses t=-XZ/Y and log(t)=t+a*t³/3 modulo s⁵. -/
def checkLog (p : ℕ) (u : Pair) (P : Point) (bits : List Bool) (v : Pair) : Bool :=
  let mul := pairMul p
  let a := mul ⟨10,0⟩ u
  let b := mul ⟨5,0⟩ (mul u u)
  let Q := bits.foldl (fun T bit =>
    let T' := step p a b T none
    if bit then step p a b T' (some P) else T') P
  let n := bits.foldl (fun k bit => 2*k + bit.toNat) 1
  let w := mul Q.x Q.z
  let y := Q.y
  let left := mul (mul ⟨0,3*n⟩ v) (mul y (mul y y))
  let right := mul w (pairAdd p (mul ⟨3,0⟩ (mul y y)) (mul a (mul w w)))
  let sum := pairAdd p left right
  n%p != 0 && Q.z.a%p == 0 && Q.y.a%p != 0 &&
    sum.a == 0 && sum.b % p^2 == 0

set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

/-- Logs divided by s, in order a₀, a₁, b₁, a₂, b₂. -/
structure Row where
  a : ℕ
  b : ℕ
  c : ℕ
  d : ℕ
  e : ℕ

def delta (p : ℕ) (x y z : Row) :=
  (x.a*y.b*z.d+x.b*y.d*z.a+x.d*y.a*z.b +
    (p-1)*(x.a*y.d*z.b+x.b*y.a*z.d+x.d*y.b*z.a)) % p

structure Relations where
  a : Pair
  b : Pair
  d : Pair

def residual (m : ℕ) (H : Relations) (x : Row) : Pair :=
  ⟨(x.c+(m-1)*(x.a*H.a.a+x.b*H.b.a+x.d*H.d.a))%m,
   (x.e+(m-1)*(x.a*H.a.b+x.b*H.b.b+x.d*H.d.b))%m⟩

def signedRow (p tag : ℕ) (x : Row) : Row :=
  let l := if tag%2 == 0 then 1 else p-1
  let r := if tag/2%2 == 0 then 1 else p-1
  ⟨x.a,l*x.b,l*x.c,r*x.d,r*x.e⟩

def combine (x y z : Row) (h k : ℕ) : Row :=
  ⟨x.a+h*y.a+k*z.a,x.b+h*y.b+k*z.b,x.c+h*y.c+k*z.c,
   x.d+h*y.d+k*z.d,x.e+h*y.e+k*z.e⟩

def agree (p : ℕ) (x y : Row) : Bool :=
  x.a%p == y.a%p && x.b%p == y.b%p && x.c%p == y.c%p &&
  x.d%p == y.d%p && x.e%p == y.e%p

/-- A unit minor and the two annihilating congruences on the global rows.
Check the quadratic interpolation and enumerate all four sign choices. -/
def test (p : ℕ) (H : Relations) (x y z v w l q : Row) (hits : List ℕ) : Bool :=
  let zero : Pair := ⟨0,0⟩
  delta p x y z != 0 &&
  [x,y,z].all (fun r => residual (p^2) H r == zero) &&
  agree p v (combine x l q 1 1) && agree p w (combine x l q 2 4) &&
  residual p H l != zero &&
  ((List.range (4*p)).filter fun i =>
    let t := i / 4
    residual p H (signedRow p i (combine x l q t (t*t))) == zero) == hits

/-- The additional residue h=3 at 31, with both ramified signs reversed.
The next digit j would have to kill both residuals simultaneously. -/
def noLift (H : Relations) (l q u : Row) : Bool :=
  let v := residual (31^2) H (signedRow (31^2) 3 u)
  let d := residual 31 H (signedRow 31 3 (combine l q q 6 0))
  (List.range 31).all fun j =>
    (v.a+31*j*d.a)%31^2 != 0 || (v.b+31*j*d.b)%31^2 != 0

theorem classes31 : QuarticDescent.sizes 8
    [133, 193, 27, 195, 32, 129] [107, 183, 131, 32, 172] = (4, 8) := by
  decide +kernel

theorem point31_0 {F : Type*} [Field F] (x : F) (hg : x^5 - 20*x^3 + 80*x + 60 = 0) :
    let X := 5425*x^4 - 15810*x^3 - 26970*x^2 + 46810*x + 49910
    let Y := -4207320*x^4 + 18126940*x^3 + 15917880*x^2 - 77770320*x - 69823160
    let D := 1271*x^4 + 3906*x^3 - 13454*x^2 - 41602*x - 25358
    2*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (170583266000*x^7 + 223575496800*x^6 - 7960774852800*x^5 + 22056684412800*x^4 - 5581801670400*x^3 - 76038196289600*x^2 + 111564732589600*x + 147234726969600) * hg

theorem point31_1 {F : Type*} [Field F] (x : F) (hg : x^5 - 20*x^3 + 80*x + 60 = 0) :
    let X := -101829*x^4 - 441819*x^3 + 1058316*x^2 + 4712400*x + 3711540
    let Y := -699999665*x^4 - 2147735658*x^3 + 7434210205*x^2 + 22835794110*x + 13807612670
    let D := 23541462*x^4 + 72346932*x^3 - 249194988*x^2 - 770552244*x - 469680876
    37044*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (284610483775723694589*x^7 + 2987282720072908448037*x^6 + 7010158165596905672619*x^5 - 23288711830777213017057*x^4 - 119735917091081200170576*x^3 - 131522362392413043057888*x^2 + 9795321856041316406280*x + 48397695180109142324940) * hg

theorem point31_2 {F : Type*} [Field F] (x : F) (hg : x^5 - 20*x^3 + 80*x + 60 = 0) :
    let X := -64521633*x^4 - 197490708*x^3 + 685947912*x^2 + 2099592180*x + 1264788840
    let Y := -329802635390*x^4 - 1009495630704*x^3 + 3506079044620*x^2 + 10731785922150*x + 6464799989960
    let D := 68634*x^4 + 210924*x^3 - 726516*x^2 - 2246508*x - 1369332
    108*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (271464992962417308202137*x^7 + 2492771931698060075482836*x^6 + 4401461577756315579558372*x^5 - 21863235008809330897862916*x^4 - 89216413279013602790476848*x^3 - 81870675734515227349070124*x^2 + 25160796607454123939276400*x + 41142083043845298156789600) * hg

theorem log31_0_0 : checkLog 31 ⟨16417,0⟩
    ⟨⟨8153,0⟩,⟨0,3846⟩,⟨1,0⟩⟩ [false] ⟨380,0⟩ = true := by
  decide +kernel

theorem log31_0_1 : checkLog 31 ⟨16417,0⟩
    ⟨⟨2653,0⟩,⟨25480,0⟩,⟨0,1⟩⟩ [] ⟨226,0⟩ = true := by
  decide +kernel

theorem log31_0_2 : checkLog 31 ⟨16417,0⟩
    ⟨⟨1705,0⟩,⟨0,18171⟩,⟨1,0⟩⟩ [false] ⟨485,0⟩ = true := by
  decide +kernel

theorem log31_0_3 : checkLog 31 ⟨16417,0⟩
    ⟨⟨14167,0⟩,⟨0,24327⟩,⟨1,0⟩⟩ [false] ⟨557,0⟩ = true := by
  decide +kernel

theorem log31_0_4 : checkLog 31 ⟨16417,0⟩
    ⟨⟨23250,0⟩,⟨0,11390⟩,⟨1,0⟩⟩ [false] ⟨362,0⟩ = true := by
  decide +kernel

theorem log31_0_5 : checkLog 31 ⟨16417,0⟩
    ⟨⟨9455,0⟩,⟨0,282⟩,⟨1,0⟩⟩ [false] ⟨849,0⟩ = true := by
  decide +kernel

theorem log31_1_0 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨18156,18350⟩,⟨8614,21061⟩,⟨1,0⟩⟩ [false,false,false] ⟨797,887⟩ = true := by
  decide +kernel

theorem log31_1_1 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨27083,5722⟩,⟨23355,24627⟩,⟨1,0⟩⟩ [false,false,false,false] ⟨860,446⟩ = true := by
  decide +kernel

theorem log31_1_2 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨26877,20460⟩,⟨25854,29218⟩,⟨1,0⟩⟩ [false] ⟨250,435⟩ = true := by
  decide +kernel

theorem log31_1_3 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨13320,15107⟩,⟨15589,10208⟩,⟨1,0⟩⟩ [false,false,false] ⟨98,416⟩ = true := by
  decide +kernel

theorem log31_1_4 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨8267,13011⟩,⟨1050,24062⟩,⟨1,0⟩⟩ [false,false,false] ⟨670,728⟩ = true := by
  decide +kernel

theorem log31_1_5 : checkLog 31 ⟨22209,5546⟩
    ⟨⟨7802,11876⟩,⟨11125,21734⟩,⟨1,0⟩⟩ [false,false,false] ⟨405,149⟩ = true := by
  decide +kernel

theorem log31_2_0 : checkLog 31 ⟨28722,75⟩
    ⟨⟨23037,12676⟩,⟨20403,3122⟩,⟨1,0⟩⟩ [false,false] ⟨538,585⟩ = true := by
  decide +kernel

theorem log31_2_1 : checkLog 31 ⟨28722,75⟩
    ⟨⟨10889,11224⟩,⟨5059,27087⟩,⟨1,0⟩⟩ [false,false,false] ⟨856,267⟩ = true := by
  decide +kernel

theorem log31_2_2 : checkLog 31 ⟨28722,75⟩
    ⟨⟨23764,22532⟩,⟨11337,7481⟩,⟨1,0⟩⟩ [false,false,false] ⟨586,913⟩ = true := by
  decide +kernel

theorem log31_2_3 : checkLog 31 ⟨28722,75⟩
    ⟨⟨3817,9305⟩,⟨3787,26710⟩,⟨1,0⟩⟩ [false,false] ⟨421,919⟩ = true := by
  decide +kernel

theorem log31_2_4 : checkLog 31 ⟨28722,75⟩
    ⟨⟨13458,29773⟩,⟨3942,3736⟩,⟨1,0⟩⟩ [false,false] ⟨707,820⟩ = true := by
  decide +kernel

theorem log31_2_5 : checkLog 31 ⟨28722,75⟩
    ⟨⟨22169,27177⟩,⟨13180,6864⟩,⟨1,0⟩⟩ [false,false] ⟨1,474⟩ = true := by
  decide +kernel

theorem test31 : test 31 ⟨⟨356,507⟩,⟨613,837⟩,⟨932,668⟩⟩
    ⟨380,797,887,538,585⟩ ⟨226,860,446,856,267⟩ ⟨485,250,435,586,913⟩
    ⟨557,98,416,421,919⟩ ⟨362,670,728,707,820⟩
    ⟨22,14,21,7,8⟩ ⟨0,0,4,0,16⟩ [0, 15] = true := by
  decide +kernel

theorem lift31 : noLift ⟨⟨356,507⟩,⟨613,837⟩,⟨932,668⟩⟩
    ⟨22,14,21,7,8⟩ ⟨0,0,4,0,16⟩ ⟨849,405,149,1,474⟩ = true := by
  decide +kernel

theorem classes71 : QuarticDescent.sizes 8
    [163, 241, 217, 227, 32, 124] [219, 243, 163, 32, 126] = (4, 8) := by
  decide +kernel

theorem point71_0 {F : Type*} [Field F] (x : F) (hg : x^5 - 80*x^3 + 1280*x - 1480 = 0) :
    let X := -18502528977657094136913590783060*x^4 + 746034221158025763143243408623030*x^3 + 10591478377960929533412957220161195*x^2 + 23923955590137129388685687659070005*x - 49871096726133066367862124323904255
    let Y := -41693829776777312983721337466931660*x^4 + 699894366120025234557975693016920050*x^3 + 12576192439687466564613844095229812400*x^2 + 30419028806577521923918169421630058960*x - 61332265058710493781528029927136225140
    let D := 16619430662497204104323787024352*x^4 + 131916730883571557578070059505794*x^3 - 285127107303467657914804971136539*x^2 - 2290884645383598978255382017638021*x + 3064726885606125044362958350959411
    153612695383997044978344862461*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (88782274725927511605964926315010911793491378967498361036189611235503398172446818646948802619200*x^7 - 5527372181828424995181015140302869338404586810510061113878511278780045223138931898145733071224800*x^6 - 13165445351868822970358099147860081126516376023704488612238184714008926639549819406543295381514800*x^5 + 2453725932961530035807155940922401036847189028014439410303118723270216944769372812481504715685430000*x^4 + 34060899975289581336082848402022014648030503122342671322582661151929612629353807320059311363819834800*x^3 + 159664720681369835792412169934926536024320881013735939687253087135125046963904756693096160989572510000*x^2 + 142869093657025713598526761072017509415160604399299695206420606786032308261241548352198691365543595700*x - 527323055551797223411712519829987036237004728479607384120899362380024361090186578108278546794593946800) * hg

theorem point71_1 {F : Type*} [Field F] (x : F) (hg : x^5 - 80*x^3 + 1280*x - 1480 = 0) :
    let X := 264109061857*x^4 + 2074716124854*x^3 - 4739320153564*x^2 - 36318241635320*x + 52075559089820
    let Y := -24581098903281*x^4 - 195360337315894*x^3 + 420612320888840*x^2 + 3403999123240080*x - 4454766489673360
    let D := 494750165632*x^4 + 3927079439704*x^3 - 8488057529124*x^2 - 68198218143836*x + 91235022731076
    4572954876*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (3443399137195023432970374135806047*x^7 + 56444908827619320159435201098481102*x^6 + 99693420433298401412771748765402672*x^5 - 2477459959873699367567170191613400152*x^4 - 9493035387668327090490410099322258368*x^3 + 31506697570578116392893088973137454616*x^2 + 115053706924614128072738511727996217760*x - 173214507803496266721993842675300972800) * hg

theorem point71_2 {F : Type*} [Field F] (x : F) (hg : x^5 - 80*x^3 + 1280*x - 1480 = 0) :
    let X := 55818464610139756325570778432996*x^4 + 441438526515382460836223334626172*x^3 - 974723755822694060363249474179632*x^2 - 7712625032225489435869032751507980*x + 10443796459396818368826702354513600
    let Y := -464180520875632380200006807607019163*x^4 - 3670274445623446852952704596364255262*x^3 + 8113595390072440071525440920582204100*x^2 + 64154253792503539899376595162971014200*x - 86883385255373432929159572463712208680
    let D := 466150232842407100527139581696*x^4 + 3700067473186606360434170429712*x^3 - 7997389932202546818418738448472*x^2 - 64255896158370553763287896714408*x + 85961016375095134381582833487128
    4308606905673657179168103528*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination (-159450443756339686762332171706545842207344217855741967582163595456368609890638045617604629064256*x^7 - 3782607931647061802177943031021223188491590909564531079873366658570504018463953393497393546950976*x^6 - 34309795176929043863963732210362457708307698681845258467015887801027349937170106079380130009969856*x^5 - 183174193575708628622013159704531356982561782100865205515274886952294881412520188585373365845364864*x^4 - 279913728118858328568848008294976835873560160501029488453290335880514649235165034262534427869654616*x^3 + 3885441708085515277168621093809421074109971915774069162378402621000875450803231131556290586606496352*x^2 + 12493902547647238700583522090595229338486069285408321361062084453323823426471223338703072258218407840*x - 21269403892690531086858454364464739193416873844143835475112984062559310081171666149300622327969234240) * hg

theorem log71_0_0 : checkLog 71 ⟨275321,0⟩
    ⟨⟨2982,0⟩,⟨0,342128⟩,⟨1,0⟩⟩ [false] ⟨2842,0⟩ = true := by
  decide +kernel

theorem log71_0_1 : checkLog 71 ⟨275321,0⟩
    ⟨⟨161541,0⟩,⟨130789,0⟩,⟨0,1⟩⟩ [] ⟨1083,0⟩ = true := by
  decide +kernel

theorem log71_0_2 : checkLog 71 ⟨275321,0⟩
    ⟨⟨233093,0⟩,⟨0,55734⟩,⟨1,0⟩⟩ [false] ⟨585,0⟩ = true := by
  decide +kernel

theorem log71_0_3 : checkLog 71 ⟨275321,0⟩
    ⟨⟨195321,0⟩,⟨0,91126⟩,⟨1,0⟩⟩ [false] ⟨291,0⟩ = true := by
  decide +kernel

theorem log71_0_4 : checkLog 71 ⟨275321,0⟩
    ⟨⟨303951,0⟩,⟨0,349123⟩,⟨1,0⟩⟩ [false] ⟨4911,0⟩ = true := by
  decide +kernel

theorem log71_0_5 : checkLog 71 ⟨275321,0⟩
    ⟨⟨162519,0⟩,⟨0,159252⟩,⟨1,0⟩⟩ [false] ⟨88,0⟩ = true := by
  decide +kernel

theorem log71_1_0 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨176830,195704⟩,⟨52359,202109⟩,⟨1,0⟩⟩ [false,false,false] ⟨1521,3786⟩ = true := by
  decide +kernel

theorem log71_1_1 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨252836,294016⟩,⟨312191,324371⟩,⟨1,0⟩⟩ [false,false,false] ⟨1499,4681⟩ = true := by
  decide +kernel

theorem log71_1_2 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨291728,235000⟩,⟨51558,142414⟩,⟨1,0⟩⟩ [false,false] ⟨248,3094⟩ = true := by
  decide +kernel

theorem log71_1_3 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨268420,115020⟩,⟨43768,203952⟩,⟨1,0⟩⟩ [false,false,false] ⟨1312,1695⟩ = true := by
  decide +kernel

theorem log71_1_4 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨11187,338713⟩,⟨37662,139623⟩,⟨1,0⟩⟩ [false,false,false] ⟨4085,3392⟩ = true := by
  decide +kernel

theorem log71_1_5 : checkLog 71 ⟨80319,60166⟩
    ⟨⟨292347,277341⟩,⟨44123,150128⟩,⟨1,0⟩⟩ [false,false,false] ⟨4870,2558⟩ = true := by
  decide +kernel

theorem log71_2_0 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨301406,306498⟩,⟨17196,114174⟩,⟨1,0⟩⟩ [false,true,false,false] ⟨4880,3615⟩ = true := by
  decide +kernel

theorem log71_2_1 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨108220,150047⟩,⟨328402,105316⟩,⟨1,0⟩⟩ [false,true,false,false,false] ⟨371,977⟩ = true := by
  decide +kernel

theorem log71_2_2 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨347098,9603⟩,⟨219092,12179⟩,⟨1,0⟩⟩ [false,true,false,false,false] ⟨40,4728⟩ = true := by
  decide +kernel

theorem log71_2_3 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨101470,339745⟩,⟨203429,2937⟩,⟨1,0⟩⟩ [false,true,false,false] ⟨1318,4561⟩ = true := by
  decide +kernel

theorem log71_2_4 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨355721,313778⟩,⟨96503,221495⟩,⟨1,0⟩⟩ [false,true,false,false] ⟨2229,3224⟩ = true := by
  decide +kernel

theorem log71_2_5 : checkLog 71 ⟨144394,3961⟩
    ⟨⟨267681,54576⟩,⟨255969,113169⟩,⟨1,0⟩⟩ [false,true,false,false] ⟨2998,527⟩ = true := by
  decide +kernel

theorem test71 : test 71 ⟨⟨3181,2502⟩,⟨4680,4650⟩,⟨4061,3002⟩⟩
    ⟨2842,1521,3786,4880,3615⟩ ⟨1083,1499,4681,371,977⟩ ⟨585,248,3094,40,4728⟩
    ⟨291,1312,1695,1318,4561⟩ ⟨4911,4085,3392,2229,3224⟩
    ⟨5,4,62,59,64⟩ ⟨0,0,48,0,30⟩ [0] = true := by
  decide +kernel
#print axioms log71_2_3
#print axioms test71
#print axioms lift31

section Span
open Matrix
variable {K : Type*} [CommRing K] [IsDomain K]

/-- Clear an arbitrary nonzero denominator in a rank-three relation
before reducing the integral logarithms. -/
theorem clear_denominator (A : Matrix (Fin 3) (Fin 3) K)
    (B : Matrix (Fin 3) (Fin 2) K) (x c : Matrix (Fin 1) (Fin 3) K)
    (y : Matrix (Fin 1) (Fin 2) K) {d : K} (hd : d ≠ 0)
    (hx : d • x = c*A) (hy : d • y = c*B) :
    A.det • y = x * A.adjugate * B := by
  have h : d • (A.det • y) = d • (x * A.adjugate * B) := by
    rw [← Matrix.smul_mul, ← Matrix.smul_mul, hx, smul_comm d, hy,
      Matrix.mul_assoc c, Matrix.mul_adjugate, Matrix.mul_smul, Matrix.mul_one,
      Matrix.smul_mul]
  ext i j
  exact mul_left_cancel₀ hd (congrArg (fun M => M i j) h)

theorem reduced_relation {R : Type*} [CommRing R] (A : Matrix (Fin 3) (Fin 3) R)
    (B H : Matrix (Fin 3) (Fin 2) R) (x : Matrix (Fin 1) (Fin 3) R)
    (y : Matrix (Fin 1) (Fin 2) R) (hu : IsUnit A.det)
    (h : A.det • y = x * A.adjugate * B) (eq : A*H = B) :
    y = x*H := by
  rw [← eq, ← Matrix.mul_assoc, Matrix.mul_assoc x, Matrix.adjugate_mul,
    Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul] at h
  ext i j
  exact hu.mul_right_inj.mp (congrArg (fun M => M i j) h)

end Span

theorem ratio31 {F : Type*} [Field F] {s : F} (hs : s^2 = -31) :
    (97-15*s)*(1-s)^5 = 131072*(1-s) := by
  linear_combination (15*s^4-172*s^3+170*s^2+4212*s-4225)*hs

theorem ratio71 {F : Type*} [Field F] {s : F} (hs : s^2 = -71) :
    (2761495-374661*s)*(409-373*s)^5 = -(2^47)*(44059^2+1107503003*s) := by
  linear_combination (2705095780676356473*s^4-34769200551272262580*s^3-
    50223954017909909338*s^2+2193222332609640503020*s+3848318053056349363113)*hs

/-- A primitive ratio determines the two bases and then the target. -/
theorem recover {V Y Z v y z W : ℕ} (hc : V.Coprime Y) (hc' : v.Coprime y)
    (hr : V^2*y = v^2*Y) (he : V^4+W*Y^2 = Z^5) (he' : v^4+W*y^2 = z^5) :
    V = v ∧ Y = y ∧ Z = z := by
  have hv : V^2 = v^2 := Nat.dvd_antisymm
    ((hc.pow_left 2).dvd_of_dvd_mul_right (by rw [← hr]; exact dvd_mul_right _ _))
    ((hc'.pow_left 2).dvd_of_dvd_mul_right (by rw [hr]; exact dvd_mul_right _ _))
  have hy : Y = y := Nat.dvd_antisymm
    ((hc.pow_left 2).symm.dvd_of_dvd_mul_left (by rw [hr]; exact dvd_mul_left _ _))
    ((hc'.pow_left 2).symm.dvd_of_dvd_mul_left (by rw [← hr]; exact dvd_mul_left _ _))
  have h := (Nat.pow_left_inj (by decide : 2 ≠ 0)).mp hv
  rw [h,hy,he'] at he
  exact ⟨h,hy,(Nat.pow_left_inj (by decide : 5 ≠ 0)).mp he.symm⟩

theorem witness71 :
    Nat.Coprime 44059 (71*1107503003) ∧
    44059^4 + 71*1107503003^2 = (9810:ℕ)^5 ∧ ¬71 ∣ (1107503003:ℕ) := by
  decide +kernel

theorem no_power {U a Y W : ℕ} (ha : 3 ≤ a)
    (h : (W = 31 ∧ Y = 1) ∨ (W = 71 ∧ Y = 1107503003)) : U^a ≠ W*Y^2 := by
  intro he
  have hp : W.Prime := by rcases h with ⟨rfl,_⟩ | ⟨rfl,_⟩ <;> decide
  have hs : ¬W^2 ∣ W := by rcases h with ⟨rfl,_⟩ | ⟨rfl,_⟩ <;> decide
  have hn : ¬W ∣ Y := by rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> decide
  exact hn (QuarticSupport.ramified_input hp (dvd_refl _) hs ha he)

#print axioms clear_denominator
#print axioms reduced_relation
#print axioms recover
#print axioms no_power
theorem witness31 :
    Nat.Coprime 1 (31*1) ∧ 1^4 + 31*1^2 = (2:ℕ)^5 ∧ ¬31 ∣ (1:ℕ) := by
  decide +kernel

/-- From either forced ratio to the exclusion at every exponent. -/
theorem exclude {V Y Z W U a : ℕ} (hc : V.Coprime Y) (he : V^4+W*Y^2 = Z^5)
    (ha : 3 ≤ a)
    (hr : (W = 31 ∧ V^2*1 = 1^2*Y) ∨
          (W = 71 ∧ V^2*1107503003 = 44059^2*Y)) : U^a ≠ W*Y^2 := by
  apply no_power ha
  rcases hr with ⟨rfl,hr⟩ | ⟨rfl,hr⟩
  · exact Or.inl ⟨rfl, (recover hc (by decide) hr he witness31.2.1).2.1⟩
  · exact Or.inr ⟨rfl, (recover hc (by decide) hr he witness71.2.1).2.1⟩

/-- The parity test and 9 ∤ W leave exactly these values in the range. -/
theorem coverage :
    ((List.range 128).filter fun w => w % 8 == 7 && w % 9 != 0) =
      [7,15,23,31,39,47,55,71,79,87,95,103,111,119,127] := by
  decide +kernel

#print axioms exclude
#print axioms coverage
end Beal.QuarticRankThree
