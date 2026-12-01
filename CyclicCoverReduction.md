# Good reduction for a four-point Jacobian factor

Let $A^r+B^s=C^u$ be a primitive positive equality, $H=C^u$ and $t=A^r/H$. Each exponent is $4$ or an odd prime. The construction below gives an abelian variety $P/\mathbb Q$ of good reduction outside the primes dividing $2rsu$, with no restriction on the prime divisors of the bases. For $\max(r,s,u)\ge7$ its polarized moduli map is nonconstant. If $P$ has geometric CM, there is an effective finite search for $t$ for that signature.

For every non-CM fibre of this factor, complex conjugation obstructs both proposed effective Shafarevich theorems. This holds for every choice of a coefficient field of the required degree, even on an isogeny factor after base change. When the three reduced exponents are pairwise coprime, the same obstruction applies to **any** faithful four-point cyclic character factor with those three exact projective inertia orders. Least height plays no role.

## The factor and its three inertia actions

For a reduced exponent $m$, set $j_m=\lfloor(m-1)/2\rfloor$, and put $x=j_r/r,\ y=j_s/s,\ z=j_u/u$. The numerators are coprime to their denominators and the fractions lie in $[1/4,1/2)$. Define

$$
 (\alpha,\beta,\gamma,\delta)=
 \tfrac12(x-y+z,\,-x+y+z,\,x+y-z,\,2-x-y-z).
$$

These four positive weights sum to one. Let $N$ be their least common denominator and $(a,b,c,d)=N(\alpha,\beta,\gamma,\delta)$. Then $a+c=Nx,\ b+c=Ny,\ a+b=Nz$. Thus $\operatorname{lcm}(r,s,u)\mid N\mid2\operatorname{lcm}(r,s,u)$. The smooth projective normalization of the following equation is geometrically connected by minimality of $N$.

$$
             Y^N=X^a(X-1)^b(HX-A^r)^c.                         \tag{1}
$$

Over $\overline{\mathbb Q}$, (1) is the fibre at $t$ of $Y^N=X^a(X-1)^b(X-t)^c$. Its scalar twist is $H^c$. Use the primitive cyclotomic idempotent of the deck group in the Jacobian. Its multiple by $N$ is an integral endomorphism invariant under Galois, since the primitive characters constitute a full Galois orbit. Its image $P$ and the restriction of the Jacobian polarization are defined over $\mathbb Q$. Each primitive character has dimension two in $H^1$, by the Euler characteristic of the four-punctured line with rank-one coefficients nontrivial at all four points. Thus $g=\dim P=\varphi(N)$. The degree-$g$ endomorphism field supplied by the construction is $E=\mathbb Q(\zeta_N)$. The field of definition of this **action** is exactly $E$. A Galois element sends the deck generator to its cyclotomic power and the generator has exact order $N$ on $P$.

Here are the exponents of the two inertia eigenvalues on a faithful character for a single positive loop of the **untwisted** family. Entries are taken modulo $N$, with a simultaneous change of sign allowed by convention. Character $k$ multiplies the entries by $k$.

| Collision | First eigenvalue exponent | Second eigenvalue exponent | Order of the ratio |
| --- | ---: | ---: | ---: |
| $t=0$ | $0$ | $a+c$ | $r$ |
| $t=1$ | $0$ | $b+c$ | $s$ |
| $t=\infty$ | $-c$ | $-(a+b+c)$ | $u$ |

