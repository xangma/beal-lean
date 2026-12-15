# An odd prime on the smaller summand

Let $X>Y>1$ be coprime, $H=X+Y$, $g=X-Y$, and $N=\operatorname{sf}(XYHg)$, with $\operatorname{sf}$ the positive squarefree part. Suppose $Y=w^s$, $w>1$, where $s=4$ or $s$ is an odd prime. **Every odd prime $q\mid Y$ gives a height-independent bound $s\le M(N,q)$.** In fact there are a constant $M_0(N)$ and an effectively computable integer $d(N)\ge1$ such that, simultaneously for the actual odd divisors,
$$
               s\le\max\{M_0(N),(1+\sqrt q)^{2d(N)}\}.                 \tag{1}
$$
The general existence proof for $M_0$ uses Faltings. Below we give effective subranges, including even $Y$, $5\nmid N$, or $q=3,5$. The exponent estimate uses only the one global power on $Y$. We impose all three for the Beal and smooth-term consequences below. Neither a rank nor a chosen generator enters the exponent bound.

## A split prime and a normalized Frey curve

Put $a=\sqrt g$, $b=\sqrt X$, $c=\sqrt H$. Any odd prime divides at most one of $g,X,Y,H$ by coprimality and $H-g=2Y$. The four squarefree parts thus divide $2N$. The three positive roots lie in $\mathbb Q(\sqrt t:t\text{ prime},\,t\mid2N)$. For the Frey curve it suffices to use the smaller Galois totally real field
$$
           K=\mathbb Q(a/b,c/b)=\mathbb Q(\sqrt{gX},\sqrt{HX}).
$$
It has degree $1,2$ or $4$ and ranges over an effective finite list at fixed $N$. For every odd $q\mid Y$, both $(a/b)^2=1-Y/X$ and $(c/b)^2=1+Y/X$ are squares in $\mathbb Q_q$ by Hensel's lemma at $1$. Therefore $q$ splits completely in $K$, even if $q\mid N$. Normalizing by $b$ avoids the unnecessary ramification that adjoining $\sqrt q$ would introduce in the larger field.

Choose signs of $a,c$, holding $b$ fixed since overall negation only changes a common scalar. Write $A,B,C$ for the resulting signed roots ($B=b$). In $K$ take the fractional differences
$$
        (u_1,u_2,u_3)=(A-B,B-C,C-A)/b,\qquad u_1+u_2+u_3=0 .
$$
All three are nonzero. Before division by $b$, multiplying each difference by its matching sum gives $-Y,-Y,2Y$ respectively. At an odd prime dividing $Y$ the three raw roots are units and at most one member of each sum/difference pair is a nonunit. At a place over any other odd prime all six factors are units. Consequently for **each** odd $\mathfrak v$ in $K$, the three valuations of the $u_i$ after subtraction of their minimum are either all zero or, in some order,
$$
                      (0,0,s\,v_{\mathfrak v}(w)).                    \tag{2}
$$
Indeed the raw valuations at an odd divisor of $Y$ are each zero or $v(Y)$, and a unique minimum is impossible in a zero sum. One may compute the raw valuations over $K(b)$ using an extension of $v_{\mathfrak v}$ with unchanged normalization. Dividing all three factors by $b$ shifts them equally, including at primes dividing $X$. Fix one $\mathfrak q\mid q$. The ratios $a/b,c/b$ reduce to $\pm1$ there. Choosing the first to reduce to $1$ and the second to $-1$ gives the valuations of $(u_1,u_2,u_3)$ as $(s\,v_q(w),0,0)$ at this very place.

Here is a choice of integral normalization keeping both the level list and the selected place under control as $q$ varies. For every ideal class of $K$ choose an integral representative avoiding 2. Choose a second system avoiding 2 and **all rational primes below the first system's supports**. These are effective finite computations. For example, choose an integral ideal $I$ in the inverse class. At every prime $\mathfrak r$ to be avoided choose a nonzero residue in $I/\mathfrak r I$. An element $\beta\in I$ realizing them by the Chinese remainder theorem gives the coprime integral representative $(\beta)I^{-1}$. At least one whole system avoids $q$. In it choose $\mathfrak a$ representing the class of the fractional common ideal $\mathfrak b=(u_1,u_2,u_3)$. Take $\alpha\in K^\times$ with $(\alpha)\mathfrak b=\mathfrak a$ and put $z_i=\alpha u_i$. These are integral. Outside the support of $\mathfrak a$, their valuations are those of the $u_i$ minus the minimum. In particular $\alpha$ is a unit at the selected mixed-sign place.

Let $S$ consist of the dyadic primes and the support of the chosen system. The curve
$$
    F:\quad y^2=x(x-z_1)(x+z_2),\qquad
    c_4=16(z_1^2-z_2z_3),\qquad \Delta=16(z_1z_2z_3)^2
$$
has good reduction when all three $z_i$ are units outside $S$. When just one has positive valuation, the cyclic expressions for $c_4$ agree and it is a unit. The displayed model is then minimal multiplicative. Thus $F$ is semistable outside $S$ and $s\mid v_{\mathfrak v}(\Delta_{\min})$ there. At $\mathfrak q\notin S$ specifically,
$$
        -v_{\mathfrak q}(j(F))=v_{\mathfrak q}(\Delta_{\min})
                              =2s\,v_q(w)>0.                          \tag{3}
