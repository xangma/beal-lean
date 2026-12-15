# Higher class-group quotients on Yao’s curves

[Research record](../research/results/division.md#higher-class-group-quotients-on-yao-curves) · [Six rational division bounds](YaoDivision.md) · [Yao, v1, §8](https://hexagonmath.org/pdf/2612.00786v1#page=26)

## The forced levels

Let $X+Y=H$ be any primitive positive sum of three nonunit powers with independently reduced labels (4 or any odd prime). This includes a least counterexample. Write $h=\log H$, $X_1=X,\ X_2=Y,\ X_3=-H$. For cyclic $(i,j,k')$, put $s=s_i=-X_j/X_{k'}$. Use the actual twists
$$
 E_{4,i}: y^2=x^3-s(1-s)^2x,\qquad E_{6,i}:y^2=x^3+s^2(1-s)^3,
 \qquad P_{\nu,i}=(s(s-1),s(s-1)^2).
$$

For every prime $q\ge7$ dividing $XYH$, choose its unique $i$ with $q\mid X_i$. Put
$$
 r_q=v_q(X_i),\qquad k=k_q=\lfloor(r_q-1)/2\rfloor.
$$
For **each** $\nu=4,6$, abbreviate $E=E_{\nu,i}$, $P=P_{\nu,i}$ and set
$$
 a=a_{\nu,i,q}=\max\{0\le t\le k:P\in[q^t]E(\mathbb Q)\},\qquad
 K_d=\mathbb Q(E[q^d]),\qquad G_d=\operatorname{Gal}(K_d/\mathbb Q).
$$

**Theorem.** For every $1\le d\le k-a$ there is a $G_d$-equivariant surjection
$$
 \psi_d:\operatorname{Cl}(K_d)/q^d\operatorname{Cl}(K_d)
               \twoheadrightarrow E[q^d]\simeq(\mathbb Z/q^d\mathbb Z)^2.       \tag{1}
$$
The rightmost identification is of abelian groups. In particular $q^{2d}$ divides the class number. The maps may be chosen compatibly under field norm and torsion reduction. They kill the classes of all primes above $q$ or above a prime of bad reduction of $E/\mathbb Q$. At $a=0$ they also kill the classes of all primes above $XYH$.

The losses at all six marks satisfy
$$
 \sum_{i=1}^3\sum_{\nu=4,6}\ \sum_{\substack{q\ge7\\q\mid X_i}}
       a_{\nu,i,q}\log q
 \ \le\ 3\log U,\qquad U=\frac{2(h+\log9)}{\log2}.                       \tag{2}
$$
There is no height floor, prescribed prime, large-label hypothesis or class-number assumption. Only the auxiliary curves have prescribed CM. The proof of (1) uses the signed primitive sum and $r_q\ge3$. The three whole powers guarantee this depth at every prime in (2).

## Local division and its endpoint

Here are the [local facts](YaoDivision.md#the-place-dividing-the-index) needed from the marked calculation. At $q$, write $1-s=q^{r_q}u$ with $u$ a unit and take $w^2=q^{r_q}$. Divide the coordinates by $w^2,w^3$. The two good coefficients over $\mathbb Q_q(w)$ are $-su^2,s^2u^3$ respectively. The scaled mark $(-su,swu^2)$ reduces to $(-\bar u,0)$ of order two. The residue group over $\mathbb F_q$ has even order less than $2q$ by Hasse. Thus it has no $q$-torsion.

Subtract the unique 2-torsion lift of this reduction. The formal logarithm has valuation $r_q/2$ in the normalization $v_q(q)=1$, since $y$ is a parameter and all positive depths are at least $1/2>1/(q-1)$. Division by $q^k$ stays at positive depth. Adding back the 2-point gives a unique division point which descends to $\mathbb Q_q$. Deeper division would have to reduce to the same 2-point and would require nonpositive formal depth. This proves that the cap $k$ is exact locally, and $E(\mathbb Q_q)[q]=0$. See [Yao, Lemma 8.1](https://hexagonmath.org/pdf/2612.00786v1#page=26) for the local construction.

Write $P=[q^a]R$ over $\mathbb Q$. Cancellation in $E(\mathbb Q_q)$ gives $R\in[q^{k-a}]E(\mathbb Q_q)$. If $a=k$ the asserted range is empty. Otherwise $R\notin[q]E(\mathbb Q)$ by maximality. Use this one $R$ throughout the tower at $(\nu,i,q)$.

## Indivisibility in every torsion field

The first-level trace argument cannot simply be iterated. Already $\mathbb Q(\mu_{q^d})\subseteq K_d$ makes $[K_d:\mathbb Q]$ divisible by $q$ for $d\ge2$. Instead **$G_d$ contains the central scalar $-I$ for every $d$**.

Indeed let $M$ be $\mathbb Q(\sqrt{-1})$ or $\mathbb Q(\sqrt{-3})$ respectively. The twists have the full CM ring $\mathcal O_M$ defined over $M$, as seen from the order-four or order-three automorphism. The group $E[q^d]$ is free of rank one over $\mathcal O_M/q^d$ by complex uniformization (both rings are principal). Over $M$ the action is by multiplication by units, and complex conjugation conjugates multiplication by $u$ to multiplication by $\bar u$. See [Lozano-Robledo, §6.2](https://arxiv.org/pdf/1809.02584v3#page=27).

The determinant is the cyclotomic character by the Weil pairing. Its restriction to the absolute group of $M$ is onto since $M$ is disjoint from $\mathbb Q(\mu_{q^d})$ by ramification. Choose $\sigma$ over $M$ of determinant $-1$ modulo $q^d$. If its action is multiplication by $u$, that of $\sigma c\sigma c^{-1}$ for complex conjugation $c$ is multiplication by $u\bar u=\det(\sigma)=-1$. This works for both split and inert $q$. Also $E[q]$ is absolutely irreducible. An element over $M$ of nonsquare determinant acts in the quadratic étale algebra modulo $q$ with distinct eigenvalues over $\overline{\mathbb F}_q$, and conjugation exchanges the two eigenlines. This is the argument of [Yao, Lemma 8.2](https://hexagonmath.org/pdf/2612.00786v1#page=27).

Let $\tau\in G_d$ be that central scalar. If $[q]T=R$ with $T\in E(K_d)$, then $T+\tau T$ is rational. For each $g\in G_d$ its difference under $g$ is
$$
 (gT-T)+\tau(gT-T)=0
$$
since $gT-T\in E[q]$. But $[q](T+\tau T)=2R$. Thus $[(q+1)/2](T+\tau T)-R$ is a rational $q$-division of $R$, a contradiction. This proves persistence without any bound on the degree of the torsion field.

## The Kummer image and local splitting

For $1\le d\le k-a$ choose $T_d$ with $[q^d]T_d=R$ and set $N_d=K_d(T_d)$. This is Galois over $\mathbb Q$ since $R$ is rational and all its $q^d$-division points differ by torsion defined over $K_d$. The map
$$
 \operatorname{Gal}(N_d/K_d)\longrightarrow E[q^d],\qquad
             g\longmapsto gT_d-T_d
$$
is an injective homomorphism, equivariant under $G_d$ acting by conjugation on the left. It is independent of the choice of division point. Its image under $[q^{d-1}]$ is nonzero, since otherwise $[q^{d-1}]T_d$ would divide $R$ by $q$ over $K_d$. By irreducibility the reduced image is $E[q]$. The kernel of $[q^{d-1}]$ on $E[q^d]$ is $qE[q^d]$. Hence for the translation image $V$ and $W=E[q^d]$ we have $W=V+qW$. Iteration gives $W=V+q^dW=V$. Compare the [higher Kummer argument for a different Jacobian](CofactorReciprocity.md#the-whole-class-group-quotient-at-every-large-base-prime) and [Dainobu, Theorem 4.1](https://arxiv.org/pdf/2304.05035#page=3) on everywhere unramified points. Neither a large outside exponent nor a general image conjecture is needed here.

The following splitting statements concern $N_d/K_d$.

* At $q$ we have a division of $R$ over $\mathbb Q_q$ itself. Each completion of $K_d$ there contains all $q^d$-torsion, so every place above $q$ splits completely.
* At a prime $\ell\ne q$ of bad reduction, integrality of $j=1728$ or $0$ forces additive reduction. Multiplication by $q^d$ is invertible on the pro-$\ell$ formal subgroup, the additive smooth quotient and the component quotient of order at most four, including in residue characteristics two and three. Thus $R$ is locally divisible and these places split too. This is the [bad-prime calculation of Yao, Proposition 8.3](https://hexagonmath.org/pdf/2612.00786v1#page=28) applied repeatedly.
* At any good $\ell\ne q$, the division fibre is finite étale on the good integral model and remains so over the completion of $K_d$. This gives unramifiedness. A place $\lambda\mid\ell$ splits precisely if the reduction of $R$ is divisible by $q^d$ over its residue field, by lifting. At good 2 or 3 the rational residue group already has order prime to $q$. At 2 this follows from Hasse. At 3 only the quartic curve can have good reduction, since $v_3(-432C^2)$ is odd for the sextic coefficient $C=s^2(1-s)^3$. The quartic curve has a rational 2-point, so its reduction group has even order at most seven.
* At good $\ell\ge5$, $\ell\ne q$ dividing $XYH$, the reduction of **$P$** has order dividing six. In fact the discriminants $-64B^3,-432C^2$ with $B=-s(1-s)^2$ show that $4\mid v_\ell(B)$ or $6\mid v_\ell(C)$ on the respective good curve, since changes of Weierstrass model change discriminant depths by multiples of twelve. Scaling to a unit coefficient preserves the quotient coordinate $s$, which reduces to $0,1$ or $\infty$. The [three fibres](YaoDivision.md#good-reduction-and-the-three-branch-values) consist of points of order $1,2$ or $3$. Thus $P$ is locally $q^d$-divisible. The translation of Frobenius for $R$ is killed by $q^a$, since $[q^a]T_d$ divides $P$ by $q^d$ and all such divisions are locally defined over the completion of $K_d$. This yields splitting for $a=0$. For $a>0$, local divisibility of $P$ alone does not justify cancelling $q^a$ at these primes.

The field $K_d$ contains $\mu_q$, so there are no real places. Thus $N_d/K_d$ is abelian and everywhere unramified. The Artin surjection factors through the ordinary class group modulo $q^d$, and respects conjugation, proving (1). The split primes can be inverted.

Take the $T_d$ compatibly with $[q]T_{d+1}=T_d$. For $e\ge d$ in range, $N_e$ contains $N_d$, and restriction of translations is multiplication by $q^{e-d}$. Under [Artin reciprocity and norms](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=231) this gives
$$
 \psi_d(\operatorname{Nm}_{K_e/K_d} x)=[q^{e-d}]\psi_e(x)
                  \qquad (x\in\operatorname{Cl}(K_e)).
$$
Indeed on a prime this is restriction of Frobenius to the lower unramified extension, with the residue degree in the ideal norm. This constructs a compatible system from $R$. Whether a particular first-layer map chosen in advance lifts is a different question.

## How much depth can be lost

For each mark form **the entire rational index on the chosen support**
$$
 b_{\nu,i}=\prod_{\substack{q\ge7\\q\mid X_i}}q^{a_{\nu,i,q}}.
$$
All factors divide the same rational point, so Bézout combines them, even at primes with both first maps. For $m=3,4,6$ put
$$
 F_m(X_t)=\sum_{\ell\ge5,\ \ell\mid X_t,\ m\nmid r_\ell}r_\ell\log\ell,
 \qquad r_\ell=v_\ell(XYH).
$$
Use $A_{4,i}=\max(F_4(X_j),F_4(X_{k'}))$ and $A_{6,i}=\max(F_3(X_j),F_6(X_{k'}))$. Set $c_4=12,\ c_6=72$ and
$$
 D_{\nu,i}=\max\{(\log 2)/2,\ A_{\nu,i}-\log c_\nu\},
 \qquad U_{\nu,i}=
     \frac{\log\max(|X_j|,|X_{k'}|)+\log 9}{D_{\nu,i}}.
$$
The [direct division inequality (2)](YaoDivision.md#the-inequality) gives
$$
 b_{\nu,i}^2\le U_{\nu,i}\le U,\qquad
 \sum_{q\ge7,\ q\mid X_i}a_{\nu,i,q}\log q\le\tfrac12\log U_{\nu,i}.
$$
Summing gives (2) with the sharper intermediate bound $\tfrac12\sum_{\nu,i}\log U_{\nu,i}$. This uses the estimate for **any** supported rational division, without a converse to Yao’s first-layer criterion.

For a missing quotient at a prescribed $1\le d\le k_q$ on either twist, the corresponding loss satisfies $a_{\nu,i,q}\ge k_q-d+1$. Thus $q^{2(k_q-d+1)}>U_{\nu,i}$ forces that level and all lower ones.

* For $q^2>U$, both towers are forced through $k_q$ with no loss. More generally the product of distinct $q$ with **any** missing level through $k_q$ on either twist is at most $U^3$. For each such $q$ one can instead count $q^{k_q-d_q+1}$ using the first missing level $d_q$ on either twist, by charging one loss per prime in (2).
* If both first maps exist, multiplicities $3,4$ give only $k_q=1$ and no additional test in (1). At multiplicities $5,6$ a missing second quotient already costs at least $\log q$. The argument permits rational division even when both first maps exist. With both first maps known, the two towers therefore reach at least $\max(1,k_q-\max_\nu a_{\nu,i,q})$ on their respective fields.

The bound is on losses. It puts no upper bound on the product of the primes where both towers exist in full, or on [Yao’s weighted support](YaoDivision.md#scope) of simultaneous first maps. An independent restriction on those class groups is still needed for that height argument. The theorem applies to arbitrary supports and isolated heights but gives no contradiction for Beal by itself.

## Replay

[HigherYaoQuotients.lean](../lean/HigherYaoQuotients.lean) checks division descent for an action with central negation, cancellation of the local depth given injectivity, the full image from reduction, the translation identity, the missing-level cost and the logarithmic estimates. The CM image, reduction, Kummer and Artin arguments are written proofs. No field or signature search is involved.

```sh
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