To see the two eigenlines, separate the colliding pair on a second component of the marked line. If the pair has weights $i,j$ and separation parameter $v$, scaling its coordinate by $v$ extracts $v^{i+j}$ from the cyclic equation. The outer component has unit scale in a monic finite collision. On each component the two remaining marks and the node give a three-point rank-one local system nontrivial at all three points, hence one dimension of $H^1$ on that character. This argument also works for a disconnected component cover by taking the eigenspace on its full inverse image. The stabilizer of an edge above the node contains the deck element of exponent $i+j\ne0\bmod N$. The permutation module of edges therefore has no faithful character. Both graph contributions in the semistable $H^1$ filtration vanish on $P$. The two component eigenvalues are distinct for one loop, so there is no unipotent part. In tame residue characteristic the same calculation over the strict henselization gives the indicated exponents multiplied by the valuation of $v$. One may take an $N$-th root of a uniformizer to compute the semistable model. Roots of units are unramified there. [Bouw–Wewers, §§2–5, especially Proposition 4.5](https://arxiv.org/pdf/1211.4459)

Fix a prime away from $N$. If it divides $A$ the contact is $r\,v(A)$, and at one dividing $B$ it is $s\,v(B)$. The coefficient $H^c$ is a unit at both. At a prime dividing $C$, write $Z=1/X$, $w=1/t=H/A^r$. The monic equation in the reciprocal chart has the common factor $w^{-c}$, giving the scalar in the last row. Multiplication by $H^c$ cancels it up to the unit $(A^r)^c$. Explicitly (1) becomes

$$
                (ZY)^N=Z^d(1-Z)^b(H-A^rZ)^c.
$$

The pair $0,w$ now has exponents $0,c+d$ on inertia and $(c+d)/N=1-z$ has denominator $u$. The contact $u\,v(C)$ kills both eigenvalues on **every** faithful character. At a prime away from $NABC$, normalization along the four disjoint tame branch sections gives smooth reduction. The Néron–Ogg–Shafarevich criterion applied with an auxiliary Tate prime different from the residue characteristic now gives good reduction of $P/\mathbb Q$ at every prime away from $N$. No field extension of the specialized factor is needed. The unipotent cusp in the earlier plus family persists in characteristic zero. [Earlier residual comparison](AdaptedFrey.md#an-exponent-dependent-field-and-an-irreducibility-test)

## Variation and complex conjugation

For the untwisted family an invariant line would choose one eigenvalue from each row with product one. The eight possible sums of exponents are precisely $\pm a,\pm b,\pm c,\pm d\bmod N$, all nonzero. If $\max(r,s,u)\ge7$, a finite projective image would have to be cyclic or dihedral. All three generators have orders greater than two and would then lie in one cyclic rotation group, preserving a common line. This contradicts the eigenvalue calculation. A constant polarized moduli point has finite monodromy since its polarized automorphism group is finite. Thus the geometric polarized factor varies, including for repetitions and fourth powers in this range. [Beauville, finite subgroups of $\mathrm{PGL}_2$, §1](https://arxiv.org/pdf/0909.3942)

For all signatures the holomorphic multiplicity at the embedding $k\in(\mathbb Z/N)^\times$ is

$$
           d_k=-1+\sum_{v\in\{a,b,c,d\}} \{-kv/N\},              \tag{2}
$$

counting the four weights with multiplicity. In particular $d_1=2,\ d_{-1}=0$ at **every** fibre. For the finitely many signatures with maximum at most five there is also a direct variation check. A primitive $k$ with $d_k=1$ gives connected monodromy projecting onto $\mathrm{SU}(1,1)$. If every $d_k$ is zero or two, the Hodge subspace on each character is respectively zero or the whole local system, and the period map is constant. Substituting in (2) gives constant primitive factors precisely at $(3,3,3),(3,4,4),(3,5,5)$, up to permutation. For the other sorted triples $(3,3,4),(3,3,5),(3,4,5),(4,4,4),(4,4,5),(4,5,5),(5,5,5)$, witnesses $k$ are $5,2,7,3,3,3,2$ respectively. For the three constant cases $N=6,12,30$ respectively, so (2) checks the entire set of embeddings. [Moonen, Lemma 2.7 and Proposition 4.7(i)](https://arxiv.org/pdf/1006.3400)

Alpöge's Theorem 1.1 lists abelian varieties with good reduction outside a given finite set over an odd-degree totally real field, assuming the degree-dimension endomorphism field acts **over that base**. The displayed cyclotomic action requires a nonreal field. In von Känel–Kret's Theorem B the base may be arbitrary, but for each constituent in the product condition, a degree-dimension field $F$ acts over the base and every $\sigma\in G_{\mathbb Q}$ must admit an isogeny $\mu_\sigma:{}^\sigma D\to D$ with $\mu_\sigma\,{}^\sigma f=f\mu_\sigma$ for all $f\in F$. Such an isogeny for complex conjugation would identify the conjugate eigenspaces in the Lie algebra. Their dimensions for $E$ here are two and zero. The isomorphism given by rationality of the unlabelled fibre does not intertwine this action. [Alpöge, Theorem 1.1](https://arxiv.org/pdf/2109.07917#page=2) · [von Känel–Kret, (1.5) and Theorem B](https://arxiv.org/pdf/2307.06944#page=11)

**Changing the coefficient field.** Suppose $P_{\overline{\mathbb Q}}$ does not have CM. Decompose it up to isogeny into distinct isotypic parts. Their rational homologies are nonzero $E$-spaces of total $E$-dimension two. If there are two parts, each has $E$-rank one, giving geometric CM for both. Hence $P\sim T^m$ geometrically for a simple $T$. Write $R=\operatorname{End}^0(P_{\overline{\mathbb Q}})$, with center $Z$, and $h=[Z:\mathbb Q]\sqrt{\dim_Z R}$, the maximal dimension of a commutative étale subalgebra. A maximal subfield of degree $h$ acts on $H_1$, so $h\mid 2g$. Since $E$ embeds, $h\ge g$, and $h=2g$ would give CM. Thus $h=g$. Any subfield of degree $g$ contains $Z$, since adjoining the center produces a commutative étale algebra of dimension at most $g$.

At an embedding $\iota:Z\to\mathbb C$, the complex matrix algebra has one standard simple module. The Lie algebra over $\iota$ consists of $m_\iota$ copies. Every maximal subfield acts on a standard copy through each embedding above $\iota$ exactly once, by faithfulness and dimension. Consequently (2) gives $m_\iota=2,\ m_{\bar\iota}=0$ for the restrictions of the embeddings $1,-1$ of $E$. These two central multiplicities persist for any positive power of $T$. Indeed replacing $T^m$ by $T^b$ scales the Lie dimension over $\iota$ and the matrix size by the same factor $b/m$. Every field of degree $\dim T^b$ in its endomorphisms is again maximal and sees that same asymmetry. Thus no geometric isogeny constituent with any such field action admits the conjugation-equivariant isogeny. Also no such action can be defined over a field with a real place, since in a real model the multiplicities for conjugate embeddings agree. This treats extra endomorphisms at special non-CM parameters and the product clause in Theorem B.

**Scope for other weights.** Suppose the three reduced exponents are pairwise coprime. Take any connected four-branch cyclic cover with a faithful character, nonzero weights in $\mathbb Q/\mathbb Z$, and the three ordered pair sums of exact orders $r,s,u$. Scalar twists preserve the geometric Hodge numbers. Let $L=\operatorname{lcm}(r,s,u)$. The three sums determine twice each weight, so their common weight denominator $N'$ is $L$ or $2L$. Two tuples with the same pair sums and total zero differ by a common element of order dividing two. We show that some conjugate tuple has positive representatives summing to one. Formula (2) and the preceding obstruction then apply to the entire primitive factor.

For three odd primes, choose target pair sums $\lfloor m/2\rfloor/m$ for $m=r,s,u$. If necessary replace the numerator at the largest prime by $\lceil m/2\rceil$. Make the sum of the three numerators even for $N'=L$ and odd for $N'=2L$. All three target fractions lie in $[1/3,4/7]$, so they satisfy the strict triangle inequalities and their sum is less than two. The four half-sums used above are positive and sum to one. Their least denominator is just $N'$ by the parity choice. The Chinese remainder theorem carries the original pair sums to the targets by one unit modulo $L$, lifted to an odd unit modulo $2L$ if needed. Exactly one of the two candidate weight tuples has this denominator, since adding $1/2$ to all weights interchanges the two denominators.

If one exponent is $4$, prescribe $1/4$ there and use the lower halves at the two odd primes. The original and target weights all have 2-primary denominator exactly eight, since each doubled weight is a signed sum of one fraction of order four and two of odd order. Thus $N'=2L$. The two unit lifts of the Chinese remainder multiplier modulo $2L$ differ by $L$. Their products with each original weight differ by $1/2$. One lift therefore gives the positive tuple above. For repeated exponents, the explicit family (1) still gives the obstruction. Independent assignment of residues to repeated moduli is not available. For a projective order two at a fourth-power contact, the exact-order-four argument does not apply.

## Effective recovery on the CM branch

If $P_{\overline{\mathbb Q}}$ has CM, von Känel–Kret's separate Theorem 7.1(ii) applies over $\mathbb Q$. With $g=\varphi(N)$, it gives
$$
             h_F(P)\ \le\ (3g)^{(5g)^2}\operatorname{rad}(N)^{5g}.
$$
This is a bound for stable Faltings height. It is invariant under the geometric isomorphism between (1) and its untwisted fibre. [von Känel–Kret, Theorem 7.1(ii)](https://arxiv.org/pdf/2307.06944#page=51)

For a nonconstant factor one can recover a finite list of rational $t$ effectively. Use the untwisted polarized family over the punctured line. Its polarization type is constant and computable from the image of the integral projector on homology and the intersection pairing. If $e$ is the primitive idempotent, it is Rosati self-adjoint since inversion preserves the primitive characters. The kernel of the restricted polarization is the intersection of $P$ with its orthogonal complement $\operatorname{im}(N(1-e))$. The endomorphism $Ne$ acts by $[N]$ on $P$ and by zero on this complement, so that kernel lies in $P[N]$.

On a finite cover choose a maximal isotropic subgroup in this kernel and quotient by it to obtain a principal polarization. The isogeny degree $D$ is the square root of the fixed polarization degree, hence $D\le N^g$. The stable height of the quotient increases by at most $\tfrac12\log D$. Its polarized moduli map is nonconstant on each dominating component, since a fixed polarized quotient has only finitely many polarized preimages of that isogeny degree. Choose a symmetric theta marking at fixed even level, for example with line bundle power $4^2$, on a further finite cover. Pazuki's Corollary 1.3(2) bounds the projective theta-null height effectively in $g$, the level and the preceding stable height. [Isogeny height inequality, §7.3.1](https://arxiv.org/pdf/2307.06944#page=67) · [Pazuki, Corollary 1.3](https://www.numdam.org/item/10.24033/bsmf.2623.pdf#page=4)

Concretely, compute the marked moduli map by algebraic equations. The Jacobian, the image of the deck projector, its finite polarization kernel, the isotropic quotients and markings can all be constructed over the function field and spread over an explicit open. On each resulting curve choose a nonconstant ratio $v$ of theta coordinates. Elimination gives a polynomial relation $F(T,v)=0$ with positive $T$-degree, primitive in the coefficients as polynomials in $v$. At a point where the ratio is defined and finite, $h(v)$ is bounded by the theta-null height. The nonzero specialized polynomial has bounded coefficient height by evaluation, so the usual polynomial root bound gives an effective bound on $h(t)$. The finitely many deleted parameters, poles and base points of the ratio are computed from the same curves and included separately. Equivalently one can compute the fibres of the marked moduli map. This uses the unconditional algebraic moduli algorithms, without invoking a general effective Shafarevich conjecture. For rational $0<t<1$, its reduced numerator, denominator and their difference give the three integer power tests. [Alpöge–Lawrence, Lemmas 12.13–12.15](https://arxiv.org/pdf/2408.11653#page=66)

The fixed-signature search on the CM branch has no base-support input. Its dimension, height bound and moduli equations vary with the exponents. A uniform cutoff on the exponents and an implication from the equality to CM both remain open for this argument. A constant moduli map leaves $t$ undetermined. The local and Hodge arguments are written proofs. Five Lean lemmas check the weight bounds, pair sums, reciprocal chart, invariant-line obstruction and two-lift ambiguity. [Lean checks](ThreePowers.lean)
