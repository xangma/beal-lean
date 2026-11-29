# A conductor test with three varying exponents

Let $X=A^r$, $Y=B^s$ and $H=C^p=X+Y$ be positive and pairwise coprime, with $r,s,p$ distinct primes greater than three. All three prime supports may vary. There are two conclusions. For the direct elliptic adaptation of the cube–square discriminant, the rational conductor has unavoidable squared factors. For the published hypergeometric Frey representation, a test at the two left exponents can prove residual irreducibility and exclude both CM specializations at the boundary.

## All rational twists of the adapted elliptic curve

The calibration $y^2=x^3+3Ax+2B^2$ for $A^3+B^4=H$ has discriminant $-1728H$. Assign $X$ to the cubic contribution to the discriminant and $Y$ to the square contribution. The ratio $4a_4^3:27a_6^2=X:Y$ fixes $j=1728X/H$. There is always a rational curve with this ratio. Every rational curve with the same $j$ is a quadratic twist of it, since $XYH\ne0$ and $j\ne0,1728$. With $d$ a squarefree signed integer the models are

$$
E_d:\ y^2=x^3+3XYd^2x+2XY^2d^3,\qquad
\Delta=-1728 X^2Y^3H d^6,\quad c_4=-144XYd^2,\quad c_6=-1728XY^2d^3 .
$$

Write $D=v_\ell(\Delta_{\min})$, $\delta=v_\ell(d)$, and let $f$ be the Artin conductor exponent on the actual $p$-torsion. In the table $\ell\nmid6p$ and residues modulo 12 lie in $[0,11]$.

| Place | $D$ | Reduction | $f$ |
| --- | --- | --- | --- |
| $\ell\mid X$, $\alpha=v_\ell X$ | $(2\alpha+6\delta)\bmod12$ | good if $D=0$, otherwise additive potentially good | $0$ or $2$, respectively |
| $\ell\mid Y$, $\beta=v_\ell Y$ | $(3\beta+6\delta)\bmod12$ | same criterion | $0$ or $2$, respectively |
| $\ell\mid H$, $\gamma=v_\ell H$, $\delta=0$ | $\gamma$ | multiplicative | $0$ since $p\mid\gamma$ |
| $\ell\mid H$, $\delta=1$ | $\gamma+6$ | additive, type $I_\gamma^*$ | $2$ |
| $\ell\nmid XYH$ | $6\delta$ | good or $I_0^*$ | $2\delta$ |

