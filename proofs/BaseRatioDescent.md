# Rational descent maps using the three bases

[Research record](../research/results/lattices.md#rational-descent-maps-using-the-three-bases) · [Earlier parameter theorem](../proofs/LeastHeightDescent.md#rational-changes-of-parameter) · [Scaling for regular multipliers](../proofs/PrimitivePowerAmplification.md#polynomial-substitutions-using-the-third-root)

## Statement

Start with a hypothetical least-height primitive positive equality
$X+Y=H$, where $X=A^r$, $Y=B^s$, $H=C^u$ and each label independently belongs to $\{4\}\cup\{\text{odd primes}\}$. Consider the whole affine surface
$$
 S:\quad A^r+B^s=C^u,\qquad t=A^r/C^u.
$$
The following is an **extra condition on a formula**. For a nonconstant $F\in\mathbb Q(S)$ fix reduced target labels $m_0,m_1,m_\infty$. On every prime divisor of the affine surface require the orders of zeros of $F$, zeros of $1-F$ and poles of $F$ to be divisible by the respective labels. Use the actual orders after cancellation, including on $ABC=0$. No regularity at the vertex, homogeneity, or condition at infinity is assumed.

**Theorem.** For pairwise distinct source labels, $F$ must be one of
$$
 t,\quad 1-t,\quad 1/t,\quad 1/(1-t),\quad t/(t-1),\quad (t-1)/t.
$$
The target labels must match the corresponding permutation of the source labels. Conversely each listed function works with that assignment. At a primitive positive input none gives a smaller primitive height. The proof needs no minimality.

## Two missing points on an orbit

Work geometrically in characteristic zero. The surface is geometrically integral. Viewed as a polynomial in $C$, its equation is Eisenstein at any irreducible factor of the squarefree $A^r+B^s$. Only the origin is singular by the partial derivatives, so all curve orders are orders at smooth generic points. Extending constants from $\mathbb Q$ preserves orders on each geometric component by separability.

We use the following count twice. For a degree $d>0$ map from a projective line to a projective line, let $N$ count distinct points above $0,1,\infty$. By [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B), $3d-N\le 2d-2$. Give a point above $i$ mass $e/m_i$ for ramification index $e$. Total mass is $d\sum_i 1/m_i\le d$. Hence the sum of one minus mass is at least two. Each positive contribution is strictly less than one, so **at least three points have $e<m_i$**. This includes the target $(3,3,3)$.

Put $L=\operatorname{lcm}(r,s,u)$ and $w=(L/r,L/s,L/u)$. On $S^*=S\cap\{ABC\ne0\}$ scale the bases by the corresponding powers of $\lambda\in\mathbb G_m$. Since $\gcd(w)=1$ (check each prime at a label attaining its maximal depth in $L$), choose an integral Laurent monomial $z$ of weight one. Negative exponents are allowed. The slice $D=\{z=1\}$ in $S^*$ gives an isomorphism
$$
 S^*\simeq D\times\mathbb G_m,\qquad P\longmapsto(z(P)^{-1}\cdot P,z(P)),
$$
with inverse the scaling action. In particular $D$ is a geometrically integral curve.

Over the function field of $D$, restrict $F$ to the generic orbit. Every closed point with $z\ne0,\infty$ gives a curve on $S^*$ by closure, with exactly the same order (localizing at the generic point of $D$). Splitting the closed point over an algebraic closure preserves this order in characteristic zero. Thus for a nonconstant restriction the only possible deficient points on its projective completion are **both endpoints** $0,\infty$. Even granting each unrestricted ramification contradicts the count. Therefore $F\in\mathbb Q(D)$, the scaling invariant field. This works for every reduced signature and avoids any inference from uncancelled numerators or a special orbit.

## Pairwise distinct labels

Now $r,s,u$ are pairwise coprime. In the Laurent exponent lattice the rows
$(r,0,-u),(0,s,-u)$ have cross product $(su,ru,rs)=w$. Appending the row for $z$ therefore gives determinant one. The three Laurent monomials $t,B^s/C^u,z$ are invertible monomial coordinates on the ambient torus. On $S^*$ the second is $1-t$. Thus $D$ is the line minus $0,1$ and $F=f(t)$ for $f\in\mathbb Q(t)$.

For $P\ne0,1,\infty$ the parameter $t-P$ has order one on its torus fibre by this product description. At the generic points of $A=0,B=0,C=0$ the corresponding coordinate vanishes simply (the other two are units and the coordinate section is generically reduced). Hence $t,1-t,1/t$ have respective orders $r,s,u$ there. These give precisely the multipliers $n_P=r,s,u$ at the three marks and $n_P=1$ elsewhere. Every preimage $P$ of target $i$ now satisfies
$$
                    m_i\mid n_P e_P(f).
$$

By the count all three marks must be deficient. Each such mark shares a prime factor with its target label, so the two reduced labels agree. Distinctness makes this a bijection. Writing $\sigma=1/r+1/s+1/u<1$, the three marks contribute at least $\sigma$ mass and all other points at least one each. Thus
$$
 d\sigma\ge N-3+\sigma\ge d-1+\sigma.
$$
This forces $d=1$. The resulting marked permutations also satisfy the divisor test by the order computation. This is the distinct-label case of the earlier parameter argument, now justified for arbitrary rational functions of the bases.

## Specialization and normalization

At the input $ABC\ne0$, $0<t<1$. All six representatives are defined and avoid the three marks. A formula initially written with a simultaneous zero of numerator and denominator must be evaluated after cancellation as a rational function. An operation requiring separate undefined data supplies no output there.

For a reduced ratio $a/b$, the generators $1-t$ and $1/t$ act on $(a,b)$ by $(b-a,b)$ and $(b,a)$. These are unimodular and permute $|a|,|b|,|b-a|$. Starting from $(X,H)$ gives gcd one by primitivity and addition. Any integral pair representing the same output ratio is an integer multiple of its reduced pair. Dividing out the common factor of the three signed terms therefore recovers exactly $X,Y,H$ in absolute value. Any valid positive reordering has height $H$. A sign cannot be absorbed into a fourth power by negating its base.

## Where repeated labels enter

The orbit argument survives. In general the two original invariant rows have cross product $(rsu/L)w$, so with repetitions they span a proper sublattice of the weight-zero lattice. The quotient changes as follows.

* With exactly two equal labels, write the bases as $P,Q,R$ with labels $n,n,h$, $n\ne h$, and $R^h=\eta P^n+\theta Q^n$ with the actual signs. Weights are $(h,h,n)$. The rows for $x=P/Q$ and $y=R^h/Q^n$ have cross product $-(h,h,n)$, so with $z$ they again give Laurent coordinates. Now $y=\eta x^n+\theta$, the invariant field is $\mathbb Q(x)$ and $t$ is a fractional linear function of $x^n$. This is an extension of degree $n$ over $\mathbb Q(t)$. On the quotient line $x=0,\infty$ have multiplier one since $P,Q$ vanish simply. Each of the $n$ distinct roots of $\eta x^n+\theta$ has multiplier $h$ by the equation at $R=0$. All other multipliers are one. The count forces at least three deficient preimages among those $n$ roots, each mapping to a target labelled $h$. It no longer forces three distinct target labels. Functions factoring through $t$ are covered by the [mixed parameter theorem](../proofs/LeastHeightDescent.md#rational-changes-of-parameter). Classification beyond that subfield and arithmetic descent there are left open by this test.
* With all labels $n$, the weights are one and the invariant field is that of the smooth projective Fermat curve $x^n+y^n=1$ in its affine chart $x=A/C,y=B/C$. The punctured cone projects locally as a product with $\mathbb G_m$ on each nonzero coordinate chart, so the multipliers on the curve are all one. The projective-line count no longer applies to that source. No classification on this curve is needed for a positive primitive input, already excluded by Fermat's Last Theorem.

One integral equality supplies values at a point. For example, at a seed $(A_0,B_0,C_0)$ the function $F=A_0^r/C_0^u+A-A_0$ specializes to the original ratio with all three prescribed powers. Yet its zero fibre has order one at generic points since fixing $A$ at the indicated constant gives a reduced plane curve in $B,C$. This leaves operations using special arithmetic at a solution, choices on further covers and formulas failing the universal divisor condition outside the conclusion. No counterexample is excluded by this rigidity theorem.
