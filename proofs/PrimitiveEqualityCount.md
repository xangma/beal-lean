# Counting primitive three-power sums by height

Let $N(T)$ count positive integer triples $X\le Y,\ X+Y=H\le T$, with $\gcd(X,Y)=1$, in which each term is a fourth power or an odd prime power of exponent at least three. A term triple counts once however many presentations it has.

**Theorem.** For each integer $k\ge1$ there is a computable $C_k$ such that $N(T)\le C_k T^{1/k}$ for every real $T\ge2$. Thus $N(T)\ll_\epsilon T^\epsilon$ for every $\epsilon>0$, with one constant for all labels and all bases. This rules out growth as a positive power of $T$. It permits an isolated counterexample and even infinitely many sufficiently sparse counterexamples.

Yi Yu's November 30, 2026 preprint already derives the $O_\epsilon(T^\epsilon)$ conclusion for the broader Fermat–Catalan count. Its Theorem 1 bounds the part with a label at least $21h^5$ by an effective $O_h(T^{2/h})$, for integers $h\ge3$, and uses Darmon–Granville for the finite box. Yu fixes the base of the isolated term and counts all its powers using the Beukers–Schlickewei unit equation. The independent derivation below counts all multiplicities on a prescribed prime support using a published theorem of Evertse and Silverman. The last section gives a computable constant also for the full count. [Yu, Theorem 1 and its corollary on p. 4](https://doi.org/10.5281/zenodo.24700489)

## Counting the other two powers on a prescribed support

Fix integers $r,s\ge3$, signs $\sigma,\tau\in\{-1,1\}$, and a squarefree integer $R\ge1$. The number of positive coprime pairs $(a,b)$ with
$$
 W=\sigma a^r+\tau b^s>0,\qquad \operatorname{rad}(W)\mid R
$$
is at most $C_{r,s}R^{E_{r,s}}$, for the explicit constants below. Take $\operatorname{rad}(1)=1$. The estimate allows every multiplicity in $W$ simultaneously and imposes no prime restriction on $ab$.

Put $m=\operatorname{lcm}(r,s),\ i=m/r,\ j=m/s$. Write $W=Dw^m$ with $0\le v_\ell(D)<m$ at every prime. There are at most $m^{\omega(R)}$ choices of $D$. For each one the rational coordinates
$$
 x=a/w^i,\qquad y=b/w^j,\qquad y^s=f(x),\quad f(U)=\tau(D-\sigma U^r)
$$
are integral away from the primes of $R$. For $W=z^p$, writing $p=\nu m+j_0$ first gives the same diagonal equation with right side $z^{j_0}$ after scaling by powers of $z^\nu$. It becomes the fixed equation $\sigma x^r+\tau y^s=1$ over $\mathbb Q(z^{1/m})$ by dividing the two coordinates by $z^{j_0/r}$ and $z^{j_0/s}$. Removing all remaining $m$-th powers gives the $D$ above. Coprimality gives $\gcd(a,W)=1$, so $x$ has denominator exactly $w^i$ and numerator $a$. Thus $D,x$ recover $w,a$ and then the unique positive $b$. This is where primitivity is essential.

Take $S$ to consist of the real place of $\mathbb Q$ and the prime divisors of $rR$, and write $t=|S|$. The polynomial has $r$ simple roots and discriminant of absolute value $r^r D^{r-1}$, a unit outside $S$. Evertse–Silverman's Theorem 1(a) bounds the number of $S$-integral $x$ with $f(x)\in\mathbb Q^{\times s}$ by
$$
 17^{M'(6+t)}s^{2M't+\kappa_s(L)}
$$
for any field $L/\mathbb Q$ of degree $M'$ containing two distinct roots. In their Lemma 1 the class-group factor bounds the size of the $s$-torsion of a quotient of $\mathrm{Cl}(L)$. One can use the number of nontrivial cyclic factors in an invariant-factor decomposition of $\mathrm{Cl}(L)$ in place of $\kappa_s(L)$. It is at most $\log_2 h_L$, where $h_L=|\mathrm{Cl}(L)|$, so $h_L^s$ suffices. The theorem includes $s=4$ and the genus-one pair $r=s=3$. [Evertse–Silverman, Theorem 1(a) and Lemma 1](https://ir.cwi.nl/pub/1788/1788D.pdf#page=2)

To bound the class number uniformly in the primes of $R$, set $F=\mathbb Q(\zeta_{2r})$, $d=[F:\mathbb Q]$, $M=rd$, $t_0=1+\omega(r)$, and
$$
 \Delta_0=|\operatorname{disc} F|^r r^{rd},\qquad e_0=d(r-1)^2.
