# Bounding the exponent on a companion that contains a retained prime

**Theorem.** In any primitive positive $X+Y=H$ in three nonunit powers, fix any actual prime exponent $p\ge5$ on one term. Retain the odd primes $\ell\ne p$ with $p\nmid v_\ell(XYH)$. Let $L\ge3$ bound them all. **Every reduced label $r$ on every term containing a retained prime satisfies $r\le B(p,L)$**, for the terminating construction [below](#one-level-bound-and-the-trace). It is enough to take the actual maximum for $L$. There is no height, square-class, parity or support assumption. [Research record](../research/results/support.md#companion-exponent-from-a-retained-prime)

If the set is empty for this $p$, the theorem gives no bound on a companion. This includes the $L=2$ case of the [height question](RetainedPrimeHeight.md). Failure for **every** actual $p$ is a separate hypothesis with [bounds in the squarefree part](AllThreeTotalFailure.md).

## The input to the comparison

Fix any retained $\ell$. Its term is distinct from the designated one, by primitivity. Use [the actual valuations](RetainedPrimeHeight.md#the-primitive-coordinates) of the remaining term modulo $p$ to write it as $a|y|^p$. Moving the term containing $\ell$ to the right and using odd $p$ to absorb both signs gives
$$
 U+V=Z,\qquad U=x^p,\quad V=a y^p,\quad Z=z^r>1.
\tag{1}
$$
Here $|U|,|V|,Z$ are pairwise coprime nonunits, $a>0$ is $p$th-power-free, every prime of $a$ is $p$ or at most $L$, and
$$
 \ell\mid z,\qquad \ell\nmid 2paxy,\qquad p\nmid r v_\ell(z).
\tag{2}
$$
Allow $|y|=1$ and primes common to $a,y$. The third original power supplies the integer $|V|$ but **no condition on its own exponent is needed** after (1)–(2).

Put $B_0=\max(p,L)$ and take $r>\max(17,B_0)$. Smaller labels, including $3,4$, are already bounded. Thus $r$ is prime. Set $g=(p-1)/2$ and $K=\mathbb Q(\zeta_p)^+$, totally real cyclic of degree $g$ and unramified away from $p$. Choose one $\lambda\mid\ell$ in $K$. We make one comparison modulo $r$ over $K$, using real multiplication when $a>1$ and the cyclotomic elliptic curve when $a=1$. In both cases $\lambda$ will be a removed multiplicative place. The proof uses no other chosen divisor of the bases.

## Nontrivial coefficient

Let $D_p(T,h)$ be the Dickson polynomial, characterized by
$D_p(u+v,uv)=u^p+v^p$. Write $h=-axy$, $k=a^g(V-U)$ and take the Jacobian $J$ of
$$
 W^2=f(T)=D_p(T,h)+k
 =\sum_{j=0}^g\frac{p}{p-j}\binom{p-j}j(axy)^j T^{p-2j}+k .
\tag{3}
$$
This is the integral model in [Azon, Definition 3.16](https://arxiv.org/pdf/2504.01967v2#page=20), with his fixed and varying prime letters interchanged. We use the model and prove the needed irreducibility and conductor bounds separately. This avoids the extra local condition of [Hypothesis 5 and Theorem 5.23](https://arxiv.org/pdf/2504.01967v2#page=53). In particular (2) specifies no even order of a residue modulo $p$.

Use the normalization of [Billerey–Chen–Dieulefait–Freitas (BCDF)](https://doi.org/10.1515/crelle-2025-0014), [Lemmas 2.16, 2.36 and Theorem 2.38](https://arxiv.org/pdf/2205.15861v5#page=18). For $t=U/Z\in\mathbb Q\setminus\{0,1\}$ the polynomial of their $C'_p(t)$ is
$$
 F_t(T)=D_p(T,-t(1-t))+[t(1-t)]^g(2t-1).
$$
With $d=-Z/(xy)^g$ we have $d^2t(1-t)=axy$ and $d^p[t(1-t)]^g(2t-1)=k$. Thus $f(T)=d^p F_t(T/d)$, a **rational quadratic twist** in this normalization. The hyperelliptic involution acts as $-1$ on the Jacobian. This keeps the multiplication by $K$ defined over $K$, with no need to adjoin $\sqrt[p]a$.

The identity
$$
 k^2-4h^p=a^{p-1} Z^2
\tag{4}
$$
gives $\operatorname{disc} f=\pm p^p(a^{p-1}Z^2)^g$ by the critical values below. Thus (3) is smooth of genus $g$, with good reduction outside $2paZ$, including at any prime of $xy$ outside $2pa$. Over $K$, the polarized Jacobian gives a compatible system of two-dimensional factors with cyclotomic determinant by [BCDF §2.2, Theorem 2.8](https://arxiv.org/pdf/2205.15861v5#page=9). Only a field embedding into the rational endomorphisms is required. At the places of the coefficient characteristic the factors are de Rham with weights $0,1$ in weight-two normalization. Indeed these are the only weights for the abelian variety and their sum on each factor is one.

### Modularity supplied by the retained prime

At the unique coefficient prime over $p$ the residual factor, up to a quadratic character, is the restriction to $K$ of the mod-$p$ representation of
$W^2=T(T-1)(T-t)$. Here we use [BCDF, proof of Theorem 4.1, equation (4.2) and Remark 4.3](https://arxiv.org/pdf/2205.15861v5#page=23) **before** passing to their particular integer model. Their comparison is the generic signature $(p,p,p)$ congruence on the punctured $t$-line of Theorem 2.38, specialized at a smooth $t$. Both systems are lisse there, so the twisting character is unramified at that parameter and specializes as well. In particular one need not realize $t$ using two rational $p$th powers. The determinants make the character quadratic or trivial. Our additional twist is the one just computed.

Up to a rational quadratic twist the Legendre curve has roots $0,U,-V$ (scale by $Z$, then reflect about $U/2$). This integral model has multiplicative reduction at $\ell$, with unit $c_4=16(U^2+UV+V^2)$ and discriminant $16(UVZ)^2$. This works at $3$ too. Its Tate inertia has a transvection modulo $p$ by (2). The full rational two-torsion excludes a rational $p$-line, since that would give a cyclic $4p$-isogeny on a two-isogenous curve. A conjugate transvection with a different fixed line then gives $\mathrm{SL}_2(\mathbb F_p)$ in the image. [Isogeny classification, Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8) · [Two-line and Tate arguments](FreyDivisionFields.md#the-equality-supplies-a-transvection)

Consequently restriction to $G_{K(\zeta_p)}=G_{\mathbb Q(\zeta_p)}$ stays absolutely irreducible, also after twisting. The Legendre curve is modular over $\mathbb Q$. Cyclic base change to $K$ and the quadratic twist give residual modularity of weight two. The base change is cuspidal since the restriction is irreducible. Indeed the rational curve is non-CM by multiplicative reduction. Apply [Khare–Thorne, Theorem 1.1](https://arxiv.org/pdf/1503.03796#page=2), including $p=5$. We have ramification at only finitely many places, the required de Rham weights and the stated residual hypotheses. Compatibility at good places and Chebotarev then give modularity at the coefficient primes over $r$ as well. Compare [BCDF, §4 and proof of Theorem 4.8](https://arxiv.org/pdf/2205.15861v5#page=24).

### Potentially good reduction at a bounded place

Take **any** prime $t_0\mid a$, including $2$ or $p$, and a place $v\mid t_0$ of $K$. Write $m=v_{t_0}(a)$, $1\le m<p$, and $e_v=v(t_0)$ for normalized $v$. In rational valuations the constant of (3) has valuation $gm$ since $x$ is a unit. Each intermediate coefficient at degree $p-2j$ has valuation at least $jm$, strictly above the chord since
$$
 pjm-2jgm=jm>0.
$$
The Newton polygon has just one side. Every root has $v$-valuation $e_vgm/p$, of denominator exactly $p$ since $e_v\le g<p$. Hence even over the maximal unramified extension the $p$ roots form one orbit. In particular
$$
 J[2]^{G_{K_v}}=0 .
\tag{5}
$$
Indeed the differences of the finite branch points from infinity generate the two-torsion with sole relation their total sum. The relation comes from $W$. A smaller nonempty subset cannot be principal, since a function regular away from infinity of pole order $<p$ is a polynomial in $T$ and has even orders at finite branch points. Counting gives the asserted generation. Each class has a unique even subset representative because $p$ is odd, and transitivity fixes only the empty even subset.

Here is why (5) excludes potential toric reduction even in residue characteristic two. Pass to a finite Galois extension with split semistable reduction. In Raynaud uniformization the period lattice $\Lambda$ has rank equal to the toric rank. It carries a finite action of the original local Galois group and a commuting action of endomorphisms defined over $K_v$. Indeed it is the kernel in the analytic universal covering group, functorial by lifting maps fixing the identity, and the split uniformization commutes with extension of the ground field. [Baker–Rabinoff, §4.1, (4.1.1)–(4.1.4)](https://arxiv.org/pdf/1308.3864#page=8)

If the rank is positive, $\Lambda\otimes\mathbb Q$ is a nonzero $K$-vector space of rational dimension at most $g$, hence a $K$-line. Its rank over $\mathbb Z$ before tensoring is $g$ and its Galois action is through the roots of unity $\{\pm1\}$ of $K^\times$. The uniformizing group is then a torus. Lifting a point of $J[2]$ and doubling the lift gives an equivariant surjection $J[2]\to\Lambda/2\Lambda$, since multiplication by two on the covering torus is surjective over the algebraic closure. This nonzero trivial quotient gives a trivial submodule by the principal polarization and $\mu_2\subset K_v$, contradicting (5). This argument takes torsion on the characteristic-zero generic fibre throughout. The toric rank is therefore zero, proving potentially good reduction at $v$ with $Nv\le B_0^g$.

### Every moving prime of the target

Let $v$ lie over an odd prime $t_0\mid z$ outside $pa$. The field $K$ is unramified here. Work after a finite unramified extension containing $\sqrt h$ and $\zeta_p$, permissible since $h$ is a unit. The $p-1$ critical points of $D_p(T,h)$ are
$$
 \pm\sqrt h\,(\zeta_p^i+\zeta_p^{-i}),\qquad 1\le i\le g,
$$
with respective values $\pm 2(\sqrt h)^p$. Substitute $T=u+h/u$ and differentiate at $u=\pm\sqrt h\,\zeta_p^i$. The change of parameter is étale there. The points stay distinct modulo $v$ since $t_0\nmid2p$ and the fibres of $u+h/u$ identify just $u,h/u$. The derivative has leading coefficient $p$, so this accounts for it completely and also proves the discriminant formula by the resultant.

By (4) exactly one of $k\pm2(\sqrt h)^p$ has valuation $2r v(z)$, the other being a unit. Thus the special polynomial has $g$ double roots and one simple root. Infinity is smooth. At each double root with lifted critical point $b$ write $f(T)=f(b)+(T-b)^2 u(T)$ with $u(b)$ a unit. Taking a square root of this unit series after an unramified extension gives a node with completed equation $uv=f(b)$, of thickness $2r v(z)$. The normalization is rational (divide out the squared factor), with one loop per node. This gives split totally toric reduction over an unramified extension.

For clarity, in split toric uniformization $J^{\rm an}=({\mathbb G}_m^g)^{\rm an}/\Lambda$ the valuations of the period coordinates are all divisible by $r$. For a Jacobian, the valuation pairing of the period lattice with the character lattice is the integral cycle pairing with edge lengths, using the principal polarization. Here it has matrix $2r v(z) I_g$ in loop bases. Subdividing the loops in a regular model adds the lengths back to the same values. [Baker–Rabinoff, (2.7.1), Theorem 2.9](https://arxiv.org/pdf/1308.3864#page=5)

It follows that $J[r]$ is unramified for $t_0\ne r$ and finite flat for $t_0=r$ in the sense of admitting a finite flat model. Indeed it is an extension of $\Lambda/r\Lambda$ by $\mu_r^g$, obtained by taking $r$th roots of a matrix of periods. Each column can be multiplied by an $r$th power to make all entries units. Away from $r$ the roots of units are unramified. At $r$ the unit columns $u_j$ give an integral model over the splitting ring. Over each tuple $0\le i_j<r$ use the component
$$
 {\bf X}^{\,r}=\prod_j u_j^{i_j}
$$
coordinatewise, multiplying components by multiplying the vectors and dividing by $u_j$ for each carry in index $j$. The unit entries make this a finite flat group, with generic fibre the given extension. Descent along the unramified splitting extension follows by full faithfulness since absolute ramification index $1<r-1$. [Raynaud's theorem in Conrad, Lemma 4.1](https://math.stanford.edu/~conrad/papers/gpscheme.pdf#page=36) · [Related Kummer criterion, BCDF §7.1](https://arxiv.org/pdf/2205.15861v5#page=39)

These conclusions hold for the semisimplified residual two-dimensional factors. Their constituents occur in $J[r]$ after scalar extension by lattice independence of semisimplification applied to the full Tate module and its rational decomposition. Finite flatness passes to subquotients by flat closure and quotient, and to finite direct sums. This avoids assuming that the integral endomorphism order realizes the full ring of integers. At a place above $r$ away from $z$ we have good reduction by (4), even if $r\mid xy$.

At the chosen $\lambda$ the lattice is a $K$-line rationally, with arithmetic Frobenius acting by $\eta=\pm1$ as above. In the rational Tate module the lattice quotient is $\Lambda\otimes\mathbb Q_r$. By functoriality for endomorphisms, each rank-two factor therefore has a one-dimensional quotient with this eigenvalue. Its cyclotomic determinant gives the other eigenvalue $\eta N\lambda$. Thus the unramified residual trace is $\eta(1+N\lambda)$ modulo $r$, with no choice of split sign required.

### Effective irreducibility when the coefficient exceeds one

Put
$$
 M=|\mathrm{GL}_{2g}(\mathbb F_3)|\,|\mathrm{GL}_{2g}(\mathbb F_5)|,\qquad h^+=h_K^+ .
$$
For each nonempty proper subset $I\subset\operatorname{Gal}(K/\mathbb Q)$ choose a totally positive unit $u_I$ with $w_I=\prod_{\sigma\in I}\sigma(u_I)\ne1$. The logarithmic unit lattice spans the trace-zero hyperplane, so enumeration terminates. Put
$$
 U_0=\prod_I |N_{K/\mathbb Q}(w_I^M-1)|,\qquad
 R_0=\max\{U_0,((B_0^g)^{M^2 h^+}+1)^{2g}\}.
$$
For $r>R_0$ every residual factor is absolutely irreducible by the [effective reducibility argument](ModularityBridge.md#effective-constants-and-the-trace-supplied-by-the-equation). We give the dependencies here.

* At any finite place away from $r$, adjoining the 3- or 5-torsion with order prime to the residue characteristic gives semistability over an extension of degree dividing $M$ by [Silverberg–Zarhin, Theorem 4.2](https://arxiv.org/pdf/alg-geom/9602014#page=4). Inertia then acts unipotently on the $r$-adic Tate module. In a reducible residual factor over $\overline{\mathbb F}_r$, both diagonal characters raised to $M$ would be unramified there.
* At $r$ the finite flat characters have digits $0,1$ since $r$ is unramified in $K$. On local units a character is thus the product, up to reciprocity inversion, of the reductions in a subset of the embeddings at that place. Indeed the digits of the tame exponent select the residue embeddings, with periodic repetition up to the residue degree since a one-dimensional local character is Frobenius invariant. Combining the places and fixing a reduction above $r$ gives one subset $I$ of the global embeddings. Reciprocity on totally positive units applied to the $M$th power gives $w_I^M\equiv1$ if $I$ is nonempty and proper, impossible for $r>U_0$. By the determinant one character raised to $M$ is therefore everywhere unramified at finite places. Its $h^+$th power is trivial. [Raynaud, Theorem 3.4.3 and Corollary 3.4.4](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=31) · [Character argument](HilbertSources.md#a-computable-bound-for-the-reducible-case)
* Use the place of a prime of $a$ just proved potentially good. The semistabilizing extension gives good reduction there and has residue degree $f\le M$. A Frobenius eigenvalue $\alpha$ lifting that character value on the extension has degree at most $2g$ and all conjugates of modulus $(Nv)^{f/2}>1$. Hence $r$ divides the nonzero norm of $\alpha^{M h^+}-1$, bounded in absolute value by $R_0$.

Thus $a>1$ supplies the required potentially good place even when its only prime divisor is $2$ or $p$. No auxiliary prime in a prescribed residue class is required.

## Unit coefficient

Now $a=1$ and the two signed inputs actually are $p$th powers. Use the cyclotomic elliptic construction over $K$ (compare [Mocanu, §2](https://arxiv.org/pdf/2212.10627#page=7)). Put
$$
 h_i=\zeta_p^i+\zeta_p^{-i},\quad F_i=x^2+h_i xy+y^2\quad(0\le i\le g).
$$
Then $F_0=(x+y)^2$ and $Z=(x+y)\prod_{i=1}^g F_i$. None vanish. Each difference of two distinct $h_i$ is a unit away from $p$, by factoring it into a root of unity times factors $1-\zeta_p^{i\pm j}$. Primitivity therefore allows at most one $F_i$ to vanish modulo a place away from $p$. At $\lambda$ exactly one does. Use that index $i$ and any two other distinct indices $j,k$, possible since $g\ge2$. Put
$$
 P=(h_j-h_k)F_i,\quad Q=(h_k-h_i)F_j,\quad R=(h_i-h_j)F_k,\qquad P+Q+R=0 .
$$
Use $W^2=T(T-P)(T+Q)$. At an odd place away from $p$ either all three are units and reduction is good, or exactly one is a nonunit. In the latter case $c_4=16(P^2+PQ+Q^2)$ is a unit and
$$
 v(\Delta_{\min})=2v(PQR)\in\{2r v(z),4r v(z)\},
$$
the second possibility coming from index zero. The Tate parameter has this same valuation. The preceding Kummer argument gives unramified residual action away from $2pr$, finite flatness above $r$ including $r\mid z$, and the signed trace $\pm(1+N\lambda)$ at $\lambda$.

The elliptic curve is modular. For $p=5,7$ respectively use [Freitas–Le Hung–Siksek, Theorem 1](https://arxiv.org/pdf/1310.7088#page=2) over a real quadratic field and [Derickx–Najman–Siksek, Theorem 4](https://arxiv.org/pdf/1901.03436#page=2) over a totally real cubic. For $p\ge11$ the abelian field $K$ is unramified at $3,5,7$, so [Yoshikawa, Theorem 1.2](https://arxiv.org/pdf/1606.06597) applies.

Let $B_K$ be the nonzero integer of [Freitas–Siksek, Theorem 1, (1.2)](https://arxiv.org/pdf/1309.4748#page=2), the lcm of norms of gcd ideals of twisted unit norms minus one for nonconstant $0,12$ signatures. Their [Theorem 2](https://arxiv.org/pdf/1309.4748#page=3) applies since $K$ is totally real Galois, $r>17$ is unramified, the curve is semistable above $r$ and $r\nmid B_K$ once $r>B_K$. Thus take
$$
 R_1=\max\{B_K,(1+3^{6g h_K})^2\}
$$
with $h_K$ the ordinary class number. For $r>R_1$ the representation on $r$-torsion is irreducible, hence absolutely irreducible since complex conjugation has two distinct rational eigenlines.

## One level bound and the trace

Suppose $r>\max(17,B_0,R_0,R_1)$. In either construction the chosen residual representation over $K$ is modular, absolutely irreducible, totally odd with cyclotomic determinant, finite flat above $r$ and unramified away from $2par$. It remains absolutely irreducible over $K(\zeta_r)$. Indeed both varieties have good or multiplicative reduction everywhere above the unramified prime $r$. Apply [BCDF, Lemma 6.9 and proof of Theorem 8.3](https://arxiv.org/pdf/2205.15861v5#page=37). If restriction to the cyclotomic kernel were reducible, a unique invariant line would be globally invariant, and scalar action would give cyclic projective image. Otherwise the group exchanges two lines and restriction to the quadratic cyclotomic subextension is reducible. That subextension ramifies above $r$, contrary to the lemma.

Use [Baldi–Grossi, Proposition 3.2.3 and Theorem 3.2.4](https://arxiv.org/pdf/1910.12303v2#page=11). For each $v\mid t_0$ over a rational prime of $2pa$, the wild residual inertia image has order $t_0^c$ with $c\le v_{t_0}(M)$. Indeed the torsion extension used above has degree dividing $M$ also in dimension one. After it, wild inertia acts trivially since it is pro-$t_0$ and acts unipotently in residue characteristic $r\ne t_0$. The conductor exponent is at most $2(1+e_v c+e_v/(t_0-1))$. Thus a common multiple of the prime-to-$r$ Artin conductors is
$$
 \mathfrak N_\ell=
 \prod_{\substack{t_0\le B_0\ {\rm prime}\\t_0\ne\ell}}
 \ \prod_{v\mid t_0} v^{\,2(1+g(1+v_{t_0}(M)))} .
\tag{6}
$$
This includes the full allowance at $2$ and $p$. It omits **every** place over $\ell$, by (2) and the moving-prime calculation.

The cited lowering theorem now gives a parallel weight-two Hilbert cusp form of conductor dividing $\mathfrak N_\ell$ realizing this residual module. Its character reduces to one by the determinant and has $r$-power order. For $r$ larger than the narrow ray class number $h_\ell^+$ of modulus $\mathfrak N_\ell$ it must be trivial. Compute
$$
 d_\ell=\dim_{\mathbb C} S_2(\Gamma_0(\mathfrak N_\ell),1)
$$
for Hilbert cusp forms over $K$, including oldforms. This is effective for arbitrary class number by [Dembélé–Voight, main theorem and §§7–9](https://arxiv.org/pdf/1010.5727#page=1). An empty space rules out this case. Otherwise the eigenvalue $a_\lambda$ has degree at most $d_\ell$ because all conjugate systems occur there. At a prime above $r$,
$$
 a_\lambda\equiv\pm(1+N\lambda).
$$
All its conjugates have absolute value at most $2\sqrt{N\lambda}<1+N\lambda$ by [Blasius, Theorem 1](https://arxiv.org/abs/math/0511007). The norm of the indicated difference is a **nonzero** integer divisible by $r$. Since $N\lambda\le L^g$, this gives $r\le (2+2L^g)^{d_\ell}$.

In particular a single computable answer is
$$
 \boxed{ B(p,L)=\max\bigl(\{17,B_0,R_0,R_1\}\ \cup\
 \{h_\ell^+,(2+2L^g)^{d_\ell}:3\le\ell\le L,\ \ell\text{ prime},\ \ell\ne p\}\bigr). }
$$
All arithmetic in this prescription uses $p,L$ alone, with unit and class group computations using unconditional bounds, for instance Minkowski's bound and certification of the full unit lattice. Neither the coefficients nor the roots have to be searched.

The designation and the retained prime may vary from one equality to another. For fixed $p$, unbounded labels on companions carrying a retained prime would require unbounded largest retained primes. This controls a second exponent on the stated branch. It supplies neither a forbidden divisor on the designated base nor an effective height cutoff, and it leaves both $p,L$ free in Beal.

[Lean replay](../lean/CompanionExponent.lean) checks the Dickson substitution, both twist coefficients, the critical product, the strict Newton inequality, the slope denominator, the even subset argument, the elliptic relation and the strict trace gap. The arithmetic geometry and modular comparison are written proofs.
