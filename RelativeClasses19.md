# The nonprincipal ideal classes at exponent 19

**The degree-18 field $F$ has ordinary class number one.** Here $K=\mathbf Q(\sqrt5)$, $F/K$ has degree nine and $E/F$ is the cubic bitangent extension. The norm $\mathrm{Cl}(E)[2]\to\mathrm{Cl}(F)[2]$ is therefore zero. Write $r_E=\dim_{\mathbf F_2}\mathrm{Cl}(E)[2]$. Exactly $2^{r_E}-1$ quartics pass the prescribed discriminant and local-algebra conditions. Of these, $2^q-1$ pass the second norm. Both $r_E$ and $q$ remain undetermined unconditionally. [Quartic correspondence and unique unramified character per ideal class](StrictClasses19.md#excluding-the-unit-quartics)

## Class number one for the base

Take $T=450{,}000$. Belabas, Diaz y Diaz and Friedman prove unconditionally that the primes of norm below $T$ generate the ordinary class group if

$$
4\sum_{(N P)^m<T}\frac{\log NP}{1+(NP)^m}
   \left(1-\frac{m\log NP}{\log T}\right)
>
\log|\Delta_F|-18(\gamma+\log(4\pi))-6+
\frac{18\pi^2/4+12\log 2}{\log T}.
$$

For the certified field of signature $(6,6)$ the two sides are $23.26120866408\ldots$ and $23.23413057586\ldots$. Outward-rounded intervals put the difference above $0.027$. PARI decomposes every rational prime below $T$ in the maximal order of $F$ and finds **37,875 prime ideals** in the norm range. For each ideal it obtains a candidate generator and checks the resulting principal ideal by exact equality of Hermite normal forms. This proves generation and principality independently of the class-group estimate used to find the generators. [Belabas–Diaz y Diaz–Friedman, Corollary 5.2](https://www.math.u-bordeaux.fr/~kbelabas/research/OnBach.pdf) · [Field equation and discriminant](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Arithmetic verifier](verify_base_class19.py)

## What the cubic splitting field contributes

Write $K_0=K(\sqrt{-19})$, $F_0=F(\sqrt{-19})$ and $E_0=E(\sqrt{-19})$. For a finite abelian group $C$, let $C_{(2)}$ be its full two-primary subgroup. There are unconditional isomorphisms

$$
\mathrm{Cl}(F_0)_{(2)}\simeq\mathbf Z/4,\qquad
\mathrm{Cl}(E_0)_{(2)}\simeq\mathbf Z/4\oplus
       \mathrm{Cl}(E)_{(2)}\oplus\mathrm{Cl}(E)_{(2)}.
$$

In particular the two-rank upstairs is exactly $1+2r_E$. The known cyclic factor comes from the biquadratic field $K_0$. A two-rank of one upstairs would prove $r_E=q=0$.

For the first isomorphism, $F_0/F$ ramifies at six real places and at the two primes above 19 with odd ramification index, of indices 1 and 3. The quadratic field of discriminant $-19$ is unramified away from 19. The verifier exhibits six independent local norm obstructions on ordinary units of $F$, using their six real signs and two odd Hilbert symbols. Chevalley's ambiguous class number formula therefore bounds the fixed class group by $h(F)2^{8-1}/2^6=2$. Conjugation acts by inversion on $\mathrm{Cl}(F_0)$ because $h(F)=1$, so this bounds $\mathrm{Cl}(F_0)[2]$. The small field $K_0$ has defining polynomial $x^4+7x^2+36$, discriminant $9025$ and certified class group $\mathbf Z/4$. Extension of its two-primary class group into $F_0$ is split injective, since the composite with norm is multiplication by nine. A finite abelian two-group of rank at most one with a direct summand of order four is cyclic of order four. [Chevalley’s formula, Li and Yu, Theorem 2.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1133.pdf) · [Exact unit, ramification and small-field checks](verify_base_class19.py)

For the second isomorphism, $E_0/F$ is the $S_3$ splitting field of $E/F$, with $F_0$ its quadratic subfield. The relative discriminant of the cubic has norm $19^2$. Its valuation is odd at each of the two norm-19 primes ramified in $F_0/F$, so each contributes exactly one. Their inertia groups are transpositions. Thus $E_0/F_0$ is an everywhere unramified cyclic cubic. [Cubic discriminant](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Quadratic resolvent](QuarticNorm19.md)

Let $\sigma$ generate $\mathrm{Gal}(E_0/F_0)$ and let $\tau$ generate $\mathrm{Gal}(E_0/E)$. On $\mathrm{Cl}(E_0)_{(2)}$ the idempotent $(1+\sigma+\sigma^2)/3$ projects onto the extended $\mathrm{Cl}(F_0)_{(2)}$. Write $Y$ for its kernel, $j$ for extension from $E$ and $n$ for norm back to $E$. The three conjugates of an extended ideal multiply to the extension of its norm to $F$, so $j\mathrm{Cl}(E)_{(2)}\subseteq Y^\tau$. The identity $j_{F,E}N_{E/F}=1+n\sigma j$ follows by extending fractional ideals to $E_0$ and multiplying the three conjugates. Its left side vanishes on classes, so $-n\sigma$ is a left inverse to $j$. Conversely, for $y\in Y^\tau$ one has $jn(\sigma y)=(\sigma+\sigma^2)y=-y$. Finally $\sigma-\sigma^2$ is invertible on $Y$ because its square is $-3$. Each $y$ has a unique expression $v+\sigma w$ with $v,w\in Y^\tau$, obtained by setting $w=(\sigma-\sigma^2)^{-1}(y-\tau y)$. This gives the two copies of $\mathrm{Cl}(E)_{(2)}$.

## The second norm on ideal classes

The field $R$ parametrizes the 36 residual triples and $I$ marks a point of such a triple. Let $T=N_{I/R}j_{E,I}$ and $T^\dagger=N_{I/E}j_{R,I}$ act on ideal classes. Artin reciprocity identifies the second norm of an unramified character with precomposition by $T^\dagger$. Since $h(F)=1$ and every inverted prime of $E$ is principal,

$$
q=0\quad\Longleftrightarrow\quad
T^\dagger\mathrm{Cl}(R)_{(2)}=\mathrm{Cl}(E)_{(2)} .
$$

Indeed, $q$ is the two-rank of the cokernel. A finite abelian two-group vanishes if its quotient by doubling vanishes. Inverting the exceptional primes in $R$ does not change the image in $\mathrm{Cl}(E)$ because their images are supported on principal primes. This gives an ideal-only criterion even when representatives of the nonprincipal order-two classes of $E$ are unavailable. [Class-field duality for the two norms](StrictClasses19.md#the-quotient)

There is also a test on individual order-two classes. Put $B=T^\dagger T$ on $\mathrm{Cl}(E)[2]$ and identify $Q^\vee$ with its subgroup by the unramified character's half-ideal. Then

$$
\operatorname{im}B\ \subseteq\ Q^\vee\ \subseteq\ \ker B.
$$

To see both inclusions, let $N$ be the 18-dimensional space of binary functions on the 27 points with even sum on each spread block. Let $J$ sum a function on each of the 36 residual triples. For $f\in N$ one has

$$
(J^tJ f)(s)=\left\langle s,\ \sum_u f(u)\,u\right\rangle .
$$

Each point belongs to four residual triples. Each orthogonal pair in different spread blocks lies on one. The contributions of a full block sum to zero, giving the formula. Lean checks it on pairs spanning $N$. Its right side is linear on each triple, so $JJ^tJ=0$ on $N$. Applying cohomology and Shapiro's lemma gives the composition of the field norms. Extension and norm preserve being unramified and split at the specified places. Taking the half-ideal commutes with both operations. This proves the inclusions. If $Bc\ne0$, then $c$ fails the second norm and $Bc$ passes it. If $q=0$, the entire endomorphism $B$ must vanish. Its rank on the actual class group remains unknown. [Lean identity](MiddleIncidence19.lean) · [Incidence cohomology](MiddleIncidence19.md#the-global-cohomology-argument)

## A restriction on smaller-field transfers

The Galois image on $W$ is the full spread stabilizer $G$ of order 1,296. It acts transitively on nine blocks. The stabilizer of a block induces $S_3$ on its three points because $E/F$ is irreducible with nonsquare discriminant. The dyadic group of order 24 fixes one block pointwise. This gives the lower bound $9\cdot6\cdot24=1296$, equal to the known upper bound. [Dyadic stabilizer](DyadicMiddle19.md) · [Finite group verifier](verify_incidence_layers19.py)

The normal rotation subgroup $Z$ has order three. The fourth derived subgroup $H$ of $G$ has order 27, exponent three and commutator subgroup $Z$. For any subgroup $J$ omitting $Z$, $H\cap J$ has order at most three, since every index-three subgroup of $H$ contains its commutators. If the intersection is trivial, $[G:J]\ge27$. Otherwise its normalizers in $G$ and $H$ have orders 108 and 9, giving $|J|\le3(108/9)=36$. Thus every subgroup of index below 27 contains $Z$. For any auxiliary $L/K$ of degree below 27, including fields outside the splitting field, the image of its absolute Galois group has index at most $[L:K]$. This image has no invariants or coinvariants on $N$, since $Z$ rotates each block. Frobenius reciprocity now shows that any ordinary restriction–norm correspondence through $L$ acts trivially on the relative squareclass component. This explains why class groups of smaller fields alone cannot detect these characters by transfer.

At the same degree there is a more precise restriction. Let $\pi:N\to W$ be the point sum in the displayed formula and $\iota:W\to N$ the pairing embedding. The six-dimensional quotient $V=\ker\pi/\iota W$ is a cubic twist of $W$. The point stabilizer has order 48 and quotient $S_3$ by its normal quaternion group. The verifier uses the rotation coordinate in this quotient to twist the action by the central rotation of $H$, and checks the resulting automorphism of $G$. On all 243 odd-order elements the Brauer character of $N$ is twice that of $W$ plus that of this twist. The two six-dimensional modules are simple and have distinct Brauer traces at an element of order three. Let $E_1/K$ be the fixed field of the inverse image of the point stabilizer under this twisting automorphism. It contains $F$, has signature $(6,24)$ and $|\Delta_{E_1}|=2^8|\Delta_E|$. At each of the two dyadic places of $F$ the twist replaces a split cubic by a totally tamely ramified cubic with residue field of size four. The other inertia cycle types give the same discriminant exponents. [Finite action, local orbits and twists](verify_incidence_layers19.py)

Writing $r_{E_1}=\dim\mathrm{Cl}(E_1)[2]$, one obtains the unconditional bound $r_E\le2q+r_{E_1}$. Indeed $\pi_*$ sends the $r_E$-dimensional unramified character space into the strict $W$-classes, of dimension $q$. Its kernel lifts uniquely to $H^1(K,\ker\pi)$ since $W^G=0$. Passage to $H^1(K,V)$ kills precisely the $q$ strict classes. These $V$-classes are unramified away from the exceptional places because inertia acts trivially on the point module there. At the exceptional places the original character splits. The local boundary to $H^1(K_v,V)$ vanishes because $(N/\iota W)^{G_v}\to W^{G_v}$ is onto. The verifier checks the possible decomposition groups at 2, 3, 19 and infinity, and at 5 unramified Frobenius has order nine on $W$, so $W^{G_v}=0$. The twisted pairing embedding is injective on global cohomology by the same rotation argument as for $W$. It therefore realizes these classes as unramified characters of $E_1$ split at the specified places. In particular, a proof that all nontrivial classes of $E$ fail the second norm, if any exist, would force at least as many independent two-classes in $E_1$. [Exceptional places](MiddleValuations19.md) · [Global rotation argument](MiddleIncidence19.md#the-global-cohomology-argument)

~~~sh
uv run --python 3.12 verify_base_class19.py --gp gp
python3 -B verify_incidence_layers19.py
lake env lean -j1 MiddleIncidence19.lean
~~~
