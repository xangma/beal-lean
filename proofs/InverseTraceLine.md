# Counting inverse traces on one unit line

[Record](../research/results/traces.md#inverse-trace-count-on-one-unit-line) · [Replay](../scripts/verify_inverse_trace_line.py) · [Trace setup](CubicTraceUnit.md) · [Earlier quotient test](RankOneCubicRatio.md)

## Scope and count

Use the irrational cubic setup $\alpha^3=\varepsilon U^a$, $K=\mathbb Q(\zeta_3,\alpha)$,
$A=(V-\zeta_3\alpha)/(V-\alpha)\notin K^{\times m}$ for prime $m>3$,
$x^m=A$, $J=K(x)$, $M=K(\xi_m)$, $L=M(x)$, $C=(1-A)^{-1}$ and
$u^{-1}=C(1-x)^m$. Missing extraction is an extra hypothesis.
The [trace identities](CubicTraceUnit.md#what-the-trace-retains) give
$N_{J/K}u=1$ and $\operatorname{Tr}_{J/K}(u^{-1})=m$ without using a companion power.

Fix any nontorsion $v\in\mathcal O_J^\times$ with $N_{J/K}v=1$.
Choose a place of $L$ unramified over a rational prime $p>m+1$, with residue size $q$. One may avoid the field discriminant. Then
$$
 \#\{t\in\mathbb Z:\operatorname{Tr}_{J/K}((uv^t)^{-1})=m\}
 \le m(q-1).
$$
Each progression modulo $q-1$ contributes at most $m$. For the square control the place over 211 gives bounds of 1470 and 7. The [calculation at two](#a-sharper-count-at-two) lowers the total bound to **434**. A further computable power depending on $v$ leaves **exactly zero as exponent**.

Every $uv^t$ preserves norm and all finite valuations. For prescribed congruences
$\operatorname{ord}_{\mathfrak l}(uv^t-u)\ge b_{\mathfrak l}$ at finitely many finite places, take a step divisible by the orders of $v$ modulo the positive ideal powers of depths $b_{\mathfrak l}-\operatorname{ord}_{\mathfrak l}(u)$, ignoring nonpositive depths. Any further multiple works.

## Interpolation

Since $[M:K]\mid m-1$, the degree $m$ over $K$ persists over $M$.
The $K$-embeddings of $J$ are restrictions of $\tau^i$ for $0\le i<m$, where $\tau$ fixes $M$ and sends $x$ to $\xi_m x$.
Write $v_i=\tau^i(v)$. The rational relations between these elements modulo torsion form just the constant line. Indeed the kernel of
$\mathbb Q^m\to L^\times\otimes_{\mathbb Z}\mathbb Q$ sending the standard basis to the $v_i$ is cyclically invariant and contains that line by the norm. The quotient by the line is irreducible by irreducibility of $\Phi_m$, and the map is nonzero. In particular every distinct pair has nontorsion quotient.

Take $E=q-1$, or any positive common multiple of the residue orders of the $v_i$. Write $w(p)=1$ for the local valuation. The logarithms
$\lambda_i=\log(v_i^{-E})$ have depth at least one, are nonzero and distinct, and their only rational relation up to scaling is the sum. Indeed log and exp are inverse on principal units and $p\mathcal O$ respectively, so clearing denominators reduces this assertion to the preceding relations.

For $t=b+ET$ put $c_i=\tau^i(u^{-1}v^{-b})$, adjoining one extra pair $(c_*,\lambda_*)=(-m,0)$. The trace minus $m$ is interpolated on $\mathbb Z_p$ by
$$
 f_b(T)=\sum_i c_i\exp(\lambda_i T)=\sum_{j\ge0} B_j T^j/j!,
 \qquad B_j=\sum_i c_i\lambda_i^j
$$
including the extra pair with $0^0=1$. This works also at negative integers.
Vandermonde gives $h=\min_{0\le j\le m}w(B_j)<\infty$.
In $\prod_i(Y-\lambda_i)$ the coefficient $l$ degrees below the leading term has depth at least $l$. The corresponding recurrence expresses $B_j$ for $j>m$ as the negative sum of those coefficients times $B_{j-l}$. Thus inductively
$w(B_j)\ge h+j-m$ for $j>m$. Since
$$
 w(j!)\le (j-1)/(p-1)<j-m\qquad(j\ge m+1),
$$
the tail coefficients have depth strictly above $h$ tending to infinity. Initial factorials are units. Strassmann gives at most $m$ zeros. Indeed dividing a convergent series $\sum a_jT^j$ by $T-r$ at an integral zero gives coefficients $\sum_{l\ge0} a_{j+1+l}r^l$, decreasing the last maximal-norm index by one. Index zero precludes any integral zero. Summing over $b$ proves the count.

## Constructing a direction with a unique hit

Use $b=0$, so $f_0(0)=0$. Here $B_1\ne0$. By the
[Baker–Brumer theorem](https://doi.org/10.1112/S0025579300003703)
([statement, Theorem 2](https://univerlag.uni-goettingen.de/bitstream/handle/3/isbn-978-3-940344-96-0/SANT.pdf?sequence=1#page=92)),
rationally independent $p$-adic logarithms of algebraic principal units remain independent over the algebraic numbers. Apply this to $\lambda_1,\ldots,\lambda_{m-1}$ after eliminating $\lambda_0$ by the sum. The coefficients $c_i-c_0$ cannot all vanish since $C(1-x)^m$ has coefficient $-mC$ at $x$ in the degree-$m$ basis after reduction.

Put $c=\min_{i\ne *}w(c_i)$, $d=w(B_1)$ and $s=d-c-1\ge0$, integers by unramifiedness. Compute $d$ by increasing local precision until the first nonzero digit, which terminates by the theorem. Log series terms at index $j$ have depth at least $j-w(j)$ before multiplication by $c_i$.
For $j\ge2$, $w(B_j/j!)\ge c+j-w(j!)\ge c+2$. Consequently in $f_0(p^sT)$ all terms of degree at least two have coefficient depth at least $c+2+2s>d+s$. The linear term dominates for every nonzero integral $T$. Thus the direction
$$
 v_{\rm iso}=v^{E p^{d-c-1}}
$$
has the desired unique hit, still true for any positive power of it.

This is a construction from any supplied $v$. For instance choose a unit $e$ independent modulo base units and take $v=e^m/N_{J/K}(e)$. A torsion result would put a positive power of $e$ in $K$. Such choices exist by Dirichlet since the totally imaginary fields $J,K$ have unit ranks $3m-1,2$. The count uses no logarithmic independence theorem beyond elementary injectivity. The isolating step uses Baker–Brumer and may depend on the direction. Neither conclusion bounds the sizes of the other exponents, the heights, or the count over all units.

## Square control

Here $17^3+2^7=71^2$, $V=17$, $U=71$, $a=2$, $\varepsilon=1$, $m=7$. The square is outside Beal and $71^2$ is not a cube.
Over $211$, fix $\zeta_3\mapsto14$ and $\xi_7\mapsto58$. For $\alpha\mapsto21,83,107$ the respective $A$ residues are $122,174,61$, and the powers $A^{30}$ are $171,58,1$, with logs $6,1,0$ to base $58$. The first rules out seventh power extraction in $K$. The last gives seven simple roots of $T^7-A$ in the residue field. Hensel lifting gives a place of $L$ with completion $\mathbb Q_{211}$ (the cubic and cyclotomic choices are also simple, with $K$ of degree six and $K\cap\mathbb Q(\xi_7)=\mathbb Q$ since the unique quadratic subfield of the $S_3$ cubic splitting field is $\mathbb Q(\sqrt{-3})$, absent from the seventh cyclotomic field). Thus $E=210$ works for every direction and $c=0$ since $A\not\equiv1,0$ there.

Run `python3 -B scripts/verify_inverse_trace_line.py` for the residue data, lifted identities and finite recurrence checks. The replay uses synthetic slopes for the recurrence and computes no global fundamental unit. The identities required of $u$ need not persist for $uv^t$ beyond the specified norm, valuations and chosen congruences. This test concerns the inverse trace alone.


## A sharper count at two

For this same square control, **at most 434 integers** on any original line satisfy the trace. The following uses no independence theorem for logarithms over algebraic coefficients.

Choose an embedding into the unramified extension of $\mathbb Q_2$ of degree six. In its residue field label a generator $g$ by $g^6+g+1=0$. The replay verifies that its 63 powers exhaust the nonzero elements. Choose residues
$$
 \bar\zeta_3=\bar\alpha=g^{21},\qquad
 \bar A=g^{42},\qquad \bar x=g^{42},\qquad \bar\xi_7=g^9 .
$$
Indeed $\bar A=(1-g^{42})/(1-g^{21})=g^{42}$ and $\bar x^7=\bar A$. All choices lift by simple roots, using the same field degrees as at 211. The completion of $K$ is the unramified quadratic field since the chosen cubic residue lifts there and $\zeta_3$ generates it. The residue Frobenius over this field raises to the fourth power and permutes the seven roots by $i\mapsto 4i$ as $\bar x\in\mathbb F_4$. All seven $1-\bar x\bar\xi_7^i$ are nonzero.

With $c_i=\tau^i(u^{-1})$ for this residue calculation, the logs to base $g$ of $\bar c_i$ are
$$
 (0,35,56,49,14,7,28).
$$
Write $\ell_i$ for the residue logs of $v_i^{-1}$. Frobenius and norm one imply, modulo 63,
$$
 (\ell_i)=(-21(a+b),a,16a,b,4a,4b,16b),\qquad a,b\in\mathbb Z/63.
$$
Put $n=63/\gcd(63,a,b)$, the common residue exponent of least positive size. For each of the $63^2$ pairs the [exact field enumeration](../scripts/verify_inverse_trace_line.py) counts the residues $t\bmod n$ with $\sum_i\bar c_i g^{t\ell_i}=1$ since $7=1$ in the residue field. The maxima are

| $n$ | 1 | 3 | 7 | 9 | 21 | 63 |
|---|---|---|---|---|---|---|
| Number of residues | 1 | 3 | 3 | 7 | 9 | 31 |

Each surviving class gives two progressions of step $E=2n$. All $v_i^{-E}$ belong to $1+4\mathcal O$ by squaring principal units. On this group the logarithm is injective with inverse exponential, so the interpolation above works with $w(2)=1$, $w(\lambda_i)\ge2$. Use the coefficients for the particular progression, including the extra constant as before. Now set $h'=\min_{0\le i\le7}w(B_i/i!)$, finite by Vandermonde. The recurrence gives
$$
 w(B_j)\ge h'+2j-10,
$$
first for $0\le j\le7$ by $\min_{0\le i\le7}(w(i!)-2i)=-10$, then inductively since a coefficient $l$ places below the leading term has depth at least $2l$. At $j=8$ the coefficient of $B_7$ vanishes by $\sum_i\lambda_i=0$. The minimum through $i=6$ is $-8$, so $w(B_8)\ge h'+8>h'+w(8!)$. Also $w(9!)=7<8$ and $w(j!)\le j-1<2j-10$ for $j\ge10$. Thus the last maximal coefficient index is at most seven. Strassmann gives at most $31\cdot2\cdot7=434$ integer hits, including zero. The residue enumeration allows patterns that might never arise from a global unit.
