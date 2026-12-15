# Weighted support of split quotients on Yao’s curves

[Research record](../research/results/division.md#weighted-support-of-split-yao-quotients) · [Six rational division bounds](YaoDivision.md#the-inequality) · [Higher quotients](HigherYaoQuotients.md#the-forced-levels) · [Yao v1, §§8–9](https://hexagonmath.org/pdf/2612.00786v1#page=29)

## The smaller support test

Let $X+Y=H$ be any primitive positive sum of three nonunit powers, including a least counterexample, with independently reduced labels (4 or any odd prime). Put
$$
 h=\log H,\qquad L_h=1+\log h,\qquad U=\frac{2(h+\log 9)}{\log 2}.
$$
Take $X_1=X,\ X_2=Y,\ X_3=-H$. For each prime $q\ge7$ of $XYH$ take the unique cyclic $(i,j,l)$ with $q\mid X_i$. Put
$$
 r=v_q(X_i),\qquad k=\lfloor(r-1)/2\rfloor,\qquad m=\lceil k/2\rceil,\qquad s=-X_j/X_l.
$$
Use both actual curves at $i$, with the indicated rational mark on each,
$$
 E_4:y^2=x^3-s(1-s)^2x,\qquad E_6:y^2=x^3+s^2(1-s)^3,\qquad
 P=(s(s-1),s(s-1)^2).
$$
For either $E$ write $K_d=\mathbb Q(E[q^d])$ and $G_d=\operatorname{Gal}(K_d/\mathbb Q)$.

Always retain $2,3,5$. Retain an actual $q\ge7$ exactly when **on each curve** there is some $m\le d\le k$ with a $G_d$-equivariant surjection
$$
 \operatorname{Cl}(K_d)\twoheadrightarrow E[q^m]
 \quad\text{annihilating every prime class over }XYH.                 \tag{1}
$$
The levels may differ. Equivalently the corresponding unramified abelian extension of $K_d$ splits completely at those places. Call this prime set $S$. Let $S_{\rm top}$ require $d=k$ on both curves. Let $S_f$ be Yao's set from [Theorem 8.6](https://hexagonmath.org/pdf/2612.00786v1#page=29), requiring only a nonzero equivariant map to $E[q]$ on each $K_1$. All three sets include $2,3,5$ and use only actual divisors beyond five.

**Theorem.** At every height
$$
 S_{\rm top}\subseteq S\subseteq S_f,\qquad
 M(S):=\sum_{q\mid XYH,\ q\notin S}v_q(XYH)\log q
 \ \le M(S_{\rm top})\le 12\log U\le24L_h.                            \tag{2}
$$
No inclusion is asserted strict. The full multiplicity bound costs the same as the earlier [first-layer estimate](YaoDivision.md#from-the-actual-powers-to-the-class-groups).

For $S=\{P_1>\dots>P_t\}$ define $W(S)=(\prod_{j=3}^t P_j)\log P_1\log P_2$. With $K=24$, $b_*=32\cdot48^4$ and $C_*=48^7 b_*^{b_*^2+3}$, the **extra** condition
$$
 W(S)\le T h/L_h^{2+\eta}\qquad (T\ge1,\ \eta>0)
$$
for fixed effective constants gives
$$
 h\le \max\{16K^2,\ \exp((4C_*KT)^{1/\eta}-1)\}.                      \tag{3}
$$
The same implication holds using just $S_{\rm top}$. This is a bound on $\log H$.

## Keep the full torsion field

Fix one $E,P,q$. Let
$$
 a=\max\{0\le j'\le k:P\in[q^{j'}]E(\mathbb Q)\},\qquad P=[q^a]R.
$$
For every $1\le d\le k$, the translations from adjoining a $q^d$-division point of **$P$** to $K_d$ give an equivariant class-group quotient with image exactly
$$
 E[q^{\max(d-a,0)}].                                                   \tag{4}
$$
It kills all classes over $XYH$, including when $a>0$.

