# Minimum prime covers of normalized neighbors

[Three-power question](../research/results/lattices.md#minimum-prime-covers-of-lattice-neighbors) · [Relaxed theorem](../research/results/lattices.md#unbounded-minimum-covers-on-two-power-grids) · [Replay](../scripts/verify_minimum_covers.py)

## The genuine grid

Suppose a least-height primitive positive $O=(X,Y,H)=(A^r,B^s,C^u)$ exists with $X+Y=H$, nonunit bases and independent labels 4 or odd primes. Use the [full grid](../proofs/NeighborCarries.md#one-grid-for-all-presentations). For each term $Z=z^m$ with $m$ the gcd of its positive prime multiplicities, take the union of $z^{im/e}$ for reduced $e\mid m$, $1\le i<e$. At each triple $(a,b,c)$ and sign put $N=\pm abc$. With $W$ the ordinary positive neighbor of determinant one against $O$, use the [content formula](../proofs/NeighborCarries.md#exact-carry-and-content)
$$
 K=\lfloor NW_3/H\rfloor,\qquad g=\gcd(N,K),\qquad U=(NW-KO)/g.
$$
Here the determinant uses the first two positions. The two raw rows sum to $O$ and have coprime contents. Keep positive rows once each (equal $K/N$ gives the same primitive positive row and conversely by unimodularity). At each matching position $i$, with divisor $d_i$ and seed term $O_i$, one has
$\gcd(U_i,O_i)=d_i/\gcd(g,d_i)$.
Indeed the raw coordinate has exact depth $v_p(d_i)$ at every $p\mid O_i$ by the determinant against the other seed coordinate, since $O_i/d_i$ still contains every prime of $O_i$. This includes the entire height support by $H=C^u$.

The full witness set $S(U)$ consists of primes of depth one or two in $U_1U_2U_3$ by primitive addition. Define $\tau$ as the least cover size, zero for no rows and infinite if any set is empty. Finiteness requires excluding rows with all three entries cube-full (all positive depths at least three, allowing 1). Minimality only excludes simultaneous nonunit powers of degrees at least three. For example the [primitive sum](../proofs/FullConjecture.md)
$2^3 3^5 73^3+271^3=919^3$ has empty witness set and incompatible depths 3 and 5 on the leftmost term. This illustrates the logical gap only. No neighbor realization is claimed.

Even conditional on nonemptiness there is a separate intersection problem. Exactly when $\tau\le t$, one can partition the rows into at most $t$ nonempty blocks passing this test. In each block choose independently one position $z_i$ per row and another position $b_i$ in that row. With pivot 0 compute
$$
 D=\gcd(z_0,\{z_0 b_i-b_0 z_i\}_i),\qquad J=\operatorname{lcm}_i z_i .
$$
Require a prime $p\mid D$ with $p^3\nmid J$. Indeed $D=\gcd_i z_i$ since $b_0$ is a unit modulo $z_0$. Thus the test is equivalent to a common witness for those choices. Assign rows to hitting primes for the converse. For identical ordered positions the absolute minors are $|KN'-NK'|/(gg')$ by unimodularity. Mixed positions require their own minors. This criterion accounts for all alternative witnesses, including those outside the seed. It gives no uniform bound on the number of blocks.

## Exact minima with a height divisor

Replace $H=C^u$ by $C^u\mid H$, keeping the grid of the three designated terms $X,Y,C^u$. For **every** ordered reduced triple, including repetitions, there are arbitrarily large pairwise coprime bases (all three exceeding any given cutoff) with no further reduced presentations of the designated terms, all rows positive with nonunit normalized entries, and
$$
 \tau=\begin{cases}
 1 & s=3,\\
 3 & s=4,\\
 2+\pi(s-1) & s\ge5,
 \end{cases}
$$
where $\pi$ counts primes. In particular along any independently chosen label triples with minimum tending to infinity these finite minima can tend to infinity. This strengthens the [earlier relaxed tests](../proofs/BoundedCovers.md) by controlling every alternative prime.

### Construction

Modify the [two-power construction](../proofs/NeighborCarries.md#an-unbounded-relaxed-grid-with-failure-everywhere). Choose a prime $p>\max(r,s,u)$, put $w=(1+p^2)^r$ and take a large prime $C\equiv1\pmod{8p^2}$. Take
$$
 A>2C^u w^s,\quad A\equiv1\pmod{4w^2},\quad A\equiv1+p\pmod{p^2},
 \quad A\equiv\xi(1+p^2)^{-s}\pmod{C^u},
$$
where $\xi^r=-1$ modulo $C^u$ (use $-1$ for odd $r$, an element of order eight for 4). Use [Dirichlet](https://arxiv.org/abs/0808.1408) for $C$ and CRT for $A$, imposing $A\equiv f\pmod{f^2}$ at a fresh prime $f$.

Set $X=A^r$, $T=1+XZ^3$, $B=T/w$, $Y=B^s$ for a large positive integer $Z$. Impose
$$
 Z^3\equiv w-1\pmod{4w^2}.
$$
This lifts from $-1$ at every prime of $w$, including 2, since $3\nmid w$. Hence $B\equiv1\pmod{4w}$. Require $Z$ divisible by $p C^u$ and by every prime outside $w$ dividing any $A^{r-i}-C^k w^v$ for strict $i,k$ and $1\le v<s$. Further finite conditions follow below. Then $B$ is coprime to these differences and to $ACw$, and $H=X+Y\equiv0\pmod{C^u}$ by $X\equiv-w^{-s}$. Crucially $H\equiv2\pmod4$, so it has maximal exponent one.

Write $a=A^i,b=B^j,c=C^k,v=s-j$. The upper raw row starts with
$$
 x=acw^v,\qquad y=ac V_v,\qquad V_v=B^{s-v}(T^v-1)/X .
$$
Indeed $X\mid T^v-1$, the three divisibilities hold, $xY-yX=abc$ and $0<x<X/2$, $0<y<xY/X<Y/2$. Thus this and its complement are the unique strip candidates. The upper content is $ac$ since $w$ is coprime to $V_v$. The lower content divides $b$ by the determinant and coprime contents, hence equals one by the imposed difference conditions. All normalized entries exceed one. Every lower first entry $a(A^{r-i}-cw^v)$ has depth one at $p$ since the parentheses are $(r-i)p$ modulo $p^2$.

### Separating all positions

The normalized uppers are $(w^v,V_v,W_v=w^v+V_v)$. For $s\ge4$ select indices
$$
 I=\{1\}\cup\{d\text{ prime}:d\le s-3\}\cup E,
$$
where $E$ contains the smallest prime in $[s-2,s-1]$ if any, otherwise is empty. Also select the lower at $i=k=v=1$. Put $J=ACw$, $L=X-J>J$, $K=Xw^s$ (local notation). Its entries are
$$
 L,\quad B^{s-1}(LB+AC)/X,\quad L+B^{s-1}(LB+AC)/X.
$$

Away from $wXB$, possible prime divisors of upper second and third entries are detected at $t=T$ by
$$
 G_v=t^v-1,\qquad F_v=K+t^s-t^{s-v},
$$
since $Xw^{s-v}W_v=F_v(T)$. The two corresponding lower polynomials are $Lt+J$ and $R=LK+t^{s-1}(Lt+J)$ after clearing factors. Over the complex numbers the following separations hold.

* Distinct selected $G$'s share only 1 since their indices are coprime. No $F$ vanishes at a root of unity since $K>2$. Two distinct $F$'s could coincide at a common zero only at zero or a root of unity, both impossible.
* The linear root has modulus below one, excluding all $G,F$. Also $LK>L+J$ excludes roots of unity for $R$. A common root of $R,F_v$ would satisfy $L+Jt^{v-1}=0$ by subtraction of $LF_v$ and cancellation of $t^{s-v}$. But $t$ is an algebraic integer by monicity and $L/J$ is rational nonintegral since $C\nmid X$.

For every coprime cross-row polynomial pair above impose $Z\equiv0$ at all primes outside $w$ dividing its nonzero resultant, and likewise at primes of $LX$ outside $w$. These are finite conditions independent of $Z$. Thus outside $wZB$ no prime can divide entries of two selected rows. Indeed a common residue root would annihilate the resultant, and for two $G$'s it would force $T=1$ modulo that prime, also impossible.

Primes of $w$ are deep in every upper first entry and primes of $Z$ are deep in every upper second entry because $(T^v-1)/X=Z^3\sum_{h=0}^{v-1}T^h$. Primitivity prevents a second position there. Primes of $B$ have depths $(s-v)v_q(B)$ in upper seconds and $(s-1)v_q(B)$ in the selected lower second. They can witness at most one selected row, the optional boundary index. Consequently the **full** witness sets of the selected rows are pairwise disjoint.

### Making the lower bound attainable

At fresh distinct primes larger than $s$ impose depth exactly one on the following polynomial values in $Z$ by CRT modulo their squares.

* Always use $T$, giving a prime $\beta$ of depth one on $B$. Thus the maximal exponents of $X,Y,C^u$ are exactly $r,s,u$. For $s=3$, $\beta$ alone hits every upper and lower second entry, since the complementary second is $B^j((X-x)B^v+ac)/X$.
* For $s\ge4$ use $F_1(T)$, giving a witness for $W_1$. For each prime $d\le s-3$ use $1+T+\cdots+T^{d-1}$. Its prime gives $T$ order $d$ and depth one on $T^d-1$, hence on $T^v-1$ for every multiple $v<s$ by geometric summation.

Indeed these polynomials are nonconstant and squarefree over characteristic zero. For $F_1$ the only possible critical points are zero and $(s-1)/s$, neither a root. The geometric sums have simple roots and none of the outer polynomials vanish at 1, the only critical value of $T$. Infinitely many primes divide values of each polynomial $P$ with $P(0)\ne0$. Given any finite forbidden list take $n$ a large multiple of its product, then $P(P(0)n)/P(0)$ is an integer congruent to 1 modulo $n$ of absolute value above one. Exclude discriminant primes and all earlier moduli and primes of $wX$. At a simple root all but one lift give depth one. This completes the simultaneous CRT choices.

For $s\ge4$ take $p$ for all lowers, the $W_1$ prime, the primes for $d\le s-3$, and $\beta$ only if $E$ is nonempty. Every composite index below $s$ has a prime divisor at most $s-3$ (no composites for $s=4$). Both boundary indices have $j\le2$. This covers every row with exactly $1+|I|$ primes, matching the disjoint family. For odd prime $s\ge5$ only $s-2$ can be prime at the boundary. This proves the formula.

## Decision and replay

Park the bounded-cover assumption as a general descent strategy. [Bounded-cover consequences](../research/results/lattices.md#bounded-prime-covers-of-lattice-neighbors) and [persistent splits](../research/results/lattices.md#persistent-split-witnesses-on-relaxed-grids) leave both genuine obligations open. Even when every row fails via a shallow prime, the carries and partial divisibilities permit unbounded minimum covers. The actual third equality would have to supply new control on shared witnesses or rule out the difficult inputs. A bounded cover alone would still need a contradiction from its order or split alternative. [Forcing a successful row](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) remains open.

Run `python3 -B scripts/verify_minimum_covers.py`. The six finite variants impose the needed gcds directly instead of enumerating resultant primes. They check the determinant, strip via positive complements, contents, full coverage and disjointness by removing known supports and testing pairwise gcds. The written proof supplies the universal construction. No Lean formalization is claimed.
