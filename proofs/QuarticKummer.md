# One forced class on both septic curves

[Record](../research/results/descent.md#one-forced-class-on-both-septic-curves) · [Lean](../lean/QuarticKummer.lean) · [The two maps](QuarticSeptic.md#trace-classes-and-elliptic-maps) · [Counting triples](QuarticUniform.md)

Start with the relaxed equation $V^4+WY^2=Z^7$ in positive integers, with $Z$ even and $\gcd(V,WY)=1$. The [trace construction](QuarticSeptic.md#trace-classes-and-elliptic-maps) sends a solution to points on two elliptic curves. Can either first descent alone exclude a solution before we know any global point?

For an elliptic curve $y^2=f(x)$ with irreducible cubic $f$ and root $e$, the [Kummer map](https://sweet.ua.pt/apacetti/papers/2selmer.pdf#page=4) records a point modulo doubling by the square class of $x-e$. The 2-Selmer group consists of the admissible classes that pass this test in every completion. Here the two cubics share a splitting field. Under the four assumptions below we exhibit the **same nonzero class** in both groups, and any trace point must give this class on both curves.

Thus the first descents leave this possibility open. Local membership gives no positive rank conclusion. The [paired Cassels test](QuarticJointLift.md) asks whether the class survives a further descent. Lean checks the [algebraic identities](#verification) used here, while local solubility and the Selmer interpretation are proved in writing.

## Statement

Take any positive squarefree $W\equiv7\bmod 8$, $7\nmid Wj$ with $j=h(\mathbb Q(\sqrt{-W}))$. Use the [oriented field](QuarticTraceUnits.md#fixing-the-field) with $s^2=-W$, $\lambda=\omega/\bar\omega$, $(\omega)=\mathfrak p^j$ for $\mathfrak p$ above two, $\beta^7=\lambda$, $jk\equiv1\bmod7$ and $1\le k\le6$. Put
$$
 F=\mathbb Q(\beta+\beta^{-1}),\quad L=\beta^k+\beta^{-k},\quad
 M=s(\beta^k-\beta^{-k}),\quad K=F(\zeta+\zeta^{-1})
$$
for a primitive seventh root $\zeta$. This is a cyclic cubic extension of $F$. Index the seven embeddings of $F$ by $\beta^k\mapsto\zeta^i\beta^k$ over $\mathbb Q(s)$. Write $u_i$ for the image of $u$ and $u=u_0$. Assume the following data, without assuming a global triple.

1. $u$ is a unit of $F$ with the [trace signs](QuarticTraceUnits.md#the-order-of-the-real-signs). In the indicated indexing the four negative entries form a translate of $\{2,3,4,5\}$, taking $\zeta=\exp(2\pi i/7)$. Thus $N(u)=1$.
2. At two, with $\pi^7=2$ in $F_2$, the class of $u$ equals $[1+z/\pi^2]$ for some $z\in\{0,2,4,6\}$.
3. At all places over primes dividing $W$, $2L/u$ is square.
4. At seven assume either that no place of $F$ splits in $K$, or that $u$ is locally square at every place over seven.

These assumptions specify the **unit** branch. They do not require class number one in either field. For a primitive sum $V^4+WY^2=Z^7$ with even $Z$ and $7\nmid V$, the [trace orders](QuarticTraceUnits.md#the-finite-symbols) and [local tests](QuarticSeptic.md#trace-classes-and-elliptic-maps) supply the indicated patterns **if** $[2t]$ has a unit representative. At seven $t^7\equiv 2V^2$ in the residue fields makes $2t$ a local square. The unit representative assumption is retained explicitly.

**Theorem.** On the [direct and reverse curves](QuarticSeptic.md#descent-results) with parameters $u,Wu$, respectively, identify the cubic algebras via the roots
$$
 e=-7u/(2-d),\qquad e'=Wu/(2+d),\qquad d=\zeta^2+\zeta^{-2}.
$$
The class
$$
                  \mathcal C=[u_0u_1u_{-1}]\in K^\times/K^{\times2}
$$
is nonzero and belongs to both 2-Selmer groups. It is the Kummer image on **both** curves of any global trace point from the given class. In particular the separate first descents cannot exclude this class by testing local membership, even with exact local images.

## The common square factors

An embedding fixing the central trace acts on the indices by multiplication by a unit modulo seven, since it takes $\beta^k$ to itself or its inverse and acts on $\zeta$ by a power. Fixing $d$ leaves only the multipliers $\pm1$. Thus the product $u_1u_{-1}$ belongs to $K$. Its three conjugates over $F$ use the pairs $\{\pm1\},\{\pm2\},\{\pm3\}$, so the norm of the representative is $u^2N(u)$. It is not a square in $K$. The embeddings over $\mathbb Q(s,\zeta)$ admit every translation since $\lambda$ has order $j$ at $\mathfrak p$ prime to seven, and the cyclotomic extension has degree prime to seven. Translate the three consecutive indices into the four negative signs to get a negative real image.

Take a trace direction $A,B$ and put
$$
 b=\beta^k(A+sB),\quad c=\beta^{-k}(A-sB),\quad Z=bc,\quad
 t_i=\zeta^i b+\zeta^{-i}c,\quad T=t_0=LA+MB,\quad
 J=s(b-c),\quad H=4Z-T^2 .
$$
Thus $J^2=WH$. Suppose $2T=u r^2$ and take its conjugates. The identities below also hold over $\mathbb Q_v$, with the seven components in the split algebra over an algebraic closure, whenever the displayed denominators and trace factors are nonzero. Put $S=r_1r_{-1}$, a paired product as above. Then
$$
 4(T^2-(2-d)Z)=4t_1t_{-1}=u_1u_{-1}S^2 .
$$
Set $g=1-d-d^2$ and $h=d^2+2d-1$. From $d^3+d^2-2d-1=0$ one gets $g^2=2+d$ and $(2-d)h^2=7$. For the unscaled abscissas of the two points,
$$
 \begin{aligned}
 -7uZ/T^2-e&=u_0u_1u_{-1}\left(\frac{hS}{2T}\right)^2,\\
 WuZ/H-e'&=u_0u_1u_{-1}\left(\frac{JS}{2gH}\right)^2 .
 \end{aligned}
$$
These square roots are defined in the cubic algebra, including at split places. Indeed products over each unordered pair descend by equivariance of the seven components. The [elliptic maps](QuarticSeptic.md#trace-classes-and-elliptic-maps) apply to these directions since $N(2T)=N(u)N(r)^2$ is square. Equivalently one applies the maps with doubled $A,B$ and $Z_0=4Z$. This proves the Kummer identities using the [cubic description of 2-descent, §1](https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4).

## Local membership without a global point

At each of the following rational places choose **one** direction over the base completion. This ensures that the formula for the paired product holds simultaneously at all places above it. The choices may differ between rational places.

* At infinity choose $b$ of modulus one with argument $(2\pi l+\theta)/7$, $0<\theta<\pi/2$, for a shift $l$ giving the prescribed signs, and $c=\bar b$. Real $A,B$ exist by solving $A+sB=b/\beta^k$. All $t_i$ and $J_i$ are nonzero, and $2T/u$ is square componentwise.
* At the oriented dyadic embedding write $\lambda=2^j\epsilon$ for a rational dyadic unit $\epsilon$. Choose $\beta=\pi^j\epsilon^{1/7}$ there. Then $\beta^k/\pi\in\mathbb Q_2^\times$. Choose $b=\pi$, $c=q/\pi$ with nonzero $q\in z+8\mathbb Z_2$. The two equations for $A\pm sB$ give $A,B\in\mathbb Q_2$ since $-W$ is square there. Now $2T=\pi^8(1+q/\pi^2)$, with the prescribed class by Hensel, since $(q-z)/\pi^2$ has order at least 19 when $v(2)=7$. The different orders of $b,c$ ensure nonvanishing.
* At $p\mid W$ take $A=1,B=0$. Here $T=L$ and $J=M$ are nonzero since $\lambda$ has nonzero order at two. The square condition is hypothesis 3.

At the remaining finite places use the [odd local image calculation](QuarticSeptic.md#global-columns-and-local-conditions). At a nonsplit odd place the square-norm kernel is trivial. At a split place away from $2,7,W$ both curves have good reduction with separated roots and the square-norm unit classes are exactly the local image. Our representative is a unit everywhere. Finally, if seven has a split place, hypothesis 4 makes the representative a square there as well. For this last assertion choose a square root of $u$ in $F\otimes\mathbb Q_7$ and take its central and paired products. This proves the theorem.

## What the perfect-power condition adds

For any field of characteristic zero, any odd $p=2n+1$, and nonzero $H,W,C$, simultaneous prescriptions $H=W y^2=C z^p$ are equivalent to
$$
                H=W^p C^{1-p}h^{2p}.
$$
Take $h=y/z^n$, or conversely $y=(W/C)^n h^p$, $z=(W/C)h^2$. Thus a square class and an odd-power class on a free variable are always compatible. The [power argument](QuarticTracePower.md#two-power-conditions-in-one-field) is stronger because it insists on the **same** $H=4Z-T^2$ for a rational direction and restricts the allowable $C$. The local models above do not impose this extra arithmetic condition.

A precise next test is whether $\mathcal C$ lifts through both 4-Selmer groups. Failure on either curve excludes a first global point, since any global point supplies such a lift. Passing both tests would still leave the common rational direction to determine.

## Verification

`lake build QuarticKummer` checks the paired trace product, cubic constants, two explicit square witnesses, norm product, negative sign obstruction and odd-power equivalence. The field and local identifications, existence of the specified local models, and Selmer interpretation are written arguments. No range of $W$ was enumerated.
