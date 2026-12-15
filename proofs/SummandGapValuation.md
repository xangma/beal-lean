# The dyadic valuation on the curve from the summand difference

**Theorem.** For each positive squarefree $N$ there is a constant $C(N)>0$ with the following property. Take coprime integers $X>Y>0$, put $H=X+Y$ and $g=X-Y$, and suppose $\operatorname{sf}(XYHg)=N$. For the unique even member $E$ of $(X,Y,H)$,
$$
 v_2(E)\le C(N)\bigl(1+\log\log(3H)\bigr).
$$
All logarithms are natural. A certified Mordell–Weil basis of $y^2=x^3-N^2x$ over $\mathbb Q$ suffices to compute a valid constant. In a primitive three-power equality, the left side is exactly $s\,v_2(w)$ for every presentation $E=w^s$. The other two powers and minimality of $H$ are unnecessary for the estimate.

## Which translate records the even term

Let $NV^2=XYHg$ with $V>0$. The curve $\mathcal E_N$ has discriminant $64N^6$. Substituting $x=NX/Y$ gives $x^3-N^2x=N^3XHg/Y^3=(N^2V/Y^2)^2$, so $P=(NX/Y,N^2V/Y^2)$ is a rational point. Write $T_e=(e,0)$ for $e=0,N,-N$. If $e',e''$ are the other two roots of the cubic, the chord through $P,T_e$ gives
$$
 x(P+T_e)=e+\frac{(e-e')(e-e'')}{x(P)-e}.
$$
Here $x(P)>N$, so all three translates are affine. Their abscissae in the order $e=0,N,-N$ are $-NY/X,\ NH/g,\ -Ng/H$.

Put $k=v_2(E)$ and $\delta=v_2(N)\in\{0,1\}$. It suffices to treat $k\ge3$, as holds for every genuine even power in the question. Primitivity gives the following **reduced** pole depths.

| Even term | Point $Q$ | $x(Q)$ | $\delta$ | $-v_2(x(Q))$ |
| --- | --- | --- | --- | --- |
| $Y$ | $P$ | $NX/Y$ | $k\bmod 2$ | $k-\delta$ |
| $X$ | $P+T_0$ | $-NY/X$ | $k\bmod 2$ | $k-\delta$ |
| $H$ | $P+T_{-N}$ | $-Ng/H$ | $(k+1)\bmod 2$ | $k-1-\delta$ |

For an even summand the other summand, $H$ and $g$ are odd. For an even height, $g=H-2Y\equiv2\bmod 4$ since $Y$ is odd. Taking the parity of $v_2(XYHg)$ gives $\delta$ in each row. Thus all three pole depths are even and at least two, including $k=3$. With $|2|_2=1/2$ we have the exact identity
$$
 k=\delta+\mathbf 1_{E=H}+\frac{\log|x(Q)|_2}{\log 2}.                       \tag{1}
$$

A point with this pole has infinite order. For such a point $W=(x,y)$ we have $y\ne0$, $2v_2(y)=3v_2(x)$ and $v_2(x^2+N^2)=2v_2(x)$. The duplication formula $x(2W)=(x^2+N^2)^2/(4y^2)$ therefore gives $v_2(x(2W))=v_2(x)-2$. Its successive doubles are distinct. Translation by rational two-torsion leaves $\hat h$ unchanged and hence $P$ also has infinite order. Rank zero rules out the whole range $k\ge3$ for these data. For an ordinary sum with $k\le2$ take $C(N)\ge2$.

## The estimate on the fixed curve

Fix a basis $\mathcal B=(B_1,\ldots,B_\rho)$ modulo torsion of $\mathcal E_N(\mathbb Q)$ when $\rho>0$. Use the canonical height normalization $\hat h=\tfrac12 h_x+O_N(1)$, where $h_x$ is the logarithmic height of the reduced rational abscissa. Write $Q=\sum m_iB_i+T$ with $T$ torsion, $M=\max_i|m_i|\ge1$, and $\log^+ a=\max(1,\log a)$ with $\log^+0=1$. Bosser–Surroca, Proposition 4.3, for $K_0=K=\mathbb Q$ and place 2 gives
$$
 \log|x(Q)|_2\le B_2(N,\mathcal B)\log^+ M.                                   \tag{2}
$$
The coefficient in that proposition specializes to
$$
 \kappa_3^{\rho^2}\rho^{2\rho^2}2^{8\rho^2+\kappa_4\rho}
 \bigl(\log^+ h_*\bigr)^{\rho+3}\prod_{i=1}^{\rho}\max(1,\hat h(B_i)),
 \qquad h_*=\max_i\hat h(B_i).
$$
The curve constants here are for the integral short equation with coefficients $-N^2,0$. The estimate has one factor $\log^+ M$. [Bosser–Surroca, §4.2, Proposition 4.3](https://arxiv.org/pdf/1208.2693#page=7) · [Journal publication](https://doi.org/10.1007/s11139-012-9440-4)

In particular, 2 divides the discriminant in every case. In the source the elliptic exponential uses the open disk $|z|_2<2^{-1/2}$, which over $\mathbb Q_2$ is $2\mathbb Z_2$. Its image is the origin together with $|x|_2>2$ on this very model. Equation (1) puts $Q$ in that image. For arbitrary basis points the proof multiplies by the exponent $\nu_2$ of the finite local quotient by the image. The proof of Lemma 4.4 even gives $\nu_2\le(5/2)\max(4,v_2(\Delta_{\min}))2^{1+v_2(\Delta)/12}\le120$ here, since $v_2(\Delta)=6+6\delta$. The logarithm of $[\nu_2]Q$ is nonzero and the torsion summand dies in the torsion-free disk. Lemma 4.5 controls multiplication at a pole. Corollary 4.7 includes residue characteristic two. These local statements apply with arbitrary other denominator primes. The deep input is Proposition 4.3 as published. Its proof invokes the estimate attributed to Hirata in Theorem 4.6, cited there as work in progress. [Bosser–Surroca, (12), Lemmas 4.4–4.5 and proof of Proposition 4.3](https://arxiv.org/pdf/1208.2693#page=9)

The reduced abscissa of $P$ has numerator $NX/\gcd(N,Y)$ and denominator $Y/\gcd(N,Y)$. Hence $h_x(P)\le\log(NH)$. Lemma 4.9 gives $\hat h(Q)=\hat h(P)\le\tfrac12\log(NH)+\kappa_8(N)$ with a computable $\kappa_8$, for example $\log(64N^6)/12+\log(1728)/8+1.07$ as in the paper. With $L=\log(3H)>1$ and $A_N=1+\tfrac12\log N+\kappa_8(N)$ this gives $\hat h(Q)\le A_N L$. Write $\lambda>0$ for the least eigenvalue of the height pairing matrix on $\mathcal B$. Then $\lambda M^2\le\hat h(Q)$ by Lemma 4.8. Consequently
$$
 \log^+ M\le 1+\tfrac12\log\max(1,A_N/\lambda)+\tfrac12\log L.
$$
Combining this with (1) and (2) proves the theorem, for example with
$$
 C(N)=2+\frac{B_2(N,\mathcal B)}{\log 2}
          \left(1+\tfrac12\log\max(1,A_N/\lambda)\right).
$$
[Bosser–Surroca, Lemmas 4.8–4.9](https://arxiv.org/pdf/1208.2693#page=13)

Every fixed curve has a Mordell–Weil basis, which proves existence for every $N$. Given a certified basis, the local linear-form bound uses effective constants. The generator heights and height pairings can be enclosed to arbitrary precision by duplication and Lemma 4.9. Positivity of the pairing ensures that increasing precision eventually certifies a positive rational lower bound for $\lambda$. Rounding all other constants upwards suffices. The argument gives no unconditional procedure that starts with every $N$ and finds a full basis or bounds the necessary generator heights. A descent rank upper bound or a single point furnished by the equality does not certify these data at arbitrary rank. [Bosser–Surroca, §§3–4](https://arxiv.org/pdf/1208.2693#page=4) · [Poonen on computing Mordell–Weil rank](https://math.mit.edu/~poonen/f01/weakmw.pdf#page=2)

## What follows for the actual labels

For fixed $N$, (1)–(2) imply $H\ge \tfrac13\exp(\exp(s\,v_2(w)/C(N)-1))$. This excludes every fixed-$N$ sequence of primitive equalities in which $s/(1+\log\log(3H))$ is unbounded.

In a three-power equality take an odd prime $t$ actually dividing a term $T$. Use $Q=P,P+T_0,P+T_{-N}$ respectively for $T=Y,X,H$, even when this differs from the dyadic choice. Each translate is nontorsion by the dyadic proof for $P$. We get exactly $-v_t(x(Q))=v_t(T)-v_t(N)$. In the height row $g\equiv-2Y\bmod t$ is a unit. In either summand row the other summand is a unit. Proposition 4.3 at $t$ now bounds $v_t(T)$ by $C(N,t)(1+\log\log(3H))$. For every nonsquare odd term $T$, some odd $t$ occurs to odd multiplicity on $T$ and is prime to the other two terms and $g$. Hence $t\mid N$. Taking the maximum of the constants over 2 and the odd primes dividing $N$ bounds the labels of the even term and of **each nonsquare odd term** on the same equality. In fact an odd square term is coprime to $N$, since each of its prime divisors has even multiplicity and misses the other three factors. A separate fixed prime, for instance 3, bounds another label by this argument only when it divides that term. A prime confined to $g$ gives no term exponent.

When $H$ is the even term, $8\mid H$ because its exponent is at least three. Both summands are odd, and two odd squares have sum $2\bmod 4$. At least one summand is therefore nonsquare, so the bound reaches at least two actual exponents at every even height.

Put $D=\operatorname{sf}(XYH)$ and $d_g=\operatorname{sf}(g)$. The exact relation is $N=Dd_g/\gcd(D,d_g)^2$, with $\gcd(D,d_g)\mid2$. The estimate leaves both $H$ and the squarefree contribution of the gap uncontrolled by $D$. It yields neither a height-free bound for a label from $D$ nor a contradiction for an isolated primitive equality.

[Dyadic bound](../research/results/gaps.md#even-term-valuation-on-the-summand-gap-curve) · [Odd-term corollary](../research/results/gaps.md#nonsquare-odd-term-exponents-on-the-summand-gap-curve) · [Lean verification of the point, translates and pole depths](../lean/SummandGapValuation.lean) · [PARI group-law controls](../scripts/verify_summand_gap_valuation.gp)
