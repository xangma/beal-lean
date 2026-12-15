# A shared Bézout relation in the rational vanishing argument

[Record](../research/results/abc.md#shared-bezout-for-rational-vanishing) · [Lean](../lean/AbcVanishing.lean) · [Eight-variable certificate](AbcPowerSlots.md)

For a primitive positive integer equality $X+Y=H$, $X\le Y$, assume the three terms are powers of **nonunit** bases with labels $p_i\ge3$ and $\sum 1/p_i\le71/105$. Using the external inputs below, we obtain
$$
 \log H < 2^{10603537275271177900005},\qquad H<2^{2^{2^{74}}}.
$$
All logarithms without a base are natural. This improves the earlier tower entry 79 on the remaining Beal signatures. The Beal application has been superseded by the [external proof](BealComparison.md). See [three power factors](OrdinaryTest.md) for a broader application.

**Why one relation helps.** The argument tests three bases $U_1,U_2,U_3$ and then the terms $Y,H$. Each test has a symbol $T_f$. We want to invert a common denominator $Z$ modulo each $T_f$. A single identity suffices,

$$Z C_0+C_1\prod_f T_f=1,$$

since reducing modulo any one $T_f$ gives $Z C_0=1$. The work is to [choose the coordinates](#coordinates-chosen-after-the-auxiliary-prime) with small enough denominators and to [preserve the degree bounds](#transporting-the-two-stages-of-vanishing) when passing through both stages. The certificate and scaled vanishing theorem come from project 11. The [verification summary](#numerical-threshold-and-verification-scope) separates the written argument from the formal checks.

## The point at which to change the proof

Use [MIT project 11](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), with the same release, module numbering, certificate inputs and specialization as in [the eight-variable argument](AbcPowerSlots.md#source-and-external-inputs). The new step concerns the transfer of vanishing, not the volume inequality. In `M12451.w269760` the expression
`loc span _ (w666098 w622782 L rule)` already gives
$$
 \texttt{w877623 w157367 (w262951 (w693083 w257939))}
$$
with the arguments of `M95433.w586686` supplied as in `M51623`. Indeed `loc` is `M86123.w244005` of type `M67108.w035431`. Stop here, before `M00169.w213371`. That last step would change $a$ to $10a$, change $k$ to $1000k^8$ and square a further enlarged threshold (`M09223.w935577` at two stages). We will use 21 variables and degree parameter $K=2^{60}k$ directly.

Keep $m=512,n=513,D=10^{10},N=23220000000,\kappa,k$ and the eight ordinary variables of [the previous certificate](AbcPowerSlots.md#volume-and-dimensions). In particular $2^{40}\le k\le 2^{46200}$ and $\kappa\ge1034$. Write $h=\log H$, $x=\log X/h$, $y=\log Y/h$. Assume $h\ge2$. Give the old variables weights
$$
 \omega_X=\max(x,10^{-4}),\quad \omega_Y=y,\quad \omega_{W_i}=\omega_{U_i}=1.
$$
Here $1/2\le y$ and $\omega_X\le y$. In the previous certificate use weights $\omega/4$, with stage thresholds $\Gamma_j/4$ where
$$
 \Gamma_0=(\omega_X+y)D+N-2D,\qquad \Gamma_1=2(2\kappa+1).
$$
Both $\Gamma_j\le k$. We can equivalently use $\omega,\Gamma_j$ in `null` by scaling the two sides of its weight comparison. The positive minimum is important. Every monomial of weight at most $\Gamma$ has ordinary normalized degree at most $10000\Gamma$.

## Inputs chosen before the auxiliary prime

Set $M=2^{40}$, $w_i=\lceil M\omega_i\rceil$ on the old symbols, and
$$
 l_j=\lceil(M+5140000)\Gamma_j\rceil,\qquad
 J=64h,\qquad \gamma_j=\frac{l_j(1+1/M)}{64M}.
$$
Use `M44363.w157367` with sizes $(21,9,3)$, $a=21$, $s=2$, $n=513$, parameter $K$, and the common threshold $Q$ computed below. Assign weights $\tau_i=w_i(1+1/M)/(64M)$ to the eight scaled variables and the same formula with weight 1 to a new symbol $Z$. Give all other symbols weight $1/4$.

The five active test values $A_f$ are $U_1,U_2,U_3$ at stage zero and $Y,H$ at stage one. Select a symbol $T_f$ for each and $Z$ for the dummy test of value 1 and power zero. Keep the old test powers $g_f\le k$ and use the excluded integer $P_0=\prod_f A_f$. These numerators are positive, divide $P_0$, and are pairwise coprime within each stage. Their logarithms are at most $h$, and $\log P_0\le5h$.

The new threshold costs satisfy
$$
 64(\gamma_j+1/K)\le (1+10^{-5})\Gamma_j+1
 \le \sum_{f\text{ at }j}g_f\log A_f/h.
$$
For stage zero the old lower estimate is still $(x+y+1-\sum c_i)D-4n^2(x+y+1)$ with $\sum c_i\le71/105$. Raising the weight of $X$ costs at most $10^6$ before rounding. For stage one use $(3\kappa+2)(y+1)$. See `price`, `stageZero` and `stageOne` in Lean.

## Coordinates chosen after the auxiliary prime

Assume $J\ge T=2^{120}k^2Q$. The theorem supplies a prime $q\nmid P_0$ with $q\le2J^{10}$. The estimate below gives $\log T\le 2^{75}$. By $\log(J/T)\le J/T-1$, we have $k^2 Q\log q\le J/64=h$ (`primeCost`). Put
$$
 L=\left\lceil\frac h{M\log q}\right\rceil,\qquad Z=q^{-L}.
$$
Thus $h/M\le L\log q\le (1+1/M)h/M$. Give each old variable of integer value $a_i$ the scaled value $a_i Z^{w_i}$. For each of the three relations homogenize to its maximum monomial weight using $Z$ of weight one. The resulting relations vanish and their degrees are at most $513M$.

For a test polynomial $A$ (write $H$ as $X+Y$), let $d_f$ be its maximum monomial weight, taking $d_H=M$ for $X+Y$ even if $w_Y<M$, and $A^*$ its homogenization. Choose
$$
 b_f=\lfloor\log A_f/\log q\rfloor,\qquad
 T_f=A_f/q^{b_f},\qquad R_f=q^{b_f}/q^{Ld_f}.
$$
Then $b_f\le Ld_f$ and $A^*=T_f R_f$. In particular $1\le T_f<q$ and $R_f\le1$. The numerator of $T_f$ is the prescribed integer.

One more relation works for **all five tests**. Put $b=\sum b_f$ and divide
$$
 q^{L+b}=a+P_0 c,\qquad 0\le a<P_0,\quad 0\le c\le q^L.
$$
The last bound follows from $P_0\ge q^b$. Take $C_0=a/q^b$, $C_1=c/q^L$. Then
$$
                   Z C_0+C_1\prod_f T_f=1.                            \tag{1}
$$
Here $C_0<q^5$ and $C_1\le1$. All new denominator exponents times $\log q$ are at most $5h$ for the symbols of weight $1/4$. For the others they are at most $\tau_i J$ by the bound for $L$. For every numerator $v$ and denominator $q^e$,
$Q(\log\max(1,|v|)-e\log q)\le5Q\log q\le J$.
The 9 defining polynomials have coefficients $0,\pm1$ and degrees at most $K$. This checks the quantifiers and bounds in `w157367`. We get a prime $\ell>K$ away from $qP_0$ and vanishing as in `M35199.w071004`.

## Transporting the two stages of vanishing

Here are details of the written polynomial argument. Use the ring on the coordinates of length-$n$ Witt vectors over the characteristic-$\ell$ field of `M56484.null`. The normalized degree of coordinate $a$ is $\ell^a/\ell^m$ for $0\le a\le m$. Multiply this by a symbol's weight for weighted degree. Write $[A]$ for the zeroth coordinate of $A$ raised to $\ell^m$. This is a ring homomorphism, and agrees with `M58801.w199037` on the integer polynomials. In particular $[Z]$ has normalized degree one.

Localize at $Z_0$ and substitute the new Witt vectors divided by $Z^{w_i}$ for the old ones. Denote this map on coordinate polynomials by $\Phi$. For a monomial of normalized degree $d$ and weighted degree $b'$ for the integer weights $w_i$, multiplying its image by $[Z]^l$ clears denominators whenever
$$
                            l\ge b'+512d.                              \tag{2}
$$
The result is homogeneous of weight $l$ for $(w_i,1)$ and has ordinary normalized degree at most $l$. To see this, divide $Z$ by the Teichmüller vector of $Z_0$, obtaining $1+V$ with $V_0=0$, $V_a=Z_a/Z_0^{\ell^a}$ for $a>0$. The first-coordinate kernel has $n$th power zero in length $n$ over characteristic $\ell$ (the Verschiebung filtration is multiplicative). Expand $(1+V)^{-w}$ in powers through $V^{n-1}$. Witt multiplication in coordinate $a$ is isobaric of degree $\ell^a$ in each operand with coordinate weights $\ell^j$, and addition is isobaric of that degree jointly. Thus the inverse unit contributes denominator exponent at most $512\ell^a$ in coordinate $a$, and the Teichmüller factor adds $w\ell^a$. This proves (2). Scaling each vector by the Teichmüller power of a common parameter with exponent its weight leaves the ratios unchanged, proving homogeneity. All integer weights are at least one. Compare the clearing calculation in `M51915`.

Call the intersection added at stage $j+1$ of `null` the new summand at $j$. For $F$ in this old summand, every monomial has $d\le k$, $d\le10000\Gamma_j$ and $b'\le M\Gamma_j+d$. Thus
$$
                         \widehat F=[Z]^{l_j}\Phi(F)
$$
is polynomial by (2), has normalized degree at most $l_j$, and has $\tau$-weight at most $\gamma_j$. We show by induction that it belongs to the corresponding new system's summand. It suffices to check the product subspace for each test.

First clear the representation to the larger exponent $S=4096Mk$. In the old product subspace, distribute sums so each term is a generator times a cofactor of normalized degree at most $k$. The cofactor clears with exponent $(M+512)k$. The possible generators are as follows.

* For $[A]^g$, multiplying its image by $[Z]^{d_f g}$ gives $[A^*]^g$. Subtract $[T_f]^g[R_f]^g$ using the difference of powers. The error is a multiple of $[A^*-T_f R_f]$, a source relation of normalized degree one. The resulting cofactors here cost at most $(M+2)k$ before adding the old cofactor and padding. The dummy generator is 1.
* The relation subspace `w783971` consists of images of source monomials of normalized degree $b'\in[1,k]$ in the coordinates of the three relations. Each old relation maps to its homogenization times $Z^{-d_i'}$, $d_i'\le513M$. Expand each Witt multiplication **before evaluating the new relation coordinates**. Separate isobaricity in the first operand preserves $b'$ exactly on the relation side. For the second operand the proof of (2) bounds the clearing exponent by $(513M+512)k$. After clearing, these second-operand coefficients have ordinary degree at most the clearing exponent by homogeneity in $Z$. The first-operand monomials are therefore eligible in the new relation subspace, including its lower cutoff.
* An earlier null element is a sum of elements from earlier summands, starting with zero. Each clears by induction with exponent $l_i\le 2Mk$ and becomes an earlier new null element.

Pad with powers of $[Z]$ to $S$ in every case. The clearing totals fit by $(513M+512)k+(M+512)k\le S$. We now have a representation of $[Z]^{S-l_j}\widehat F$ with the required generators and cofactor degrees at most $2S$. These are polynomial identities since localization at an indeterminate is injective.

Finally apply `splitUnity` with $z=[Z]$, $t=[T_f]$, $c=[C_0]$, $d=[C_1]\prod_{i\ne f}[T_i]$ and $r=1-zc-td$, the image of relation (1) with the indicated sign. It gives
$$
                  1=z^{S-l_j}A+t^gB+rE
$$
with coefficient degrees at most $6(S-l_j+g)$. Both `splitUnity` and `cancelScale` now use the same integer weight on the whole polynomial ring, giving coordinate $a$ weight $\ell^a$. Put $L_{\rm norm}=\ell^m$ and $D=6L_{\rm norm}$. Every bracketed symbol has integer weight $L_{\rm norm}$. The product bound is subadditive and the sum bound is a maximum. Divide the resulting bound by $L_{\rm norm}$ once. Use the entire generator subspace as $G$ and $2S L_{\rm norm}$ as the initial cofactor bound. Multiplication by $\widehat F$ now removes the extra power without division in the subspace. The last two terms use the test and the source relation of degree one. All cofactor degrees are at most $2S+6(S+k)\le K$. For the dummy test membership follows directly from the generator 1. This proves the induction.

Choose integer representatives of the scaled coordinates modulo $\ell^n$ by inverting $q$. At this evaluation $[Z]\ne0$. Every old stage-two element splits as a sum of old summands, each of whose cleared images vanishes. Divide by their respective powers of $[Z]$ **at this evaluation** and add. Applied to the certificate this forces $[Y(X+Y)]^{2\kappa+1}=0$ in the recovered variables. Their first coordinates are the original integers modulo $\ell$, so this contradicts $\ell\nmid YH$. No equality of the two clearing exponents is needed.

## Numerical threshold and verification scope

Expanding `w262951` and `w693083` in 67108 with $c=7\cdot21=147$ gives
$$
\begin{aligned}
 E&=(2K+2)^{20},\qquad P=(2K+2)^{22cn+40},\\
 b_*&=4\cdot2^{c\cdot11 n^2\cdot11^2}(128 n^3\,11^2(cn)^4 E^4)^{cn},\\
 u&=(P+1)b_*^2,\qquad v=((100u^3)^{200}3^{100n^2})^{(84n+94+2000)530},\\
 Q&=(v+1)P,\qquad T=2^{120}k^2Q.
\end{aligned}
$$
Lean bounds $T\le2^B$ with $B=10603537275271177900005$ and $B+1<2^{74}$. Thus $\log T\le2^{75}$ as used above. The contradiction for $64h\ge T$ and $h\ge2$ yields the stated bounds using $\log 2>1/2$.

Run `lake build AbcVanishing`. The division, polynomial splitting with degree bounds, weight and stage inequalities, auxiliary prime cost, numerical threshold and conditional last step are local Lean proofs. The external project, the old certificate specialization, the application-specific support bounds and the induction are written inputs. The [Witt transport](WittTransport.md) now covers polynomial clearance and the scaling law in Lean. MIT's [verification of the rational theorem](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#AbcInequalityRationalsProved) does not certify this modification.
