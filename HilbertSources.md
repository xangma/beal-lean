# A bound on the exponent of the even base

**Theorem.** For every pair of distinct primes $d,e>3$ there is a computable $P(d,e)$ such that no three nonzero, pairwise coprime integers satisfy
$$
a^d+b^p+c^e=0,\qquad d\mid a,\quad e\mid c,\quad 2\mid b
$$
for a prime $p>P(d,e)$ distinct from $d,e$. There is no squarefreeness condition or bound on any prime divisor of the bases. The same proof gives an inequality for **each** prime divisor of $b$, including when $b$ is odd. A separate residual-image test below excludes all CM Hilbert forms on an infinite family even for $p$ below the bound.

Exchange the outside terms if necessary so that $d>e$, as in PVT. Write $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$, $n=[K:\mathbb Q]=(d-1)(e-1)/4$, $\mathfrak N=\prod_{v\mid de}v^3$ and $h=|\mathrm{Cl}_{\mathfrak N}^+(K)|$, using all real places in the ray modulus. Let $D$ be the dimension of the parallel-weight-two cusp space over $K$ of level $\Gamma_0(\mathfrak N)$ and trivial character, including oldforms. For a finite place $v$ put $Q_v=\#k_v$.

## A trace forced by a divisor of the middle base

Use the weight-two normalization of the plus hypergeometric representation at $t=-a^d/c^e$. The orders of $t$ at the divisors of $a,c$ are multiples of $d,e$. The identity $1-t=-b^p/c^e$ gives order $p\,v(b)$ at each $v\mid b$. These three orders give the residual conductor bound $\mathfrak N$ away from $p$ and finite flatness at $p$, including when $p\mid b$. The weight-two determinant is cyclotomic. The two hypotheses $d\mid a$ and $e\mid c$ give characteristic-zero modularity. The characteristic-zero representation has multiplicative reduction at every $v\mid b$, since $b$ is coprime to $de$. In particular the specialization itself has no CM if $|b|>1$. [Golfieri Madriaga–Pacetti (GP), Theorems 4.1–4.3 and 5.7](https://arxiv.org/html/2412.08804v2#S4) · [Pacetti–Villagra Torcomian (PVT), §§2–3 and Proposition 5.8](https://arxiv.org/html/2512.17845v1#S2) · [Conductor and determinant](AdaptedFrey.md#an-exponent-dependent-field-and-an-irreducibility-test)

Suppose $p>5$ and the representation at some coefficient prime above $p$ is absolutely irreducible. It stays absolutely irreducible over $K(\zeta_p)$. Indeed $K$ is unramified at $p$. If restriction to the kernel of the cyclotomic character were reducible, the global group would exchange two lines through the unique quadratic subextension of $K(\zeta_p)/K$. A unique invariant line would be globally stable, while scalar action of the kernel would give a cyclic projective image. The quadratic subextension ramifies at $p$. In the line-pair normalizer wild inertia at $p$ is trivial, and cyclic tame inertia would contain a reflection and thus have projective order two. Raynaud's finite-flat characters at this unramified prime have digits zero or one. At common niveau $s$ their exponent difference has absolute value at most $(p^s-1)/(p-1)$, strictly below the half-period required for order two. This also follows from the real-multiplication criterion of Billerey–Chen–Dieulefait–Freitas (BCDF). [Raynaud, Corollary 3.4.4](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=31) · [BCDF, Lemma 6.9 and proof of Theorem 8.3](https://arxiv.org/pdf/2205.15861#page=37)

Weight and level lowering now give a Hilbert cusp form $g$ of parallel weight two with the same residual representation and conductor dividing $\mathfrak N$. Here the inputs are residual modularity, total oddness, cyclotomic determinant, finite flatness, $p>5$, and irreducibility over $K(\zeta_p)$. Its nebentype reduces to one and hence has $p$-power order. Its conductor divides $\mathfrak N$, so $p\nmid h$ implies that it is trivial. [Baldi–Grossi, Theorem 3.4](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/finite-descent-obstruction-for-hilbert-modular-varieties/B21E7CDF8F5A95AEBE13A457A2A8C199) · [Breuil–Diamond, Theorem 3.2.2](https://arxiv.org/pdf/1208.5367#page=36)

Fix any prime $\ell\mid b$ other than $p$, and any $v\mid\ell$. At $v$ the multiplicative representation has Frobenius eigenvalues $\eta,\eta Q_v$ on the semisimplification, with $\eta^2=1$ by the determinant. Its reduction is unramified there. Thus for some sign and some prime $\mathfrak P\mid p$ of the Hecke field of $g$,
$$
a_v(g)\equiv\pm(Q_v+1)\pmod{\mathfrak P}.
$$
Every conjugate satisfies $|a_v(g)^\sigma|\le 2\sqrt{Q_v}<Q_v+1$. The norm of the corresponding difference is a nonzero integer divisible by $N\mathfrak P$. If $p\nmid h$, the degree of the Hecke field is at most $D$, since all conjugate eigensystems occur in the indicated space. Consequently
$$
p^{f(\mathfrak P/p)}\ \le\ (\sqrt{Q_v}+1)^{2D}.
\tag{1}
$$
More precisely, writing $H_v(X)=\det(X-T_v\mid S_2(\Gamma_0(\mathfrak N),1))\in\mathbb Z[X]$, every absolutely irreducible case with $p>5$ satisfies
$$
p\mid h\,H_v(Q_v+1)\,H_v(-Q_v-1)\ne0 .
\tag{2}
$$
The empty space gives $H_v=1$. Both evaluations are nonzero by the same strict inequality. A prime of $b$ is essential here. The conductor and finite-flat conditions alone supply no such Frobenius trace. [PVT, equation (40)](https://arxiv.org/html/2512.17845v1#S7.E40) · [Blasius, Theorem 1](https://arxiv.org/abs/math/0511007) · [Dembélé–Voight, computation of the Hecke module](https://arxiv.org/abs/1010.5727)

## A computable bound for the reducible case

PVT Corollary 6.2 already gives absolute irreducibility for sufficiently large $p$ here when $|b|>1$. The following specialization of the unit and Frobenius argument makes a sufficient bound explicit in field data. Fix $w\mid e$. For each nonempty proper subset $S$ of $G=\mathrm{Gal}(K/\mathbb Q)$ choose a totally positive unit $u_S\equiv1\bmod\mathfrak N$ with $u_S^{[S]}=\prod_{\sigma\in S}\sigma(u_S)\ne1$. Such units exist and can be found from generators. Their logarithms span the hyperplane of coordinate sum zero by Dirichlet's unit theorem, and the indicator of $S$ is nonconstant. Put
$$
U=\prod_S\big|N_{K/\mathbb Q}(u_S^{[S]}-1)\big|,\qquad
R=\max\{5,U,(Q_w^h+1)^{2n}\}.
$$
[BCDF, Theorem 2 and its unit argument](https://arxiv.org/pdf/1605.02198#page=3) · [PVT, Corollary 6.2](https://arxiv.org/html/2512.17845v1#S6)

Suppose the semisimplification has characters $\psi,\bar\chi_p/\psi$. Each has conductor away from $p$ dividing $\mathfrak N$. At places over $p$, Raynaud's digits describe $\psi$ on units by a subset $S$ of the embeddings $K\hookrightarrow\overline{\mathbb Q}_p$, identified with $G$ upon fixing one embedding. In detail, at a place of residue degree $j$ the rank-one character factors on inertia through $\mathbb F_{p^j}^{\times}$ by the Frobenius relation. Its $j$ digits are zero or one. Enlarging the niveau repeats those digits. Reciprocity for totally positive ray units then gives $\prod_{\sigma\in S}\sigma(u)\equiv1$ at the chosen prime above $p$ for every such $u$ (inverting all local characters gives the same congruence). If $p>U$, the choice of $u_S$ forces $S$ empty or full. The full subset gives cyclotomic inertia, so one of the two characters, $\psi_0$, is unramified at every prime above $p$. It factors through the narrow ray class group of modulus $\mathfrak N$. Hence $\psi_0^h=1$. [Raynaud, §3.4](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=31) · [Global unit calculation](https://arxiv.org/pdf/1605.02198#page=4)

At $w$, primitivity and $e\mid c$ give $e\nmid ab$. Conductor three would force absolute irreducibility, so this is the conductor-two row. The characteristic-zero inertia is tame of order four on each rank-two factor. Over $K_w(\sqrt[4]{\pi_w})$ for a uniformizer $\pi_w$, all factors of the Tate module are unramified, giving good reduction of the dimension-$n$ Jacobian factor. This extension is totally ramified and its residue field still has size $Q_w$. A Frobenius eigenvalue lifting the residual value of $\psi_0$ is therefore an algebraic integer $\alpha$ of degree at most $2n$, with every conjugate of absolute value $\sqrt{Q_w}$. The nonzero integer $|N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha^h-1)|$ is divisible by $p$ and is at most $(Q_w^{h/2}+1)^{2n}$. This proves absolute irreducibility for $p>R$. [Order-four inertia and good reduction](FreyConductorCoverage.md#what-conductor-two-still-decides) · [PVT, Jacobian factor](https://arxiv.org/html/2512.17845v1#S2.SS2) · [Serre–Tate, good-reduction criterion](https://annals.math.princeton.edu/1968/88-3/p05)

Taking $v\mid2$ in (1) proves the theorem, for example with
$$
P(d,e)=\max\{R,(2Q_v+2)^D\}.
$$
Here $R>h$. For arbitrary $b$ and $p>R$, (1) gives $p\le(\ell^{n/2}+1)^{2D}$ for **every** prime $\ell\mid b$, since $Q_v\le\ell^n$. If $\ell=p$ this inequality already holds for $D\ge1$, and $D=0$ rules out the form altogether. Thus any fixed bound on the least prime factor of $b$ gives an effective bound on $p$ for each pair $d,e$. When $d,e\equiv3\bmod4$, the local test already gives absolute irreducibility for every $p>5$. Then (2) applies without an irreducibility threshold or a condition modulo $d^2,e^2$. [Conductor-two criterion](FreyConductorCoverage.md#what-conductor-two-still-decides)

## Which CM and small-image sources are excluded

For the same modular divisibilities, let both
$$
(4a^d)^{e-1}\not\equiv1\bmod e^2,\qquad
(4c^e)^{d-1}\not\equiv1\bmod d^2 .
$$
These are the two conductor-three conditions. Put $f_z=\operatorname{ord}_{(\mathbb Z/z)^\times/\{\pm1\}}(p)$ for $z=e,d$, $f=\operatorname{lcm}(f_e,f_d)$, and $q=p^f$. The residual coefficient field of $K$ is $k=\mathbb F_q$. If $q$ has **opposite signs** modulo $d$ and $e$, the residual projective image is $\mathrm{PGL}_2(k)$ for $f$ odd and $\mathrm{PSL}_2(k)$ for $f$ even. In particular it excludes reductions of all CM Hilbert forms over $K$, including inductions from genuinely $K$-defined quadratic extensions, at any level. It also determines the minimal projective field of coefficients.

Indeed at each $z$ the Swan conductor is one. Wild inertia has nontrivial projective $z$-group image, since it has determinant one and the scalar subgroup of determinant one has order two. Thus the projective image contains an element of order $z$. Its eigenvalue ratio $\xi_z$ is a primitive $z$-th root. For any representing matrix $M$, the projective invariant $\mathrm{tr}(M)^2/\det(M)-2=\xi_z+\xi_z^{-1}$ has degree $f_z$ over $\mathbb F_p$. Its Frobenius conjugate agrees with it exactly when the ratio is unchanged or inverted. The two invariants therefore generate $k$ over $\mathbb F_p$, even when the signs agree. Every projectively congruent source has residue degree divisible by $f$. In (1) this strengthens the lower bound to $p^f$. [Wild inertia from the two power tests](AdaptedFrey.md#an-exponent-dependent-field-and-an-irreducibility-test) · [Related coefficient-field criterion, BCDF Proposition 8.4](https://arxiv.org/pdf/2205.15861#page=43)

In a projectively dihedral image the elements of odd orders $d,e$ lie in the cyclic rotation subgroup. It would contain an element of order $de$. A semisimple element in $\mathrm{PGL}_2(k)$ has eigenvalue ratio of order dividing $q-1$ or $q+1$, according as Frobenius fixes or exchanges its two eigenlines. The opposite signs rule out both possibilities for $de$. A CM form is induced from a character of a quadratic extension, so its residual semisimplification is reducible or preserves a pair of lines. Both are excluded here. The exceptional groups $A_4,S_4,A_5$ are excluded because one of $e,d$ exceeds five. Absolute irreducibility excludes a Borel. Dickson's classification leaves a subfield $\mathrm{PSL}_2$ or $\mathrm{PGL}_2$, and the two invariants force its field to be all of $k$. The cyclotomic determinant takes every value in $\mathbb F_p^\times$ since $K$ is unramified at $p$. These values are all squares in $k$ exactly for even $f$, which selects the stated group. [Dickson's classification, Faber Theorem D](https://arxiv.org/pdf/1112.1999#page=5)

For each $d,e$, $p\equiv1\bmod e$ and $p\equiv-1\bmod d$ give opposite signs with $f=1$. One may also let $e\equiv3\bmod4$ grow, choose $p\bmod e$ generating the squares, and prescribe $p\equiv-1\bmod d$. Then $f=(e-1)/2$ is odd and unbounded. Dirichlet's theorem supplies infinitely many $p$ for each pair. The two digit conditions admit simultaneous local power solutions, with $b$ even if desired, by Hensel lifting and the Chinese remainder theorem. The projective-image argument applies to any representation with those two wild types and determinant. The bound on an equality uses the additional multiplicative place supplied by $b$ and the cancellation of its residual ramification by the exact $p$-th power.

For even $b$ the remaining primes lie within the pair-dependent bound. There is a precise limitation for odd $b$ with unrestricted prime support. Fix $d,e,p$ and any finite list of candidate Hilbert forms with chosen residual primes. Take the normal closure over $\mathbb Q$ of the compositum of their residual fixed fields, $K$ and $\mathbb Q(\zeta_p)$. Infinitely many rational primes $\ell\nmid 2dep$ split completely there by Chebotarev. At every $v\mid\ell$ all the residual Frobenius matrices are the identity and $Q_v=\ell\equiv1\bmod p$. Thus even a prime choice $b=\ell$ can pass the trace congruence for every form on the list. Deciding whether such primes can be the support of an actual $b$ requires more information about $a^d+c^e$.

The dihedral test leaves the equal-sign and missing-wild-inertia cases open on its own. Bases outside the two modularity divisibilities, repeated exponents, cubes and fourth powers also remain outside the exponent bound. The global arithmetic and applications of published theorems are written proofs. [Lean checks of the ratio, tame-character bound and Hecke gap](ThreePowers.lean) · [Finite-field check](verify_adapted_frey.gp)