$$
Strip $r$-th powers from $D$, leaving $D_0\mid R^{r-1}$. Then $L=F(D_0^{1/r})$ contains all roots of $f$ for either sign and $M'\le M$. The relative field discriminant divides the polynomial discriminant ideal of the integral generator's minimal polynomial. That monic polynomial divides $U^r-D_0$ over $\mathcal O_F$, so its discriminant divides the latter's by the product and resultant formula. The tower formula gives $|\operatorname{disc} L|\le\Delta_0 R^{e_0}$, including reducible binomials. Minkowski's bound gives a representative of every ideal class of norm at most $U=2^M\sqrt{|\operatorname{disc} L|}$. Counting ideals by $U^2\zeta_L(2)\le U^2\zeta(2)^M$ gives $h_L\le 8^M|\operatorname{disc} L|$. Now $t\le t_0+\omega(R)$ and $2^{\omega(R)}\le R$. Summing over $D$, one may take
$$
 C_{r,s}=17^{6M}(17s^2)^{Mt_0}(8^M\Delta_0)^s,\qquad
 E_{r,s}=m+M(5+2s)+s e_0 .
$$
This bounds actual integer pairs. The earlier support estimate bounded the number of possible exponents on $W$. [Exponent count with free multiplicities](ExponentDepths.md#other-supports-and-the-remaining-question)

## Combining the exponent ranges

If one summand is 1, the other and $H$ would be consecutive nonunit perfect powers. The only such pair is $8,9$, and 9 has no reduced label. Two unit summands give $H=2$. For the remaining terms every available label is at most $\log_2 T$. Choose one presentation per term, for instance the largest available label. [Mihăilescu's consecutive-power theorem](https://doi.org/10.1515/crll.2004.048)

1. First fix $L_0=\max(5,4k)$. There are at most $T^{1/L_0}\lfloor\log_2T\rfloor$ possible term values having label at least $L_0$. If two terms have such labels, their positions and values determine the third. Their contribution is at most $3T^{2/L_0}(\log_2 T)^2$, hence at most an effective multiple of $T^{1/k}$.
2. **After fixing $L_0$** take $E_*=\max_{3\le r,s<L_0} E_{r,s}$ and $P_0=\max(L_0,k(E_*+1))$. If only one label is at least $L_0$ and that label $p$ is at least $P_0$, isolate its term $W=z^p$, wherever it occurs in the sum. The other two powers have fixed labels below $L_0$ and some signs in the support estimate. In particular a fourth power retains a positive base in every ordering. Now $R=\operatorname{rad}(z)\le z\le T^{1/P_0}$. Sum the estimate over squarefree $R\le Z=\lfloor T^{1/P_0}\rfloor$. Since $\sum_{R\le Z}R^{E_*}\le Z^{E_*+1}\le T^{1/k}$, only a constant depending on $k$ remains, including the finitely many pairs, signs and term positions. This sum already covers all possible $p$ and all the valuations of $z$.
3. Every remaining label is below $P_0$, fixed before $T$ is given. For each ordered triple the reciprocal sum is less than one except at $(3,3,3)$, which Fermat's theorem for cubes excludes. Darmon–Granville's Theorem 2 gives finitely many primitive solutions to each of the remaining signatures. Summing over this finite box proves the asserted order of growth. All repetitions and all placements of 4 are included. [Darmon–Granville, Theorem 2](https://doi.org/10.1112/blms/27.6.513)

## Computing a constant for the finite box

The preceding finiteness argument leaves its contribution unspecified. For a computable $C_k$ it suffices to bound the **bounded-height count** in each fixed hyperbolic signature by an effective polynomial in $1+\log T$. The following construction avoids computing any Mordell–Weil generators or heights of all solutions.

Fix one such signature $(r,s,u)$. Take a three-point Galois cover $\pi:D\to\mathbb P^1$ of exact branch orders $r,s,u$. Its genus is at least two by Riemann–Hurwitz. One can enumerate Belyi maps with these orders, testing the deck group, until a Galois cover is obtained. Fix its defining field, enlarged to define all deck maps. Compute a finite set of bad rational primes by spreading out the cover and the disjoint branch sections, also including the primes of its degree and of the field discriminant. For example, enlarge the set using equations until the projective source is smooth and the finite map is étale off the sections with the indicated tame orders on them. These conditions are checkable by elimination, and hold after inverting a finite integer. [Darmon–Granville, §3, Propositions 3.1 and 3.2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=13) · [Javanpeykar–Voight, §4](https://jvoight.github.io/articles/belyidegree-14102018.pdf#page=11)

For the actual $t=X/H$, the three contact orders at good primes are multiples of the respective branch orders by primitivity and the power hypotheses. Over the defining field $K_0$ a point field has degree at most $\deg\pi$ and is unramified outside that fixed set. Its absolute degree is at most $[K_0:\mathbb Q]\deg\pi$. Take the normal compositum of the effective Hermite–Minkowski list of fields with those bounds. The list is computable since at each possible discriminant prime $\ell$ its exponent for a field of degree $n$ is at most $n(1+\lfloor\log_\ell n\rfloor)$. Thus every $t$ being counted lifts to a point on the **same** curve over one computable number field. The construction of the cover and fields depends only on the fixed labels. [Fixed-signature field bound](LiftedPointHeight.md#a-cover-and-a-field-chosen-from-the-exponents)

Enlarge the field to include a base point of $D$, the data of its Abel–Jacobi embedding $\iota:D\hookrightarrow J$ and $J[2]$, and call it $K$. Use a sufficiently high power of a symmetric ample bundle for a projectively normal embedding of $J$. For an explicit search one may enumerate, over number fields, a smooth geometrically connected commutative projective group with group-law charts, a closed immersion of $D$, and quartic forms giving doubling with no common zero on the group. Elimination checks these conditions. The embedded Jacobian ensures termination, and any such group works in its place after adjoining its 2-torsion. The quartic doubling map gives a symmetric polarization since $[2]^*\mathcal L\simeq\mathcal L^{\otimes4}$. With $\Sigma$ the finite places above 2 and of bad reduction for $J$ (a computable superset suffices), Kummer theory over $K$ gives
$$
 \rho=\operatorname{rank}J(K)
 \le 2\dim J\left(r_1(K)+r_2(K)+|\Sigma|+\log_2 h_K\right).
$$
Indeed, division by two at good odd places is unramified. Each Kummer coordinate has even valuations off $\Sigma$, so its dimension is bounded by the $\Sigma$-unit rank plus one and the 2-rank of the localized class group. Minkowski gives an effective upper bound for $h_K$. [Fixed-field rank and height argument](ExponentDepths.md#rank-and-effectivity)

There are effective constants $c,c_0$ with
$$
 h(\iota(Q))\le c(1+h(\pi(Q))),\qquad
 |\widehat h(V)-h(V)|\le c_0\quad(V\in J(\overline{\mathbb Q})).
$$
For the first inequality, each affine coordinate of the embedded curve satisfies a nonzero polynomial over $K[t]$ by finiteness of $\pi$. Specializing and bounding the heights of polynomial roots proves it outside a computable finite set of $t$. Each exceptional fibre is computable and can also be counted separately. For the second, the projective Nullstellensatz applied to the quartic doubling forms on $J$ gives an effective bound on $|h(2V)-4h(V)|$. Telescoping gives $c_0$. Let $M_0\ge1$ be an effective upper bound for the number of $K$-points of the ambient projective space of height $\le c_0+1$, obtained by bounding the integral minimal polynomials of affine coordinates on its standard charts. This bounds torsion. A nontorsion point of canonical height $\le4^{-M_0}$ would have $M_0+1$ distinct iterated doublings of height at most $c_0+1$. The Mordell–Weil lattice modulo torsion thus has minimum norm at least $2^{-M_0}$.

Distinct primitive triples give distinct reduced fractions $X/H$, of logarithmic height $\log H$. Packing disjoint balls of radius $2^{-M_0-1}$ in the rank-$\rho$ lattice's real span, and restoring torsion, bounds their number up to $T$ by an effective multiple of $(1+\log T)^{\rho/2}$, plus the finitely many exceptional parameters. An effective rank upper bound suffices. For fixed $b,k$ the maximum of $(1+x)^b e^{-x/k}$ on $x\ge0$ is computable. Summing the resulting bounds over the finite box gives a procedure for $C_k$. No numerical $C_k$ or maximum height of a counterexample is obtained here.

General uniform Mordell bounds retain a Jacobian rank as input. The rank estimate here concerns a fixed field and cover only after both exponent cutoffs. Lean checks the signed scaling, recovery from a reduced coordinate, and the integer exponent inequality used in the second cutoff. The counting and effectivity arguments are written proofs. [Dimitrov–Gao–Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04) · [Lean declarations](../lean/ThreePowers.lean)
