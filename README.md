# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** If positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, the conjecture says that a prime divides all three bases. A primitive equality, with $\gcd(A,B,C)=1$, would be a counterexample. It suffices to consider exponents that are each 4 or an odd prime. [Exponent reduction](Beal.lean)

[Current question](#current-direction) · [Proof map](#pathways-to-resolving-the-conjecture) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduce](#reproduce)

## Current direction

### Can primes other than 3 obstruct the required multiplicities in a rational partition?

Every primitive equality $X+Y=H$ gives $XYH=nt^3$ with $n$ cube-free. A rational point on its marked elliptic curve records which term contains each prime of $n$. This rules out $n=2540$ at every height, even though all its partitions pass at every place. For other $n$, a rational point may assign the primes to more than one term. A term labelled $e$ must then contain each of its assigned primes with multiplicity divisible by $e$. [Research record](research/records/power-multiplicities-in-a-rational-cube-partition.json) · [Exclusion at 2540](RationalCubePartitions.md#the-certificate-at-2540)

Starting from a rational point with that partition, can a multiple of the point meet these multiplicities simultaneously at every prime of $n$ other than 3? If 3 divides $n$, the test also asks to preserve the starting multiplicity there. A positive answer would identify where these tests can still exclude a candidate. Primes in $t$ outside $n$ also matter for all three terms to be powers. [Precise test](Results.md#power-multiplicities-in-a-rational-cube-partition) · [Exact valuation formula](FixedCubeHeight.md#exact-denominators-and-the-effective-step-still-needed)

## Pathways to resolving the conjecture

Solid arrows show established consequences under the stated hypotheses. Dotted arrows show what remains to prove.

```mermaid
---
config:
  flowchart:
    nodeSpacing: 24
    rankSpacing: 32
    padding: 10
    wrappingWidth: 240
---
flowchart TD
    accTitle: Which arguments reach a primitive Beal equality
    accDescr: For two fixed cube-free parts, a prime exponent dividing its own target base is effectively bounded. The active question chooses the unique even term and tests the rational comparison at 2.
    B["A hypothetical primitive equality"]
    B -->|Squarefree parts of all three terms| SC["A smaller positive primitive sum exists<br/>in the same three square classes"]
    SC --> SM["Retired · Use a minimum-height conic point<br/>to descend with all three powers"]
    B -->|All reduced signatures| BM["Retired · Exclude locally primitive solutions<br/>with finitely many Brauer–Manin conditions"]
    B -->|All reduced signatures| U["The three terms give a rational<br/>point on a cubic curve"]
    U -->|Inverse doubling formula| D["Any rational half preserves both odd powers<br/>and forces 480 to divide XYH"]
    D -->|Fixed outside exponents prime to three| L["For sufficiently large p the cubic point<br/>gives a nontrivial quadratic extension"]
    D -->|Shared gap and Ribet's theorem| Q["No half for any fourth power at least height<br/>or a repeated prime exponent ≥ 5"]
    B -->|All reduced signatures| M["The Frey discriminant records every<br/>odd prime's multiplicity in the even term"]
    M -->|Four order-three subgroups| EQ["The four subgroups and the four halves<br/>correspond over their fields of definition"]
    U -->|Four geometric halves| EQ
    EQ -->|No rational half| FI["The Frey curve has full mod-3 image"]
    Q --> FI
    FI -->|Quadratic extension from the marked point| CF["Exact conductor at 2 and 3<br/>and quartic field discriminant"]
    B -->|Exactly three factors of 2 in the even term| CU["Infinitely many cube classes are<br/>impossible for any primitive sum"]
    CF -->|Everywhere unramified| TR["Retired · Extract a new obstruction from<br/>the three ideal roots and the marked character"]
    B -->|Choose a term of largest exponent| KI["The multiplicity of each prime away from rp<br/>determines its inertia in the radical extension"]
    KI -->|Exponent and base conditions| KN["A specified factor gives a nontrivial<br/>degree-p extension in these ranges"]
    KI -->|A deep outside base and a height condition| KH["Trivial factors leave a finite range<br/>for each fixed outside exponent r"]
    KN -->|Repeated largest exponent| KT["Two arithmetic tests on a weighted product<br/>give class group or base restrictions"]
    KN -->|Three distinct odd primes and irreducible binomials| KC["Retired · Cancel ramification by combining<br/>two orderings that both ramify at p"]
    KI -->|Three distinct odd primes and base conditions| KO["An unramified product requires a<br/>large enough designated exponent"]
    KI -->|Compare all choices on exact three-power sums| RS["Retired · Select an exponent using the<br/>six norm identities and finite prime tests"]
    M -->|Even cube or power of two at least height| RI["The Frey curve has irreducible 3-torsion"]
    M -->|Three rational subgroups of order two| SQ["Another triple requires the sum<br/>and a summand to be squares"]
    SQ -->|Exact height and power test| IS["Retired · Isogeny descent for an even cube<br/>or power of two at least height"]
    RI --> IS
    M -->|Degree-three quotient and subgroup count| IT["The rational isogeny class has at most one<br/>smaller triple, with an exact power test"]
    SQ --> IT
    M -->|Compare parametrization degrees| K["Each odd divisor of the even base forces<br/>a factor p in the modular degree for p ≥ 5"]
    K --> JMD["All prime labels at least five force<br/>a joint divisor of the optimal modular degree"]
    JMD --> JMS["Retired · Exclude large conductors from<br/>the size of this divisor alone"]
    K --> W["For fixed outside primes d,e ≥ 7 every fixed<br/>power p^m divides the degree at sufficiently large p"]
    M -->|Level lowering and the trace at 3| I["For fixed d,e ≥ 7 and any fixed trace-degree cap<br/>only finitely many equalities admit such a target"]
    I -.-> Y["Parked · Bound the trace degree<br/>of at least one target from above"]
    K -->|Controls on actual Frey curves| Z["Retired · Read one deep lower-level<br/>congruence from the total modular degree"]
    K -->|Two exact powers already suffice| O["Retired · Bound the degree ratio<br/>from a fixed set of base primes"]
    B -->|Three distinct odd primes| T["At the even base, each boundary match<br/>requires p to divide an explicit integer"]
    B -->|Even middle base and an outside cube| C["For prime q ≥ 11, p above P(q)<br/>forces 3q to divide the even base"]
    B -->|Crossed divisibilities and prime criterion| X["Two varying outside primes<br/>imply a pair-dependent bound for p"]
    B -->|Distinct outside primes at least 7| R["For sufficiently large p, every even base<br/>gives a modular reference in one ordering"]
    R -->|Fixed line cover and modular comparison| G["For large p the full system is residually<br/>reducible and both outside primes divide B"]
    G -->|Every prescribed prime eventually divides B| CS["For fixed outside primes d,e ≥ 7 and fixed primes<br/>in the cube-free and squarefree parts, only finitely<br/>many primitive equalities remain"]
    G -->|Large p forces many base primes| W
    G -->|Forced primes persist after rescaling| EB["Retired · Bound the even base by rescaling<br/>the superelliptic equation"]
    G -->|Large p forces 3 into the even base| I
    L -->|Fixed outside primes at least 7| V["At large p the cubic field has even class number<br/>and every prescribed prime eventually splits in the extension"]
    G -->|Every fixed prime eventually divides B| V
    V -->|Controls with two global powers| N["Retired · Detect the cubic class<br/>by a fixed list of local power tests"]
    G -->|Torsion and Merel’s theorem| E["At sufficiently large p the full plus<br/>factor has no elliptic quotient"]
    E -.-> J["Parked · Force an elliptic quotient<br/>from the original equality"]
    B -->|Selected even bases in the reducible case| P["Parked · The boundary class admits<br/>a common lift modulo p²"]
    B -->|All reduced signatures| H["Known height and radical inequalities"]
    H -->|Lattice of arithmetic derivatives| WR["Retired · Bound the height from the<br/>product of derivative sizes"]
    H -->|Use each exponent at every prime of its base| HC["Height is bounded when the exponents are large<br/>relative to the product of the base primes"]
    HC -.-> A["Open · Bound the height on the remaining equalities<br/>with all exponents and base primes free"]
    H --> RP["Radical exponent at most 103/156<br/>outside three exceptional sets of labels"]
    RP -.-> RD["Parked · Exclude the remaining signatures<br/>using their classifications"]
    B --> SU["Retired · Every power S-unit normalization<br/>misses the strict place-count bound"]
    B --> CT["Across all exponents the count grows more slowly<br/>than every positive power of height"]
    CT -.-> CA["Parked · Would one counterexample force<br/>polynomially many others?"]
    B --> PS["Retired · Polynomial substitutions on the multiplier<br/>surface return only the original primitive pair"]
    M --> FS["Opposite signs at a multiplicative prime<br/>restrict the congruence prime"]
    FS -.-> FC["Parked · Control full-level congruences<br/>when all multiplicative signs agree"]
    H -.-> F["Fallback · Use a weaker uniform estimate<br/>and check the remaining finite range"]
    H -->|Test the wider estimate on Nitaj’s cubic| CP["On the Cohn family the estimate forces<br/>a large product of new primes of multiplicity one"]
    CP -.-> CH["Parked · Prove the wider height estimate<br/>along the Cohn family"]
    M -->|Odd prime of multiplicity indivisible by p| FI5["Full mod-p image for every prime p ≥ 5<br/>excludes classical CM comparison forms"]
    FI5 -->|Compare the actual torsion fields| FO["Fields at distinct odd primes are independent<br/>and the possible quadratic overlap is explicit"]
    FO --> FT["Retired · Exclude additional bases from<br/>the division-field intersection"]
    FI5 -->|Use the original powers when p is the sole witness| DA["An odd prime away from p is forced<br/>under explicit conditions on p and the even term"]
    DA --> SW["Simultaneous witness failure requires<br/>a base-two Wieferich exponent"]
    DA -->|Compare inertia and Frobenius| WF["A positive-density set of primes<br/>cannot divide the chosen base"]
    SW -->|A distinct witness in the covered cases| WF
    WF -.-> PF["Parked · Force an actual divisor of a base<br/>into its forbidden set"]
    G --> EW["At a sufficiently large even-term exponent<br/>a distinct odd witness is forced"]
    EW --> WF
    G --> FX["Exact trace excludes both outside bases<br/>and gives a test for a divisor of the even base"]
    FX --> FJ["The two Frobenius actions are compatible<br/>at a positive-density set of primes"]
    FI5 --> FJ
    FJ -.-> JB["Parked · Put a prime with both actions<br/>below the required bound"]
    U --> FD["The three translates have one denominator<br/>with a factor coprime to every term"]
    FD --> CDR["Retired · Lift the supplied roots between<br/>distinct terms using their size"]
    FD --> CDT["Two terms with the same prime exponent p ≥ 5<br/>force a prime congruent to 1 modulo 3p in G"]
    FD --> FR["Retired · Obtain a contradiction from the<br/>index three supplied by the natural lift"]
    D -->|At least height| HR["A rational half gives R^35 &lt; H^22<br/>for every reduced signature"]
    HR -->|If the radical target fails| FI
    B -->|Two actual cubes at any height| TC["The even term has 2-adic valuation three<br/>and the marked point has no rational half"]
    TC --> FI
    FI --> QR["The three quartic ideal norms are the<br/>squares of the original terms"]
    CF --> QR
    QR --> QN["Retired · Carry the rational radical saving<br/>through all four norms"]
    B -->|If the radical estimate fails| HB["The primes of any one base give<br/>an explicit height cutoff"]
    HB --> PG["The largest prime in each base grows<br/>at an effective rate with the height"]
    RP -->|If the radical estimate fails| RW["Each cube base supplies primes that survive<br/>level lowering at the largest exponent"]
    PG -->|Size relative to the exponent| RW
    RW -->|Supplies the retained prime| WF
    RW --> MF["Retired · Extract a further restriction<br/>from 3-torsion at a forced cube-base prime"]
    FI --> MF
    B -->|Primes of one base bounded| CAT["Height is bounded for a bounded root degree<br/>or equal companion exponents"]
    CAT -.-> CDG["Parked · Remove the degree condition<br/>for distinct companion exponents"]
    B -->|Large companion exponent product relative to log height| LPM["Large prime powers account for almost<br/>all of the logarithmic height in a term"]
    LPM --> LWR["Large designated exponent products supply<br/>an odd retained prime in a companion"]
    LWR -->|Supplies the retained prime| WF
    B -->|Valuation of the even term| LPH["A bound for the two smallest exponents<br/>at every height and every dyadic depth"]
    B -->|Nearly equal summands| LCG["The two largest exponents have a product<br/>bounded by log H times a logarithmic factor"]
    LCG -.-> LCL["Parked · Remove the logarithmic factor<br/>when the exponent remainder grows"]
    B -->|Bounded least signed inverse modulo H| FINV["A bounded or shared power exponent<br/>gives an effective height cutoff"]
    FINV -.-> FINQ["Parked · Bound the height when all three<br/>power exponents grow independently"]
    B -->|Adjoin the three roots on the diagonal cubic| CIN["The three coordinate inertia groups<br/>generate the full root extension"]
    CIN --> GKL["Retired · Lift the generic cubic point<br/>through an isogeny using these roots"]
    B -->|Remove fourth powers from all three terms| KFW["A prime at least five survives<br/>in a term with an odd reduced exponent"]
    KFW --> KFI["At that prime inertia on the Frey<br/>8-torsion has order two or four"]
    KFW -->|Bound the largest surviving prime| KHC["The least fourth-power factor above the cutoff<br/>gives a computable height bound"]
    KHC -.-> KFH["Parked · Bound the height from<br/>the largest surviving prime alone"]
    KFW -->|Use the power on the even term| KFO["A prime at least five with multiplicity<br/>indivisible by four lies on an odd term"]
    KFO --> KQC["The odd terms give a real quadratic field<br/>ramified at one of these primes"]
    KFI -->|Locate the quadratic field in the 8-division field| KQC
    KQC -->|Apply the radical and height criteria| KRC["A ramified prime survives level lowering<br/>in the proved ranges"]
    KRC -->|A retained prime in the covered placements| WF
    KRC -.-> KRJ["Parked · Force a common prime<br/>for every least counterexample"]
    B -->|Extract cubes from all three terms| CBF["Fixing the cube-free part gives finitely many<br/>heights across all exponents"]
    B -->|Assign each cube-free prime to its term| CBM["Even cube-free products require a matrix<br/>kernel of dimension at least two"]
    B -->|Use the rational cubic descent| CBR["Cube-free product 2540 is excluded<br/>although all its partitions pass locally"]
    B -.->|Use a nonconstant rational partition| CBD["Can a prime other than 3 obstruct<br/>the required power multiplicities?"]
    CBF -.-> CBH["Parked · Compute a height cutoff<br/>for every cube-free product"]
    B -->|Test cube-free parts supported on two and three| CBS["The rank and denominator tests reduce<br/>nine cube classes to two assignments"]
    CBS -->|Modulo nine excludes both| CBQ["Every counterexample has a prime at least five<br/>left after removing cubes"]
    C2L["Two genuine companion powers can pass<br/>all comparisons at the fixed coefficient primes"]
    C2L --> C2F["Parked · Bound heights from<br/>those local comparisons alone"]
    C2L -.-> C2G["Parked · Exclude a fixed global comparison<br/>when the target is prime to 6abp"]
    M -.-> C2G
    B -->|Two fixed cube-free parts and p divides its target base| C2P["The target exponent has<br/>a computable upper bound"]
    B -->|Choose the unique even term| C2E["The pairing at 2 fixes one square class<br/>independently of the target depth"]
    C2E --> C2S["Parked · Two powers can pass the tests<br/>at the fixed primes at every depth"]
    B -->|Factor the signed cubic norm| C2I["Two valuations or one ideal class and one unit<br/>decide whether the cubic factor has a root"]
    C2I --> C2H["One small term bounds the target exponent<br/>at two fixed cube-free parts"]
    C2H -.-> C2U["Parked · Bound the target exponent when<br/>all three logarithmic sizes are close"]
    C2I --> C2N["Parked · Force a root for every<br/>sufficiently large target exponent"]
    M -->|Classical level and the trace at a removed three| C3R["The retained companion primes<br/>bound the target exponent"]
    C3R -.-> C3P["Parked · Bound the exponent<br/>using only the two cube-free coefficients"]
    B -->|At most one cube and a radical bound| C34R["A single prime survives<br/>both power removals"]
    CBQ -->|Factor the signed sum of two cubes| C34T["Both kinds of prime divide<br/>the target of two cubes"]
    B -->|Extract a cube or fourth power from each term| C34H["Both kinds occur on one term<br/>except at finitely many heights"]
    C34H -.-> C34A["Parked · Exclude all remaining primitive<br/>three-power points on the mixed equations"]
    B -->|Test all mixed coefficient assignments| C34M["Every failure puts distinct prime exponents<br/>on the even term and the odd multiple of three"]
    C34T --> C34M
    C34M -.-> C34A
    C34M --> C34J["Three signed equations are excluded<br/>at every height"]
    C34J -.-> C34A
    CBQ -.-> PQL["Parked · Bound the largest exponent<br/>from the two forced primes"]
    KFO -.-> PQL
    CBQ -->|Both companions are cubes outside 2 and 3| PQB["The least cube witness gives<br/>an effective exponent bound"]
    M -->|Two global powers and fixed witnesses| PQD["Both trace degrees can grow<br/>on every matching form"]
    B -->|Two odd squares at least height| OSB["The even base has at least<br/>two distinct odd prime divisors"]
    OSB -.-> OSQ["Parked · Exclude two odd squares<br/>for the remaining even bases"]
    C34R -.-> C34["Parked · Force one prime to survive<br/>both power removals at every height"]
    LPH --> LDC["Retired · Full precision at 2 and the real sizes<br/>allow near sums with unbounded exponent ratio"]
    LPM -->|The same examples pass the size estimates| LDC
    FX -.-> FA["Parked · Force a divisor by excluding<br/>every smooth trace-two fibre at a short prime"]
    WF --> RC["Retired · Force this divisor by<br/>companion-power reciprocity"]
    B --> CG["The four-point factor has good reduction<br/>away from the signature primes and 2"]
    CG --> RG["Retired · Recover the parameter from varying<br/>rank-two polarized moduli over Q"]
    DA -.-> DP["Parked · Exclude the remaining cases<br/>where p is the only odd witness"]
    classDef active fill:#d9f4e9,stroke:#24624c,color:#123c2f,stroke-width:3px
    class CBD active
    click B href "Beal.lean"
    click SC href "#a-smaller-sum-in-the-same-square-classes"
    click SM href "#minimum-height-conic-descent"
    click CS href "#fixed-primes-in-the-cube-free-and-squarefree-parts"
    click BM href "#finite-brauer-conditions"
    click U href "#the-cubic-point-from-the-three-terms"
    click D href "#rational-halving-at-least-height"
    click Q href "#fourth-powers-and-repeated-exponents"
    click M href "#the-frey-discriminant-at-odd-base-primes"
    click EQ href "#frey-subgroups-and-marked-halves"
    click FI href "#full-mod-3-image"
    click CF href "#conductor-of-the-marked-extension"
    click TR href "#the-three-roots-in-the-marked-class-group"
    click KI href "#ramification-at-the-third-exponent"
    click KN href "#nontrivial-radicals-at-the-largest-exponent"
    click KT href "#weighted-product-at-a-repeated-exponent"
    click KC href "#combining-two-ramified-orderings"
    click KO href "#exponent-bound-for-an-unramified-product"
    click RS href "#selecting-an-exponent-by-finite-prime-tests"
    click KH href "#a-height-bound-for-trivial-radicals"
    click CU href "#excluded-cube-free-products"
    click RI href "#irreducible-three-torsion-at-least-height"
    click SQ href "#rational-two-isogeny-endpoints"
    click IS href "#isogeny-descent-for-an-even-cube-or-power-of-two"
    click IT href "#complete-rational-isogeny-test"
    click WR href "#height-from-the-product-of-derivative-sizes"
    click K href "#the-even-exponent-in-the-modular-degree"
    click W href "#modular-degree-for-fixed-outside-exponents"
    click I href "#bounded-trace-degree"
    click Y href "#a-uniform-upper-bound-on-trace-degree"
    click Z href "#one-deep-congruence-from-the-modular-degree"
    click O href "#a-degree-bound-from-a-fixed-set-of-primes"
    click L href "#finiteness-for-rational-halves"
    click V href "#even-class-number-at-large-exponents"
    click N href "#finite-prime-detection"
    click T href "#the-two-boundary-forms-at-the-forced-prime-2"
    click C href "#an-even-exponent-bound-with-an-outside-cube"
    click X href "#a-bound-with-crossed-outside-primes"
    click R href "#modular-reference-for-every-even-base"
    click G href "#both-outside-primes-divide-the-even-base"
    click EB href "#superelliptic-estimate-for-the-even-base"
    click E href "#finiteness-with-an-elliptic-quotient"
    click J href "#forcing-an-elliptic-quotient"
    click A href "research/records/height-bound-for-three-exact-powers.json"
    click RP href "#radical-margin-by-signature"
    click RD href "#uniform-radical-margin"
    click SU href "#power-s-unit-height-comparison"
    click CT href "#counting-primitive-equalities-by-height"
    click CA href "#forcing-many-primitive-equalities"
    click PS href "#polynomial-substitutions-from-one-equality"
    click FS href "#opposite-signs-at-the-full-level"
    click FC href "#same-sign-full-level-congruences"
    click SW href "#witnesses-for-all-three-exponents"
    click EW href "#the-witness-at-the-even-exponent"
    click FX href "#exact-traces-at-possible-base-divisors"
    click FA href "#forcing-by-smooth-fibre-exclusion"
    click FJ href "#two-frobenius-traces-at-one-prime"
    click JB href "#small-prime-for-the-two-traces"
    click FD href "#the-marked-fermat-cubic-denominator"
    click FR href "#the-natural-index-three-on-the-fermat-cubic"
    click HR href "#the-radical-at-a-rational-half"
    click TC href "#two-cubes-and-rational-halving"
    click QR href "#the-norms-of-the-four-halves"
    click QN href "#the-radical-bound-from-four-norms"
    click HB href "#height-from-the-primes-of-any-one-base"
    click PG href "#prime-growth-in-each-base"
    click RW href "#retained-primes-from-the-cube-bases"
    click MF href "#mod-three-at-a-forced-cube-base-prime"
    click CAT href "#the-joint-root-degree-and-height"
    click CDG href "#unrestricted-height-from-one-base"
    click LPM href "#large-prime-powers-in-each-term"
    click LWR href "#retained-primes-from-large-exponent-products"
    click LPH href "#height-and-the-two-smallest-exponents"
    click LDC href "#full-precision-at-two-and-the-real-sizes"
    click JMD href "#joint-divisor-of-the-modular-degree"
    click JMS href "#size-of-the-modular-degree-divisor"
    click CDR href "#short-root-transfer-at-the-cubic-denominator"
    click CDT href "#a-detecting-prime-for-a-repeated-exponent"
    click LCG href "#largest-exponents-at-near-equal-summands"
    click LCL href "#linear-bound-with-growing-exponent-remainder"
    click FINV href "#height-at-a-bounded-inverse-denominator"
    click FINQ href "#bounded-inverse-with-independent-exponents"
    click CIN href "#ramification-after-adjoining-the-three-power-roots"
    click GKL href "#generic-isogeny-descent-on-the-cubic"
    click KFW href "#a-prime-survives-fourth-powers"
    click KFI href "#ramification-on-the-frey-eight-torsion"
    click KHC href "#height-from-the-fourth-power-factors"
    click KFH href "#effective-height-from-the-surviving-primes-alone"
    click KFO href "#a-fourth-power-witness-on-an-odd-term"
    click KQC href "#the-real-quadratic-field-from-the-odd-terms"
    click KRC href "#where-a-ramified-prime-survives-level-lowering"
    click KRJ href "#a-common-prime-in-every-least-counterexample"
    click CBF href "#finiteness-at-a-fixed-cube-free-product"
    click CBR href "#cube-free-product-2540"
    click CBD href "#current-direction"
    click CBS href "#cube-free-parts-supported-on-two-and-three"
    click CBQ href "#a-prime-beyond-three-in-every-cube-free-product"
    click C2L href "#local-comparisons-at-two-fixed-cube-free-parts"
    click C2G href "#global-match-on-a-target-prime-to-six-and-its-exponent"
    click C2P href "#a-target-exponent-dividing-its-own-base"
    click C2E href "#the-weil-pairing-at-the-unique-even-term"
    click C2S href "#an-exponent-bound-from-the-even-term-pairing"
    click C2F href "#finiteness-from-the-coefficient-primes-alone"
    click C2I href "#the-root-criterion-for-the-cubic-factor"
    click C2N href "#a-root-for-every-large-target-exponent"
    click C3R href "#retained-companion-primes-at-a-target-divisible-by-three"
    click C3P href "#an-exponent-bound-from-the-two-coefficients-alone"
    click C34R href "#a-common-prime-from-the-radical"
    click C34T href "#both-kinds-of-prime-on-a-two-cube-target"
    click C34H href "#cubes-and-fourth-powers-outside-a-finite-prime-set"
    click C34M href "#mixed-power-assignments"
    click C34 href "#one-prime-for-both-power-tests-at-every-height"
    click C34A href "#same-term-exceptions"
    click C34J href "#three-mixed-equations-excluded-at-every-height"
    click PQL href "#two-witness-exponent-bound"
    click PQB href "#exponent-bounds-at-the-least-witnesses"
    click PQD href "#trace-degrees-at-fixed-witnesses"
    click C2H href "#a-small-term-bounds-the-cubic-target-exponent"
    click C2U href "#the-cubic-unit-bound-for-terms-of-similar-size"
    click CBM href "#even-cube-free-products-excluded-by-the-matrix"
    click CBH href "#an-effective-height-for-every-cube-free-product"
    click OSB href "#two-odd-primes-in-the-even-base"
    click OSQ href "#excluding-two-odd-squares"
    click P href "#the-common-lift-modulo-p-squared"
    click H href "FullConjecture.md#a-height-estimate-that-would-suffice"
    click HC href "#height-from-three-prime-supports"
    click F href "#height-and-radical"
    click CP href "#new-primes-in-cohns-doubling-factors"
    click FI5 href "#full-residual-image-at-every-prime-at-least-five"
    click DA href "#an-odd-prime-away-from-the-largest-exponent"
    click WF href "#prime-divisors-excluded-from-the-designated-base"
    click PF href "#forcing-a-forbidden-base-divisor"
    click RC href "#companion-reciprocity-for-forbidden-divisors"
    click CG href "#signature-only-good-reduction"
    click RG href "#rank-two-inertia-at-rational-cusps"
    click DP href "#the-exponent-as-sole-odd-witness"
    click FO href "#the-frey-division-field-intersection"
    click FT href "#a-base-exclusion-from-the-intersection"
    click CH href "#the-height-bound-on-nitajs-cubic"
```

<a name="results"></a>

## Route status

Each route links to its hypotheses and evidence. The [full results catalogue](Results.md) includes the proof chains and computational certificates.

<details>
<summary><strong>Established</strong> · what is proved</summary>

| Route | Result and evidence |
| --- | --- |
| <a name="cube-free-product-2540"></a>Cube-free product 2540 | No primitive equality has $XYH=2540t^3$, at any height or choice of reduced exponents. The four cubics from nonconstant partitions of $2^2,5,127$ have points at every place. The rank-one rational descent puts all three factors on the same term, forcing an excluded even power from two cubes. At other even $n$, the criterion requires a rank bound of one and a sum of two rational cubes whose point passes a reduction test at one good prime. [Proof and certificate](RationalCubePartitions.md#the-certificate-at-2540) · [General criterion](research/records/rank-one-cube-sums-with-constant-rational-assignments.json) |
| <a name="the-weil-pairing-at-the-unique-even-term"></a>The Weil pairing at the unique even term | For an even target $Z^p=ax^3+by^3$ with $p\ge5$ prime, write $h=v_2(au^3+bv^3)$ for the primitive reference parameters $(u,v)$. A reference scaled by $g$ with a pole at 2 matches there exactly when $p\nmid h-4$ and $x/(gu)$ is a dyadic square. Its pairing multiplier then has square class $4-h$ modulo $p$, independent of $v_2(Z)$. [Proof](EvenCubicPairing.md#normalization-and-the-exact-dyadic-test) · [Research record](research/records/dyadic-multiplier-of-a-cubic-comparison.json) |
| <a name="a-target-exponent-dividing-its-own-base"></a>A target exponent dividing its own base | Fix the two cube-free parts $a,b$ other than $(1,1)$ in a primitive signed equality $ax^3+by^3=Z^p$. If $p\ge5$ is prime and divides $Z$, it has a computable upper bound depending only on the primes in $6ab$. This covers every placement and arbitrary additional factors of $Z$. For each fixed pair there are finitely many heights on this branch. [Proof](TwoFreyTargetPrimes.md#two-torsion-on-every-permitted-reference) · [Research record](research/records/bounded-exponent-dividing-the-cubic-target.json) |
| <a name="three-mixed-equations-excluded-at-every-height"></a>Three mixed equations excluded at every height | In a possible failure of the two prime tests, the terms cannot be $2x^3,3y^3,z^4$ in any placement. Their signs give a primitive point of $w^4+3v^3+2u^3=0$ with even $u$ and $\lvert w\rvert>1$. The two rational parameters in the relevant descent branch each make a cube coordinate zero. The classification covers every permitted original exponent. [Proof and source replay](MixedPrimitiveLists.md#the-three-exclusions) · [Research record](research/records/primitive-reductions-of-the-mixed-coefficient-equations.json) |
| <a name="a-small-term-bounds-the-cubic-target-exponent"></a>A small term bounds the cubic target exponent | Fix two coprime cube-free parts $a,b$ other than $(1,1)$ in a primitive signed equality $ax^3+by^3=Z^p$, with $Z>1$ coprime to 3 and prime $p\ge5$. If the smallest absolute term is at most $H^{1-\delta}$ for fixed $0<\delta<1$, the proof gives a computable exponent cutoff and finitely many heights. The maximum height is ineffective. [Size bound](CubicUnitHeights.md#three-archimedean-distances) · [Research record](research/records/logarithmic-sizes-with-two-fixed-cube-free-parts.json) |
| <a name="even-cube-free-products-excluded-by-the-matrix"></a>Even cube-free products excluded by the matrix | Write $XYH=nt^3$ with $n$ cube-free. A cubic residue matrix computed from $n$ restricts which term can contain each prime. For even $n$, if only constant assignments survive, the other two terms must be cubes and the even target is impossible. This excludes an infinite family at every height, with arbitrarily many prime divisors and all exponents free. [Proof and examples](FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation) · [Research record](research/records/even-cube-free-products-with-only-constant-assignments.json) |
| <a name="two-odd-primes-in-the-even-base"></a>Two odd squares force two odd prime divisors | In a least-height counterexample with two odd squares, at least two distinct odd primes divide the even base. If the even term is a square or a cube, this holds at every height. For a cube one of the primes is 3. A separate descent works with arbitrarily many prime divisors when the even base is $2Z^{e-1}$, its exponent is $e\ge4$ and the odd squares carry odd prime exponents. [Proof](OddSquareNeighbors.md) · [Even-base record](research/records/two-odd-primes-in-the-even-base-of-an-odd-square-equality.json) · [Descent record](research/records/descent-from-twice-the-even-half.json) |
| <a name="exponent-bounds-at-the-least-witnesses"></a>Exponent bounds at the least witnesses | If both companions of a term of largest exponent $P$ are cubes outside 2 and 3, the least cube witness $q\ge5$ bounds $P$ effectively even when all the original labels vary. With a square and a cube as companions, any prime $t\ge5$ on the target gives $P\le(1+\sqrt t)^2$. [Bounds and placements](TwoWitnessExponents.md#when-the-companions-put-a-bound-on-the-target) · [Research record](research/records/largest-exponent-with-cubic-or-quartic-companions.json) |
| <a name="trace-degrees-at-fixed-witnesses"></a>Trace degrees at two fixed primes | Primitive sums with two exact powers can keep both least primes fixed while every matching form has growing trace degrees at both. The third term is locally a power at every prime through the larger witness and has multiplicity one at a prime farther out. [Construction](TwoWitnessExponents.md#fixed-least-witnesses-and-unbounded-trace-degrees) · [Research record](research/records/unbounded-trace-degrees-at-two-fixed-witnesses.json) |
| <a name="mixed-power-assignments"></a>When no term passes both tests | The odd term coprime to 6 is the only genuine cube or fourth power. The even term and the odd multiple of 3 have distinct prime exponents. The proof uses the fact that a primitive signed equation $u^4+v^3=c^p$ in nonunit powers forces $\gcd(c,6)=1$ for every prime $p\ge5$. [Proof](MixedPowerAssignments.md) · [Inventory record](research/records/mixed-power-assignments-on-three-primitive-terms.json) · [Target record](research/records/target-coprime-to-six-for-a-cube-and-a-fourth.json) |
| <a name="cubes-and-fourth-powers-outside-a-finite-prime-set"></a>Cubes and fourth powers outside a finite prime set | Fix a finite set of primes containing 2 and 3. Only finitely many primitive heights allow each term to be a cube or a fourth power away from that set. Thus in any unbounded sequence lacking a common prime, two distinct primes of the two kinds must grow on the same term. [Proof](CommonPowerFreePrimes.md#what-must-grow-on-one-term) · [Research record](research/records/finiteness-with-cubes-or-fourths-outside-fixed-primes.json) |
| <a name="a-common-prime-from-the-radical"></a>A common prime from the radical | If at most one term is cube-labelled and $R^{11}\ge H^7$, some prime at least five has multiplicity divisible by neither three nor four. Under $R^{156}\ge H^{103}$ the proof gives a prime of multiplicity one in each base with label at least five at $(3,5,7)$ and $(3,4,11)$. [Proof and two-cube size condition](CommonPowerFreePrimes.md#a-size-test-on-the-actual-bases) · [Research record](research/records/common-power-free-prime-from-the-radical.json) |
| <a name="both-kinds-of-prime-on-a-two-cube-target"></a>Both kinds of prime on a two-cube target | In any primitive signed $x^3+y^3=c^p$ with prime $p\ge5$ and nonunit bases, the target base $c$ has both kinds of prime outside 2 and 3. If the two sets are disjoint on $c$, distinct $q,\ell\ge(\sqrt p-1)^2$ satisfy $q^4\ell^3\mid c$. [Proof](CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) · [Research record](research/records/a-fourth-power-free-prime-on-the-two-cube-target.json) |
| <a name="retained-companion-primes-at-a-target-divisible-by-three"></a>Retained companion primes at a target divisible by three | For fixed coprime cube-free $a,b$ other than $(1,1)$ and $3\mid Z$ in $ax^3+by^3=Z^p$, a bound on the primes retained from $xy$ gives a computable bound on $p$ and finite heights. For $p$ outside a density-zero set depending on $a,b$, every retained prime is different from $p$. [Exponent bound](CubicTargetAtThree.md#an-effective-bound-from-the-retained-companion-primes) · [Moving-prime test](CubicTargetAtThree.md#when-the-residual-prime-divides-a-companion) · [Research record](research/records/classical-level-bound-at-a-target-divisible-by-three.json) |
| <a name="the-root-criterion-for-the-cubic-factor"></a>The root criterion for the cubic factor | For the primitive cubic norm with $p>3$ and $(a,b)\ne(1,1)$, divisibility of $Z$ by 3 gives two valuations indivisible by $p$. Otherwise an ideal class and one unit exponent decide whether the root exists. When $p$ is prime to the class number, only the unit exponent remains. [Proof](CubicNormFactor.md#the-complete-obstruction) · [Criterion record](research/records/ideal-and-unit-criterion-for-the-cubic-factor.json) · [Limits of the companion tests](research/records/nonzero-unit-compatible-at-the-companion-primes.json) |
| <a name="local-comparisons-at-two-fixed-cube-free-parts"></a>Local comparisons at two fixed cube-free parts | For infinitely many pairs $a,b$, two powers with independently chosen prime exponents pass the local torsion comparisons at every prime dividing $6ab$ for arbitrarily large target labels. A prime of valuation one prevents the third term from being that power. For a genuine target $Z^p$ with $p>163$, a divisor 2 or 3 of $Z$ rules out every comparison curve with integral $j$ at that divisor. [Construction](FixedCompanionCubes.md#a-nonaxis-rational-comparison) · [Small-prime exclusion](FixedCompanionCubes.md#unit-coefficients-and-the-finiteness-gap) · [Research record](research/records/nonaxis-comparison-at-two-fixed-cube-free-parts.json) |
| <a name="a-prime-beyond-three-in-every-cube-free-product"></a>A prime beyond three in every cube-free product | Every primitive three-power equality has a prime $q\ge5$ with $3\nmid v_q(XYH)$. It belongs to a term of exponent greater than three. The modular trace bound there depends on $q$ and the other two cube-free parts. [Proof and scope](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) · [Research record](research/records/prime-beyond-three-in-the-cube-free-product.json) |
| <a name="finiteness-at-a-fixed-cube-free-product"></a>Finiteness at a fixed cube-free product | For every fixed cube-free $n$, only finitely many primitive three-power triples have $XYH=nt^3$. One exponent from the equality has an effective bound in terms of $n$. Fixed-exponent finiteness then applies. The resulting finite sets can still contain a counterexample. [Proof and hypotheses](CubicSupport.md#finiteness-at-fixed-cube-free-product) · [Research record](research/records/finiteness-at-fixed-cube-free-product.json) |
| <a name="cube-free-parts-supported-on-two-and-three"></a>Cube-free parts supported on two and three | Among the nine possibilities for $n=2^i3^j$, $0\le i,j\le2$, the rank and denominator tests leave only the split coefficients $(1,2,3)$ and $(1,4,3)$. The power on the term divisible by 3 eliminates both modulo 9. The marked-point computation also excludes simultaneous positive denominator depths at 2 and 3. [Classification](CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three) · [Exact joint depths](CubicSupport.md#the-two-denominators-on-the-same-marked-curve) · [Denominator record](research/records/joint-denominator-depths-at-six-and-twelve.json) |
| <a name="where-a-ramified-prime-survives-level-lowering"></a>Where a ramified prime survives level lowering | Put $R=\operatorname{rad}(ABC)$. On $H^{103}\le R^{156}$ a common prime exists in every surviving placement except an even cube with odd labels $4,11$. Without this radical condition, three distinct prime labels $5\le e_1<e_2<e_3$ suffice when $\log H<e_1e_2\log e_3$. These give a prime for the divisor test. Its forbidden set must still meet the base carrying the chosen exponent. [Proof and bounds](FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) · [Research record](research/records/ramified-retained-primes-on-the-radical-exceptions.json) |
| <a name="a-fourth-power-witness-on-an-odd-term"></a>A fourth-power witness on an odd term | If the even term of a positive primitive sum is a perfect power divisible by eight, one of the odd terms has a prime $\ell\ge5$ with multiplicity indivisible by four, except in $1+8=9$. Thus a Beal counterexample cannot confine all such primes to the even term. [Arithmetic proof](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) · [Research record](research/records/fourth-power-witness-on-an-odd-term.json) |
| <a name="the-real-quadratic-field-from-the-odd-terms"></a>The real quadratic field from the odd terms | Let $M$ be the product of the two odd terms. For nonsquare $M$ the field $\mathbb Q(\sqrt M)$ lies in the 4-division field. For square $M$ the field $\mathbb Q(\sqrt[4]{M})$ lies in the 8-division field and ramifies at a prime unramified at level four. In both cases the field is quadratic, ramifies at a prime $\ell\ge5$ on an odd term, and intersects the 3-division field in $\mathbb Q$. [Field construction](FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) · [Research record](research/records/quadratic-ramification-at-a-forced-fourth-power-prime.json) |
| <a name="height-from-the-fourth-power-factors"></a>Height from the fourth-power factors | Suppose every prime left after removing fourth powers from $XYH$ is at most $B_0$, with $B_0\ge5$. Write the part of each term supported at primes above $B_0$ as $w_T^4$. For $m=\min_T w_T$ there are computable $K,D$ depending only on $B_0$ with $m^4\le H\le K m^D$. If even one term uses only primes up to $B_0$, then $H\le K$. [Proof and hypotheses](FreyDivisionFields.md#height-from-one-fourth-power-factor) · [Research record](research/records/quartic-height-from-one-outside-fourth-power-factor.json) |
| <a name="a-prime-survives-fourth-powers"></a>A prime survives fourth powers | In every primitive three-power equality $X+Y=H$, some prime $\ell\ge5$ divides $XYH$ with multiplicity indivisible by four. It divides exactly one term, whose label is an odd prime. The proof eliminates all 100 ways to assign fourth-power remainders at 2 and 3 when no larger prime survives. [Proof and sources](FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) |
| <a name="ramification-on-the-frey-eight-torsion"></a>Ramification on the Frey eight-torsion | At the forced prime let $m=v_\ell(XYH)$. The Frey curve has multiplicative reduction with minimal discriminant valuation $2m$. Inertia on its $8$-torsion has order $4/\gcd(4,m)$, hence order four for odd $m$ and order two for $m\equiv2\bmod4$. [Tate calculation and hypotheses](FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) |
| <a name="ramification-after-adjoining-the-three-power-roots"></a>Ramification after adjoining the three power roots | Over $\overline{\mathbb Q}$ on the cone $ax^3+by^3=cz^3$, at a zero of a coordinate with root degree $d$, the inertia subgroup has order $d/\gcd(d,3)$ and fixes the other two roots. The three subgroups generate the whole Galois group, even for repeated degrees. [Proof for all positive root degrees](CubicSupport.md#isogeny-lifts-from-the-three-power-roots) |
| <a name="height-at-a-bounded-inverse-denominator"></a>Height at a bounded inverse denominator | Let $q$ be the least positive integer with $qX\equiv\pm1\bmod H$. For $q\le Q$, if any term is a $k$-th power with $2\le k\le E$, then $H\le F(Q,E)$ explicitly. If two terms share any $k\ge2$, then $k\le(5040\max(1,\log q))^2$, giving a height cutoff depending only on $Q$. Both tests use the actual terms, including extra powers in the bases. The finite ranges are unsearched. [Proof and constants](ThreePowers.md#height-from-the-least-inverse-denominator) · [Shared powers](ThreePowers.md#when-two-terms-share-a-power-exponent) |
| <a name="largest-exponents-at-near-equal-summands"></a>Largest exponents at near-equal summands | Put $L=\log H$ and order the labels $e_1\le e_2\le e_3$. If the summands differ by at most $H^{1-\varepsilon}$, their own exponent product satisfies $rs\le10^9\varepsilon^{-2}L$, and $e_2e_3\le10^{12}\varepsilon^{-2}(1+\log e_2)L$ in every placement. The bound is linear in $L$ when a largest pair has bounded exponent remainder, any label repeats, or any base is a power of two. [Proof and constants](ThreePowers.md#the-two-largest-exponents-near-equal-summands) |
| <a name="a-detecting-prime-for-a-repeated-exponent"></a>A detecting prime for a repeated exponent | If two distinct terms in a primitive sum $X+Y=H$ are $p$-th powers for a prime $p\ge5$, their integer roots give an element of order $p$ modulo some prime $q\mid X^2+XY+Y^2$ with $3p\mid q-1$. The equation supplies this prime even if $p$ itself divides the denominator. [Proof of detection](FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) |
| <a name="joint-divisor-of-the-modular-degree"></a>Joint divisor of the modular degree | Write $m_\ell=v_\ell(XYH)$. For any positive primitive sum with $8\mid XYH$, the part prime to six of the product of the $m_\ell$ over odd primes dividing $XYH$ divides the classical optimal Frey modular degree. This includes contributions from every base carrying a prime label $p\ge5$, including repeated labels. [Proof, size and scope](Results.md#all-prime-labels-in-one-modular-degree) |
| <a name="height-and-the-two-smallest-exponents"></a>Height and the two smallest exponents | With $L=\log H$ and $\beta$ the multiplicity of 2 in the even base $w$, every primitive equality satisfies $\beta(e_1e_2)^{3/2}<6{,}000{,}000L^2(1+\log L)$. A linear bound holds at unequal odd-base depths and when the common available depth is at least $\log(w)/\beta$. [Bounds, scope and verification](Results.md#height-and-the-product-of-the-two-smallest-exponents) |
| <a name="retained-primes-from-large-exponent-products"></a>Retained primes from large exponent products | Choose a prime exponent $p\ge5$ and let $h$ be the smallest different exponent. A companion supplies an odd retained prime if $ph\ge 10{,}000\log H$, or if $p$ occurs twice and $ph\log p\ge\log H$. For sufficiently large $ph/\log H$, these primes in one companion account for almost all of $\log H$ when counted with multiplicity. [Proof and thresholds](Results.md#retained-primes-from-large-exponent-products) |
| <a name="large-prime-powers-in-each-term"></a>Large prime powers in each term | For any term, let $T$ be the product of the companion exponents divided by $\log H$. Above an effective threshold, its prime-power factors at primes greater than $T^{1/4}$ have product at least $H^{1-\varepsilon}$. When all three ratios qualify, the conclusion holds in every term at a common cutoff, with disjoint prime supports. [Proof and threshold](Results.md#large-prime-powers-when-the-companion-exponents-vary) |
| <a name="the-joint-root-degree-and-height"></a>The joint root degree and height | A bound on the primes of one base gives a height cutoff when its two normalized roots have bounded joint degree. If both companion exponents equal an odd prime, the equation forces a larger prime in the chosen base. This also gives a cutoff for equal companions in any placement. [Theorems and evidence](Results.md#height-from-one-base-when-both-companion-exponents-vary) |
| <a name="retained-primes-from-the-cube-bases"></a>Retained primes from the cube bases | On every radical exception, primes occurring once in each cube-labelled base and away from $6rsu$ have product greater than $H^{1/10}$. Each supplies the retained prime for the comparison at the largest exponent. The largest of them divided by that exponent tends to infinity with $H$. [Proof, height floor and research record](Results.md#the-radical-exceptions-supply-a-retained-frey-prime) |
| <a name="prime-growth-in-each-base"></a>Prime growth in each base | Whenever $H^{103}\le R^{156}$, each largest base prime $P$ exceeds $c\,\log_2 H\,\log_3 H/\log_4 H$ for every fixed $0<c<1/2$ above an effective threshold. Here $\log_j$ is the $j$-fold natural logarithm. If either companion label exceeds three, $P>(\log H)/14$ at every height. [Proof, stronger bounds and research record](Results.md#how-quickly-the-largest-prime-in-each-base-must-grow) |
| <a name="height-from-the-primes-of-any-one-base"></a>Height from the primes of any one base | On every primitive equality with $H^{103}\le R^{156}$, a prime cutoff on any one base gives an explicit height cutoff. If either companion label exceeds three, $H<\operatorname{rad}(U)^{13}$. A bound on the median label also gives a cutoff from one base at any radical. [Proof and two research records](Results.md#height-from-one-base-on-the-radical-exceptions) |
| <a name="the-norms-of-the-four-halves"></a>The norms of the four halves | With no rational half the normalized coordinate ideals have norms $X^2,Y^2,H^2$. For a prime $\ell>3$ of multiplicity prime to three, the two primes above it each have residue degree one. Their contribution explains the loss on returning to the rational radical. [Proof and exact local factors](Results.md#the-radical-at-the-four-conjugate-halves) |
| <a name="the-radical-at-a-rational-half"></a>The radical at a rational half | For every least-height primitive equality with a rational half, $R^{105}<2^{60}3^{18}H^{53}$ and $R^{35}<H^{22}$. The published height floor gives $R^{840}<H^{433}$. Any least counterexample failing $R^{156}<H^{103}$ must have full Frey mod-3 image. [Proof, surviving cases and verification](Results.md#the-radical-on-the-rational-half-branch) |
| <a name="two-cubes-and-rational-halving"></a>Two cubes and rational halving | If two terms are cubes, the unique even term is a cube of 2-adic valuation three. A rational half requires the even term to have valuation at least five. Thus this entire family has full Frey mod-3 image at any height. [Parity theorem and its application](HalfRadical.md#two-cube-terms-at-any-height) · [Research record](research/records/two-cube-terms-exclude-a-rational-half.json) |
| <a name="the-marked-fermat-cubic-denominator"></a>The marked denominator on the Fermat cubic | All three translates give the same denominator. It contains a factor greater than one coprime to all three terms. A translate lifts through the dual isogeny exactly when two of the terms are cubes. [Formula, lift and verification](Results.md#the-denominator-on-the-fermat-cubic) |
| <a name="two-frobenius-traces-at-one-prime"></a>Two Frobenius traces at one prime | For fixed distinct outside primes $d,e\ge7$ and sufficiently large even-term exponent $p$, splitting of the Euler units gives a good trace congruence modulo $p^2$. For the actual classical curve the contrary trace prescription is compatible at a positive-density set of primes. The Weil inequality needs $q<(p^2-p+4)^2/16$. [Proof, bound and controls](Results.md#the-size-limit-for-comparing-two-traces-at-one-prime) |
| <a name="the-witness-at-the-even-exponent"></a>The witness at the even exponent | For each fixed pair of distinct primes $d,e\ge7$, every primitive signed $a^d+c^e=B^p$ with $B$ even and $p$ sufficiently large has an odd prime $\ell\ne p$ of multiplicity indivisible by $p$ on an outside term. This includes Wieferich $p$ and unrestricted base multiplicities. [Counting argument and scope](Results.md#a-distinct-witness-at-the-even-exponent) |
| <a name="exact-traces-at-possible-base-divisors"></a>Exact traces at possible base divisors | For fixed distinct primes $d,e\ge7$ and sufficiently large even-term exponent $p$, an eligible short prime $q\equiv1\pmod p$ divides neither outside base. If it also misses $B$, the smooth Euler factor is isogenous to a power of an ordinary elliptic curve of known trace. Splitting of the specified units forces $q$ into $B$. [Eligibility, criterion and certificate](Results.md#exact-traces-at-possible-divisors-of-the-even-base) |
| <a name="witnesses-for-all-three-exponents"></a>Witnesses for all three exponents | Suppose some label is a prime at least five. At any height, if each such prime is its own only odd witness, one label must be Wieferich to base two. In the mixed case the even label must be Wieferich and satisfy two reciprocal congruences with each non-Wieferich label. Through 1093 the only possible failure has 1093 once on an odd term and labels 3 or 4 on the other two. [Theorem and scope](Results.md#witnesses-for-all-three-exponents) |
| <a name="opposite-signs-at-the-full-level"></a>Opposite signs at the Frey curve’s level | Suppose a prime $q\ge5$ outside the conductor divides a full-level congruence index. At every multiplicative prime $\ell$ where the two forms have opposite signs, $q$ divides both $\ell+1$ and $v_\ell(\Delta_{\min})$. This applies across all reduced signatures. [Proof](FullLevelFreyCongruences.md#the-condition-at-a-retained-prime) |
| <a name="counting-primitive-equalities-by-height"></a>Counting primitive equalities by height | For every $\varepsilon>0$, at most $C_\varepsilon T^\varepsilon$ distinct primitive term triples have height at most $T$, across all exponents and bases. The written proof gives a procedure for the constant. The bound permits isolated counterexamples and sparse infinite sets. Yi Yu's preprint obtained the growth rate for the broader Fermat–Catalan problem. [Proof and scope](PrimitiveEqualityCount.md) · [Yu's preprint](https://doi.org/10.5281/zenodo.24700489) |
| <a name="radical-margin-by-signature"></a>Radical bound by exponent triple | Every reduced signature outside $(3,5,7)$, $(3,4,11)$ and the indicated two-cube family satisfies $R^{156}<H^{103}$. The first prime label in the two-cube family is $1\,000\,000\,009$. It passes the exponent tests. The existence of a corresponding equality remains open. [Partition, hypotheses and verification](ReciprocalRadical.md#the-partition) |
| <a name="height-from-three-prime-supports"></a>Height from the primes of all three bases | Let $R=\operatorname{rad}(ABC)$ and $V=(1+r)^{\omega(A)}(1+s)^{\omega(B)}(1+u)^{\omega(C)}$. For fixed $m,\eta>0$, the conditions $\omega(R)\le m$ and $V\ge R^{1+\eta}$ bound the height effectively in terms of $m,\eta$. The prime divisors, multiplicities and all three exponents may vary. With arbitrarily many primes, $V\ge R^{8/3+\eta}$ also gives finiteness. [Proof, remaining range and checks](Results.md#height-from-the-prime-factors-of-all-three-terms) |
| <a name="prime-divisors-excluded-from-the-designated-base"></a>Prime divisors excluded from the designated base | An odd witness $\ell\ne p$ gives a positive-density set of primes that cannot divide the base of the chosen $p$th power. The result allows varying exponents, levels and other prime divisors. The set depends on the two extracted coefficients, $p$ and $\ell$. [Theorem and scope](Results.md#prime-divisors-excluded-from-the-designated-base) · [Proof and example](FreyWitnessFrobenius.md) |
| <a name="an-odd-prime-away-from-the-largest-exponent"></a>An odd prime away from the largest exponent | Let $5\le p<350$ be the largest reduced exponent. If $p\equiv3,5\pmod8$ or $p\mid v_2(XYH)$, some odd prime $\ell\ne p$ has multiplicity indivisible by $p$ in $XYH$. This holds at every height with arbitrary odd prime divisors. Explicit class-number and Bernoulli conditions extend the tests to larger $p$. [Theorem and scope](Results.md#an-odd-prime-away-from-the-largest-exponent) · [Proof](DiagonalFreyPrime.md) |
| <a name="full-residual-image-at-every-prime-at-least-five"></a>Full residual image at every prime at least five | For any primitive positive sum with $8\mid XYH$, the classical Frey curve has full $\mathrm{GL}_2(\mathbb F_p)$ image for every prime $p\ge5$. An odd prime in $XYH$ has multiplicity indivisible by $p$. It supplies a transvection even if it equals $p$. This excludes every classical CM comparison form. [Proof and scope](Results.md#full-galois-image-for-the-classical-frey-curve) |
| <a name="the-frey-division-field-intersection"></a>The Frey division-field intersection | The division fields at distinct odd prime levels are jointly linearly disjoint. For a least counterexample with largest exponent $p$ and remaining coprime labels of lcm $4t$, the common field is quadratic exactly when a base carrying an odd exponent is $pz^2$ or $ptz^2$. Otherwise it is rational. [Criterion, including the case at 3](Results.md#the-intersection-of-the-frey-division-fields) |
| <a name="new-primes-in-cohns-doubling-factors"></a>New primes in Cohn’s doubling factors | On Nitaj’s orbit the proposed height bound at step $n+1$ forces $H_n^{13}\le2^{192}Q_n^7$. Here $Q_n$ is the product of new odd primes appearing exactly once in the doubling factors. A fixed elliptic point has one of two specified reduction orders at each such prime. Distinct steps give disjoint sets of primes. [Theorem, orders and checks](Results.md#prime-divisors-required-by-the-wider-height-estimate) |
| <a name="exponent-bound-for-an-unramified-product"></a>Exponent bound for an unramified product | With three distinct odd prime exponents, no exponent dividing another base and no base a power of either other exponent, a product unramified above a designated $p$ can use companion degree $r$ only if $p>r(r-1)/2$. If the largest exponent is below $m(m-1)/2$, with $m$ the smallest, none of the three designations can supply a nontrivial such product. [Selection bound and hypotheses](Results.md#testing-all-three-choices-of-exponent) |
| <a name="weighted-product-at-a-repeated-exponent"></a>Weighted product at a repeated exponent | For $A^p+b^p=\pm C^s$ with $s<p$, exact tests at the cyclotomic cofactor and at $p$ decide when the product gives an everywhere-unramified degree-$p$ extension split over $pAbC$. A nonzero finite dilogarithm in the all-unit case forces a prime divisor of $C$ congruent to one modulo $p$ whose multiplicity is indivisible by $p$. [Criteria, proof and examples](Results.md#an-unramified-extension-at-a-repeated-largest-exponent) |
| <a name="nontrivial-radicals-at-the-largest-exponent"></a>Nontrivial radicals at the largest exponent | For $r,s<p$ with $r>2\lfloor p/r\rfloor+1$ and $p^2\nmid AC$, some specified factor in the two orderings has nonzero class modulo roots of unity and $p$th powers. For a tie $r=p$, every factor in that ordering has nonzero class when $s\,v_p(C)\le p$. [Nontriviality theorem and surviving cases](Results.md#specified-radicals-at-the-largest-exponent) |
| <a name="a-height-bound-for-trivial-radicals"></a>A height bound for trivial radicals | Suppose $p\mid C$, $k=v_p(C)$, $r<p-1$, and $\max(A^r,C^s)\le p^{2sk}$. If the factors all have trivial class in this ordering, then $p<256r^2$ and $H<2(256r^2)^{8r}$. For $p\ge7$ and $sk\ge2r$, triviality is already impossible in this range. [Height proof and hypotheses](PowerRadicals.md#the-global-restriction-at-a-deeply-divisible-outside-base) |
| <a name="ramification-at-the-third-exponent"></a>Ramification at the third exponent | At $\ell\mid W$ away from $rp$, adjoining the specified radicals gives inertia order $p/\gcd(p,v_\ell(W))$. It is one for $W=B^p$ and is $p$ at a prime of multiplicity one in the two-power examples. The global classes can still be trivial. [Factors and exact hypotheses](Results.md#ramification-at-the-proposed-third-exponent) |
| <a name="excluded-cube-free-products"></a>Excluded cube-free products | For infinitely many explicit cube-free integers $n$, no primitive positive $X+Y=H$ satisfies $XYH=nt^3$ and $v_2(XYH)=3$. For Beal this excludes an even cube with base twice an odd integer in these classes for all choices of the odd exponents. [Family and unit proof](Results.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes) |
| <a name="conductor-of-the-marked-extension"></a>Conductor of the marked extension | With full mod-3 image, the quadratic extension is everywhere unramified exactly when $v_2(XYH)\ge4$ and $3\mid XYH$. Its conductor gives the exact discriminant of the quartic field of a Frey subgroup. [Local behavior, class group restrictions and field discriminant](Results.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes) |
| <a name="frey-subgroups-and-marked-halves"></a>Frey subgroups and marked halves | For every primitive positive equality $X+Y=H$, the four order-three subgroups of the Frey curve correspond to the four halves of the marked point. The explicit inverse maps preserve each individual field of definition. [Four-point theorem and proof](Results.md#the-four-halves-determine-the-frey-mod-3-image) |
| <a name="full-mod-3-image"></a>Full mod-3 image | For a Beal equality without a rational half, the Frey curve has full $\mathrm{GL}_2(\mathbb F_3)$ image. This is forced by a repeated prime exponent at least five at any height, and by any fourth power, an even cube or an even power of two at least height. With a rational half the projective image is $S_3$. [Image calculation and hypotheses](Results.md#the-four-halves-determine-the-frey-mod-3-image) |
| <a name="complete-rational-isogeny-test"></a>Complete rational-isogeny test | For every primitive three-power equality, the full rational isogeny class gives at most one strictly smaller triple of root differences. The degree-two and degree-three formulas decide whether it retains all three powers. [Both cases and verification](Results.md#the-complete-test-for-rational-isogeny-descent) |
| <a name="rational-two-isogeny-endpoints"></a>Primitive triples reached by rational 2-isogenies | Every primitive three-power equality has at most one smaller triple reachable by these maps. One exists precisely when the sum and a summand are both odd squares. The two power tests on their square roots determine whether it is another Beal equality. With irreducible $E[3]$, the list covers the entire rational isogeny class. [Formula, power test and proof](Results.md#primitive-triples-reached-by-rational-2-isogenies) |
| <a name="irreducible-three-torsion-at-least-height"></a>Irreducible 3-torsion at least height | If the even term of a least-height counterexample is a cube or a power of two, its Frey curve has no rational 3-isogeny. For an even cube this proves the modular degree bound at 3 for all odd divisors of its base, with arbitrary multiplicities. [Descent, exact scope and verification](Results.md#when-a-rational-3-isogeny-forces-descent) |
| <a name="a-smaller-sum-in-the-same-square-classes"></a>A smaller sum in the same square classes | Every primitive counterexample of height $H$ gives a positive primitive sum of height below $H^{71/105}$ with the same three squarefree parts. All reduced signatures and all prime supports are covered. [Proof, including zero-coordinate exceptions](Results.md#the-smallest-sum-in-the-three-square-classes) |
| <a name="fixed-primes-in-the-cube-free-and-squarefree-parts"></a>Fixed primes in the cube-free and squarefree parts | For each fixed pair of distinct odd-term prime exponents $d,e\ge7$ and finite prime set $S$, only finitely many primitive equalities with even base $B$ and odd prime exponent $p$ have both parts supported on $S$ in at least one ordering. Independently of $d,e$, specifying a prime $q\ge5$ dividing $B$ gives a computable bound on $p$ in terms of $S,q$. [Finiteness theorem, sharp bound at 5 and verification](Results.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts) |
| <a name="bounded-trace-degree"></a>Finiteness at bounded trace degree | When $3\mid B$ and the even term is $B^p$ with prime $p\ge5$, every minimal-level form has $[\mathbb Q(a_3):\mathbb Q]\ge\log p/\log(4+2\sqrt3)$. For each fixed pair of distinct odd-term primes $d,e\ge7$, only finitely many equalities admit even one target of any prescribed bounded trace degree. [Theorem, hypotheses and verification](Results.md#finiteness-when-one-lowered-form-has-bounded-trace-degree) |
| <a name="the-even-exponent-in-the-modular-degree"></a>The even exponent in the modular degree | For every primitive equality with even term $B^p$ and prime $p\ge5$, each odd divisor $q$ of $B$ contributes $1+v_p(v_q(B))$ to a lower bound for the valuation of the classical optimal modular degree. This includes $q=p$ and either placement of the even term. [Theorem and verification](Results.md#the-even-exponent-in-the-classical-modular-degree) |
| <a name="modular-degree-for-fixed-outside-exponents"></a>Modular degree for fixed outside exponents | Fix distinct prime exponents $d,e\ge7$ on the odd terms and an integer $m\ge1$. Only finitely many primitive equalities with even term $B^p$ for prime $p\ge5$ can have a modular degree whose $p$-adic valuation is below $m$. The cutoff depends on $d,e,m$. [Proof and quantifiers](Results.md#the-even-exponent-in-the-classical-modular-degree) |
| <a name="fourth-powers-and-repeated-exponents"></a>Fourth powers and repeated exponents | A rational half is impossible for a least-height counterexample containing a fourth power. A repeated prime exponent at least five excludes a half at every height. With even $B^p$, $p\ge5$ prime, one odd fourth power or one odd $p$-th power suffices regardless of the other term. [Theorem and verification](Results.md#fourth-powers-and-repeated-exponents-rule-out-rational-halves) |
| <a name="the-frey-discriminant-at-odd-base-primes"></a>The Frey discriminant at odd base primes | Every odd divisor $q$ of $XYH$ is multiplicative for the classical Frey curve and has minimal discriminant valuation $2v_q(XYH)$. If $q$ divides a base of exponent $p$, this is a multiple of $2p$. [Local proof and conductor](JointFreyComparisons.md#the-two-lowered-levels) |
| <a name="even-class-number-at-large-exponents"></a>Even class number at large exponents | For fixed distinct outside primes $d,e\ge7$ and all sufficiently large even-term exponents $p$, the cubic point gives a nontrivial everywhere-unramified quadratic extension. The ordinary class number of the cubic field is even. Above any prescribed finite list of primes, all places split once $p$ exceeds that list's cutoff. [Proof](Results.md#a-nonzero-cubic-two-descent-class-at-large-exponents) |
| <a name="rational-halving-at-least-height"></a>What a rational half forces | Across all reduced signatures and base multiplicities, a rational half preserves both odd powers in a smaller primitive sum and forces $480\mid XYH$. In a least-height counterexample an even cube, fourth power or power of two rules out a half. [Proof and finite checks](Results.md#what-rational-halving-forces-at-least-height) |
| <a name="finiteness-for-rational-halves"></a>Finiteness for rational halves | If both odd terms have fixed reduced exponents prime to three, only finitely many positive primitive sums can have a rational half, even before imposing a power on the even term. This includes fourth powers. Three consecutive signed powers give a fixed-coefficient equation and determine at most two progressions. [Finiteness proof and consequence for $d,e\ge7$](Results.md#a-nonzero-cubic-two-descent-class-at-large-exponents) |
| <a name="finiteness-with-an-elliptic-quotient"></a>Finiteness with an elliptic quotient | For each fixed pair of distinct primes $d,e\ge7$, only finitely many primitive signed $a^d+c^e=B^p$ with even $B>1$ and odd prime $p$ can have a geometric elliptic quotient on the full plus factor used in the comparison. Every base divisor and multiplicity can vary. The overall cutoff is ineffective. [Statement, proof and Lean checks](Results.md#finiteness-when-the-frey-variety-has-an-elliptic-quotient) |
| <a name="both-outside-primes-divide-the-even-base"></a>Both outside primes divide the even base | For every fixed pair of distinct primes $d,e\ge7$, every primitive signed $a^d+c^e=B^p$ with $B>1$ even and sufficiently large prime $p$ forces $de\mid B$. Every prescribed finite set of primes also divides $B$ beyond a threshold depending on the set and the outside pair. All multiplicities are free. The bounds are ineffective. [Proof](OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) · [Quantifiers and verification](Results.md#both-outside-primes-divide-the-even-base-at-large-exponents) |
| <a name="modular-reference-for-every-even-base"></a>A modular reference for every even base at large $p$ | For each distinct outside pair $d,e\ge7$, the reflected factor at a rational Dickson root gives a fixed binary form independent of $p$. Its primitive solutions are finite. For sufficiently large prime $p$, the root-free test therefore gives a modular smaller Jacobian in an ordering allowed at 2, with arbitrary base prime factors and multiplicities. [Binary-form theorem and root-free alternative](MovingPrimePlus.md#using-both-powers-at-one-dickson-root) |
| <a name="finiteness-with-the-even-term-exponent-free"></a>Finiteness with the even-term exponent free | For distinct outside primes $d,e\ge7$ both $3\bmod4$, suppose an ordering allowed at 2 has $h\nmid xB$ in $x^u+y^h=B^p$. The root and root-free arguments together give finitely many primitive equalities for the pair across all odd prime $p$. The bound is ineffective. [Proof and example](Results.md#finitely-many-equalities-with-the-even-term-exponent-free) |
| <a name="a-bound-with-crossed-outside-primes"></a>A bound with crossed outside primes | For distinct primes $q>r\ge5$ with $q\equiv-1\pmod r$, a primitive $a^q+b^p+c^r=0$ with $b$ even, $r\mid a$ and $q\mid c$ forces $p\le P(q,r)$ for a computable bound. A unit test extends the result to further pairs. The other prime factors of the bases are unrestricted, and the bound is unevaluated. [Full conditions and proof](HilbertSources.md#a-bound-when-each-outside-prime-divides-the-opposite-base) |
| <a name="an-even-exponent-bound-with-an-outside-cube"></a>An even-exponent bound with an outside cube | For prime $q\ge11$ and even $b$, every primitive $a^q+b^p+c^3=0$ with an odd prime $p\notin\{3,q\}$ above a computable $P(q)$ forces $3q\mid b$, $a^2\equiv1\pmod9$ and $c^{q-1}\equiv1\pmod{q^2}$. No size or multiplicity bound on the base primes enters $P(q)$. [Full statement and remaining reducible case](HilbertSources.md#an-effective-even-exponent-bound-with-an-outside-cube) |
| <a name="the-two-boundary-forms-at-the-forced-prime-2"></a>The two boundary forms at the forced prime 2 | For each pair of distinct odd outside primes $q>r$, a match at boundary $i$ forces the prime exponent $p$ of the even term to divide $D_i(q,r)$. For $(q,r)=(5,3)$ neither boundary admits an allowed $p$. [Proof and certificate](HilbertSources.md#the-two-boundary-traces-at-the-forced-prime-2) |
| The exponent prime distinguishes two CM forms | At $p\mid b$ with $p^h\equiv-1\pmod{qr}$ for some $h\ge1$, supersingular reduction excludes both trivial-solution CM matches. [Precise statement](Results.md#two-cm-forms-at-the-middle-exponent) |
| <a name="signature-only-good-reduction"></a>Good reduction for every reduced triple | The four-point abelian variety has good reduction outside primes dividing $2rsu$. For a fixed reduced triple with maximum at least 7, its CM fibres admit an effective finite search. [Proof and scope](Results.md#good-reduction-from-three-exact-powers) |
| Divisor classes and rank over a full point field | For mixed reduced exponents of maximum at least 7, an actual full-image point outside a computable finite set forces rank growth of at least $d-1$, where $d$ is the point-field degree. [Rank and period criteria](Results.md#rank-forced-by-a-full-point-field) |
| Descent of the full-image point field | For mixed reduced exponents of maximum at least 7, failure of the required real descent with its outer action produces incompatible local data at a positive density of primes. [Field criterion](Results.md#what-one-rational-parameter-forces) |
| Splitting above a prime-power right base | Above the height cutoff each pole label has the same total local degree for a prime-power right base. A transitive action already meets these proportions. [Splitting and height hypotheses](Results.md#how-a-prime-dividing-the-right-base-splits) |
| Field discriminant and integral index for every remaining signature | The log root discriminant is $O(\log^2(2M))$ for $M=\max(r,s,u)$. The integral index grows with the height. An independent upper estimate could make the search finite. [Theorem and finite-search threshold](Results.md#what-the-field-of-a-lifted-point-controls) |
| Descent when a quadratic root exists | A normalized quadratic $p$-th root for $B^p$, $p\ge5$, forces large prime divisors on both sides. If also $p\nmid AC$ and $B$ is itself a power of exponent at least three, descent lowers the height. [Exact hypotheses and the index-one case](Results.md#when-changing-the-isolated-term-can-lower-height) |
| Real quadratic traces at both summands | For primitive $(Fa^2)^r+B^p=2^n$ with odd squarefree $F>1$, odd prime $p$, $B>1$, odd $r\ge3$ and $n\ge3$, a computable divisor $M(F,p)$ cannot divide $B$. [Divisor criterion and varying right bases](Results.md#a-divisor-test-for-simultaneous-powers) |
| The dyadic index for arbitrary squarefree parts | For primitive $A^r+B^p=2^n$ with odd prime exponents $r,p$ and $n\ge3$, the index is 1 or a prime larger than $r,p,\sqrt{n-2}$. [Theorem and descent](Results.md#the-dyadic-index-is-one-or-a-single-large-prime) |
| Entire squarefree products in a sum equal to $2^n$ | Two coprime odd nonsquares summing to a power of two give an excluded squarefree product if two distinct primes each occur exactly once in their product. [Representation criterion](Results.md#excluding-an-entire-squarefree-product) · [Earlier height and divisibility bounds](Results.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target) |
| The exponent when the right term is a matching power | For prime $p\ge5$, a primitive $A^r+B^p=2^{kp}$ leaves only a computable finite set of $r$ for that $p$, at every height. [Exact divisibility and large-height refinement](Results.md#which-exponents-can-occur-when-the-right-term-is-a-matching-power) · [Fifth-power consequence](Results.md#when-five-divides-the-other-exponent) |
| Several exceptional primes in the first base | For every prime $p\ge5$ and $m\ge2$, infinitely many sets of $m$ exceptional prime factors in $A$ force $p^2\mid n$ and the base-2 Wieferich condition in $A^r+B^p=2^n$ for all allowed multiplicities. [Hypotheses, examples and limitations](Results.md#several-exceptional-primes-in-the-first-base) |
| One varying exceptional prime | For a non-Wieferich prime $p\ge5$ and fixed nonzero $ir\bmod p$, infinitely many $q$ exclude $(q^i a^p)^r+B^p=2^nR^p$ at every height, even after fixing the allowed odd primes in $R$. [Exact quantifiers and conductor classification](Results.md#one-exceptional-prime-in-the-first-base) |
| Entire spaces of modular forms | For $r\ge3$, prime $s\ge7$ and nonunit bases, $A=23^i a^s$ is excluded in a primitive $A^r+B^s=2^n$. The comparison also excludes certain pairs of singleton odd supports for arbitrary $C$. [Proof and complete-space certificates](WholeFreySpaces.md#moving-right-support-and-the-eisenstein-alternatives) |
| Signs at both modular levels | For distinct primes $r,s\ge5$, a dyadic right base and odd $u$, the common square class excludes infinitely many newform pairs. Other pairs pass the retained signs and the two designated removed-prime tests. [Construction](JointFreyComparisons.md#an-infinite-family-detecting-the-difference) |
| Small prime factors of the outside bases | With fixed right support, a sufficient share of small primes in $A$ bounds the height. For a dyadic right base, sufficiently close left bases are excluded in the middle third. [Statement and controls](BalancedOutsidePrimes.md) |
| Effective height from the primes of $C$ | Fixing $\operatorname{rad}(C)$ gives an effective height bound if one left exponent is fixed or if the smaller summand is at most $H^{1-\delta}$ for fixed rational $0<\delta<1$. [Bounds and dependence](PerfectPowerGap.md) |
| Number of small gaps at arbitrary $C$ | For $r\ge3$, $C\ge2$ and $C\nmid A$, at most $2^{40}r^2$ right exponents $u\ge3$ leave a gap at most $\sqrt{C^u}$. [Uniform count](Results.md#how-many-right-exponents-can-leave-a-small-gap) |
| Gaps at right bases near an $r$-th power | For $C=h^r+1$, $h\ge2$ and prime $r\ge11$, no $u\ge3$ leaves a lower $r$-th power within $\sqrt{C^u}$. [Binomial gap theorem](BinomialPowerGap.md) |
| Joint reciprocity on $a,c$ | For fixed eligible even $B$ with squarefree odd part, infinitely many outside-prime pairs pass arbitrarily precise congruences at its primes but violate the reciprocity identity. [Prime-pair construction](OutsideHeisenberg.md#excluded-outside-bases-for-every-exponent-triple) |
| Heights at dominant primes | In the eligible even-base families, dyadic dominance bounds the exponent. Concentration on a few primes can bound the bases, and a period mismatch excludes certain dominant divisors. [Exponent bound](ToricIsogenyHeight.md) · [Bound on the bases](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places) · [Period test from the height of one quotient](MarkedComponentHeight.md#a-test-independent-of-the-outside-bases) |
| Class groups at the primes of the even base | For every distinct prime pair $d,e\ge7$, localization excludes infinitely many even bases using prime factors of multiplicity $de$. The same step preserves every candidate quotient on squarefree odd parts. [Construction](MiddleBaseLocalization.md#a-finite-certificate-using-only-divisors-of-the-middle-base) · [Squarefree case](MiddleBaseLocalization.md#what-the-same-localization-does-for-squarefree-support) |
| An effective bound for common odd multiplicities | For distinct primes $d,e\ge7$ and $\lvert B\rvert=2^kL^m$ with odd squarefree $L$, $k,m\ge1$ and $\gcd(m,2de)=1$, every prime $p$ above a computable pair-dependent cutoff forces $de\mid B$. In specified congruence classes, a relative density-one set also forces $p\mid B$. [Outside-prime theorem](OutsidePowerPrimes.md) |
| Euler periods | For many middle exponents, periods exclude infinitely many otherwise eligible odd divisors. Some supports pass every period comparison. [Polynomial test](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve) · [Limit of the comparisons](EulerPeriodTest.md#where-the-unit-comparison-stops) |
| A small prime outside the even base | For the even-base family $\lvert B\rvert=2^kL^m$ with odd squarefree $L$, $k,m\ge1$ and $\gcd(m,2de)=1$, one small odd prime outside $deL$ gives an effective exponent bound for fixed distinct primes $d,e\ge7$. [Height bound and finiteness](MovingSupportRunge.md#scope) |
| Exponents for given base primes | For $B=2^k\ell$ with $\ell$ prime and $\ell>\operatorname{lcm}(r,s)+1$, at most $C_{r,s}\log\ell$ middle exponents survive, uniformly in $k$. The theorem also bounds the count for general $B$ of fixed radical. [Theorem and generalization](ExponentDepths.md) |
| Splitting above the outside bases | When the even base $B$ has squarefree odd part and contains distinct odd exponents $d,e$, a positive-density set of primes divides neither outside base for any middle exponent coprime to $de$. [Outside-divisor theorem](JointPureKernels.md#a-restriction-on-both-outside-bases) · [Ray condition](CofactorReciprocity.md#what-survives-reciprocity-on-the-two-norm-twists) · [First-level compatibility and conjugate factors](OutsideRayCompatibility.md) |
| Cyclotomic Runge bound | For an even base with two prime factors, multiplicities divisible by the smaller outside exponent give an effective base and exponent bound for each fixed outside pair. [Height bound](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) · [Joint cover calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point) |
| Frey representations and powers of two | The modular bound reaches certain even bases with several odd prime factors. A height argument covers a pure power of two for each fixed pair of outside exponents at least three. [Modular hypotheses](Results.md#a-bound-independent-of-the-moving-odd-prime) · [Pure powers of two](Results.md#when-the-even-base-is-a-power-of-two) |
| Residual extensions | For a qualifying prime $\ell$ of residue degree $f_\ell$ in the coefficient field $K$, the space of permissible reverse extensions acquires $[K:\mathbb Q]/f_\ell$ dimensions. The Jacobian supplies one particular extension. [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes) |
| <a name="the-cubic-point-from-the-three-terms"></a>The cubic point from the three terms | Writing $XYH=nt^3$ gives a rational point on $y^2=x^3+16n^2$ for every primitive equality. If two bases are squarefree, greater than one and have exponents prime to three, the point is indivisible modulo torsion. Other deductions use additional size, splitting or ideal-class hypotheses. [Point and indivisibility](PrimitiveCubicPoint.md) · [Size and congruence tests](Results.md#base-sizes-and-balanced-powers) · [Cubic descent](Results.md#cubic-descent) · [Prime factors and ideal classes](Results.md#prime-factors-and-ideal-classes) |
| Bounded searches | Lean covers bases at most six for unbounded exponents. A separate search covered bases through 256 and exponents through 1024. [Bounds and search record](Results.md#bounded-verification) |

</details>

<details>
<summary><strong>Parked</strong> · what would reopen each route</summary>

| Route | Reopening condition and evidence |
| --- | --- |
| <a name="an-exponent-bound-from-the-even-term-pairing"></a>An exponent bound from the even-term pairing | For infinitely many fixed odd pairs $a,b$, two genuine odd powers can match one reference at every prime of $6abp$ for unbounded $p$ and any prescribed depth of the even base at 2. A prime elsewhere divides their sum exactly once. An exponent bound for a genuine $Z^p$ with $p\nmid Z$ still needs a condition involving the third global power. [Construction](EvenCubicPairing.md#a-reference-passing-at-every-tested-place) · [Research record](research/records/pairing-at-two-for-the-even-target.json) |
| <a name="global-match-on-a-target-prime-to-six-and-its-exponent"></a>A fixed global comparison with the target prime to $6abp$ | For a fixed non-CM reference integral at 2 and 3, all sufficiently large target exponents require $\gcd(Z,6abp)=1$. The two companion powers and the local data can agree with the reference at any finite selection from an infinite set of split primes. Reopen with a contradiction on the divisors of a genuine target or a global condition that couples them. [Scope of the controls](TwoFreyTargetPrimes.md#what-both-original-companion-powers-supply) · [Research record](research/records/two-frey-curves-at-primes-of-the-cubic-target.json) |
| <a name="the-cubic-unit-bound-for-terms-of-similar-size"></a>The cubic unit bound for terms of similar size | At fixed cube-free parts $a,b$, the proved bound allows large target exponents when the smallest term has nearly the full logarithmic height. Reopen with an argument using the two companion powers together with the target power to bound the exponent in this range. [Remaining gap](CubicUnitHeights.md#where-the-two-companion-powers-enter) · [Research record](research/records/target-exponent-with-a-cubic-unit-factor.json) |
| <a name="an-effective-height-for-every-cube-free-product"></a>An effective height for every cube-free product | An effective bound for any one of the three cube coordinates would suffice. Starting from a nonboundary point on $x^3+y^3=nw^3$ with cube-free $n>2$, all three coordinates can acquire arbitrarily many new prime divisors while preserving their valuations at any prescribed finite set. Reopen with an argument using the third global power on the inputs that survive the matrix. [Proof and exact scope](FixedCubeHeight.md#what-finite-denominator-data-can-preserve) · [Height question](research/records/effective-height-at-fixed-cube-free-product.json) |
| <a name="excluding-two-odd-squares"></a>Excluding two odd squares | With several odd primes in the even base, both the sum and the difference of the coprime halves can still be required to be powers while neither the even half nor its double supplies the power needed for descent. A restriction on both odd roots that covers these bases would reopen the route. [Remaining cases](OddSquareNeighbors.md#scope-of-the-descent) · [Research record](research/records/odd-multiplicity-prime-on-an-odd-term.json) |
| <a name="two-witness-exponent-bound"></a>A bound from the two least witnesses alone | A uniform bound for the largest exponent would require control from the third global power when both modular traces have growing degree, or a different argument that also covers retained primes. [Remaining implication](TwoWitnessExponents.md#what-the-classical-comparison-gives-at-both-primes) · [Research record](research/records/largest-exponent-from-two-forced-primes.json) |
| <a name="same-term-exceptions"></a>Both tests on one term at every height | Only finitely many heights can fail. The local tests leave 54 signed equations, and the primitive-solution lists exclude three. Of the 51 survivors, 21 force a common factor on the comparison model and 30 have no allowed rational rescaling to it. Reopen with a global argument covering the remaining equations with their two distinct original prime powers. [Surviving patterns](MixedPrimitiveLists.md#rational-and-primitive-matches) · [Research record](research/records/both-power-tests-on-one-term-at-every-height.json) |
| <a name="one-prime-for-both-power-tests-at-every-height"></a>One prime for both power tests at every height | Distinct primes on a single base can satisfy the two tests separately. To force a common prime at every height requires excluding disjointness even in that configuration and at the possible isolated exceptional heights. [Remaining implication](CommonPowerFreePrimes.md#remaining-implication) · [Research record](research/records/one-prime-in-the-cube-free-and-fourth-power-free-parts.json) |
| <a name="an-exponent-bound-from-the-two-coefficients-alone"></a>An exponent bound from the two coefficients alone | When $3\mid Z$, unbounded $p$ forces unbounded retained companion primes. If the primes other than $p$ stay bounded, $p$ must itself pass an explicit trace test from a fixed finite list of curves. Bounding both possibilities would give finite heights on this branch. [What must grow](CubicTargetAtThree.md#what-must-grow) · [Fixed-pair question](research/records/target-exponent-at-a-base-divisible-by-three.json) |
| <a name="a-root-for-every-large-target-exponent"></a>A root for every large target exponent | For each fixed pair, the proposed universal root requires a bound for $p$ on genuine equalities with $3\mid Z$ and vanishing of the unit exponent on the other branch for all large $p$. Two exact companion powers alone can pass all their local tests with a nonzero unit class. [Proof and examples](CubicNormFactor.md#a-nonzero-unit-compatible-at-all-companion-primes) · [Universal root question](research/records/norm-one-class-of-the-designated-power.json) |
| <a name="finiteness-from-the-coefficient-primes-alone"></a>Finiteness from the coefficient primes alone | A rational comparison curve can survive all local tests at the primes of $6ab$, and for infinitely many target primes $p$ the test at $p$ as well. To use this comparison for finiteness, one must exclude the global match on the actual $p$-th power or independently bound $p$. [Scope and remaining gap](FixedCompanionCubes.md#unit-coefficients-and-the-finiteness-gap) · [Finiteness record](research/records/finiteness-at-two-fixed-cube-free-parts.json) |
| <a name="a-common-prime-in-every-least-counterexample"></a>A common prime in every least counterexample | An even cube with odd terms labelled $4,p$ puts every ramified prime at least five on the $p$-th power, where the multiplicity is divisible by $p$. A universal proof must exclude these placements for every $p\ge5$. Other placements admit two-power examples with disjoint prime sets even when the even term has the required root at all prescribed primes. [Structural obstruction](FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) · [Local examples](FreyWitnessFrobenius.md#local-power-conditions-with-disjoint-prime-sets) · [Universal question](research/records/ramified-quadratic-prime-retained-at-an-exponent.json) |
| <a name="effective-height-from-the-surviving-primes-alone"></a>Effective height from the surviving primes alone | If every prime left after removing fourth powers is at most $B_0$, only finitely many primitive points occur. To compute a height cutoff from $B_0$ alone, it suffices to bound the least of the three fourth-power factors supported above $B_0$. The original exponent labels restrict their multiplicities but leave their sizes uncontrolled. [Proof and remaining gap](FreyDivisionFields.md#height-from-one-fourth-power-factor) · [Unrestricted question](research/records/effective-height-from-the-fourth-power-free-part.json) |
| <a name="bounded-inverse-with-independent-exponents"></a>Bounded inverse with independent exponents | For $q=2$ the summands would be consecutive perfect powers and the only pair, $8,9$, is inadmissible. For bounded $q\ge3$, along any sequence of increasing height the maximal exponents must eventually be pairwise coprime and their least prime factors must tend to infinity. Reopen with a global restriction on the two summands in the exact arithmetic progression. Every prescribed finite set of local power tests still admits examples with the right-hand power exact. [Proof and local examples](ThreePowers.md#what-the-three-unit-differences-leave-open) · [Open cutoff](research/records/height-from-the-least-inverse-denominator.json) |
| <a name="linear-bound-with-growing-exponent-remainder"></a>Linear bound with a growing exponent remainder | When a largest pair includes the right-hand exponent, the coefficient $2$ enters both comparisons with $H$. Cancelling it removes that exponent as well. Exponent and height parameters alone permit $e_2e_3/\log H$ to grow. Reopening this step needs a further constraint on the integer bases in an exact equality. [Scope and open implication](research/records/largest-exponent-pair-near-equal-summands.json) |
| <a name="unrestricted-height-from-one-base"></a>Unrestricted height from one base | At $U=2$ with distinct odd prime labels the required root degree equals the product of the two companion labels. The argument needs control of this degree at the same base, or a height estimate uniform in it. [Exact degree and local example](PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) · [Unrestricted question](research/records/height-from-one-base-with-varying-companion-exponents.json) |
| <a name="small-prime-for-the-two-traces"></a>A sufficiently small prime for the two traces | For any search bound, primitive sums with both outside powers and the required local roots can miss the entire range. Reopen with a bound for the field of a genuine primitive three-power equality that puts a prime with both actions inside the Weil range. [Construction and missing global input](JointTracePrime.md#how-far-the-least-prime-can-move-on-controls) · [Unresolved question](research/records/one-prime-for-both-frobenius-traces.json) |
| <a name="forcing-by-smooth-fibre-exclusion"></a>Forcing a divisor by excluding smooth fibres | All 641 smooth parameters fail at $q=643$ for $(d,e,p)=(7,23,107)$ under an unverified residual comparison at 107. Each smooth parameter can occur on a locally primitive three-power model. Reopen with a proof excluding the required isogeny class for all parameters along an unbounded family. [Certificate and surviving case](ExactTracePrimes.md#which-smooth-parameters-the-powers-permit) |
| <a name="same-sign-full-level-congruences"></a>Full-level congruences with matching signs | For $2^4+3^3=43$ the index is exactly 5 at level 129. Both forms have the same signs at 3 and 43, and 5 divides neither bad discriminant valuation. Since 43 is prime, the three-power question remains open. An additional restriction supplied by the third power in a Beal equality could reopen the height argument. [Example and certificate](FullLevelFreyCongruences.md#an-exact-index-at-level-129) · [Three-power question](research/records/full-level-frey-congruence-primes.json) |
| <a name="forcing-many-primitive-equalities"></a>Forcing many primitive equalities | An arithmetic construction taking one counterexample to at least $cT^\delta$ others up to arbitrarily large $T$, for some $c,\delta>0$, would contradict the counting theorem. A construction outside the classified polynomial identities would reopen this route. [Missing implication](PrimitivePowerAmplification.md#what-would-suffice-for-beal) |
| <a name="uniform-radical-margin"></a>Extending the radical bound by classifying exceptional signatures | The classification route would give the global margin if the remaining signature exclusions claimed in the cited preprints are verified. [Exact dependencies and the published GRH alternative](ReciprocalRadical.md#what-the-newer-inputs-would-change) |
| <a name="forcing-a-forbidden-base-divisor"></a>Forcing a forbidden divisor of an actual base | The witness is guaranteed on the radical exceptions and in the exponent-product ranges above. The designated base may still miss the entire forbidden set. Reopen when all three powers supply a global relation forcing a hit for some choice of term and witness. [Open question](research/records/force-forbidden-base-divisor.json) |
| <a name="the-exponent-as-sole-odd-witness"></a>The exponent as sole odd witness | When $2$ and $p$ divide the same term, the remaining cases require a cyclotomic cofactor of the exact form $p Z^{rp}$ with $Z>1$. A second case at base-two Wieferich primes passes the local power tests at $2,p$ to every depth. Reopen with a global exclusion that handles a surviving case uniformly. [Cofactor, local construction and scope](DiagonalFreyPrime.md#the-unresolved-cases) |
| <a name="the-height-bound-on-nitajs-cubic"></a>The height bound on Nitaj’s cubic | Two doublings pass. The unconditional lower bound for $\log R_n$ grows as $(\log\log H_n)^2$, while the proposed inequality needs a lower bound proportional to $\log H_n$. Reopen with an independent estimate on the new prime factors strong enough to bridge this gap, or an exact violation. The family has two perfect powers at every step. [Proof and remaining gap](CohnHeight.md#which-primes-occur-once) |
| <a name="a-uniform-upper-bound-on-trace-degree"></a>A uniform upper bound on trace degree | For each fixed outside pair $d,e\ge7$, a bound in terms of $d,e$ on the degree of $a_3$ of at least one minimal-level target per equality would bound the even-term prime $p$. The dimension of the space of forms grows with the unrestricted level. Two-power controls already force large trace degrees. [Lower bound and missing upper bound](Results.md#finiteness-when-one-lowered-form-has-bounded-trace-degree) |
| The common gap with distinct odd exponents | The two cyclotomic cofactors restrict the primes and multiplicities of the same even base. The sum-of-squares factorization used for fourth powers has no established counterpart for the two odd cofactors. Reopen if their simultaneous power values exclude the general case with a rational half. [Restrictions and remaining case](PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent) |
| <a name="forcing-an-elliptic-quotient"></a>Forcing an elliptic quotient | The required point of order $p$ survives on any elliptic quotient with connected kernel over the bounded-degree field in the proof. Such a quotient would force the whole variety to be isogenous over the algebraic closure to a power of an elliptic curve. The natural maps to lower-degree deck quotients vanish on the primitive factor. Reopen if a property of genuine equalities forces the splitting or supplies a uniform torsion bound on the remaining higher-dimensional fibres. [Proof and obstruction](ToricIsogenyHeight.md#torsion-on-elliptic-quotients) |
| <a name="the-common-lift-modulo-p-squared"></a>The common lift modulo $p^2$ | For each pair of distinct outside primes at least seven and all sufficiently large $p$, infinitely many even-base supports admit a global lift pairing the boundary class with every permitted reverse class at the chosen coefficient prime. Reopening requires an arithmetic condition specific to the integral Jacobian that this construction fails. [Construction and missing geometric condition](EulerPeriodTest.md#the-common-lift-modulo-the-square-of-the-residual-prime) |
| Uniform height via the four-point factor | The two direct height theorems tested encounter a conjugate-eigenspace obstruction. Reopen with an arithmetic restriction on non-CM fibres and a height estimate uniform in the exponents. [Non-CM obstruction](CyclicCoverReduction.md#variation-and-complex-conjugation) · [Fixed-signature scope](CyclicCoverReduction.md#effective-recovery-on-the-cm-branch) |
| A rank upper bound on the point-stabilizer quotient | A surviving field would need a vanishing ray-class contribution and a full-rank localization matrix. That would leave a finite set of parameters to check for that field. [Upper bound and hypotheses](Results.md#why-the-quotient-rank-test-is-parked) |
| Excluding whole bases by joint reciprocity and splitting | Every eligible middle base admits outside primes passing both tests. Reopen with information about the norm factor of an actual equality or an independent restriction. [Construction and remaining gap](OutsideHeisenberg.md#simultaneous-compatibility-at-every-prescribed-middle-base) |
| Orders at the right primes | At every prescribed precision, balanced candidates can match the orders and fail the congruence. Reopen with a constraint on the residues from the additive equality. [Construction](BalancedOutsidePrimes.md#testing-what-the-estimates-leave-open) |
| Integral functions at surviving dominant primes | Sampling and denominator bounds leave the cusp determinant uncontrolled. An effective $o_{d,e}(p^4)$ upper bound for the determinant quantity on the actual cusp conditions would exclude the branch. [Norm comparison and determinant](MarkedSectionLattice.md) |
| Marked-vector rank test | All scalar components must have positive rank for a large-$p$ equality in the reducible case. Reopen with an independent upper bound below the forced rank. [Rank and quotient proof](MarkedVectorQuotients.md) |
| A contradiction from the two first-level ray ranks | The two necessary ranks coexist on a certified squarefree base, and eligible pairs of classes can lift locally everywhere. Reopen with a global restriction on the classes supplied by an equality. [Ray-rank theorem](MiddleRayRanks.md) · [Squarefree example](JointPureKernels.md#an-unconditional-squarefree-certificate) · [Local lifting theorem](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) |

</details>

<details>
<summary><strong>Retired</strong> · where each proposed method stops</summary>

| Route | Demonstrated obstacle and evidence |
| --- | --- |
| <a name="generic-isogeny-descent-on-the-cubic"></a>Generic isogeny descent on the cubic | Every nontrivial subextension of the three-root field ramifies at a coordinate divisor. An isogeny of degree greater than one gives an unramified cover, so the original generic point cannot lift through it over this field. A descent at an integer point still needs a rational point in the specialized fibre and a smaller primitive sum of three powers. [Theorem and scope](research/records/isogeny-lift-after-adjoining-the-three-power-roots.json) |
| <a name="short-root-transfer-at-the-cubic-denominator"></a>Short root transfer at the cubic denominator | The integer roots at distinct selected prime labels $p_i\ge5$ determine a unique simultaneous residue modulo $G=X^2+XY+Y^2$. If a selected term differs from the target $Z$, every positive representative $c$ satisfies $c^{\prod_i p_i}\ge G+Z$. An alternative short root would already make $Z$ an integer power of that product exponent. [Proof and scope](Results.md#transferring-integer-roots-at-the-cubic-denominator) |
| <a name="size-of-the-modular-degree-divisor"></a>Size of the modular-degree divisor | At effectively large conductor, the entire forced divisor is at most $\delta^\eta$ for any fixed $\eta>0$. An exclusion would require an independent arithmetic restriction on the prime factors of that same degree. [Size comparison](ModularDegree.md#all-prime-labels-in-the-classical-modular-degree) |
| <a name="full-precision-at-two-and-the-real-sizes"></a>Full precision at two and the real sizes | For every sufficiently large prime $k$, triples with three distinct prime exponents have summands on opposite sides of $H/2$ and meet the full congruence at 2 with nonzero error less than $\min(X,Y)/(4k)$. The least exponent product divided by $\log H$ grows like $\sqrt{k}/(2\log 2)$. The smaller summand has vanishing share of $H$. [Proof and scope](ThreePowers.md#the-full-congruence-at-two-and-the-real-sizes) |
| <a name="mod-three-at-a-forced-cube-base-prime"></a>Mod-three Frobenius at a forced cube-base prime | At every supplied prime, the common cubic field fixes the orientation when the prime is $1\bmod 3$. For primes $2\bmod 3$ there is only one symplectic class. The comparison adds no restriction on the base. [Proof and verification](Results.md#mod-three-frobenius-at-the-forced-primes) |
| <a name="the-radical-bound-from-four-norms"></a>Transferring the radical bound through all four norms | The norm at a base prime of multiplicity equal to its noncubic label can be exhausted by the original divisibility. At multiplicity three a cube can yield ideal valuation one. The three exceptional signature sets still admit a failure of the target bound. [Exact calculation](ConjugateHalfNorms.md#the-radical-loss) · [Transfer record](research/records/radical-bound-from-the-four-conjugate-halves.json) |
| <a name="the-natural-index-three-on-the-fermat-cubic"></a>A contradiction from the natural index three | At the triple of a rational point with even first denominator, the power of two in the denominator is unchanged. Every perfect-power denominator there already meets Reynolds’s necessary divisibility. An independently supplied rational half gives a different test under an explicit condition. [Proof and scope](FermatCubicDenominator.md#where-reynolds-gives-a-restriction) · [Transfer record](research/records/perfect-power-denominator-on-the-fermat-cubic.json) |
| <a name="polynomial-substitutions-from-one-equality"></a>Polynomial substitutions from one equality | On $Z^u=XM^d+YN^d$ with $d=\operatorname{lcm}(r,s)$, take two polynomial multipliers with nonconstant ratio and no common curve of zeros. If they give a power identically, the only positive primitive pair they can produce from $(1,1,C)$ is $(1,1)$. Powers occurring only at individual integer points remain possible. [Proof and hypotheses](PrimitivePowerAmplification.md#polynomial-substitutions-using-the-third-root) |
| <a name="power-s-unit-height-comparison"></a>Height from a power S-unit equation | Every signed choice has at least as many required places as cusp orbits. In balanced sums with squarefree bases the regulator alone exceeds the normalized height when the second-largest prime is sufficiently large. No new family of equalities was excluded. [Proof and scope of the external estimate](PowerSUnitHeight.md#comparison-with-the-height-estimates) · [Research record](research/records/power-s-unit-place-and-regulator-bounds.json) |
| <a name="superelliptic-estimate-for-the-even-base"></a>Superelliptic estimate for the even base | For fixed distinct primes $d,e\ge7$ the tested upper bound for the rescaled coordinate is at least $\operatorname{rad}(B)^{3d^2e^2}$ in both outside orderings. It holds automatically at large $p$ when $B$ is squarefree. [Proof, divisor-count obstruction and checks](Results.md#why-the-superelliptic-estimate-leaves-the-even-base-unbounded) |
| <a name="companion-reciprocity-for-forbidden-divisors"></a>Companion reciprocity for forbidden divisors | When the designated prime is coprime to both companion labels, the full product of local symbols cancels above each actual base prime separately. Solvable-field Frobenius prescriptions remain compatible on switching labels. [Proof and limits](Results.md#what-companion-reciprocity-at-a-base-prime-decides) |
| <a name="rank-two-inertia-at-rational-cusps"></a>Rank-two recovery from three rational cusps | A global degree-$g$ coefficient action on a polarized family of dimension $g$ leaves only finite projective orders $1,2,3$. Three finite cusps, or one projectively trivial cusp, give constant polarized moduli. [Theorem and scope](Results.md#the-rank-two-family-at-three-rational-cusps) |
| <a name="a-base-exclusion-from-the-intersection"></a>A base exclusion from the intersection | The only possible quadratic agreement is forced by a base’s square class. Both the trivial and quadratic intersections occur on primitive sums with two exact powers. The test imposes no further condition on the bases of a prospective counterexample. [Examples and joint action](FreyDivisionFields.md#the-intersection) |
| <a name="selecting-an-exponent-by-finite-prime-tests"></a>Selecting an exponent by finite prime tests | For every distinct odd prime signature and every finite set of primes chosen in advance, some balanced positive three-power equalities have all six norm identities and no nontrivial product unramified above any of the three designated exponents. Each equality has a common prime divisor outside the prescribed set. [Construction and explicit example](RadicalOrientations.md#a-positive-integer-control-with-all-six-norm-identities) |
| <a name="combining-two-ramified-orderings"></a>Combining two ramified orderings | For three distinct odd primes with both outside binomials irreducible, a ramified factor in each ordering makes inertia at the largest prime injective on their combined span. Every nontrivial product then ramifies there. Equal outside degrees, reducible binomials and fourth powers can behave differently. [Proof and exact scope](Results.md#ramification-for-three-distinct-exponents) |
| <a name="the-three-roots-in-the-marked-class-group"></a>The three roots in the marked class group | With full mod-3 image and $48\mid XYH$, tripling produces larger primitive sums with the same quadratic character and new primes at which it splits. There are infinite sequences with two odd cubes and an even term that never becomes a proper power. Taking the three rational ideal roots adds only principal ideals. The tested ideal away from the product gives the existing marked class. [Proof, geometric scope and certified example](Results.md#why-the-three-ideal-roots-do-not-distinguish-the-third-power) |
| <a name="height-from-the-product-of-derivative-sizes"></a>Height from the product of derivative sizes | The exact product of the successive minima with zero Wronskian leaves room for the elementary lower bound on the shortest derivative with nonzero Wronskian. The comparison gives no stronger height bound for any reduced signature. [Covolume calculation, integer bounds and verification](Results.md#why-the-derivative-product-does-not-bound-the-height) |
| <a name="isogeny-descent-for-an-even-cube-or-power-of-two"></a>Isogeny descent for an even cube or power of two | For either even term at least height, irreducibility at 3 makes the degree-two list exhaustive. The arithmetic of the two square roots rules out a smaller three-power neighbor on that list. The original equalities remain open. [Exhaustion and obstruction](Results.md#primitive-triples-reached-by-rational-2-isogenies) |
| <a name="minimum-height-conic-descent"></a>Descent through a minimum-height conic point | In every sum of least height in the three square classes, a prime occurs exactly once or twice. If the original right side is the cube of a squarefree base, even changing exponents and permuting classes cannot give a smaller three-power sum in those classes. In general a point at an intermediate height remains possible. [Size obstruction and finite-congruence examples](Results.md#the-smallest-sum-in-the-three-square-classes) |
| <a name="finite-brauer-conditions"></a>Exclusion by finitely many Brauer–Manin conditions | For every reduced exponent triple and every finite list of Brauer classes, there are locally primitive solutions at all primes passing the whole list, with any positive real solution. One can give each base a prime divisor of its own. Imposing the full group recovers exactly the finite coordinates of positive primitive integer solutions. [Theorem and the case with first base 1](Results.md#what-a-finite-list-of-brauer-conditions-can-detect) |
| <a name="one-deep-congruence-from-the-modular-degree"></a>One deep congruence from the modular degree | Balanced primitive sums with both odd powers exact give arbitrarily deep congruences with the integral orthogonal complement. Every individual eigenform omitting even one of the chosen primes has normalized precision at most one on these examples. For a genuine equality the smallest local bound among omitted primes controls the precision, including when the omitted prime equals the exponent. [Proof and control family](ModularDegree.md#what-one-lowered-eigenform-detects) |
| <a name="a-degree-bound-from-a-fixed-set-of-primes"></a>A degree bound from a fixed set of primes | Fix the outside exponents, the prime $p\ge5$ and a nonempty even set of odd primes for the Shimura comparison. Balanced primitive sums with both odd powers exact have arbitrarily large degree ratios under the prescribed local power conditions. A further prime occurs once in their even term. [Construction and range of the result](ModularDegree.md) |
| <a name="finite-prime-detection"></a>Detecting the cubic class from a fixed list of local power tests | For fixed distinct outside primes $d,e\ge7$, every odd prime $p$ and any finite list of primes, infinitely many balanced primitive sums have both odd powers exact and their even term a $p$-th power locally throughout the list. Their nonzero quadratic characters split above the whole list. A prime outside the list occurs exactly once in the even term. A fixed detecting list for genuine equalities would already imply finiteness across $p$ for that pair. [Construction and equivalence](Results.md#what-a-finite-list-of-splitting-primes-can-detect) |
| Excluding a descended full-image field by adding large good primes | Beyond a computable threshold, every good prime admits compatible local data for an already descended full-image field. [Threshold and construction](ConjugateFrobenius.md#which-candidate-fields-large-primes-distinguish) |
| A smaller solution by a universal rational change of parameter | The three marked multiplicities alone give only six rational permutations for a mixed reduced signature, all preserving the primitive height. [Proof and scope](LeastHeightDescent.md#rational-changes-of-parameter) |
| Exclusion by retained signs alone at large squarefree levels | Every sign pattern occurs at every squarefree level $N\ge2^{64}$. Some pairs at arbitrarily large levels also agree at 3 and 5. [Dimension bound](WholeFreySpaces.md#where-disjoint-sign-spaces-end) · [Surviving pairs](WholeFreySpaces.md#large-levels-can-also-agree-at-3-and-5) |
| Direct elliptic transfer | For the calibrated $j=1728a^q/C^p$ with squarefree left bases, every rational elliptic twist retains each prime of $ac$ outside $6p$ in the conductor. Removing them by extension forces field ramification. [Twist and field calculations](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) |
| Automatic transfer from $(3,5,p)$ | For $p\ge11$ the proposed transfer of covers preserves the signature up to permutation. The restricted $p=11,19$ exclusions and $p=31$ necessary conditions remain archived. [Results and proof chains](Results.md#fixed-exponent-families) · [Transfer obstruction](FullConjecture.md#how-far-the-existing-covers-reach) |
| Transferring the toric comparison by permutation | After interchanging the middle base with an odd outside base, the permuted systems have good reduction at the dominant prime away from $2dep$ where the original system is toric. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Using the pole count alone on the joint cover | A reference component for outside exponents $7,11$ has exactly four arithmetic pole orbits. The Runge argument also needs width-one reduction at the base primes. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |

</details>

<details>
<summary><strong>Fallback</strong> · a weaker estimate and an explicit finite search</summary>

| Route | Sufficient bound and evidence |
| --- | --- |
| <a name="height-and-radical"></a>A finite search from a weaker height bound | An effective $H\le K R^\kappa$ with explicit $K$ and $0<\kappa<105/71$, uniform in the exponents and base primes, would give $H<K^{1/(1-71\kappa/105)}$. If that exceeds the published search cutoff, the resulting range still needs to be checked. Control of the product of arithmetic derivative sizes alone is insufficient. [Height argument](FullConjecture.md#a-height-estimate-that-would-suffice) · [Limit of the derivative estimate](Results.md#why-the-derivative-product-does-not-bound-the-height) |

</details>

## Reproduce

Run the commands from the repository root. PARI/GP checks the incompatible local multipliers at 3 and 9157. Lean checks the supporting identities for the pairing, coefficients and division fields. The Galois arguments have written proofs. The other commands reproduce the height, radical and cubic calculations. [Pairing certificate and scope](Results.md#prime-divisors-excluded-from-the-designated-base) · [Division-field certificates](Results.md#the-intersection-of-the-frey-division-fields) · [Cohn verification](CohnHeight.md#exact-checks-and-scope)

```sh
python3 -B verify_cohn_height.py
python3 -B verify_power_radicals.py
python3 -B verify_cubic_halving.py
python3 -B verify_fixed_cube_product.py
gp -q -f verify_marked_conductor.gp
gp -q -f verify_witness_frobenius.gp
lake exe cache get
lake build
lake env lean Beal.lean
lake env lean ThreePowers.lean
```

The verification guide gives all commands and records what each one checks. [Lean and PARI/GP](Results.md#lean-and-parigp) · [Python certificates](Results.md#integer-certificates) · [Fixed-exponent calculations](Results.md#fixed-exponent-calculations) · [Bounded search](Results.md#bounded-search)

### Interactive pathway

Edit this README to change the proof pathway. On changes to the guide or its renderer on `main`, GitHub Actions builds the interactive version from the same introduction, question, diagram, and route tables. Open the latest successful run, download `beal-pathway`, and open its `index.html`. The file works offline and links to evidence at the revision it was built from. [Pathway builds](https://github.com/xangma/beal-lean/actions/workflows/pathway.yml)

For a local build, run `./build-pathway.sh` with Pandoc and Mermaid CLI (`mmdc`) installed, then open `_site/index.html`. The script also accepts an output file path. To publish the same output after the repository becomes public, choose **GitHub Actions** in the repository’s Pages settings, set the Actions variable `PUBLISH_PATHWAY` to `true`, and run the pathway workflow on `main`.
