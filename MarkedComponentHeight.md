# Which primes can dominate the even base?

Fix distinct primes $d,e\ge7$, put $N=de$, $K=\mathbb Q(\mu_d)^+\mathbb Q(\mu_e)^+$ and $n=[K:\mathbb Q]=(d-1)(e-1)/4$. Consider a primitive equality of nonzero signed integers
$$
a^d+c^e=B^p,\qquad b=|B|=2^k L,\qquad k\ge1,\quad L\ \text{odd and squarefree}.
$$
There is an effective $P(d,e)$ with the following property. Let $p>P(d,e)$ be a prime splitting completely in $K$, equivalently $p\equiv\pm1$ independently modulo $d$ and $e$. If $\ell\mid L$, $\ell\equiv1\bmod Np$ and $\log\ell\ge\frac12\log b$, then **all primitive values of the Euler period polynomial $D_\ell$ must agree**. This test uses only $d,e,p,\ell$. Within the progression $1\bmod Np$, a set of primes of relative natural density at least $1-1/p$ fails it. Every such prime is excluded as a dominant divisor for all primitive outside bases and either ordering, including when $dep\mid B$. The cutoff has not been evaluated.

## The height of a quotient by one marked line

Above the previous effective cutoff the equality supplies an ordering in which the original primitive Euler factor $A=A_t$, $t=-a^d/c^e$ in that ordering, has a $K$-stable line $C_\lambda$ of cyclotomic character times the fixed quadratic character for every coefficient prime $\lambda\mid p$. Forgetting the other vector and the simultaneous scalar on the two-vector cover gives such a line. Its order is $p$ because the residue degree is one. Fix one line per coefficient prime. Write $b_r=v_r(b)$. The signed height estimate gives $h(t)\le p\log b+O_{d,e}(\log b)$. For $Y_\lambda=A/C_\lambda$ the fixed-family height comparison and the degree-$p$ isogeny inequality give, effectively,
$$
h_F(Y_\lambda)\le h_F(A)+\tfrac12\log p\ll_{d,e}p\log b.
$$
The bound for $A$ follows from the principally polarized model by its fixed-degree isogeny. [Modular alternative](MovingSupportRunge.md) · [Original lines and signed height estimate](ToricIsogenyHeight.md) · [Rémond, Proposition 2.1](https://www-fourier.univ-grenoble-alpes.fr/~remond/2476.pdf#page=2)

Let $\mathcal T$ consist of primes $r\mid b$ away from $2dep$ for which **some** $C_\lambda$ is the toric line at **some** place $v\mid r$ of $K$. Pass to a finite extension $K'$ giving semistable reduction and split toric uniformization at the places in question. Write $A=T/\Lambda$ locally. For the integer-normalized valuation at $w$, the geometric component group has order $[X_*(T):\operatorname{trop}_w\Lambda]$. At the middle cusp the primitive edge pairing has full rank $n$. Its form is the contact $v_w(1-t)=e(w/r)p b_r$ times a fixed positive rational form, up to the bounded lattice indices of the primitive projectors. Taking its determinant gives
$$
(\#\Phi_{A,w})^{1/n}\ge c_{d,e}\,e(w/r)\,p b_r
$$
with effective $c_{d,e}>0$. [Primitive monodromy lattice](ToricIsogenyHeight.md#finite-and-real-contributions-of-the-same-kernel) · [Component group from uniformization, Gao–Gu §4.3](https://arxiv.org/html/2608.22285v2#S4)

For a subgroup $H\subset A[p]$ of dimension $h$, let $j=\dim(H\cap T[p])$. After a further splitting extension, quotienting the torus by $H\cap T[p]$ enlarges its cocharacter lattice with index $p^j$. The periods inject into this quotient since their valuation map is injective. The preimage of the remaining $H/(H\cap T[p])$ enlarges the period lattice with index $p^{h-j}$. Its projection modulo old periods identifies with the image of $H$ in $\Lambda/p\Lambda$ by the torsion exact sequence. The new period lattice still injects under valuation since a multiple of each period is an old period and all torsion in the preimage was removed by quotienting the torus. Thus
$$
\#\Phi_{A/H,w}=p^{2j-h}\#\Phi_{A,w}.
$$
In particular a toric $C_\lambda$ multiplies the component order by $p$ at every $w\mid v$.

Gao–Gu's finite boundary-height inequality for a semistable $n$-dimensional abelian variety $Y/K'$ bounds the sum of $(\#\Phi_{Y,w})^{1/r_w}\log\mathrm Nw/[K':\mathbb Q]$ over bad places by $96h_F(Y)+8n\log(\pi\sqrt2)$, where $r_w$ is the toric rank. It applies to each individual quotient with arbitrary polarization. At a chosen toric line $r_w=n$. Summing over $w\mid v$ contributes at least $c_{d,e}p^{1+1/n}b_r\log r\,[K_v:\mathbb Q_r]/n$ by the local degree formula. Assign each $r\in\mathcal T$ to one witness $(v,\lambda)$, then sum the height upper bounds for the $n$ quotients. This proves
$$
p^{1/n}\sum_{r\in\mathcal T}b_r\log r\le C(d,e)\log b. \tag{1}
$$
Any fixed share $\delta>0$ carried by those primes forces $p\le(C(d,e)/\delta)^n$. At a prime away from $2dep$ carrying half the weight above the cutoff for $\delta=1/2$, every marked line at every place is transverse to the toric line. The two distinct stable lines split the original local representation on each coefficient factor. [Finite boundary-height inequality, Proposition 8.1](https://arxiv.org/html/2608.22285v2#S8)

## A test independent of the outside bases

At $\ell\equiv1\bmod Np$, choose an additive power-residue logarithm $\nu:\mathbb F_\ell^\times/\mathbb F_\ell^{\times p}\simeq\mathbb F_p$ and a primitive $N$-th root $\xi$ in $\mathbb F_\ell$. Write $r_0=(d-e)^{-1}$, $s_0=(d+e)^{-1}\bmod N$. The coefficients of $D_\ell$ are $A_0=-2\nu(N)$ and $A_i=\nu((1-\xi^{r_0 i})(1-\xi^{s_0 i}))$ for $0<i<N$. For $\omega$ of order $N$ in $\overline{\mathbb F}_p$, splitting on mode $u$ gives $D_\ell(\omega^u)=d\nu(a)$. Equation (1) requires splitting for every primitive mode at a dominant prime, hence $D_\ell\bmod\Phi_N$ is constant. Reversing the ordering negates $r_0$, changing the node factor by a root of unity of order dividing $2N$, whose log vanishes. The equality gives $d\nu(a)=e\nu(c)$. The earlier test comparing a single primitive value with its Frobenius is automatic when $p$ splits in $K$. [Euler period formula (2)](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve)

Write $x_i=\zeta_d^i+\zeta_d^{-i}$, $y_j=\zeta_e^j+\zeta_e^{-j}$ with the standard complex roots and reduce at a place over $\ell$. Index $\xi^{r_0 k}=\zeta_d^i\zeta_e^j$ by the Chinese remainder theorem. Then $\xi^{s_0 k}=\zeta_d^{-i}\zeta_e^j$. The node product is $\zeta_e^j(y_j-x_i)$, giving $A_{ij}=\nu(y_j-x_i)$ off $(0,0)$. On $\mathbb Z/d\times\mathbb Z/e$ the primitive frequencies have both coordinates nonzero. If their Fourier values are constant $c$, subtract $c$ from the array at $(0,0)$. Fourier inversion now expresses the adjusted array as a row function plus a column function. Conversely, such a decomposition off $(0,0)$ extends by choosing that entry, giving constant primitive values. Thus every rectangle avoiding the exceptional corner has vanishing alternating logarithm. Rectangles with a fixed nonzero reference row and column suffice, by solving for the two functions.

In particular $\ell$ must see a $p$-th power at every conjugate of
$$
U=\frac{(2-x_1)(y_j-x_2)}{(2-x_2)(y_j-x_1)}\in K,\qquad j=(e-1)/2.
$$
All conjugates occur because the condition uses every rectangle. The inequalities $y_j<x_2<x_1<2$ give $0<U<1$. The first ratio is $1/((1+\zeta_d)(1+\zeta_d^{-1}))$, a unit by $\Phi_d(-1)=1$. Each $y_j-x_i$ used here is, up to a root of unity, a product of two differences $1-\zeta_N^k$ with $(k,N)=1$. These are units since $\Phi_N(1)=1$. At every complex embedding, $|\sigma U|\le N^4$ follows by bounding the length of each nonzero chord between $N$-th roots between $4/N$ and $2$. If $U=u^p$ in $K$ with $p>8\log N/\log2$, then $u$ is a unit and every real $|\sigma u|<\sqrt2$. The nonzero integer $\mathrm N_{K/\mathbb Q}(u^2-1)$ would have absolute value strictly below one.

Put $F=\mathbb Q(\mu_N,\mu_p)$. As $[F:K]\mid4(p-1)$, taking norms shows $U\notin F^{\times p}$ in that range. Adjoining the $p$-th roots of all conjugates of $U$ gives a Galois extension $M/\mathbb Q$ of degree at least $p$ over $F$. At a dominant $\ell$ split in $F$, the residue test forces complete splitting in $M$ by Kummer theory. Chebotarev gives the stated lower bound on the excluded relative density. For each admissible $p,k$, fix any odd squarefree $L_0$ divisible by $dep$, including any previously forced odd divisors, and choose a failing $\ell>2^k L_0$. The resulting $b=2^k L_0\ell$ admits no equality at that exponent. [Kummer theory and Chebotarev, Milne](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## The remaining sections on the actual cover

At a surviving dominant prime the sum of the marked lines injects into $\Lambda/p\Lambda$ because its projection is injective on each distinct real-multiplication factor. Thus every subgroup of that sum of dimension $h$ has component-order ratio $p^{-h}$ at this place. The height amplification in (1) is exhausted there. Primes splitting in the field obtained from $F$ by adjoining $p$-th roots of all the nonzero conjugate node factors and $N$ pass the constant-value test with value zero. The equality would still require $a,c$ to be local $p$-th powers there.

On the actual two-vector cover the remaining labels at that prime have both quotient coordinates nonzero. The relative scalar group $\mathbb F_p^\times$ permutes their $p-1$ ratios transitively. Each label has pole degree $p^2$, including multiplicities, and the full pole divisor $D_\infty$ has degree $(p-1)(p+1)^2$. If a nonzero scalar eigenfunction in $L(uD_\infty)$ vanishes as a section to depth $v$ times one such label, its divisor forces the same vanishing on every such label. Counting degrees gives
$$
v/u\le (1+1/p)^2<2 .
$$
This rules out a single scalar character, including a pullback from the two projective-line markings, for the Runge argument requiring $v/u>2$ at half the weight. The earlier degree calculation and clearing denominators give integral sections without a common zero on the generic fibre. For the depth-three system with $u=1$, the product formula at an equality requires $M_p\ge p\log b/4$, and the forced prime divisors give $p\log b\gg_{d,e}p^4$. An effective logarithmic upper bound $M_p=o_{d,e}(p^4)$ for suitable linear combinations would close the dominant-prime case for these $p$. That estimate remains open. [Degree, integral normalization and product-formula bound](MiddleRayRanks.md#what-the-concentrated-place-height-estimate-still-needs)

When $p\equiv1\bmod N$ the remaining section problem admits a quotient of degree $D'=N(p+1)^2$. Divide the two-vector cover by the subgroup of index $N$ in the relative scalar group over $K$. The equality supplies its point by projection. Each of the $N$ nonzero-ratio labels has weight $p^2$, each of the two axis labels has weight $Np$, and the zero label has weight $N$, by counting vector pairs modulo the subgroup. For any union $E$ of at most $n$ labels and $p>N$, the divisor $4D'_\infty-12E$ has degree at least $4D'-12np^2>D'+2$ since $4n<N$, where $D'_\infty$ is the pole divisor of $z$. Riemann–Hurwitz at the three branch points gives $2g-2\le D'(1-1/d-1/e-1/p)$. Thus this system is basepoint-free on the generic fibre. Integral sections spanning it retain the depth-to-pole ratio $12/4$ in the product formula. Bounding their archimedean sizes would now suffice on this progression.

Equation (1) also handles dispersed prime factors when their failing weights sum to a fixed positive share. It applies to common odd multiplicity $m$ coprime to $2de$ with $b_r=v_r(b)$, and to arbitrary even bases whenever the earlier reducible orientation and height estimate hold. It allows $p\nmid B$. Small $p$, outside $3,4,5$, repeated exponents and the surviving supports remain beyond this test.

The finite-field checker evaluates the rectangles by modular powering. In its two certificate cases it independently checks constancy by polynomial arithmetic on all primitive modes and evaluates the node factors directly. At $(7,11,43,19867)$ the old gcd has full degree $60$, while the new test gives symbol $621\ne1$ at corner $(0,1)$. Reproduce it with `python3 -B verify_euler_periods.py --dominant 7 11 43 19867`. This checks the local formula independently of the unevaluated cutoff. Lean checks the two lattice indices, the share-to-cutoff implication, the node product identity and the strict real cross-ratio inequalities. The geometry, height, Fourier and number-field arguments are written proofs. [Period checker](verify_euler_periods.py) · [Lean lemmas](ThreePowers.lean)
