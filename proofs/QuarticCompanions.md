# Detecting companions on the two septic curves

[Global comparison record](../research/results/descent.md#shared-loss-for-septic-selmer-groups) · [Companion record](../research/results/descent.md#detecting-companions-on-the-septic-quotients) · [Lean](../lean/QuarticCompanions.lean) · [Replay](../scripts/verify_quartic_companions.py)

Can a nontrivial product of Cassels pairings exclude the trace that gave rise to the curves? At $W=95$ the distinction is visible in the integer identity
$$
 23^4+95\cdot 1^2=6^7.
$$
This solves the relaxed equation with even target. The coefficient $95$ is squarefree, so $95\cdot 1^2$ cannot be a power of exponent at least three.

Under the [four unit-branch hypotheses](QuarticKummer.md#statement), let $S_e,S_f$ be the direct and reverse 2-Selmer groups in the common cubic algebra and $I=S_e\cap S_f$. A companion is a class $\eta\in I$. The [paired test](QuarticJointLift.md) needs
$$
 P(\mathcal C,\eta)=-1,\qquad
 P(\xi,\eta)=\langle\xi,\eta\rangle_e\langle\xi,\eta\rangle_f,
$$
where $\mathcal C$ is the class forced by a trace. At 95, index 3, [two companions detect one another](#the-actual-companions) with product $-1$. The displayed integer solution places $\mathcal C$ in the radical, so $P(\mathcal C,\eta)=+1$ for every companion.

We first sharpen the [local bound](QuarticLocalPair.md) by checking the common quadratic structure required by [Klagsbrun–Mazur–Rubin](https://arxiv.org/pdf/1111.2321#page=12). The [verification notes](#verification) separate the global duality argument, replayed pairing signs and Lean calculations.

## One bound for both codimensions

Assume all the [previous local hypotheses](QuarticLocalPair.md). Let $z$ denote the dyadic residue, $t$ the number of primes $q\mid W$ with $q\equiv\pm1\bmod 7$, and put
$$
 d=[z\in\{0,4\}],\qquad \delta=2t+d,\qquad
 a=\dim S_e-\dim I,\qquad b=\dim S_f-\dim I.
$$
**Theorem.** The exact local codimension at two is $d$. Globally
$$
                a+b\le\delta,\qquad a+b\equiv\delta\bmod2.
$$
In particular if $\delta=1$ one group is contained in the other with codimension one. For equal dimensions and $\delta=2$ the common space loses at most one dimension in each.

### Exact comparison at two

All completions here use $F_2=\mathbb Q_2(\pi)$, $\pi^7=2$, and its unramified cubic extension. Write $U=1+z/\pi^2$. Replace $u,Wu$ by $U,-U$ respectively. The ratios are squares because $-W\equiv1\bmod8$, so abscissas and corresponding roots rescale together by squares. With $b_0^3+b_0^2-2b_0-1=0$, the corresponding roots are $-7U/(2-b_0)$ and $-U/(2+b_0)$.

The [replay](../scripts/verify_quartic_companions.py) realizes these fields by completing $\mathbb Q(\sqrt[7]2)$ and its compositum with the real cyclotomic cubic. It checks the unique places with ramification and residue degrees $(7,1)$ and $(7,3)$. Each mask in `SAMPLES` gives the abscissa $\sum_{i=0}^{14}\mathrm{bit}_i\,\pi^i$. The replay verifies nonzero square ordinates locally and writes the Kummer classes in the same unit basis on both sides. Strip an even valuation, then use the parity of the coordinates in the unit group modulo 8. This detects square classes exactly, since every element of $1+8\mathcal O$ is square by Hensel and the valuation of 8 is 21. The seven rows per image are independent and span by the [local Kummer size formula, Lemma 1.3](https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4).

| $z$ | Direct dimension | Reverse dimension | Sum dimension | Intersection dimension |
|---|---:|---:|---:|---:|
| 0 | 7 | 7 | 8 | 6 |
| 2 | 7 | 7 | 7 | 7 |
| 4 | 7 | 7 | 8 | 6 |
| 6 | 7 | 7 | 7 | 7 |

These four local calculations cover every eligible twist. The [odd and real comparison](QuarticLocalPair.md#places-away-from-two) gives the other $2t$ dimensions, two at each exceptional degree-one place.

### Identifying the quadratic forms

Parity requires one common quadratic structure. We verify this for the two different curves. For roots $e_i$ of the direct cubic let $T_i=(e_i,0)$, and use sections $s_i=(x-e_i,T_i)$ of the theta group of $2[O]$. The divisor of $x-e_i$ is $2[T_i]-2[O]$. The group law pulls back the first function by translation by the second point and multiplies by the second function, as in [Klagsbrun–Mazur–Rubin, section 5, (5.1)](https://arxiv.org/pdf/1111.2321#page=12). Translation by $T_j$ sends $x$ to
$$
 e_j+(e_j-e_i)(e_j-e_k)/(x-e_j).
$$
For distinct $i,j,k$ this yields
$$
 s_i^2=(e_i-e_j)(e_i-e_k),\qquad s_i s_j=(e_j-e_i)s_k.
$$
The same formulas hold for $s'_i$ on the reverse curve with roots $f_i$. Use the [root scales](QuarticJointLift.md#a-common-conic) $a_i$ there, so $(a_i a_j)^2(f_j-f_i)=7W(e_j-e_i)$. Set
$$
                  t_i=\frac{7W}{a_i^2 a_j a_k}.
$$
Then $(f_j-f_i)t_k=t_i t_j(e_j-e_i)$ and $(f_i-f_j)(f_i-f_k)=t_i^2(e_i-e_j)(e_i-e_k)$. Thus $s'_i\mapsto t_i s_i$, fixing the central scalars, gives an isomorphism of theta extensions. It is Galois equivariant by the indexing. The commutators identify the Weil pairings, and the connecting maps give the same quadratic forms at every place.

Both local Kummer images are therefore Lagrangian for the same form by [Klagsbrun–Mazur–Rubin, Lemma 5.4](https://arxiv.org/pdf/1111.2321#page=13). They give two Selmer structures, unramified at good places away from two. [Their Theorem 3.9](https://arxiv.org/pdf/1111.2321#page=7) now gives $\dim S_e-\dim S_f\equiv\delta\bmod2$, which yields the asserted parity.

For the inequality let $A_v,B_v$ be the local images and $C_v=A_v\cap B_v$. The local Tate pairing gives a perfect pairing between $A_v/C_v$ and $B_v/C_v$, since the annihilator of each Lagrangian is itself. The two global quotients by $I$ inject into the respective sums of these local quotients, each of total dimension $\delta$. Their images annihilate one another by global reciprocity applied to the cup product. Equivalently, polarize the global sum condition of [Definition 3.3](https://arxiv.org/pdf/1111.2321#page=6). Hence $b\le\delta-a$.

## The actual companions

Use the [previous bases, dimensions](QuarticSeptic.md#descent-results) and [pairing signs](QuarticSecond.md#pairing-calculation). In each dimension-three comparison encode the first two classes from [the cover data](../data/quartic_second.json) by masks 1 and 2, with the global reference at mask 4. Addition is bitwise exclusive or. The comparison reconstructs the reverse root from $b_0=2+7u/e$ and $f=Wu/(2+b_0)$ in the direct cubic algebra. Two masks agree when the product of their representatives is a square in that field. The replay checks all 64 pairs at each of 95 and 127, including independence within each basis.

| $W$, index | $(\dim S_e,\dim S_f)$ | $\delta$ | $\dim I$ | Product on $I$ |
|---|---|---:|---:|---|
| 15, 0 | $(3,2)$ | 1 | 2 | trivial |
| 95, 3 | $(3,3)$ | 0 | 3 | rank two |
| 127, 0 | $(3,3)$ | 2 | 2 | trivial |

The dyadic residues $4,6,2$ come from the [trace tests](QuarticTraceUnits.md#replay-and-scope) and [the unit index at 95](QuarticSeptic.md#trace-classes-and-elliptic-maps). At 15 the global bound already forces the intersection to be the reverse group. The direct rank is three and the reverse has dimension two with a nonzero global class, so both pairings vanish. At 127 precisely the equal masks $0,1,4,5$ agree. Both individual pairings vanish.

At 95 all eight equal masks agree. The replay repeats the two Fisher evaluations on masks 1 and 2, giving direct $+1$ and reverse $-1$. Since the reference is global and both forms are alternating, for masks $x,y$ with bits indexed from zero we get
$$
                P(x,y)=(-1)^{x_0 y_1+x_1 y_0}.
$$
Thus the two explicit companions detect one another. The radical consists exactly of masks $0,4$. For each of the six inputs off that line, four of the eight companions detect it.

### Why the forced input escapes

More generally take any rational direction $A:B$ with $T=LA+MB$, $N=N_{F/\mathbb Q}(T)$, and $NT/u$ a nonzero square in $F$. Scale the direction by $N/2$. Then twice its trace is $NT$, and the [common Kummer identities](QuarticKummer.md#the-common-square-factors) give $\mathcal C$ on both quotients (with the nonzero trace denominators there). The reference abscissas are unchanged by scaling. This proves that the common reference is the forced class in the examples, using the earlier check of $NT/u$ in [the first descent](../scripts/verify_quartic_septic.py).

For $W=95$ the direction $1:1$ has a particularly simple explanation. With $s^2=-95$,
$$
 (13+3s)(1+s)^7=4^7(13-3s)(529+s).
$$
Here $j=8$, $k=1$, $\beta^7=(13+3s)/(13-3s)$. Taking $b=\beta(1+s)/4$ gives $b^7=529+s$, and its conjugate supplies the other factor. Thus $23^4+95\cdot1^2=6^7$. The reference is a genuine primitive point on the relaxed equation. It fails the Beal requirement $95\mid Y$ for $Y=1$. On either elliptic curve a global point supplies Kummer lifts to every $2^n$-Selmer group by taking the connecting class of that point at $2^n$. So this particular forced class survives all separate lifting tests. This explains why the [additional divisibility condition](QuarticSecond.md#the-fourth-coordinate) matters even when the product pairing has positive rank.

## Verification

Run `PYTHONDONTWRITEBYTECODE=1 uv run scripts/verify_quartic_companions.py` and `lake build QuarticCompanions`. The script checks the local samples against the Lean rows, the two basis identifications, reference squares and the two signs at 95. The prior dimension and rank certificates are reused. Lean checks row elimination, the translation and theta multiplication identities, the numerical codimension consequence, the relaxed point and the radical in the matched basis. Local field computations, the interpretation via theta groups, global duality and the application of the parity theorem remain outside Lean. No negative product on a forced input is claimed.
