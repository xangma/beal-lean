# Exponents on both odd terms from the fourth-power-free part

**Theorem.** Let $X+Y=H$ be any primitive positive equality in three nonunit powers. Let $B\ge P_4$, where $P_4$ is the largest prime of multiplicity indivisible by four in $XYH$. Each odd term admits an actual reduced label at most the computable $F(B)$ below. In fact on an odd term that is not a fourth power, **every** reduced label satisfies the bound. [Research record](../research/results/division.md#two-odd-term-exponents-from-the-fourth-power-free-part)

Use the [odd-term witness](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) to ensure $P_4\ge5$. For integer $B\ge5$ the following deliberately large integers suffice, with products over rational primes.
$$
 \begin{aligned}
 m_B &=4\prod_{3\le q\le B}q,\qquad M=2\varphi(m_B),\\
 J &=2M\,|\mathrm{GL}_2(\mathbb F_3)|\,|\mathrm{GL}_2(\mathbb F_5)|
   =2M\cdot48\cdot480,\\
 N_B&=\prod_{q\le B} q^{\,2(2+v_q(J))},\\
 F(B)&=\max\left\{B,\ (3^J+1)^2,\ \big(2(B+1)^M\big)^{1+N_B^4}\right\}.
 \end{aligned}
\tag{1}
$$

The proof descends a residual representation to $\mathbb Q$ using a twist of bounded order. This permits a single character argument for real and imaginary quadratic fields. It uses no choice of an auxiliary divisor besides one prime of the target.

## What each odd term supplies

Fix either odd term $T$. If it is a fourth power, choose label 4. Otherwise some odd $\ell\mid T$ has $4\nmid v_\ell(T)$, so $\ell\le B$. Take **any** reduced label $r$ on $T=z^r$. Moving it to the right gives
$$
 a x^4+\epsilon b y^4=z^r,\qquad
 \epsilon\in\{1,-1\},\quad \ell\mid z,\quad \ell\nmid 2abxy.
\tag{2}
$$
For the height use the two summands and the plus sign. For a summand use the height first and the other summand second, with the minus sign. Here $a,b$ are the positive fourth-power-free parts of the two other terms. Their primes are at most $B$ by primitivity. The three whole terms are pairwise coprime. The coordinates $x,y$ may be one, and $a,x$ or $b,y$ may share primes. Actual labels of the inputs remain free. The proof only needs the fourth-power extraction on those inputs, the genuine target power, and the stated primitivity and support conditions. See [the earlier finite coefficient list](FreyDivisionFields.md#height-from-one-fourth-power-factor).

We can assume $r>\max\{B,(3^J+1)^2\}$, so $r$ is an odd prime greater than $J$ and different from $\ell$. Put $S=\{q:q\mid 2ab\}$. It is essential that $\ell\notin S$, even if $\ell=3$.

## The curve and its places away from the coefficients

Put
$$
 d=-\epsilon ab,\quad K=\mathbb Q(\sqrt d),\quad u=ax,\quad w=a y^2,
 \qquad h_\pm=u^2\pm w\sqrt d .
$$
Allow $K=\mathbb Q$ if $d$ is a square, using either square root. In this case $h_+,h_-$ are just two rational factors. In every case
$$
 h_+h_-=a^3z^r .
$$
Use the elliptic curve over $K$
$$
 E:\quad Y^2=X^3+A X^2+C X,\qquad A=4u,\quad C=2h_+ .
\tag{3}
$$
The model is the one in [Pacetti–Villagra Torcomian (PVT), (4) and Proposition 2.2](https://arxiv.org/pdf/2007.11486v3#page=5). We check the descent below to allow the multiplier $a^3$ and both signs of $d$. In particular we do not invoke [PVT, Theorem 3.4](https://arxiv.org/pdf/2007.11486v3), which assumes a fundamental unit of norm $-1$ for a real quadratic field.

We have $A^2-4C=8h_-$,
$$
 \Delta=16 C^2(A^2-4C)=2^9 h_+^2 h_-,
 \qquad c_4=16(A^2-3C).
$$
Thus (3) has good reduction away from $S$ and primes of $z$. For $q\mid z$ outside $S$, the congruence $d\equiv (u^2/w)^2\bmod q$ has nonzero right hand side. Consequently $q$ splits if $K$ is quadratic, and every completion there is $\mathbb Q_q$. At each such place exactly one of $h_\pm$ vanishes modulo $q$, since their sum is the unit $2u^2$. The invariant $c_4$ reduces to $2^8u^2$ or $2^6u^2$, a unit also at 3. Reduction is multiplicative, with
$$
 v(\Delta_{\min})\in\{r v_q(z),2r v_q(z)\}.
\tag{4}
$$

For $q\ne r$ this makes $E[r]$ unramified there, with arithmetic Frobenius trace $\pm(1+q)$ by the Tate parameter. Indeed after the unramified splitting extension the parameter has valuation divisible by $r$, and $r$th roots of units are unramified. At $q=r$ a parameter with valuation divisible by $r$ gives a unit Kummer class and hence a finite flat extension of $\mathbb Z/r$ by $\mu_r$. This covers $r\mid z$. Otherwise there is good reduction over the unramified completions at $r$, including when $r\mid xy$. [Tate uniformization, Silverman, Appendix C §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456) · [Unit classes and finite flat descent](CompanionExponent.md#every-moving-prime-of-the-target)

## Extending the action to the rationals

For $K$ quadratic let $\delta:G_{\mathbb Q}\to\{0,1\}$ record the action on $\sqrt d$ additively modulo two. Put $\iota=\sqrt{-2}$ and use $\kappa$ similarly for $\iota$. For $g\in G_{\mathbb Q}$ take $\mu_g:{}^g E\to E$ to be the identity if $\delta(g)=0$. Otherwise take the quotient by $(0,0)$ followed by the identification with $E$ over $K(\iota)$.

Indeed the degree-two quotient of the model with coefficients $A,C$ has coefficients $-2A,A^2-4C$. The map
$$
 (X,Y)\longmapsto (X+A+C/X,\ Y(1-C/X^2))
$$
has this equation, degree two and pullback multiplier one for $dX/(2Y)$. Applied to the conjugate curve with $h_-$ in place of $h_+$, the quotient has coefficients $-8u,8h_+$. Dividing its coordinates by $\iota^2,\iota^3$ gives $E$ with differential multiplier $\iota$. Hence the pullback multiplier for $\mu_g$ is $\iota^{\delta(g)}$. All the chosen isogenies are defined over $K(\iota)$. The curve and the isogenies need not be defined over the same field.

On $E[r]$ with scalars extended to $\overline{\mathbb F}_r$, put
$$
 A_g=\iota^{-\delta(g)}\mu_g\circ g .
$$
Here and below algebraic scalars are reduced at a fixed place above $r$ and act as constant matrix scalars. In particular $g$ transports torsion points, with linear extension of scalars. Since $r$ is odd the maps are invertible. Comparing differentials in characteristic zero gives
$$
 \mu_g\circ{}^g\mu_h
 = [(-1)^{\kappa(g)\delta(h)}(-2)^{\delta(g)\delta(h)}]\,\mu_{gh},
 \qquad
 A_g A_h=c(g,h) A_{gh},\qquad c(g,h)=(-1)^{\kappa(g)\delta(h)} .
\tag{5}
$$
The differential determines the map because a nonzero homomorphism of elliptic curves in characteristic zero is separable. By the Weil pairing $\det A_g=(-1)^{\delta(g)}\chi_r(g)$, where $\chi_r$ is the mod-$r$ cyclotomic character. If $K=\mathbb Q$ put $\delta=0$ and use $E[r]$ directly in what follows.

### Controlling the scalar twist

We claim there is a continuous finite-valued cochain $\beta$ on $G_{\mathbb Q}$, with **trivial** action on the scalar group, such that
$$
 \beta(g)\beta(h)/\beta(gh)=c(g,h),\qquad
 \beta|_{I_q}=1\quad(q\notin S),\qquad \beta^M=1 .
\tag{6}
$$
For $\delta=0$ take $\beta=1$. Otherwise apply [Tate's vanishing theorem in Ribet, (6.3)](https://arxiv.org/pdf/alg-geom/9208002#page=13) to the sign cocycle. This gives the first equality with discrete coefficients $\overline{\mathbb Q}^{\times}$. The image is finite by compactness, and $\beta^2$ is a character, so all values are roots of unity. Project them to their 2-primary parts, which preserves the first equality. Multiplication by any character also preserves it.

* For $q\notin S$, both bits in (5) are trivial on inertia. Hence $\beta|_{I_q}$ is a character invariant under conjugation by the decomposition group, directly from the first equality of (6). As $q$ is odd it kills wild inertia. Frobenius acts on tame inertia by the $q$th power, so the character's order divides $q-1$. It therefore factors through the inertia action on $\mu_q$, the cyclic tame quotient of order $q-1$. Cancel it by a global character of conductor dividing $q$ obtained from that action. Only finitely many cancellations are needed since the locally constant cochain factors through a finite quotient. They do not interfere at other finite primes.
* By Kronecker–Weber, the resulting $\beta^2$ is a Dirichlet character unramified outside $S$. Its odd-prime conductor exponents are at most one because its order is a power of two. On $1+4\mathbb Z_2$ take a finite character whose square is the inverse of this restriction. Such a character exists since $1+4\mathbb Z_2\simeq\mathbb Z_2$ and one can take a root of unity of twice the order on a topological generator. Extend trivially on $\{\pm1\}$ to a Dirichlet character of 2-power conductor and multiply $\beta$ by it. Now $\beta^2$ has conductor dividing $4\prod_{q\in S,\ q\ne2}q$, a divisor of $m_B$. This gives (6).

In particular no computation of Tate's cochain is required to compute (1). Define
$$
 \overline\rho(g)=\beta(g) A_g .
$$
The two signs in the multiplication law cancel. This is a continuous linear representation over a finite field of characteristic $r$, with
$$
 \det\overline\rho=\chi_r\beta^2(-1)^\delta,\qquad
 \overline\rho|_{G_K}=\beta|_{G_K}\otimes E[r].
\tag{7}
$$
The restriction of $\beta$ here is an ordinary character. At complex conjugation $c_\infty$, $\kappa(c_\infty)=1$ and $\beta(c_\infty)^2=(-1)^{\delta(c_\infty)}$. Thus the determinant is $-1$, **including for the imaginary field when the target is the height**. The finite-character part of the determinant can be nontrivial.

## Inertia, conductor and weight

At $q\notin S$ inertia lies in $G_K$ and the scalar is trivial there. By (4) and good reduction elsewhere, $\overline\rho$ is unramified outside $S\cup\{r\}$. In particular at the supplied $\ell$, splitting gives the **whole** decomposition group in $G_K$. Thus
$$
 \operatorname{tr}\overline\rho(\operatorname{Frob}_\ell)
 =\xi(1+\ell),\qquad \xi=\pm\beta(\operatorname{Frob}_\ell),\qquad \xi^M=1.
\tag{8}
$$
Here Frobenius is arithmetic and $M$ is even. The sign need not be predicted.

At $r$, the determinant on inertia is $\chi_r$. The representation is finite flat over $\mathbb Z_r$. Indeed $K$ is unramified there, and after a finite unramified extension one is over $K$ locally with the finite unramified twist in (7) killed. Over this extension we have the finite flat representation just checked for $E[r]$, with scalars extended to a finite coefficient field. Raynaud full faithfulness applies since the absolute ramification index is $1<r-1$. The generic-fibre descent isomorphisms and coefficient action extend uniquely, so finite flat descent along this unramified extension gives the assertion over $\mathbb Z_r$. See [Conrad, Lemma 4.1](https://math.stanford.edu/~conrad/papers/gpscheme.pdf#page=36).

For $q\in S$ take $t=3$ unless $q=3$, in which case take $t=5$. In the inertia group $I_q$, first restrict to $I'=I_q\cap G_K$ (index dividing two), then to the kernel $I''$ on $I'$ of both $\beta$ and the action on $E[t]$. This second index divides $M|\mathrm{GL}_2(\mathbb F_t)|$. Over the local extension adjoining $E[t]$, the curve is semistable since $t\ge3$ and $t\ne q$. Thus $I''$ acts unipotently on $E[r]$ and on (7), by the [Raynaud and Galois criteria, Silverberg–Zarhin, Theorems 4.2 and 4.1](https://arxiv.org/pdf/alg-geom/9602014v2#page=4). There are two consequences.

* For every $\sigma\in I_q$, $\sigma^2\in I'$ and $\sigma^J\in I''$ by the kernel description. Any one-dimensional constituent of (7) has $J$th power unramified there.
* The wild image has order $q^c$ dividing $J$. In fact the intersection with $I''$ of wild inertia acts trivially, being pro-$q$ with unipotent image in characteristic $r\ne q$. Intersecting wild inertia with the two successive subgroups gives indices dividing the same two bounds.

By [Serre's conductor estimate, Baldi–Grossi, Proposition 3.2.3](https://arxiv.org/pdf/1910.12303v2#page=11), over $\mathbb Q_q$ the conductor exponent is at most
$$
 2\left(1+c+\frac{1}{q-1}\right)\le 2(2+v_q(J)).
$$
This includes $q=2,3$ in $S$. In particular the prime-to-$r$ Artin conductor $n$ divides $N_B$ **and is supported on $S$**. Although $\ell\mid N_B$, we have $\ell\nmid n$.

## Effective absolute irreducibility

Suppose $\overline\rho$ is reducible over $\overline{\mathbb F}_r$. The two diagonal characters of $G_{\mathbb Q}$ have restrictions $1,\chi_r$ to $I_r$ in some order. Indeed finite flatness and the determinant give precisely these or the conjugate pair of fundamental characters of level two, by [Raynaud, Corollaire 3.4.4](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=31) as applied in [Serre, §2.8, proof of Proposition 4](https://aghitza.github.io/publications/translation-serre-duke.pdf#page=12). The latter two are interchanged by Frobenius and cannot be restrictions of individual characters of the decomposition group.

Take the constituent $\theta$ unramified at $r$. By the inertia calculation $\theta^J$ is unramified at every finite prime and therefore trivial over $\mathbb Q$ by Kronecker–Weber. Over $G_K$, the character $\theta/\beta$ on a subquotient of $E[r]$ then has order dividing $J$.

The invariant line on restriction and untwisting is defined over $\mathbb F_r$. Indeed $I_r\subset G_K$ and $\beta|_{I_r}=1$. An inertia element with $\chi_r\ne1$ acts on $E[r]$ with two distinct eigenvalues in $\mathbb F_r$, so every invariant line over the algebraic closure is one of its two rational eigenlines. If the bounded character occurs on the line, $E$ acquires a point of order $r$ over an extension of $K$ of degree at most $J$. If it occurs on the quotient, take the elliptic curve over $K$ obtained by dividing $E$ by the invariant line. The image of $E[r]$ on this curve realizes the quotient and gives the same conclusion.

In either case the absolute field degree $d_0$ is at most $2J$. For $d_0\ge3$, [Oesterlé's bound, Derickx–Kamienny–Stein–Stoll, Theorem 6.1](https://arxiv.org/pdf/1707.00364#page=21) gives $r\le(3^{d_0/2}+1)^2$. In degrees one and two the respective maxima are 7 and 13 by Mazur and Kamienny [as recalled there](https://arxiv.org/pdf/1707.00364#page=2). This contradicts $r>(3^J+1)^2$. Thus the representation is absolutely irreducible without any hypothesis on the unit group of $K$ or on whether $E$ has complex multiplication.

## A nonzero trace difference at the target divisor

We now have a continuous odd absolutely irreducible two-dimensional representation of $G_{\mathbb Q}$ in characteristic $r$. Its Serre weight is two by [Serre, §2.8, Proposition 4](https://aghitza.github.io/publications/translation-serre-duke.pdf#page=11), using both finite flatness and the determinant on $I_r$. By the strong form of Serre modularity it arises from a normalized cuspidal eigenform $f$ of weight two on $\Gamma_1(n)$, allowing all characters. This uses [Khare–Wintenberger I, Theorems 1.2 and 9.1](https://www.math.ucla.edu/~shekhar/papers/results.pdf#page=18), including [Kisin's theorem](https://doi.org/10.1007/s00222-009-0207-5) for hypothesis (H) in the general case. Theorem 1.2 alone for odd residual characteristic would require odd conductor.

At a coefficient prime above $r$, (8) yields
$$
 a_\ell(f)^M\equiv(1+\ell)^M .
$$
The Hecke eigenvalue is an algebraic integer, and for every conjugate $a_\ell'$ the [weight-two Frobenius bound, Theorem 19.1](https://www.bprim.org/sites/default/files/kt.pdf#page=25) gives $|a_\ell'|\le2\sqrt\ell<1+\ell$. Here $\ell\nmid nr$. In particular
$$
 0\ne (1+\ell)^M-a_\ell(f)^M
$$
has absolute norm from $\mathbb Q(a_\ell(f))$ divisible by $r$. The degree of this field is at most $\dim S_2(\Gamma_1(n))$, since the distinct conjugate eigenvalues occur on this space. Its dimension is the genus of $X_1(n)$, at most $1+n^4$ by the modular curve genus formula (index at most $n^4$ by reduction modulo $n$). Bounding every factor of the norm now gives
$$
 r\le \big(2(1+\ell)^M\big)^{1+N_B^4}\le F(B).
$$
This is independent of the form, scalar twist, base primes and label choices. Repeat for the other odd term with the **same** $B$. No comparison between the two forms is needed.

## Scope and checks

Take $B=P_4$. At **every** height, including in a least counterexample, the least reduced exponent on each odd term is at most $F(P_4)$. A fourth power may still admit other large labels. At fixed $B$ the earlier signed quartics already give qualitative finiteness. The present bound on two labels gives no algorithm for the maximum height of their primitive points. On the even term a fourth-power-free part supported only at 2 supplies no odd divisor for (8). Primes of depth two modulo four can be arbitrarily large in the support data while invisible to $\operatorname{sf}(XYH)$, so replacing $P_4$ by a bound from the squarefree part still requires an additional implication. Growing $P_4$ and isolated candidate equalities remain open for Beal.

Run `lake env lean OddQuarticExponents.lean` in a configured checkout. The [eight declarations](../lean/OddQuarticExponents.lean) check the norm, coefficient and discriminant identities, rational quotient equation, multiplicative reduction algebra including characteristic three, sign cocycle and determinant cancellation, scalar removal and strict complex trace inequality. The descent, local and global Galois arguments and final norm estimate are written proofs. No search over labels or primes enters the result.