For $\ell>3$ minimalization of a short model scales by $\ell^k$ for $k=\min(\lfloor v_\ell(a_4)/4\rfloor,\lfloor v_\ell(a_6)/6\rfloor)$. At $X$ the second floor gives the minimum and at $Y$ the first does. At $H$ the valuation of $c_4$ is $2\delta$. For integral $j$, nonzero $D$ gives tame inertia of order $12/\gcd(12,D)$ because a good model requires $12\mid eD$ after ramification index $e$, and scaling achieves good reduction over the maximal unramified extension after adjoining an $e$-th root of a uniformizer for this least $e$. The order is prime to $p$ and the determinant is trivial on inertia, so a nonidentity generator has no fixed vector on $E_d[p]$. At a multiplicative place, Tate uniformization gives trivial residual inertia precisely when $p\mid-v_\ell(j)$. A ramified quadratic twist there has a scalar eigenvalue $-1$ on a tame inertia element. [Tate's algorithm](https://wstein.org/Tables/antwerp/tate/tate.pdf) · [Freitas–Kraus, Proposition 12](https://arxiv.org/pdf/1607.01218)

Choose $\delta=\alpha\bmod2$ at $X$, $\delta=\lfloor\beta/2\rfloor\bmod2$ at $Y$ and zero elsewhere. The product of the selected primes defines a single rational twist. Its two residues $D$ are $4(2\alpha\bmod3)$ and $3(\beta\bmod2)$. Conversely $12\mid2\alpha+6\delta$ requires $3\mid\alpha$, and $12\mid3\beta+6\delta$ requires $2\mid\beta$. The minimum conductor away from $6p$ over **all** rational curves of this $j$ is therefore

$$
U^2V^2,\quad
U=\prod_{\substack{\ell\mid A,\ \ell\nmid6p\\3\nmid r v_\ell(A)}}\ell,\qquad
V=\prod_{\substack{\ell\mid B,\ \ell\nmid6p\\2\nmid s v_\ell(B)}}\ell .
$$

For squarefree bases every eligible prime in $AB$ survives. Permuting the signed terms changes which two supports occur. Arbitrarily large primes are allowed by the local power equation itself. For any $\ell\nmid6rsp$, take $A=\ell,B=1$ and lift $C^p=1+\ell^r$ from $C=1\bmod\ell$. Interchange $A,B$ for the other left base. At $C=\ell$, $A=1$, lift $B^s=\ell^p-1$ from $-1$. These are local solutions. The formulas also cover nonsquarefree bases, repeated left exponents and a fourth power on the left. A cube in the cubic slot or a fourth power in the square slot removes its entire product. A fourth power on the right supplies no odd $p$ automatically dividing its multiplicity. For a different residual prime the multiplicative row retains exponent one whenever $p\nmid\gamma$. [Lean valuation identities](ThreePowers.lean) · [PARI check of minimal models and elliptic conductors](verify_adapted_frey.gp)

At $\ell=p>3$ the same minimal discriminants and reduction types hold. The Weil pairing forces ramification on $E_d[p]$ there. At $2,3$ unit data can affect minimality. For an exact rule over $\mathbb Q_\ell$, start with $y^2=x^3+a_4x+a_6$. Take the largest $0\le k\le v_\ell(\Delta)/12$ for which the five quantities
$$
2z,\quad 3w-z^2,\quad 2t,\quad a_4+3w^2-2zt,\quad a_6+w a_4+w^3-t^2
$$
have valuations at least $k,2k,3k,4k,6k$ for some $w,z,t\in\mathbb Z_\ell$. These are the integrality conditions for a Weierstrass change with scale $\ell^k$. For $k\ge1$ the first and third force $z,t$ integral and the second forces $w$ integral (at $3$, $3^k\mid z$). Thus $D=v_\ell(\Delta)-12k$. It gives good reduction for $D=0$, multiplicative when $D>0$ and $v_\ell(c_4)=4k$, and additive otherwise. For additive potentially good reduction the inertia order divides 24, so reduction mod $p$ preserves its conductor. For additive potentially multiplicative reduction the exponent is twice the conductor exponent of the splitting character of $\mathbb Q_\ell(\sqrt{-c_6})$, by the twisted Tate representation. In all cases $f_2\le8$, $f_3\le5$. [Tate's algorithm](https://wstein.org/Tables/antwerp/tate/tate.pdf) · [Brumer–Kramer, Theorem 6.2](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf)

## The field cost of elliptic cancellation

Over $F=\mathbb Q(\sqrt[3]{X},\sqrt Y)$ the curve
$$
y^2=x^3+3\sqrt[3]X\,x+2\sqrt Y
$$
has integral coefficients and $\Delta=-1728H$. At every $\lambda\nmid6$ it has good reduction away from $C$ and multiplicative reduction with minimal discriminant valuation $p v_\lambda(C)$ above $C$. Its prime-to-$p$ residual conductor has norm at most $2^{8d}3^{5d}$ for $d=[F:\mathbb Q]\le6$. Indeed the elliptic conductor exponents at $2,3$ are at most $2+6v_\lambda(2)$ and $2+3v_\lambda(3)$, and reduction can only lower the conductor away from $p$. [Brumer–Kramer](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf) · [von Känel, elliptic specialization of the bounds](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlms/tlu003)

**Necessary field discriminant.** Let $L$ be any number field over which some elliptic curve of this $j$ has unramified $p$-torsion at every place above $UV$. Its root discriminant satisfies
$$
|\operatorname{disc}L|^{1/[L:\mathbb Q]}\ \ge\ U^{2/3}V^{1/2}.
$$
At each such place the curve has potentially good reduction. Its finite tame inertia of order prime to $p$ must be trivial. On a good model $j=c_4^3/\Delta$ and $j-1728=c_6^2/\Delta$. At $\ell\mid U$, the valuation of $j$ forces $3\mid e_\lambda\alpha$ at every $\lambda\mid\ell$, hence $3\mid e_\lambda$. At $\ell\mid V$, $j-1728=-1728Y/H$ similarly gives $2\mid e_\lambda$. Summing the local different bounds $f_\lambda(e_\lambda-1)$ gives the inequality. In $F$ both contributions are sharp. Adjoining the nonunit radical gives tame index three or two, and the other radical of a unit is unramified at that prime. Thus a relative conductor bound for this elliptic template transfers the varying supports into its field discriminant. This conclusion covers every twist with the specified $j$. [Dedekind's different bound and discriminant formula](https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf#page=12)

## An exponent-dependent field and an irreducibility test

Write the same equality $a^q+b^p+c^h=0$ with $q>h>3$ the two left exponents in decreasing order, $a,c$ their positive bases and $b=-C$. Put $t=-a^q/c^h$ and $K=\mathbb Q(\zeta_q)^+\mathbb Q(\zeta_h)^+$. The plus hypergeometric motive of Golfieri Madriaga–Pacetti, with parameters $(1/h,-1/h),(1/q,-1/q)$, has cusp inertia of orders $q,h$ at $0,\infty$ and unipotent inertia at $1$. The orders of $t$ and $1-t$ supplied by the equality match these three groups. For an irreducible residual representation at $\mathfrak p\mid p$, PVT's Theorem 1 gives unramifiedness away from $pqh$. The conductor tables bound the prime-to-$p$ conductor by $\operatorname{rad}(qh\mathcal O_K)^3$. The same bound holds for the global semisimplification in the reducible case because outside $pqh$ inertia is trivial or unipotent in characteristic zero. Each of the two residual characters is then trivial on inertia. In particular its conductor norm is at most $q^{3(h-1)/2}h^{3(q-1)/2}$, since the two ramification indices are $(q-1)/2,(h-1)/2$. The field and bound depend only on the exponents. For modularity of this general plus motive we use the hypotheses $q\mid a$ **and** $h\mid c$ in the originating proof. PVT's Theorem 2.1(5) states a weaker divisibility hypothesis and cites a theorem for a different family. The simultaneous case here follows directly from Golfieri Madriaga–Pacetti's Theorem 5.7. [Golfieri Madriaga–Pacetti, §§4–5, especially Theorem 5.7](https://arxiv.org/html/2412.08804v2#S5) · [Pacetti–Villagra Torcomian (PVT), Theorems 1 and 2.1, Corollary 3.11 and Proposition 3.14](https://arxiv.org/html/2512.17845v1)

**Corollary.** Each row independently proves absolute irreducibility of the plus representation at every $\mathfrak p\mid p$ and residual conductor exponent three at every place over the indicated prime. Each rules out a specified residual CM specialization. When both rows hold, the plus motive is modular up to Tate twist, the prime-to-$p$ conductor equals $\operatorname{rad}(qh\mathcal O_K)^3$, and both CM boundary specializations are excluded.

| Hypotheses | Prime | Excluded specialization |
| --- | --- | --- |
| $h\mid c$ and $(4a^q)^{h-1}\not\equiv1\pmod{h^2}$ | $h$ | $t=0$ |
| $q\mid a$ and $(4c^h)^{q-1}\not\equiv1\pmod{q^2}$ | $q$ | $t=\infty$ |

For the first row $h\nmid ab$ by primitivity. PVT's degree-$h$ polynomial $F(T)$ in Lemma 3.13 is $T^h+4a^q\bmod h^2$, since its other terms contain $c^2$ or $c^h$. The constant after translating by $-2c^h-4a^q$ is $4a^q-(4a^q)^h\bmod h^2$. The hypothesis gives valuation one. The translated polynomial is Eisenstein, so Corollary 3.11 gives characteristic-zero conductor three. Proposition 3.14 gives the interchanged computation for the other row. [PVT, §3.2.3 and §3.3](https://arxiv.org/html/2512.17845v1#S3) · [Exact checks of the shifted polynomial](verify_adapted_frey.gp)

The determinant is unramified at the indicated place. Indeed the weight-two system is a rank-two component of a Jacobian factor with real multiplication by $K$ defined over $K$. A compatible polarization gives determinant cyclotomic there by the alternating Weil pairing. Explicitly one may project any polarization form onto the sum of its diagonal blocks for the real embeddings of $K$. The sum is rational by Galois invariance, positive since the projectors are real, and the action of $K$ is self-adjoint on it. A Tate twist preserves unramifiedness of the determinant away from $p$. In characteristic zero, an inertia-fixed vector would force both diagonal characters on wild inertia to be trivial. Its finite characteristic-zero image would be unipotent and hence trivial. Thus conductor three gives codimension two of invariants and Swan conductor one. All positive ramification groups have order prime to $p$ in the image, so their invariant dimensions, hence the Swan conductor, survive reduction on any stable lattice. If the residual local representation had a line over the algebraic closure, its two diagonal characters would have inverse restrictions to wild inertia. Their Swan conductors are equal integers by Hasse–Arf. Their sum cannot be one. This proves local and global absolute irreducibility and gives residual conductor $2+1=3$. More generally the same argument applies whenever the relevant PVT conductor table gives three, including unit inputs detected by their translated-polynomial test. [PVT, §2.2, Jacobian realization](https://arxiv.org/html/2512.17845v1#S2.SS2)

At $t=0$ the characteristic-zero exponent at $h$ is at most two, and at $t=\infty$ the exponent at $q$ is at most two. Reduction cannot increase either. This proves the stated exclusions for the same exponents and residual prime. The two hypotheses are simultaneously compatible with the local power equations for every choice of $q,h,p$. At $h$ set $c=h$, $a=1+kh$. All but one $k\bmod h$ give the required inequality by expanding to first order, since $q(h-1)$ is a unit. The equation for $b$ lifts from $-1\bmod h$ since $h\ne p$. Interchange the roles at $q$ and use the Chinese remainder theorem for the two prescriptions. This verifies local compatibility at the two specified primes. The marked point $t=1$ has unipotent monodromy and does not give a cuspidal boundary form in this comparison. [PVT, Remark 4.3 and Lemmas 4.4–4.5](https://arxiv.org/html/2512.17845v1#S4)

Excluding a positive solution in the simultaneous case still requires eliminating every other form of that conductor over the varying fields $K$, including any nonboundary specializations. The [signed conductor tests and descent theorem](FreyConductorCoverage.md) give an irreducibility criterion in the conductor-two row and exclude rational base changes on an infinite family of exponent triples. The independent height test and its exact remaining estimate are in [PowerWronskian.md](PowerWronskian.md).
