# Heights from the three modular inverses

[Record](../research/results/lattices.md#height-from-the-three-inverse-residues) · [Lean](../lean/InverseHeight.lean) · [Cost of the derivative](MixedContact.md#the-cost-of-one-unit-derivative)

The three centered inverses control the cost of an auxiliary polynomial. What do they control about the original height? Each of the three gives an effective height bound with **one additional squarefree factor**. All exponents can vary and repeated labels are allowed. The factor measures primes occurring to odd order in a neighbouring integer.

## Six choices

Let $X+Y=H$ be a primitive sum of three positive powers of nonunit bases with labels at least three. Write $R_N=\operatorname{rad}N$. Let $a,b,c$ represent $H^{-1}$ modulo $R_X$, $-X^{-1}$ modulo $R_Y$, and $X^{-1}$ modulo $R_H$ respectively. Centering is optional. For each omitted term $N$ take either entry $(v,T)$ in its row.

| $N$ | First choice | Second choice |
|---|---|---|
| $X$ | $(a,H)$ | $(a,Y)$ |
| $Y$ | $(-b,H)$ | $(-b,X)$ |
| $H$ | $(c,X)$ | $(-c,Y)$ |

In every case $R_N\mid vT-1$. The sign change in the third row uses $Y\equiv-X\bmod H$. Write $T=x^k$ and set
$$
 U=|v|T,\quad V=|vT-1|,\quad
 K_k(v)=\prod_{k\nmid v_p(|v|)}p,\quad D=\operatorname{sf}(V)=\prod_{2\nmid v_p(V)}p,\quad
 L=2 K_k(v)D.
$$
Here $v_p$ is the usual prime valuation. The two products have disjoint support since $U,V$ are consecutive. A large prime occurring to a multiple of $k$ in $v$ costs nothing in $K_k$.

**Theorem.** Write $B(L)=L\,3^{2L^{L^{4513}}}$. For every entry in the table,
$$
             T\le B(L)+1,\qquad R_N\le B(L).                        \tag{1}
$$
Thus $H$ is bounded effectively in terms of $L$ alone. In particular for **each** row one can choose $T\ge H/2$, giving
$$
 H\le 2(B(L)+1)\le 2\big(B(2M\operatorname{sf}(|vT-1|))+1\big)        \tag{2}
$$
for the centered inverses of maximum absolute value $M$. For these three choices one may take the **minimum** of the three bounds. The large constants simplify the dependence on moving prime supports.

Equivalently, fix any finite set $S$ of rational primes. If $H>2(B(2\prod_{p\in S}p)+1)$ then **every** entry with $T\ge H/2$, for **every** representative, has a prime $p\notin S$ at which
$$
             k\nmid v_p(|v|)\quad\text{or}\quad v_p(|vT-1|)\ \text{is odd}.
$$
For example, if a centered inverse has absolute value one, only the second alternative is available. This is a restriction on the prime divisors of that neighbour even if the base of $T$ acquires arbitrarily many new primes.

## Proof of the bound

Take $S$ to contain all primes in $K_k(v)D$, allowing extra primes and now writing $L=2\prod_{p\in S}p$. Write $V=D z^2$. With $s=1+|S|$, count the infinite place as well. Over the rational $S$-integers the consecutive pair satisfies
$$
          f(z)=D z^2\pm1=U=b y^m
$$
for a positive integral $S$-unit $b$. If a prime outside $S$ divides $U$, take $m=k$ and collect all outside prime powers into $y^m$. This works because $T=x^k$. Then $y$ is a nonunit. If $U$ is supported on $S$, take $m=3,b=U,y=1$ and skip the exponent theorem.

Both roots of $f$ are simple and its coefficient height is $D\le L$. The field degree, absolute discriminant and $S$-norm of $b$ are one. Put $P=\max(S\cup\{1\})$ and $\log^*P=\max(1,\log P)$. In the nonunit case [Bérczes et al., Theorem 2.2](https://arxiv.org/pdf/2310.09704#page=5) gives
$$
 m\le2C\log C,\qquad C=4^{48s}(40s)^{76s}D^{24}P^4(\log^*P)^{6s}.
$$
We have $2^s\le L$, $s!\le L$ by ordering the primes, and $s^s\le(s!)^2$ by pairing $i$ with $s+1-i$. Also $(\log^* P)^s\le s!\exp(\log^*P)\le L^3$. Hence $C\le L^{96+608+24+4+18}=L^{750}$ and $m\le L^{1501}$ in both cases.

The multiplicity parameters are $m,m$ with $m\ge3$. Now [Theorem 2.1(ii), equation (2.9)](https://arxiv.org/pdf/2310.09704#page=4) applies even for $y=1$. It gives
$$
 \log z\le(12s)^{112m^3s} L^{76m^2}
 \le L^{748m^3}\le L^{L^{4513}},
$$
since $(12s)^s\le L^6$ and $748\le L^{10}$. Thus $V\le B(L)$ and $T\le U\le V+1$. Since $R_N\mid V$, this proves (1) and the large-side result.

For the smaller side, $2^k\le T\le B(L)+1$ gives $k\le B(L)$. Use the [signed polynomial estimate at any one base](PerfectPowerGap.md#a-height-cutoff-from-any-one-base) with chosen term $N$, fixed companion label $k$ and remaining label $m'$ unrestricted. Specifically write $N=WQ^k$ with $W\le R_N^{k-1}$. The polynomial $\pm W\pm t^k$ at $t=x/Q$ is the remaining power times $Q^{-k}$. Its base is a nonunit outside the primes of $N$ by primitivity. The same two published estimates bound $m'$ and $\log\max(x,Q)$ using just $k,R_N$. Then $H\le (1+W)\max(x,Q)^k$. Use the numerical bounds of that note with both $k,R_N$ enlarged to $B(L)$ after applying the estimates at the actual support. This uses the label on one specified companion, with no condition on the other two labels.

## What lifting changes

There is an exact relation at full precision. Choose the centered inverse $c_*$ of $X$ modulo $H$ and write $j=(c_*X-1)/H$, $a_*=-j$, $b_*=j-c_*$. Then
$$
 a_*Y-b_*X=1,\qquad a_*+b_*+c_*=0.
$$
In particular $a_*H=1-c_*X$ and $b_*H=-1-c_*Y$. Since $H>2$, a unit modulo $H$ cannot be exactly half the modulus. Thus $2|c_*|\le H-1$ and $2|a_*|H\le 2+(H-1)X<HX$, with the analogous inequality for $b_*$. These are exactly the centered inverses at $X,Y$ with the original sign conventions. They reduce to the original classes. All simultaneous Bézout lifts are obtained by adding $t(X,Y,-H)$ to $(a_*,b_*,c_*)$ for an integer $t$, by coprimality.

At this precision $V$ is a full term times another lift. For example with $T=Y,v=a_*$ we have $V=|b_*|X$, and with $T=H,v=a_*$ we have $V=|c_*|X$. If $X$ is square, the squarefree part in both cases comes entirely from the other lift. If $X$ has odd label, its base can contribute to $D$.

There is also a useful fixed-label version without a square assumption. Suppose $T=x^k,N=w^m$ with $k$ fixed, $m\ge3$ free, and $V=|b'|N$ for a full lift. Then $H$ is effectively bounded by $k$ and the primes in $K_k(v)K_m(b')$ alone. Indeed take those primes as $S$ and extract $U=A t^k$ with $A\le(\prod_{p\in S}p)^{k-1}$ by reducing valuations modulo $k$. Now $A t^k\pm1=V$ has all valuations outside $S$ divisible by $m$. Apply the same nonunit argument, changing to exponent three when $V$ is an $S$-unit. The polynomial has $k$ simple roots. Bounding $t$ bounds $U,V$, and $H\le T+N\le U+V$. This permits arbitrary perfect-power factors in the two lifts.

**Remaining gap.** The centered residues at the radicals need not satisfy the full Bézout identities. Even a small $M$ does not give us a bound for the odd prime multiplicities of the shifted products. The quadratic estimate for $T$ alone holds for any nonzero multiplier. The inverse condition enters through $R_N\mid V$ and the relations between the six choices. A stronger argument would have to exploit those relations to control at least one extra factor, or force an incompatibility between the six required prime witnesses. This gives no unconditional upper bound for Beal heights.

## Verification

`lake build InverseHeight` checks all six signs, the full lift identities and centering, the prime factorization and square extraction, the unit case, numerical compression of the height estimate and the large-prime alternative. `quadratic` explicitly assumes the two specialized analytic estimates, and `allSides` takes the earlier signed bound as input. Their application, the factorial estimates, and the fixed-label variant are written arguments.