$$
The two systems give two fixed possibilities for $S$ per field. All signs and the choice of twist by the common scalar are allowed in this construction.

## Lowering at the actual prime

It suffices to consider prime $s>5$ distinct from $q$, since $s=q$ already satisfies (1). For the finitely many $K,S$, put into $M_0$ the norms of places in $S$, the prime divisors of the field discriminants, $2[K:\mathbb Q]+1$, and the effective irreducibility constant of Freitas–Siksek. For $s>M_0$ every place above $s$ is unramified over $\mathbb Q$ and outside $S$, and $[\mathbb Q(\zeta_s)^+:\mathbb Q]>[K:\mathbb Q]$. Formula (2) gives semistability and divisibility of the minimal discriminant valuations at **all** these places even when $s$ divides a term. Good reduction or the multiplicative finite-flat criterion gives the required weight-two behavior at $s$. The irreducibility theorem applies over each Galois totally real $K$. Irreducibility here is also absolute, since complex conjugation has the two distinct eigenvalues $1,-1$ and a non-absolutely-irreducible two-dimensional irreducible image would act through a nonsplit Cartan. [Nowroozi–Siksek, Theorems 8–9](https://arxiv.org/pdf/2312.08997#page=5)

Freitas–Le Hung–Siksek give a finite set of possible nonmodular $j$-invariants over each $K$. Include in $M_0$ the largest pole order of any of these invariants at **any** finite place, taking zero when there are no poles. This is a single finite constant independent of $q$. By (3) a curve with $s>M_0$ is modular. Weight-two level lowering in Nowroozi–Siksek, Theorem 8, then gives a Hilbert eigenform $f$ and $\lambda\mid s$ with $\bar\rho_{F,s}\sim\bar\rho_{f,\lambda}$. Its level is the conductor with the primes of multiplicative reduction and $s$-divisible minimal discriminant valuation removed. Outside $S$ every bad prime meets this condition. At $\mathfrak v\in S$ the original conductor exponent is at most $2+3v_{\mathfrak v}(3)+6v_{\mathfrak v}(2)$. This bounds every lowered level in an effective finite list. Let $d(N)\ge1$ bound the degrees of the eigenvalue fields for this list over all the candidate fields and both systems. For example, take the maximum of one and the degrees over all eigensystems at the indicated levels. The parallel weight is two and there are finitely many level characters. These Hilbert spaces and their Hecke eigenvalues are computable. [Freitas–Le Hung–Siksek, Theorem 5 and §7](https://arxiv.org/pdf/1310.7088) · [Nowroozi–Siksek, §§3–4, 7](https://doi.org/10.1112/blms.13135)

In particular $\mathfrak q$ is removed, has norm $q$, and is away from $s$. At this same prime $a_{\mathfrak q}(f)\equiv\pm(q+1)\pmod\lambda$, with the sign from multiplicative splitting. Each conjugate of $a_{\mathfrak q}(f)$ has absolute value at most $2\sqrt q<q+1$. Thus $s$ divides the absolute value of a **nonzero** rational norm which is at most $(q+1+2\sqrt q)^{[\mathbb Q_f:\mathbb Q]}$. This proves (1), with $M_0\ge5$ taking care of 3, 4 and 5. The integer power $Y$ furnished both the common depth away from $S$ and the particular prime to remove. No divisibility-sequence hypothesis is needed. [Nowroozi–Siksek, Remark 7(b) and proof of Theorem 3](https://arxiv.org/pdf/2312.08997#page=6)

The pole bound for the exceptional $j$-invariants is the sole ineffective ingredient in (1). If modularity holds for all elliptic curves over the candidate fields, omit it. In particular degree at most two suffices, as does a totally real quartic field without $\sqrt5$. To bound $s$ for given $(N,q)$, only fields on the finite list in which $q$ splits completely need be tested. If $5\nmid N$, none contains $\sqrt5$, since each is unramified at 5. If $q$ does not split in $\mathbb Q(\sqrt5)$, the splitting test alone excludes all fields containing $\sqrt5$. This includes $q=3$ and the ramified prime $q=5$. For even $Y$ the first dyadic calculation below also forces 2 to split in $K$, whereas 5 is not a square in $\mathbb Q_2$. The same effective bound therefore applies on the entire even-$Y$ placement with a specified $q$. Take the maximum over the finite list after imposing the applicable splitting restrictions. For the remaining biquadratic fields containing $\sqrt5$, the argument still gives the unconditional existence bound. [Freitas–Le Hung–Siksek, Theorem 1](https://arxiv.org/pdf/1310.7088#page=1) · [Box, quartic modularity theorem](https://arxiv.org/abs/2103.13975) · [Effectivity in Nowroozi–Siksek, §7](https://arxiv.org/pdf/2312.08997#page=11)

## All signs at two

Work first with the valuation $\nu(2)=1$ on an algebraic closure of $\mathbb Q_2$. In each pattern two differences realize the minimum and the third exceeds it by $h>0$. Scaling all three leaves $j$ unchanged. The cyclic $c_4$ expression, with the deepest difference in the squared slot, gives
$$
                            \nu(j)=8-2h .                              \tag{4}
$$

If $Y$ is even, put $k=v_2(Y)=s\,v_2(w)\ge3$. Then $a,b,c$ are units. For adjacent roots in $a,b,c$ the two valuations of the sum and difference are $1,k-1$, since their sum or difference is twice a unit and their product has valuation $k>2$. For $a,c$ the valuations are $1,k$. Call a signed pair close if its difference has valuation $>1$. For each pair exactly one relative sign is close, and closeness is transitive. Thus among the four choices up to overall sign, one aligns all three, and each of the others aligns exactly one pair. Both ratio squares are $1\bmod 8$, so 2 splits completely in $K$ here.

| Close signed roots | Number of signs up to overall sign | Three difference depths, in increasing order | $v_2(j)$ |
| --- | ---: | --- | ---: |
| All three | 1 | $k-1,k-1,k$ | $6$ |
| Just $a,b$ or just $b,c$ | 2 | $1,1,k-1$ | $12-2k$ |
| Just $a,c$ | 1 | $1,1,k$ | $10-2k$ |

For prime $s\ge7$ the last two rows are poles and $s$ divides neither pole order, since $s\mid k$. Over the at-most-quadratic field where the curve is a split Tate curve the valuation can at most double. Its Tate parameter still has valuation prime to $s$, so inertia on $F[s]$ contains a nontrivial unipotent of order $s$. Every such dyadic place remains in the residual conductor, including when the original twist is additive potentially multiplicative. The first row has potentially good reduction. In that case the characteristic-zero inertia image is finite of order dividing 24. Reduction modulo $s\ge7$ retains any nontrivial inertia and the dimensions of its invariants. Good reduction from the outset gives a good-to-good comparison. Thus no sign gives a removed dyadic multiplicative prime for this trace argument. [Freitas–Siksek, Lemma 3.4 and its Tate-curve proof](https://doi.org/10.1112/S0010437X14007957)

If $Y$ is odd, each adjacent pair has opposite parity in its squares. Its sum and difference are units. The endpoint factors $C-A,C+A$ have product of valuation $1$, and their difference $2A$ has valuation at least $1$. Their valuations must therefore both equal $1/2$. Formula (4) gives $\nu(j)=7$ for every sign, in either placement of the even term. With integer-normalized valuations at a prime of $K$, multiply this value by its ramification index. This case also gives potentially good reduction.

## Consequence for heights

Return to a primitive equality in **three** nonunit powers. For fixed $N$ and any finite set of odd primes, the heights for which $Y$ has a divisor in that set are finite at every rank. This follows by bounding $s$ by (1) and applying the fixed-label denominator theorem on the gap curve. The latter finiteness is ineffective even when an exponent cutoff is computable. In particular, if $\operatorname{sf}(Y)$ has an odd factor, the equation itself puts such a divisor on $N$. [One bounded label gives finitely many heights](SummandGapDoubling.md#finiteness-from-one-bounded-label)

If $\operatorname{sf}(Y)=1$ or $2$, every odd divisor of $Y$ has even multiplicity and is prime to $N$. A separately supplied bounded odd divisor still suffices. A whole term supported on primes of $2N$ and primes below a fixed bound already gives an effective height cutoff by the one-chart theorem, since $D=\operatorname{sf}(XYH)$ divides $2N$ and the finitely many primes of $N$ can be included in the smoothness bound. This includes a smaller summand which is a power of two. Rank one and the previously proved nonzero first logarithm digit also give fixed-$N$ finiteness. [Smooth chart theorem](ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes) · [Rank and first-digit cases](SummandGapDoubling.md#finiteness-from-one-bounded-label)

Along any surviving sequence of three-power heights tending to infinity at a single $N$, eventually $\operatorname{sf}(Y)\in\{1,2\}$, $Y$ has an odd prime divisor, and its **least** odd prime divisor tends to infinity. Indeed each fixed finite prime set contributes only finitely many heights, and the pure dyadic case is already finite. Once the bounded labels are past, $s$ is odd and $w$ itself is a square or twice a square. Away from 2 every raw sum/difference factor above divides $2Y$ as an ideal, so this construction gets a multiplicative place outside its normalization set only over $Y$. Formula (1) retains the size of that actual odd prime. The dyadic table provides no substitute. The other two global power conditions have yet to force a bounded prime on this smaller summand or give an independent cutoff in this range. Isolated equalities, including a least one, and varying $N$ remain.

[Standing question](../research/results/gaps.md#the-smaller-summand-exponent-from-three-square-roots) · [Fixed-prime theorem](../research/results/remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent) · [Dyadic conductor calculation](../research/results/remainders.md#dyadic-conductor-of-the-three-root-differences) · [Formal identities](../lean/SmallerSummandRoots.lean) · [Exact local checks](../scripts/verify_smaller_summand_roots.gp)
