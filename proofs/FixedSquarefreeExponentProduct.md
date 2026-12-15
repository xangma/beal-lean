# The two smallest exponents at squarefree part ten

**Theorem.** At the single value $D=\operatorname{sf}(XYH)=10$ there are pairwise coprime positive nonunit powers with distinct least reduced labels $k<s<r$, all prime, such that
$$
 \frac{ks}{\sqrt{k}\log H}\longrightarrow\frac{1}{4\log 2}.
$$
The same triples satisfy all the real, prime-power and divisor-count conditions of the [combined test](../research/results/covers.md#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part). In particular, $Y<H/2<X<H$, and their defects $\Delta=X+Y-H$ satisfy
$$
 0<\frac{\Delta}{Y}<\frac1{4k},\qquad
 2^{v_2(XYH)+1}5^{v_5(XYH)+1}\mid\Delta .
$$
Hence even a finite constant $K(10)$ cannot give $ks\le K(10)\log H$ under these tests. The additional divisibility that fails at a prime of the even term is identified below.

## A fixed square class and both full congruences

Let $k$ run through sufficiently large primes. With $h=\lceil\sqrt{k}\rceil$, choose primes $a,b\equiv11\bmod200$ in $(2^h,2^{h+1})$ and $(2^{2h},2^{2h+1})$, respectively. The prime number theorem for this fixed progression gives both. Set $A=a^2$, $B=b^2$. We will use
$$
 X=(10Q^4)^k,\qquad Y=B^s,\qquad H=A^r .
$$
Here $Q$ will be a prime larger than $a,b,5$. The square classes in the positive ordering are $(10,1,1)$. The conic already has the positive primitive point $10\cdot2^2+9^2=11^2$. The maximal power exponents of $X,Y,H$ are $k,2s,2r$, respectively, by their prime factorizations. For odd primes $k,s,r$ the unique reduced labels are therefore $k,s,r$. In particular the two whole squares introduce no fourth-power label.

Put $M=10^{k+1}$ and $m=2^{k-2}5^k$. Modulo $M$, $B$ generates the full subgroup congruent to $1\bmod8$ and $1\bmod5$. Indeed $B\equiv9\bmod16$ and $B\equiv21\bmod25$. Its order at $2^{k+1}$ is $2^{k-2}$ since squaring adds one to the depth of $B-1$ and of each successive square minus one. At $5^{k+1}$ its order is $5^k$, since $(1+5z)^5-1=25z(1+5c)$ for an integer $c$. In each component the order equals the size of the indicated subgroup. The orders are coprime, so the two components are generated simultaneously.

Fix a positive $r_0$ coprime to ten, for instance $1$. There is a class $s_0\bmod m$ with
$$
 B^{s_0}\equiv A^{r_0}-10^k\pmod M .
$$
The right side belongs to the subgroup just described. Reduction modulo 16 makes $s_0$ odd. Reduction modulo 25 gives $1+20s_0\equiv1+20r_0$, so $5\nmid s_0$. Consequently **both** required exponent progressions are reduced. For primes $r\equiv r_0$ and $s\equiv s_0\bmod m$ we get $H-Y\equiv10^k\bmod M$. Every prime $Q>5$ has $Q^4\equiv1\bmod10$, giving $X\equiv10^k\bmod M$ for any such $Q$. The unit digit agrees at 2 and 5 independently of the eventual real choice of $Q$.

## Choosing the real sizes

Keep $k,a,b,m$ fixed while taking $r>2^{k^2}$ arbitrarily large in its progression. Take $s$ in its progression in the interval
$$
 \left(1-\frac1{16k}\right)\frac{r\log A}{\log B}
  <s<
 \left(1-\frac1{32k}\right)\frac{r\log A}{\log B}.
$$
The endpoints are fixed distinct positive multiples of $r$ at this stage. The prime number theorem in progressions gives $s$ for every sufficiently large eligible $r$. Thus $k<s<r$ and $H^{1-1/(16k)}<Y<H^{1-1/(32k)}$. Increase $r$ so $Y<H/8$. Only after completing these choices do we increase $k$. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.3](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5)

Choose $Q$ so that
$$
 H-Y+\frac{Y}{8k} < 10^k Q^{4k} < H-Y+\frac{Y}{4k}.
$$
The endpoints of the interval for $Q$ are asymptotic to $z=10^{-1/4}H^{1/(4k)}$ as $r\to\infty$ at fixed $k$. By the mean value theorem its length is $\gg_k YH^{1/(4k)-1}\gg_k z^{3/4}$. The interval ending at its midpoint with length equal to that midpoint to the power $0.525$ lies inside it for all sufficiently large $r$. It contains a prime by Baker–Harman–Pintz. In particular we can require $Q>\max(a,b,5)$. All prime factors and all real and congruence conditions now belong to the same triple. The theorem can be replayed as an integer construction by enumerating primes in these intervals. The tests for $s$ become $H^{16k-1}<Y^{16k}$ and $Y^{32k}<H^{32k-1}$. [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)

