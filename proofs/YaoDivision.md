# Full companion multiplicities under rational division

[Research record](../research/results/division.md#companion-multiplicities-in-yao-rational-division) · [Yiran Yao, v1, §§7–9](https://hexagonmath.org/pdf/2612.00786v1#page=22)

## The inequality

Write $(X_1,X_2,X_3)=(a_1,a_2,-c)$ for any primitive positive sum $a_1+a_2=c$, and $H=\log c$ **in this note**. Use cyclic $(i,j,k)$ and put
$$
 s=s_i=-X_j/X_k,\qquad 1-s=-X_i/X_k,\qquad
 B=-s(1-s)^2,\quad C=s^2(1-s)^3.
$$
On Yao's two curves and quotients
$$
 E_{4,i}:y^2=x^3+Bx,\quad \pi_4=-x^2/B,\qquad
 E_{6,i}:y^2=x^3+C,\quad \pi_6=-x^3/C
$$
the mark $P_{\nu,i}=(s(s-1),s(s-1)^2)$ has $\pi_\nu(P_{\nu,i})=s$. Keep these twists and this order. Interchanging the companions can change the sextic twist.

Set $r_\ell=v_\ell(a_1a_2c)$ and define
$$
 F_d(X)=\sum_{\ell\ge5,\ \ell\mid X,\ d\nmid r_\ell} r_\ell\log\ell,\qquad
 (d_0,d_1,d_\infty)=
 \begin{cases}
 (4,2,4)&\nu=4,\\
 (3,2,6)&\nu=6.
 \end{cases}
$$
Write $A_0=F_{d_0}(X_j)$, $A_\infty=F_{d_\infty}(X_k)$ and $A_{\nu,i}=\max(A_0,A_\infty)$. These are **full** valuations at the selected primes, including 5. Let $c_4=12,\ c_6=72$.

**Theorem.** Suppose $P_{\nu,i}=[b]Q$ with $Q\in E_{\nu,i}(\mathbb Q)$ and $b\ge1$ supported on the primes $q\ge7$ of $X_i$. Put $z=\pi_\nu(Q)$ and use $h(u/v)=\log\max(|u|,|v|)$ in lowest terms. Then
$$
 A_{\nu,i}\ \le\ h(z)\ \le\ \frac{h(s)+\log9}{b^2}+\log c_\nu
 \ \le\ \frac{H+3}{b^2}+\frac{\log(8192\cdot46656)}3.                 \tag{1}
$$
For each prime counted, $z$ and $s$ have **the same signed valuation**. Moreover
$$
 b^2\max\big\{\tfrac12\log2,\ A_{\nu,i}-\log c_\nu\big\}
 \ \le\ h(s)+\log9.                                               \tag{2}
$$
The constant in (2) works even with no companion contribution. It comes from the smallest prime of a nontrivial division index. Neither (1) nor (2) uses a class group, a height floor or the powers. The application below uses the three independent powers to supply deep primes, with no restriction on their number or positions.

## Good reduction and the three branch values

Over an algebraic closure, dividing $x,y$ by $w^2,w^3$ with $w^\nu=B$ or $C$ respectively changes the model to $y^2=x^3+x$ or $y^2=x^3+1$. The quotient coordinate becomes $-x^2$ or $-x^3$ in these new coordinates. Thus the map $g_{\nu,b}$ induced by $[b]$ on the quotient is **independent of the twist**. Indeed the quotient is by $(x,y)\mapsto(\zeta^2 x,\zeta^3 y)$ for $\zeta^\nu=1$, as the invariant function has degree $\nu$. Multiplication commutes with the action. The descended map is unique, rational over $\mathbb Q$ and has degree $b^2$.

Here is why the quotient map of multiplication has good reduction at every $\ell\ge5$, even where the original twist has bad reduction. On the two fixed smooth models the quotient still has degree $\nu$ in the residue field. Multiplication still has degree $b^2$ and is étale for $\ell\nmid b$ ([Stacks, Lemmas 39.9.8–9](https://stacks.math.columbia.edu/tag/0BF9)). Take an $\ell$-primitive integral homogeneous pair for $g_{\nu,b}$. On reduction, after any cancellation, the rational maps satisfy
$$
 \overline g_{\nu,b}\circ\overline\pi_\nu=\overline\pi_\nu\circ[b]
$$
on the fixed curve. This follows by reducing at the generic point of the smooth fibre, where at least one pulled-back entry remains nonzero. Comparing degrees forces $\deg\overline g_{\nu,b}=b^2$, ruling out any cancellation.

The branch table above holds in characteristic zero and on these fibres.

* Over $\infty$ the identity has index $\nu$. Over $0$ the quartic quotient has $(0,0)$ of index four, and the sextic quotient has $(0,\pm1)$ of index three.
* Over $1$ are the remaining points with $y=0$, each of index two. At a simple root of the cubic the coordinate $y$ is a parameter and $x-x_0$ has order two. Elsewhere off the identity $x$ is unramified when $y\ne0$. This gives the full list.

The points over $0$ are of order two or three (horizontal flexes for the sextic model), those over $1$ of order two. As $(b,6)=1$, $g_{\nu,b}$ fixes each of $0,1,\infty$, also after reduction. For $\ell\nmid b$ its reduced local degree at each is one, by the composition identity and equality of the branch indices at a lift and its multiple. Hence the derivative in the corresponding chart is a unit. For $z$ reducing to $0,1,\infty$ the respective positive depth measured by $z,1-z,1/z$ is therefore unchanged. The point $z$ cannot equal a branch value over $\mathbb Q$, since $s$ does not.

## Why the entire depth persists

It remains to rule out an ordinary preimage of a branch value in the residue field. On a point with quotient coordinate $z$ the exact identities are
$$
  z(1-z)^2=-y^4/B^3\quad(\nu=4),\qquad
  z^2(1-z)^3=(xy)^6/C^5\quad(\nu=6).
$$
Thus, writing $J_\nu(z)$ for the respective left side, $J_\nu(s)/J_\nu(z)$ is a rational $\nu$th power. If $s$ reduces to $\lambda=0,1,\infty$ at positive depth $r$, the valuation of $J_\nu(s)$ is $r$ times the corresponding entry of $(1,2,-3)$ or $(2,3,-5)$. It is divisible by $\nu$ exactly when $d_\lambda\mid r$.

Consequently if $d_\lambda\nmid r$, the reduction of $z$ must be exceptional, since otherwise $J_\nu(z)$ is a unit. It must be $\lambda$ itself by the fixed values of $\overline g_{\nu,b}$. Every prime counted on the two companions is prime to $b$ by primitivity, so the unit derivative gives depth exactly $r_\ell$. Multiplying within the numerator and within the denominator of $z$ proves the lower bound of (1). Taking the maximum accounts for both coordinates of the same rational number. Adding the two bounds would require another argument.

This uses the [idea of retaining many local depths](CofactorReciprocity.md#adding-the-common-denominator-depths-before-bounding-global-division) on one rational division point. The essential ingredient here is the common twist. There is no fixed outside exponent pair or hypothesis about [first valuations in a divisibility sequence](MarkedPrimitiveDivisors.md#exact-quotient-at-a-prime-power).

## The place dividing the index

If $b>1$, let $q$ be its smallest prime divisor. In the local calculation let $\ell\ge5$ divide $X_i$, put $r=r_\ell$, $1-s=\ell^r u$ and take $w^2=\ell^r$. Over $\mathbb Q_\ell(w)$ the rescaling by $w^2,w^3$ gives good reduction with coefficients $-su^2$ and $s^2u^3$ respectively. The residue field is $\mathbb F_\ell$, and the scaled mark $(-su,swu^2)$ reduces to $(-\bar u,0)$ of order two. The quotient is unchanged, using the scaled coefficient.

If $\ell\le q$, the reduction group has even order at most $(1+\sqrt\ell)^2<2q$, by Hasse and $q\ge7$. All its prime factors are less than $q$. Thus $[b]$ permutes the group and fixes the reduction of the mark. The scaled $Q$ has **that same reduction**. In particular $z\equiv1\pmod q$ at $q$ itself. No étaleness at $q$ was used. If $r$ is odd, the twist test at $1$ gives this same conclusion $z\equiv1\pmod\ell$ even for $\ell>q$. For $b=1$ it holds at every such place.

Whenever $z$ reduces to $1$, the scaled $Q$ reduces to a 2-torsion point, which must be the reduction of the mark because $b$ is odd. Let $T$ be its unique 2-torsion lift in the good model. For the scaled point $Q'$,
$$
 v_\ell(1-z)=2v_\ell(y(Q'))=r-2v_\ell(b).                         \tag{3}
$$
Indeed $1-z$ is $y^2/(B'x)$ or $y^2/C'$ with unit denominator in these coordinates. The local parameter $y$ at $T$ agrees up to a unit with the formal parameter after subtracting $T$. The formal logarithm preserves valuations here, normalized by $v_\ell(\ell)=1$. All positive depths are at least $1/2>1/(\ell-1)$. Integrating the unit-normalized integral invariant differential gives a linear term $t$ and coefficients of $t^n$ of valuation at least $-v_\ell(n)$. The higher terms are a strict contraction on this ideal since $v_\ell(n)\le (n-1)/(\ell-1)$. This also gives an inverse there. Since $[b]T=T$, multiplication adds $v_\ell(b)$ to the formal depth, proving (3). For even $r$ and $\ell>q$ we need no assumption about other preimages of $1$.

## Heights and the first doubling

On the quotient, duplication induces
$$
 f_4(z)=\frac{(z+1)^4}{16z(z-1)^2},\qquad
 f_6(z)=\frac{z(z+8)^3}{64(z-1)^3}.
$$
These follow by applying $\pi_\nu$ to the usual tangent formula. Use Yao's [Lemma 8.5](https://hexagonmath.org/pdf/2612.00786v1#page=28) with the following smaller lower-comparison constants. For primitive $[u:v]$ with $M=\max(|u|,|v|)$ the pairs are
$$
 ((u+v)^4,16uv(u-v)^2),\qquad (u(u+8v)^3,64v(u-v)^3).
$$

* The first maximum lies between $M^4/16$ and $64M^4$. If $|u+v|<M/2$, use $|u|,|v|\ge M/2$ and $|u-v|\ge M$. Only 2 can cancel. With both entries $u,v$ odd, one of $u\pm v$ has 2-adic valuation one, bounding cancellation by $64$.
* The second maximum lies between $M^4/8$ and $729M^4$. When $|u|=M$, either $|u+8v|\ge M/2$ or $|v|\ge M/16$ and $|u-v|\ge M$. When $|v|=M$, either $|u-v|\ge M/2$ or $|u|\ge M/2$ and $|u+8v|\ge M$. Only 2 and 3 can cancel. If $u$ is even the denominator has 2-adic valuation six, otherwise the numerator is odd. A common factor 3 requires both coordinates to be units there, with $\min(v_3(u-v),v_3(u+8v))\le2$. Thus cancellation is at most $64\cdot3^6=46656$.

These checks include zero entries and poles. Since $16\cdot64<12^3$ and $8\cdot46656=72^3$, telescoping yields
$$
 h(z)-\log c_\nu\le\widehat h_\nu(z)
 :=\lim_{n\to\infty}4^{-n} h(f_\nu^n(z))\le h(z)+\log9.
$$
The maps $f_\nu$ and $g_{\nu,b}$ commute. Applying $h(g_{\nu,b}(t))=b^2h(t)+O_{\nu,b}(1)$ to the iterates gives $\widehat h_\nu(s)=b^2\widehat h_\nu(z)$. The ordinary height formula follows from a homogeneous coprime pair, using its resultant to bound cancellation and compactness on the real unit boundary. There is no need for a uniform error in $b$. Since $h(s)=\log\max(|X_j|,|X_k|)\le H$, this proves the upper bounds of (1).

For $b>1$, the smallest $q\mid b$ gives a pole of $f_\nu(z)$ at $q$ of depth $(\nu/2)v_q(1-z)\ge\nu/2$. The numerator at $1$ is a $q$-unit. Hence
$$
 4\widehat h_\nu(z)=\widehat h_\nu(f_\nu(z))
 \ \ge\ (\nu/2)\log7-\log c_\nu\ >\ \log4
$$
by $49>4\cdot12$ and $343>4\cdot72$. This proves (2). For $b=1$ the constant part of (2) is immediate from $\log9>\tfrac12\log2$. This argument gives a height gap **on the relevant division points only**. It does not assert such a gap on all rational nonpreperiodic points.

One can keep the whole first denominator. Let $R$ be the sum of $(r_\ell-2v_\ell(b))\log\ell$ over $\ell\ge5$ dividing $X_i$ with $r_\ell$ odd or $\ell\le q$ (take all for $b=1$). In (2) one may include the additional entry
$$
 \big(A_\infty+\mathbf 1_{\nu=4}A_0+(\nu/2)R-\log c_\nu\big)/4.
$$
Indeed $\infty$ is a simple pole of both maps, $0$ is a simple pole only for $f_4$, and (3) gives the contributions over $1$. They lie on disjoint supports.

## From the actual powers to the class groups

Now impose the original nonunit powers with any independent reduced labels. Every $r_q>0$ is at least three. For each $q\ge7$ dividing $X_i$ write
$$
 k_q=\left\lfloor(r_q-1)/2\right\rfloor,\quad
 K=\mathbb Q(E_{\nu,i}[q]),\quad G=\operatorname{Gal}(K/\mathbb Q),\quad
 \mathcal H_{\nu,i,q}=\operatorname{Hom}_{\mathbb F_q[G]}
       (\operatorname{Cl}(K)/q\operatorname{Cl}(K),E_{\nu,i}[q]).
$$
These are separate first-layer torsion fields. The CM is that of the auxiliary twists themselves.

The input from [Yao, Lemmas 8.1–2 and Proposition 8.3](https://hexagonmath.org/pdf/2612.00786v1#page=26) is
$$
  \mathcal H_{\nu,i,q}=0\quad\Longrightarrow\quad
      P_{\nu,i}\in[q^{k_q}]E_{\nu,i}(\mathbb Q).                     \tag{4}
$$
Here is the hypothesis check and argument.

1. Take $\ell=q$ in the good scaling above. The reduction order is prime to $q$ and the formal group is torsion-free. The formal logarithm of the scaled mark minus $T$ has depth $r_q/2$. Division by $q^{k_q}$ leaves depth at least $1/2$. Adding back $T$ and undoing the scaling gives the unique local division point over the extension, hence a rational one over $\mathbb Q_q$ by Galois invariance. There is no local $q$-torsion. Formula (3) for a single prime power also rules out deeper local division.
2. The CM ring is $\mathbb Z[i]$ or $\mathbb Z[\zeta_3]$, and $q$ is unramified in its quadratic field. The torsion is rank one over that ring modulo $q$ by complex uniformization. The image lies in a Cartan normalizer of order $2(q-1)^2$ or $2(q^2-1)$, prime to $q$. Over the CM field the cyclotomic determinant is onto since the field is disjoint from $\mathbb Q(\mu_q)$. A nonsquare determinant gives a nonscalar Cartan element with distinct eigenlines over $\overline{\mathbb F}_q$. Conjugation exchanges them, giving absolute irreducibility. The kernel fixes the CM field since the two conjugate ring generators differ by a unit modulo $q$. Thus $K$ has no real places.
3. If global division fails, take $P_{\nu,i}=[q^a]R_0$ with $a<k_q$ maximal. Then $R_0$ is locally $q$-divisible at $q$ by step 1, but is not $q$-divisible over $K$ by trace and $q\nmid [K:\mathbb Q]$. Adjoining its $q$-division points gives a Galois extension of $\mathbb Q$ with translation group over $K$ a nonzero $G$-submodule, hence all of $E_{\nu,i}[q]$. Every place above $q$ splits. Away from $q$ the extension is unramified at good places by finite étale multiplication. All bad places are additive since $j$ is integral. At a bad prime unequal to $q$, multiplication by $q$ is invertible on the formal subgroup, the additive smooth quotient and the component group of order at most four. Thus these places split too. Equivariant Artin reciprocity gives a surjection from the indicated class group modulo $q$, proving (4).

For each $(\nu,i)$ insert in (2)
$$
 b_{\nu,i}=\prod_{\substack{q\ge7,\ q\mid X_i\\\mathcal H_{\nu,i,q}=0}}q^{k_q},
 \qquad D_{\nu,i}=\max\{\tfrac12\log2,\ A_{\nu,i}-\log c_\nu\}.
$$
The product divides the **same mark** by Bézout for coprime indices, including when it is empty. Indeed $mG'\cap nG'=mnG'$ for any abelian group $G'$ and coprime $m,n$. Thus
$$
 b_{\nu,i}^2 D_{\nu,i}\le h(s_i)+\log9.
$$
In particular $q^{2k_q}D_{\nu,i}>h(s_i)+\log9$ forces a nonzero homomorphism for this twist, necessarily surjective by irreducibility. If the inequality holds for both twists, both surjections are required. The converse to (4) is unnecessary and is not asserted.

Let $S_*$ consist of the actual $q\ge7$ dividing the product for which both spaces at their unique $i$ are nonzero. Counting each remaining prime at least once, and using $r_q\le4k_q$, gives
$$
 \sum_{\substack{q\ge7,\ q\mid a_1a_2c\\q\notin S_*}}r_q\log q
 \ \le\ 2\sum_{\nu,i}\log\frac{h(s_i)+\log9}{D_{\nu,i}}
 \ \le\ 12\log\frac{2(H+\log9)}{\log2}.                             \tag{5}
$$
Indeed the contribution for each mark is at most $4\log b_{\nu,i}$. This version of the [six-point estimate](https://hexagonmath.org/pdf/2612.00786v1#page=29) needs no $H>10$ threshold or orbit count. The three powers enter through their **actual** valuations. In particular the [cube](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) and [fourth-power](FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) results each supply a prime at least five. The former contributes in both companion positions for $\nu=6$, the latter in both for $\nu=4$. For each $\nu$ at least two indices $i$ therefore have $A_{\nu,i}\ge3\log5$, with at least one index common to both sets. There $D_{\nu,i}\ge\log(125/72)$. This does not put a prime above five on $X_i$ at the common index.

## Scope

If $\mathcal H_{\nu,i,q}=0$, every companion prime $\ell\ge5$ counted at $\lambda=0$ or $\infty$ must satisfy
$$
 r_\ell\log\ell\le \log c_\nu+(H+\log9)/q^{2k_q}.
$$
More strongly, (1) controls their entire contribution on each companion. If $b_{\nu,i}\to\infty$, each such sum is $o(H)$ along that sequence. If both indices of division grow at the same $i$, each companion's mass above three at depths indivisible by twelve is $o(H)$, by taking the union for the two branch indices. This does not bound the primes in that mass. In particular the [one-remainder problem](OneRemainder.md#what-must-escape-together) has additional fixed-support hypotheses.

For $H>10$, (5) gives the first condition of [Yao, Theorem 9.3 and Corollary 9.5](https://hexagonmath.org/pdf/2612.00786v1#page=31) with $K=24$, since $2(H+\log9)/\log2<e^2H$. The second condition is extra. For $S_f=\{2,3,5\}\cup S_*=\{P_1>\dots>P_t\}$ it asks for
$$
 \Big(\prod_{j=3}^t P_j\Big)\log P_1\log P_2
       \le T H/(1+\log H)^{2+\eta}
$$
with fixed effective $T\ge1,\ \eta>0$. That condition would give a computable height bound. Equation (5) leaves the double-map support uncontrolled, including the possibility that all primes above five lie there. Nothing here assumes a positive fraction of height in either companion sum, bounds that support, or rules out an isolated primitive counterexample.

## Verification

[YaoDivision.lean](../lean/YaoDivision.lean) checks the marked equations, twist identities, exponents at the three branches, cleared duplication pairs, archimedean lower bounds, constants, the implication from the first pole bound to the height gap and the integer depth inequality. The quotient reduction, formal group, height and class-field arguments are written proofs.

```sh
lake env lean lean/YaoDivision.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
