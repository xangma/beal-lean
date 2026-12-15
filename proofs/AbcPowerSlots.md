# Eight variables for the three exact powers

[Record](../research/results/abc.md#eight-variables-for-three-powers) · [Local Lean proofs](../lean/AbcPowerSlots.lean) · [Earlier direct application](AbcExplicit.md)

**Why eight variables?** Two variables describe the sum, and each of its three terms gets a base and a residual factor. Project 11 allows many more factors. We keep the full certificate until the required ideal membership is known, then set the unused slots to 1. The point of this order is that a valid membership survives substitution. This lets us count with fewer variables. The [next argument](AbcVanishing.md) also reduces the number of denominator relations.

## Conditional cutoff

Suppose $X+Y=H$ is a positive primitive sum, $X\le Y$, and the three terms are powers with labels $p_i\ge3$ and $\sum 1/p_i\le71/105$. This covers all [surviving reduced signatures](FullConjecture.md#a-height-estimate-that-would-suffice). Write $T_0(x)=x$ and $T_{i+1}(x)=2^{T_i(x)}$.

**Using the intermediate results specified below from project 11**, we get
$$
 \log H < 2^{566650160705141222176432}, \qquad H<T_3(79).
$$
The second assertion follows since the exponent plus one is less than $2^{79}$ and $\log 2>1/2$. The earlier direct substitution gave $H^{31}<T_3(114)^{315}$. These are upper bounds for a possible exception. The smaller one still leaves a huge interval starting at $2^{80}$.

## Source and external inputs

I used the [MIT source](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), parts 10 and 11, checked against [the SHA-256 list](https://math.mit.edu/~drew/alpoge-anon-claude/source/tarballs.sha256). All module numbers refer to `Arithmetic/project-11/src/P/M<number>.lean` in the 12 December release. [MIT checked the published rational theorem](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#AbcInequalityRationalsProved). The specialization here changes its argument before the published conclusion.

* In 51623 the rational theorem comes from `v942309`. In 95433 and 12451 the route to exponent $4/3$ sets $j=4$. In 09223 this costs $r=2400$ exponent slots per term, depth $2^{14}$ and a cardinality bound $3r+5=7205$. It rounds the logarithmic threshold in 12451 before converting to an abc multiplier. We use `w794403` of 51623 directly. Its type `w877623` in 09223 gives `v285448` of 56484 when the three index sets have cardinalities at most $a$, $a,n,s$ are positive and at most $k$, and both threshold arguments equal $B$ defined below.
* The other two inputs are `w834351` and `w747859` of 41697. The first is supplied by `w473868` of 58921 applied to `w199459` and `elim` as in 51623. The second is the composition headed by `w483675` of 34862, the last argument supplied to `w378110` in 51623. They provide a polynomial certificate from the volume inequality and its membership in a recursively defined submodule. We retain the full certificate with all exponent slots. The reduction to eight variables is applied **after** obtaining membership.
* The final contradiction follows the evaluation in 03901. We replace the general radical decomposition of 53227 by the exact-power decomposition below. In particular no use of the general sufficient condition `w551207` is needed here.

## Volume and dimensions

Use $r=m=512$, $n=m+1=513$, $t=10^8$, $i=t$, $D=100t$, $N=232.2t$, $T=8t/\log 2$. With $\mathcal H_m=\sum_{j=1}^m1/j$, the condition `w111917` of 82031 is
$$
 3(D+i)+3m e^{-D/T}\big(-T\log(1-e^{-i/T})+T/i\big)\le N+T\mathcal H_m-2.
$$
For $y=e^{-t/T}$ one has $y^8=1/2$, $m e^{-D/T}=y^{28}\le0.0884$, $-\log(1-y)\le(18/5)\log2$. The last bound follows by raising $1-y\ge0.0829$ to the fifth power. The harmonic comparison at 31 gives $\mathcal H_m\ge9\log2+0.56$, so $T\mathcal H_m\ge78.45t$. The left side is at most $303t+3(0.0884)(28.8t+12)$, which suffices. See `volume` in Lean.

Set
$$
 \kappa=(2n+2)N(2m)!(N+1)^{2m},\qquad k=(r+2)^3(N+1)+4\kappa+2.
$$
These are `w858573` of 18430 and `w391297` of 41697. We have $2D\le N$. For every prime $\ell>k$, hence above both $r$ and $\kappa$, the two external certificate results give membership of
$$
 \iota((Y(X+Y))^{2\kappa+1})
$$
in stage two of `null` for the large system of 41697. Here $X,Y$ also denote the first two indeterminates and $\iota$ sends a variable to its zeroth Witt coordinate raised to $\ell^m$ (58801). The membership holds for any weights between zero and $1/4$.

## Three power relations

For a term $L_i=b_i^{p_i}$ put
$$
 q_i=\lceil p_i/r\rceil,\quad d_i=\lfloor p_i/q_i\rfloor,\quad
 e_i=p_i-q_id_i,\quad W_i=b_i^{e_i},\quad U_i=b_i^{q_i}.
$$
Then $1\le d_i\le r$ and $L_i=W_i U_i^{d_i}$. The cost $c_i=(e_i+q_i)/p_i$ equals $1/p_i$ for $p_i\le r$. Otherwise $q_i\ge2$ and $e_i+q_i\le2q_i-1\le3(q_i-1)<3p_i/r$. Thus $\sum c_i\le71/105$ even with an arbitrarily large label, since $2/3+3/512<71/105$. No restriction on the prime multiplicities in $b_i$ enters.

Keep $X,Y$, three $W_i$ and three $U_i$. In the large system each term has $r$ slots indexed by $d=1,\ldots,r$. Keep the one at $d_i$ and replace all other slots by 1. The three relations become
$$
             X-W_1U_1^{d_1},\quad Y-W_2U_2^{d_2},\quad X+Y-W_3U_3^{d_3}.
$$
Use tests $U_1,U_2,U_3$ in stage zero with powers
$g_i=\max(0,(d_i-1)D-4n^2d_i)$, and $Y,X+Y,1$ in stage one with powers $3\kappa+2,3\kappa+2,0$.

### Why membership survives

Use the explicit definitions `null` and `w783971` of 56484 and the weight and evaluation maps of 36453. Specialize each deleted Witt indeterminate to the vector $1=(1,0,\ldots)$, retaining every coordinate of the eight live vectors through index $m$. This substitution gives an algebra homomorphism. It also maps the padded Witt vectors to the corresponding padded vectors since the deleted coordinates beyond $m$ are zero. Witt evaluation of each relation commutes with this homomorphism by functoriality. The same is true of $\iota$ on the tests.

For the two upper weight bounds, each monomial either vanishes or loses only nonnegative weights. Use the same weights on the retained variables. The lower weight cutoff in `w783971` is imposed in the polynomial ring on the **three relations before evaluation**. Its domain is unchanged. The image of that subspace therefore maps into its counterpart for the reduced relations. Induct on the stage of `null` starting at zero. Sums, spans and products of subspaces map into the corresponding sums, spans and products. For each intersection over tests, retain just the three chosen tests at that stage. Each has a preimage among the original tests, including any inactive stage-one slot for the dummy 1. These facts prove the induction. In particular the displayed certificate, which only involves $X,Y$, belongs to the reduced stage two. This is a written argument about the source definitions.

## Checking the transfer hypotheses

Write $J=4\log H$ and assume $\log H\ge2$, $J\ge B$. Assign weights $\log X/J,\log Y/J$ and $1/4$ on all other variables. The relations vanish at the chosen integers. All test evaluations are positive and at most $H$. The three $U_i$ are pairwise coprime, as are $Y,H,1$. All polynomial coefficients are $0,\pm1$, so the logarithmic coefficient cost is zero. Degrees are at most 513, and all test powers are at most $k$.

Write $x=\log X/\log H$, $y=\log Y/\log H$ and $l=(x,y,1)$. In stage zero, four times the sum of the test contributions satisfies
$$
 \sum_i g_i\frac{\log U_i}{\log H}
 \ \ge\ D\sum_i(1-c_i)l_i-4n^2\sum_i l_i
 \ \ge\ D(x+y)+N-2D+4/k .
$$
Indeed $(34/105)D\ge N-2D+12n^2+1$ and $k\ge4$. For stage one $Y\ge H/2$ gives $y\ge1/2$, so $(3\kappa+2)(y+1)\ge2(2\kappa+1)+4/k$. These are the two required thresholds `w911179` multiplied by four, including the strictness allowance.

Use `v285448` with index sizes $(8,3,3)$, $a=8$, $s=2$, $n=513$, and excluded integer $YH$, of log height at most $kJ$. It supplies a prime $\ell>k$ away from $YH$ at which every member of stage two evaluates to zero. Evaluation of the certificate gives $(YH)^{(2\kappa+1)\ell^m}\ne0$ in characteristic $\ell$ by Frobenius. This contradiction excludes the asserted range.

## The remaining constant

Expanding 09223, 67108, 12451, 54950 and 69332 at these dimensions gives
$$
\begin{aligned}
 Q&=1000k^8,\quad E=(2Q+2)^{20},\quad P=(2Q+2)^{22\cdot560n+40},\\
 b&=4\cdot2^{560\cdot11 n^2\cdot11^2}(128 n^3\,11^2(560n)^4 E^4)^{560n},\\
 u&=(P+1)b^2,\qquad v=((100u^3)^{200}3^{100n^2})^{(84n+94+2000)530},\\
 B&=(10^4 k^8((v+1)P+1))^2 .
\end{aligned}
$$
Here $560=7\cdot10\cdot8$ and the two 11s come from the integer logarithm and square root in 67108. The [Lean calculation](../lean/AbcPowerSlots.lean) bounds $k\le2^{46200}$, then bounds $B\le2^{566650160705141222176432}$ by carrying exponents through all these operations. For instance $(1024)!\le2^{10240}$.
**What the specialization saves.** Hold $m,r,D,N,k$ fixed. In the uncompressed transfer formula replace $560$ by $70a$, with $a=3r+5=1541$, and recompute the integer square root in $b$. Since $k\ge(N+1)^{1024}>2^{34\cdot1024}$, we have $\log_2 P\ge 8\cdot34\cdot1024\cdot22\cdot70a\cdot513$. Also $u\ge P$, $v\ge u^{600\cdot84\cdot513\cdot530}$ and $B\ge v^2$. Thus $\log_2 B>2^{82}$ at $a=1541$, above the new upper bound $2^{79}$ at $a=8$. Even at eight the same lower estimate gives $\log_2 B>2^{75}$. Lean checks the numerical products in `lowerCosts`. This is a lower bound on this particular formula for sufficient $J$, with no implication that a Beal example must be large. The main remaining cost already occurs in the dependence on $P$ before accounting for the $b^2$ factor.

Run `lake build AbcPowerSlots`. The decomposition, normalized costs, volume, size and last conditional height step are local Lean proofs. The specialization of the Witt submodules and the invocation of the external lemmas are written proofs. The MIT projects use Lean 4.34.1 and the local project uses 4.36.0. We have not linked the two builds.