We have $Y/(8k)<\Delta<Y/(4k)$ and $M\mid\Delta$, with $v_2(XYH)=v_5(XYH)=k$. Exact addition would require **$Q^{4k}\mid H-Y$**. If this held, $Q^{4k}\mid\Delta$. Coprimality with $M$ would then give $10X\mid\Delta$, impossible since $0<\Delta<X$. This identifies a failed divisibility at the actual remaining prime of $X$.

## All numerical estimates on these triples

Use natural logarithms and put $L=\log H$, $w=10Q^4$. Uniformly along the sequence,
$$
 \log A\sim2\log2\,\sqrt{k},\quad
 \log B\sim4\log2\,\sqrt{k},\quad
 \log w=L/k+O(1/k),\quad
 \frac{\log Y}{L}\longrightarrow1 .
$$
Thus $L=r\log A\asymp r\sqrt{k}$, $s/r\to1/2$, and $ks/L=(k/\log B)(\log Y/L)$ gives the claimed limit.

**Both real and dyadic bounds (1).** The even-base depth is $\beta=1$. Both odd-base depths are four since $A,B\equiv9\bmod16$, giving $G=\max(1,\log w/4)$. The ratio of $ks/L$ to $(k/r)G$ tends to $1/(2(\log2)^2)$, while $G\to\infty$. Hence $ks/L<400000(k/r)G(1+\log G)^2$ eventually. Also $(ks)^{3/2}/L^2=O(\sqrt{k/r})\to0$, giving the second bound with its stated constant. [Both inequalities (1)](ThreePowers.md#the-two-smallest-exponents-and-the-height)

**Concentration (7) and (8).** For each term $N$, let $T$ be the product of its two companion labels divided by $L$, and $t$ be $L$ divided by the product of the logarithms of their bases. Write $N_{>y}$ for the full prime-power part above $y$. The table gives the loss for every real $2\le y<P_N$, where $P_N$ is the moving prime of $N$.

| $N$ | $P_N$ | Order of each of $T,t$ | Upper bound on $\log(H/N_{>y})/L$ for $y<P_N$ |
| --- | --- | --- | --- |
| $H$ | $a$ | $\asymp\sqrt k$ | $0$ |
| $Y$ | $b$ | $\asymp\sqrt k$ | $1/(16k)$ |
| $X$ | $Q$ | $\asymp L/k$ | $(\log2+k\log10)/L$ |

The last row uses $H/X<2$ and counts everything at 2 and 5 with multiplicity. In every row the loss below $P_N$ is $O(1/t)$, uniformly in $y$. Since $t\to\infty$, it is eventually at most $K(1+4y^2)(10+\log t)^2/t$ for the original constant $K\ge35$. For $y\ge P_N$, the loss is at most one, and $P_N^2/t\to\infty$ in each row. This proves (8) also at and above each jump. All three $T$ tend to infinity and $T^{1/4}<P_N$ eventually. At this cutoff the displayed losses are $o(T^{-1/4})$, proving (7) with its stated $500K$. [Exact cutoff estimates and domains](BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary)

**Both divisor upper bounds and the lower comparison (5).** Here
$$
 R=10Qab,\qquad \tau(XYH)=(1+k)^2(1+4k)(1+2s)(1+2r).
$$
In each $Z_i$ of label $e_i$, all valuations are at least $e_i$ and their maximum is at least their $\log\ell$-weighted mean $\log Z_i/\log\operatorname{rad}(Z_i)$. Using that maximum at one prime in each term gives exactly the lower comparison in (5), including its correction to $\prod_i(1+e_i)^{\omega(Z_i)}$. For the upper comparisons, $\log\tau=O(\log r+\log k)=o(\log Q)$ because $\log Q\sim L/(4k)\asymp r/\sqrt{k}$. Thus $\tau<R$ eventually, which implies both upper bounds for the original constants, in particular at $\epsilon=1/3$. [Divisor comparisons (5)](BalancedOutsidePrimes.md#height-from-all-three-prime-supports)

The unbounded ratio disproves the proposed implication for the relaxation. For genuine equalities the full divisibility at $Q$ is compulsory, and the fixed-$D$ linear bound remains open. The constructed even term is a summand and $Y/H\to0$ although $\log Y/L\to1$.

**Replay.** Lean checks the unit fourth power modulo ten, the polynomial identity lifting the 5-adic depth, and the exclusion of the missing full factor for a small positive defect. A separate exact triple of the displayed shape uses $k=7,s=101,r=1201$ and $r_0=r$. It checks both digits, the failed $Q^{28}$ divisibility, the actual least labels, and (1), (5), (7), (8) numerically with certified intervals. At this finite input $T\ge16$ on the even term. The proof above gives $T\to\infty$ on all three and establishes the prime choices for arbitrarily large $k$. [Lean](../lean/FixedSquarefreeExponentProduct.lean) · [Arithmetic replay](../scripts/verify_fixed_squarefree_exponent_product.py)