If $d\le a$, a rational division exists and the extension is trivial. Otherwise choose $T_d$ with $[q^{d-a}]T_d=R$, hence $[q^d]T_d=P$. The field $N=K_d(T_d)$ contains all $q^d$-division points of $P$ and is Galois over $\mathbb Q$. Since $R$ is rational and all $q^d$-torsion is defined over $K_d$, the translation $g\mapsto gT_d-T_d$ embeds $\operatorname{Gal}(N/K_d)$ equivariantly into $E[q^{d-a}]$.

By maximality $R\notin[q]E(\mathbb Q)$. The [central negation argument](HigherYaoQuotients.md#indivisibility-in-every-torsion-field) gives $R\notin[q]E(K_d)$ even if $q\mid[K_d:\mathbb Q]$. If multiplication by $q^{d-a-1}$ killed the translation image, then $[q^{d-a-1}]T_d$ would divide $R$ by $q$ over $K_d$. Thus the image projects nontrivially to $E[q]$, hence onto by irreducibility. The kernel of this projection on $E[q^{d-a}]$ is $qE[q^{d-a}]$. Surjectivity modulo $q$ fills the entire module by iteration. This proves the image assertion directly over the **larger** torsion field $K_d$.

For splitting, use the [local calculations](HigherYaoQuotients.md#the-kummer-image-and-local-splitting) on the original mark.

* At $q$ the [formal depth](HigherYaoQuotients.md#local-division-and-its-endpoint) $r/2$ gives $P\in[q^k]E(\mathbb Q_q)$ in both parities.
* At a bad prime different from $q$, the reduction is additive since $j(E)$ is integral. Multiplication by $q$ is invertible on the formal group, additive reduction and component quotient of order at most four.
* At good 2 or 3 the residue group has order prime to $q$. Hasse suffices at 2. At 3 only the quartic curve can have good reduction, by the odd discriminant valuation on the sextic curve. The quartic has a rational 2-point and the residue order is even and at most seven.
* At good $\ell\ge5$ different from $q$ dividing $XYH$, the [scaled quotient coordinate](YaoDivision.md#good-reduction-and-the-three-branch-values) $s$ reduces to $0,1,\infty$ according to the owner. On the unit model every point in these fibres has order dividing six. Thus $P$ is $q^d$-divisible locally by good reduction and lifting.

At each indicated place all $q^d$-divisions of $P$ are defined over the completion of $K_d$, since one is locally rational and their differences lie in $E[q^d]$. In particular $T_d$ is fixed there. At remaining primes good reduction and finite étale multiplication give unramifiedness. There are no real places since $\mu_q\subset K_d$. Artin reciprocity gives (4) and the asserted vanishing of Frobenius translations.

When $d-a\ge m$, multiply this image by $q^{d-a-m}$ to give (1) on the **same class group**. In particular we may take $d=k$ whenever $2a\le k$. When $a<k$, starting with the earlier quotient over $K_{k-a}$ gives translations killed by $q^a$ at good product primes. Projecting that quotient would guarantee only depth $\max(k-2a,0)$ there. Passing to $K_k$ before constructing the quotient avoids that second loss. We neither cancel $q^a$ in a local group nor assume that a norm from $K_k$ onto a lower field is surjective modulo $q$.

## Full mass including shallow depths

Any $q$ lost from $S_{\rm top}$ has some $a=a_{\nu,i,q}$ with $k-a<m$, hence $k\le2a-1$. The three whole powers supply $r\ge3$, so $k\ge1$ and
$$
 r\in\{2k+1,2k+2\},\qquad r\le4a.
$$
For $r=3,4$ one needs a split first map already over $K_1$ and omission costs $a=1$ on a curve. For $r=5,6$ a single rational division still gives the split first torsion quotient on $K_2$. For $r=7,8$ the required target is $E[q^2]$, obtained on $K_3$ through $a=1$. Failure of this sufficient construction says nothing about unrelated class-group maps.

Charge each omission to one failing curve. For each of the six fixed marks the product of the $q^a$ for its primes divides that same rational point by Bézout. The [six product bounds](HigherYaoQuotients.md#how-much-depth-can-be-lost) give
$$
 M(S_{\rm top})\le4\sum_{\nu,i}\sum_{q\ge7,\ q\mid X_i}a_{\nu,i,q}\log q
 \le 2\sum_{\nu,i}\log U_{\nu,i}\le12\log U,
$$
where $U_{\nu,i}$ are the individual bounds for the squared division indices in that proof. Indeed this cost suffices even if we keep beyond five only primes with $2a\le k$ on **both** marks. Also $q^{2(\lfloor k/2\rfloor+1)}>U$ forces retention at the top. Since $H\ge16$, $U<4h/\log2<\mathrm e^2h$, giving (2).

## Comparison with the first-layer support

To verify $S\subseteq S_f$ for the **existence** tests, even a quotient unrelated to $P$ must be considered. Work on one actual curve. Project any (1) onto $A=E[q]$ by $[q^{m-1}]$, keeping the source field $K_d$. By class field theory this gives a Galois extension $J/\mathbb Q$ with $\operatorname{Gal}(J/K_d)=A$ under conjugation, unramified over $K_d$ and completely split there above $q$. Here the Galois assertion follows because the kernel of the class-group map is $G_d$-stable. For this inclusion we use only splitting at $q$.

Let $B=\operatorname{Gal}(J/K_1)$. The subgroup $A$ is central in $B$ since $B$ acts trivially on $E[q]$. Lift the central scalar $-I\in G_d$ to $\tau\in\operatorname{Gal}(J/\mathbb Q)$ and put
$$
 D:B\longrightarrow A,\qquad D(b)=\tau b\tau^{-1}b^{-1}.
$$
The commutator belongs to $A$ by centrality modulo $A$. It is multiplicative because $A$ is central in $B$. Changing the lift by $A$ does not change $D$, so conjugation equivariance follows by conjugating the lift. On $A$ this map is $[-2]$ and hence onto.

We check that the quotient of $B$ so obtained gives an unramified extension of $K_1$.

* At every $\ell\ne q$, $K_d/K_1$ is unramified. The inertia image on the $q$-adic Tate module is finite by potential good reduction and $j(E)$ integral. Its subgroup congruent to 1 modulo $q$ is trivial since $1+qM_2(\mathbb Z_q)$ has no torsion for odd $q$ (a $q$-th power raises the first nonzero congruence depth by exactly one, and powers prime to $q$ preserve it). Thus $J/K_1$ is unramified there. [Silverman, VII.5.5 and VII.7.3](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=213)
* Write $M=\mathbb Q(\sqrt{-1})$ or $\mathbb Q(\sqrt{-3})$ respectively. We have $M\subseteq K_1$ because the two conjugate CM generators differ by a unit modulo $q$, and $\operatorname{Gal}(K_d/M)$ is abelian by the [rank-one CM action](YaoDivision.md#from-the-actual-powers-to-the-class-groups). Fix a place of $J$ over $q$ and let $B_q'$ be its decomposition group in $B$. It injects into $\operatorname{Gal}(K_d/K_1)$ by splitting over $K_d$. The decomposition group over $M$ normalizes $B_q'$ and acts trivially on its projection by abelianness, hence centralizes $B_q'$. By equivariance the image $D(B_q')$ lies in $E(M_{\mathfrak q})[q]$ for the place $\mathfrak q$ below.
* This last group is zero. The completion $M_{\mathfrak q}$ is unramified of degree at most two. Over $M_{\mathfrak q}(\sqrt{q^r})$ the good model from the [local division proof](HigherYaoQuotients.md#local-division-and-its-endpoint) has reduction defined over $\mathbb F_q$ with a rational point of order two. If the trace there is $c$, both $q+1\pm c$ are even, positive and less than $2q$ by Hasse for $q\ge7$. Neither is divisible by $q$. Their product is the order over $\mathbb F_{q^2}$ by the [Frobenius formula](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=159). The residue degree is still at most two and the formal group has no $q$-torsion since all positive depths are at least $1/2>1/(q-1)$. Thus every place above $q$ splits in the quotient by $\ker D$.

Artin reciprocity now supplies a $G_1$-equivariant surjection $\operatorname{Cl}(K_1)/q\to E[q]$. This proves the inclusion for both curves. It does not transport the required splitting at all other product primes down to $K_1$. All fields in this comparison belong to the same twist.

## Applying the varying-set estimate

Use [Yao, Lemmas 9.1–9.2 and Theorem 9.3](https://hexagonmath.org/pdf/2612.00786v1#page=31) with the set in (2). To see the dependencies, factor $X=A X_0,\ Y=B Y_0,\ H=C H_0$ with the subscript-zero parts supported on $S$ and the other parts prime to $S$. We have $\log(ABC)=M(S)$. Then
$$
 \frac AC\frac{X_0}{H_0}+\frac BC\frac{Y_0}{H_0}=1.
$$
The variables are rational $S$-units, the nonzero coefficient heights are at most $M(S)$, and the height of $X/H$ is $h$ by primitivity. Apply [Győry, Theorem 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=5) with the infinite place included, degree and class number one, ordinary unit rank zero, $t+1$ places and regulator $\prod_{j=1}^t\log P_j$. The [correction to Proposition 5](https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1) preserves the bound. With $\log^*x=\max(1,\log x)$ this gives
$$
 \begin{aligned}
 h&\le M(S)+F(S)\max(1,M(S)),\\
 F(S)&=(t+1)^5(16\mathrm e)^{4t+7}
 \frac{P_3}{\log^*P_3}
 \left(1+\frac{\log^*\log P_1}{\log^*P_3}\right)
 \prod_{j=1}^t\log P_j .
 \end{aligned}
$$
Here $t\ge3$ and $P_1\le H$ even if some of $2,3,5$ were adjoined. The parenthesis is at most $2L_h$. Using $(t+1)^5\le32^t$ and $16\mathrm e<48$, the rest divided by $W(S)$ is at most
$$
 48^7 b_*^3 \prod_{j=4}^t\frac{b_*\log P_j}{P_j}\le C_* .
$$
Indeed $\log x\le\sqrt x$ for $x\ge1$, so factors for $P_j\ge b_*^2$ are at most one. There are at most $b_*^2$ smaller ones and each is at most $b_*$. There is no hidden dependence on the differing fields, exponents or number of primes.

It follows that $h\le KL_h+2C_* K W(S)L_h^2$. For $h\ge16K^2$ the first term is at most $h/2$ by $L_h\le2\sqrt h$. Thus **unconditionally** in this range
$$
 W(S)\ge\frac{h}{4C_*K L_h^2}.
$$
The extra upper bound would give $L_h^\eta\le4C_*KT$ and prove (3), hence an effective ceiling for $H$ by exponentiation. The same proof applies at the top level. Adding a prime increases $W$, since the product of the two largest logarithms cannot decrease and the remaining product increases. Thus the old upper-bound hypothesis implies the new one at the same constants. We have not shown the two tests differ on any genuine equality. If the supports coincide, this last step is exactly the earlier height criterion. The new input is complete splitting and a target depth growing with the actual multiplicity at the same omitted-mass cost. There is no weighted upper bound here, no guaranteed omission, and no exclusion of an isolated equality.

## Checks

[SplitYaoSupport.lean](../lean/SplitYaoSupport.lean) verifies the division identity, local translation vanishing, projection on the same source, the two commutator identities, integer and weighted loss bounds and the last support inequality from its real hypotheses. The field, image, class-field, local and unit-equation applications are written proofs, using the two earlier files for the division and six-mark inputs. No family computation is needed.

```sh
lake env lean lean/SplitYaoSupport.lean
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
