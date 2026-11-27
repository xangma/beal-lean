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

## A degree-and-signature discriminant test

A nontrivial strict character gives a quadratic extension of $E$ unramified at all finite places and split at the real places. It would have degree 108, signature $(12,48)$ and root discriminant $\operatorname{rd}(E)=(2^{72}3^{24}5^{27}19^{44})^{1/54}=101.1252\ldots$. A lower bound depending only on this degree and signature cannot exclude it. [Discriminant of $E$](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Strict splitting conditions](StrictClasses19.md#the-quotient)

For an explicit comparison, take the totally real degree-12 field $D=\mathbf Q(\zeta_{35})^+$ and the cubic fields $L$ and $C$ defined by $x^3+x^2+2x+3$ and $x^3-x-1$. The rational root test proves both cubics irreducible. Their polynomial discriminants are $-175$ and $-23$, so each has one real embedding. The abelian field $D$ contains no conjugate of the non-Galois cubic $L$, hence $[DL:\mathbf Q]=36$. Its normal closure is unramified outside 5 and 7, with degree dividing $12\cdot6$, so all ramification is tame. The tame discriminant formula gives $v_\ell(\Delta_{DL})=\sum_{\mathfrak p\mid\ell}f_{\mathfrak p}(e_{\mathfrak p}-1)<36$ for $\ell=5,7$, hence $\operatorname{rd}(DL)<35$.

The cubic $C$ has field discriminant $-23$, so no conjugate of $C$ is contained in $DL$. Thus $DLC$ has degree 108 and $12\cdot1\cdot1=12$ real embeddings. The discriminant of the product of integral bases gives
$$
\operatorname{rd}(DLC)\le \operatorname{rd}(DL)\sqrt[3]{23}
  < 35\sqrt[3]{23} = 99.5353\ldots < \operatorname{rd}(E).
$$

## The second norm on ideal classes

The field $R$ parametrizes the 36 residual triples and $I$ marks a point of such a triple. A residual triple stabilizer has orbits of sizes three and six on the nine spread blocks. It fixes no block, so $R$ contains no $K$-isomorphic copy of $F$. Let $T=N_{I/R}j_{E,I}$ and $T^\dagger=N_{I/E}j_{R,I}$ act on ideal classes. Artin reciprocity identifies the second norm of an unramified character with precomposition by $T^\dagger$. Since $h(F)=1$ and every inverted prime of $E$ is principal,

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

## Both norms equal to one on a six-dimensional torus

Every strict squareclass has a representative $x\in E^\times$ with **both norms equal to one in the fields**. More precisely, let $\mathcal T$ be the identity component of the common kernel of the two norms on $\operatorname{Res}_{E/K}\mathbf G_m$. There is an unconditional injection
$$
Q^\vee\ \hookrightarrow\ \mathrm{Cl}_{\Sigma}(\mathcal T)[2],
\qquad \Sigma=\{v:v\mid 2,3,5,19\}.
$$
Thus an odd class number for this torus after inverting $\Sigma$ suffices to exclude the restricted Beal branch. Its class number remains to be computed.

**Integral lift.** On the 27 points let $A$ send an integer vector to its sums on all 45 triples. The cocharacter lattice of $\mathcal T$ is $\Lambda=\ker A$. Put $C=A^tA$ and let $U$ be the all-ones matrix. Lean verifies $C^2=6C+5U$ entry by entry. Each row of $C$ sums to 15. Since $\operatorname{tr} C=135$, the eigenvalues $15,6,0$ have multiplicities $1,20,6$. The saturated lattice $\Lambda$ has rank six and the binary incidence kernel also has dimension six. Hence $\Lambda/2=W$ inside the point module, with the previously certified pairing embedding, and $\mathcal T[2]=W$. [Lean Gram identity](MiddleIncidence19.lean) · [Integral and binary checks](verify_incidence_layers19.py) · [Incidence kernel](MiddleIncidence19.md#the-global-cohomology-argument)

**Lifting a strict class.** Away from $\Sigma$ the torus has good reduction and a strict $W$-class is unramified. Its image in $H^1(K_v,\mathcal T)$ vanishes by Lang’s theorem and Hensel lifting. At the exceptional places its $W$-localizations vanish except possibly at $19^+$, where the remaining line is unramified. For inertia $J$ there, the fixed space $W^J$ and the saturated fixed lattice $\Lambda^J$ both have rank one. It follows that $\Lambda^J/2=W^J$. The unramified cocycle therefore takes values in the two-torsion of the unramified subtorus with cocharacters $\Lambda^J$. The same good-reduction argument applies. The real local groups vanish. [Exceptional local kernels](StrictClasses19.md#the-quotient) · [Inertia check](verify_incidence_layers19.py)

The normal order-three rotation has no invariants on the dual lattice $\Lambda^\vee$, since its block averages vanish on $\Lambda_{\mathbf Q}$. Averaging at 2 and the Hochschild–Serre sequence give $H^2(G,\Lambda^\vee)_{(2)}=0$. Tate duality identifies the dual of the locally trivial subgroup of $H^1(K,\mathcal T)$ with a subgroup of this finite-group cohomology in degree two. The strict class consequently lifts by the Kummer sequence to a unique class in $\mathcal T(K)/2\mathcal T(K)$. Its coordinate in $E$ represents the original squareclass and has both norms one. The same averaging kills the two-primary part of $H^1(G,\Lambda^\vee)$, so Ono’s formula makes the Tamagawa number of $\mathcal T$ a 2-adic unit. [Macedo–Newton, Theorem 2.3](https://doi.org/10.1017/S0305004121000268) · [Ono’s formula](https://msp.org/ant/2024/18-3/ant-v18-n3-p05-p.pdf)

Outside $\Sigma$ the torus divisor group is $\bigoplus_v\Lambda^{D_v}$, where $D_v$ is a decomposition group and a uniformizer realizes each invariant cocharacter over the unramified splitting field. Quotienting by divisors of $\mathcal T(K)$ gives $\mathrm{Cl}_{\Sigma}(\mathcal T)$. The valuations of the representative are even in point coordinates. Their halves belong to $\Lambda^{D_v}$ by saturation. Taking the half-divisor therefore gives the displayed map. If it has trivial class, division by a square from $\mathcal T(K)$ gives a representative supported above $\Sigma$. Its remaining valuations in $E$ are even. Those exceptional primes are principal, so division by an $E$-square gives an ordinary unit. The unit exclusion proves injectivity. [Principal primes and unit exclusion](StrictClasses19.md#excluding-the-unit-quartics)

**Conductor and units.** The rational kernel projector is $1-C/6+U/18$. The verifier uses its trace to compute inertia invariants. The tame conductor exponents are 4 at the prime of $K$ over 3 and 5 at each prime over 19. At the dyadic prime the inertia group has order 24, wild group $Q_8$, and an octic permutation factor of discriminant exponent 12. The wild lower groups consist of $a$ copies of $Q_8$ followed by $b$ copies of its order-two centre, since tame conjugation permutes the three order-four subgroups. The octic conductor gives $7+(7a+b)/3=12$. The alternative $(a,b)=(2,1)$ would give $[G_2,G_2]\not\subseteq G_4$. Thus $(a,b)=(1,8)$. All three inertia groups fix rank two on $\Lambda$, giving conductor exponent $4(1+1/3+8/12)=8$. The other finite places of $K$ are unramified. Both real places fix rank three and $\Lambda^G=0$, so the torus has ordinary unit rank six. The Artin representation induced to $\mathbf Q$ has conductor $D=5^6 2^{16}3^8 19^{10}$ and archimedean factor $\Gamma_{\mathbf C}(s)^6$. Its completed $L$-function has scale $\sqrt D/(2\pi)^6\simeq1.04\cdot10^8$. The 15 pairs of splitting types in $E,F$ leave two ambiguous Frobenius traces. Adding the splitting type in $R$ determines the trace in all 17 resulting cases. Cycle lengths determine those of powers, so Newton’s identities recover every good Euler factor from these three fields. A parity proof still requires arithmetic information on the torus class group. [Dyadic inertia and octic discriminant](DyadicMiddle19.md) · [Artin conductor formula, Serre, Chapters IV and VI](https://doi.org/10.1007/978-1-4757-5673-9) · [Unit rank, Platonov–Rapinchuk, §5.4](https://uva.theopenscholar.com/files/andrei-rapinchuk/files/agnt_english.pdf)

## Six explicit torus units and their saturation at two

The integral matrix $P=18I-3C+U$ maps ordinary $E$-units into the torus and acts there by the 18th power. Let $U'$ be the ordinary units obtained from the zero-divisor products of the 700 certified field elements and the twelve subfield units. The divisor map surjects onto $\mathbf Z^{614}$, so every product with even divisor differs from a unit of $U'$ by a square of a product of the same elements. The 30 independent residue bits thus give $[U_E:U']$ odd. The torus has unit rank six and trivial torsion, since $E$ has a real place and $-1$ fails the cubic norm. [Principal divisors and unit witnesses](NormUnits19.md#testing-unit-norms-at-30-primes)

The six stored units $u_1,\ldots,u_6$ form a $\mathbf Z$-basis of $P(U')$. The 45-triple incidence matrix has 21 nonzero Smith invariants, all one, so its common norm kernel is connected. At both embeddings of $K$, certified intervals place every triple product of each stored unit within distance one of $1$. The difference is an algebraic integer with all conjugates of absolute value less than one and therefore vanishes. Each integral element is a unit because its inverse is a product of the other two integral elements on a triple. [Integral coordinates and square roots](TorusUnits19.json) · [Arithmetic verifier](verify_torus_units19.py)

For generation, the 700 divisors have a primitive relation lattice of rank 86. The verifier projects their logarithms at all 54 embeddings, using that $P$ kills the 113 elements from $F$. It recovers integral coordinates for every projected relation in the displayed basis. Their row Hermite normal form contains $I_6$. To certify a proposed relation $w$, the interval check gives $|\log|\sigma(w)||<1/4096$ for every embedding. The six real factors of $N(w^2-1)$ have absolute value below $1/1024$ and the other 48 are below $9/4$. Their product has absolute value less than one, forcing $w^2=1$ and hence $w=1$. This proves the integer generation claim.

Among all 63 nonempty products of the six basis units, exactly three are squares. Write $v_m$ for the product in which bit $i-1$ of $m$ selects $u_i$. The three products are

| Mask $m$ | Indices of the factors |
|---:|---|
| 31 | 1, 2, 3, 4, 5 |
| 42 | 2, 4, 6 |
| 53 | 1, 3, 5, 6 |

The stored $h_{31},h_{42}$ lie in the torus and satisfy $h_m^2=v_m$ by exact field arithmetic. The third root is $h_{31}h_{42}/(u_2u_4)$. A quadratic nonresidue at one of the 30 probes excludes every other product. Replacing $u_1,u_6$ by $h_{31},h_{42}$ gives a group $H$ with $[H:P(U')]=4$. Its six residue words are independent. Consequently **$H$ has odd index in the full ordinary torus unit group** and the two-primary part of the original index is exactly four.

The regulator of $H$ in primitive invariant-character coordinates lies strictly between $40{,}366{,}917{,}690.85200$ and $40{,}366{,}917{,}690.85201$. For the normalization, take the Euclidean covolume of $(\log|\sigma(u)|)_{\sigma:E\hookrightarrow\mathbf C}$ for the six generators, counting both embeddings of each complex pair. At each of the two real places of $K$ the invariant cocharacter lattice has Gram determinant $5184$ in the point coordinates. Dividing the Euclidean covolume by $5184$ therefore gives the primitive cocharacter regulator, $630{,}733{,}088.9195625\ldots$. The invariant characters pair with these cocharacters with index eight at each place, giving the factor $8^2$ above. Write $d=[U_{\mathcal T}:H]$, so the full ordinary unit regulator is $R_{\mathcal T}=R_H/d$.

**Precision needed to recover the class-number parity.** The odd integer $d$ is less than $2^{62}$. Indeed every nonidentity torus unit $u$ generates $E/K$. All proper intermediate fields lie in $F$, and for $u\in F$ its cubic norm gives $u^3=1$, hence $u=1$. Put $M(u)=\prod_\sigma\max(1,|\sigma(u)|)$ and $\ell(u)=(\log|\sigma(u)|)_\sigma$. Hadamard's inequality on the two degree-27 Vandermonde matrices for $1,u,\ldots,u^{26}$ gives
$$
2^{72}3^{24}19^{44}=N_{K/\mathbf Q}\mathfrak d_{E/K}
   \ \le\ \big|N_{K/\mathbf Q}\operatorname{disc}(1,u,\ldots,u^{26})\big|
   \ \le\ 27^{54} M(u)^{52}.
$$
Since $u$ is a unit, $\|\ell(u)\|_2\ge 2\log M(u)/\sqrt{54}$. Substituting the preceding bound gives a lower bound $b=0.14578\ldots$ for the shortest nonzero vector. Disjoint open balls of radius $b/2$ around the full log lattice give it covolume at least $\pi^3(b/2)^6/6$. Dividing the verified Euclidean covolume of $H$ by this volume gives $d<4.22\cdot10^{18}<2^{62}$. [Subfield enumeration](NormConic19.md#fields-of-definition-of-the-three-points) · [Field discriminant](CubicTower19.md#maximal-orders-and-primes-above-the-support)

For $h_\Sigma=|\mathrm{Cl}_\Sigma(\mathcal T)|$, the quotient $(h_\Sigma R_{\mathcal T})/R_H=h_\Sigma/d$ has odd reduced denominator below $2^{62}$. Distinct rationals with such denominators are more than $2^{-124}$ apart. An unconditional interval of that width for the quotient would therefore determine $h_\Sigma$'s parity from the reduced numerator, even without the exact odd unit index. Evaluating the class-number product with the factors at $\Sigma$ remains open.

## A restriction on smaller-field transfers

The Galois image on $W$ is the full spread stabilizer $G$ of order 1,296. It acts transitively on nine blocks. The stabilizer of a block induces $S_3$ on its three points because $E/F$ is irreducible with nonsquare discriminant. The dyadic group of order 24 fixes one block pointwise. This gives the lower bound $9\cdot6\cdot24=1296$, equal to the known upper bound. [Dyadic stabilizer](DyadicMiddle19.md) · [Finite group verifier](verify_incidence_layers19.py)

An absolute subfield enumeration also shows that the only proper subfields of $E$ above $\mathbf Q$ are $K$ and $F$, excluding a quadratic descent to a degree-27 field. [Certified subfield list](NormConic19.md#fields-of-definition-of-the-three-points)

The normal rotation subgroup $Z$ has order three. The fourth derived subgroup $H$ of $G$ has order 27, exponent three and commutator subgroup $Z$. For any subgroup $J$ omitting $Z$, $H\cap J$ has order at most three, since every index-three subgroup of $H$ contains its commutators. If the intersection is trivial, $[G:J]\ge27$. Otherwise its normalizers in $G$ and $H$ have orders 108 and 9, giving $|J|\le3(108/9)=36$. Thus every subgroup of index below 27 contains $Z$. For any auxiliary $L/K$ of degree below 27, including fields outside the splitting field, the image of its absolute Galois group has index at most $[L:K]$. This image has no invariants or coinvariants on $N$, since $Z$ rotates each block. Frobenius reciprocity now shows that any ordinary restriction–norm correspondence through $L$ acts trivially on the relative squareclass component. This explains why class groups of smaller fields alone cannot detect these characters by transfer.

At the same degree there is a more precise restriction. Let $\pi:N\to W$ be the point sum in the displayed formula and $\iota:W\to N$ the pairing embedding. The six-dimensional quotient $V=\ker\pi/\iota W$ is a cubic twist of $W$. The point stabilizer has order 48 and quotient $S_3$ by its normal quaternion group. The verifier uses the rotation coordinate in this quotient to twist the action by the central rotation of $H$, and checks the resulting automorphism of $G$. On all 243 odd-order elements the Brauer character of $N$ is twice that of $W$ plus that of this twist. The two six-dimensional modules are simple and have distinct Brauer traces at an element of order three. Let $E_1/K$ be the fixed field of the inverse image of the point stabilizer under this twisting automorphism. It contains $F$, has signature $(6,24)$ and $|\Delta_{E_1}|=2^8|\Delta_E|$. At each of the two dyadic places of $F$ the twist replaces a split cubic by a totally tamely ramified cubic with residue field of size four. The other inertia cycle types give the same discriminant exponents. [Finite action, local orbits and twists](verify_incidence_layers19.py)

Writing $r_{E_1}=\dim\mathrm{Cl}(E_1)[2]$, one obtains the unconditional bound $r_E\le2q+r_{E_1}$. Indeed $\pi_*$ sends the $r_E$-dimensional unramified character space into the strict $W$-classes, of dimension $q$. Its kernel lifts uniquely to $H^1(K,\ker\pi)$ since $W^G=0$. Passage to $H^1(K,V)$ kills precisely the $q$ strict classes. These $V$-classes are unramified away from the exceptional places because inertia acts trivially on the point module there. At the exceptional places the original character splits. The local boundary to $H^1(K_v,V)$ vanishes because $(N/\iota W)^{G_v}\to W^{G_v}$ is onto. The verifier checks the possible decomposition groups at 2, 3, 19 and infinity, and at 5 unramified Frobenius has order nine on $W$, so $W^{G_v}=0$. The twisted pairing embedding is injective on global cohomology by the same rotation argument as for $W$. It therefore realizes these classes as unramified characters of $E_1$ split at the specified places. In particular, a proof that all nontrivial classes of $E$ fail the second norm, if any exist, would force at least as many independent two-classes in $E_1$. [Exceptional places](MiddleValuations19.md) · [Global rotation argument](MiddleIncidence19.md#the-global-cohomology-argument)

~~~sh
uv run --python 3.12 verify_base_class19.py --gp gp
python3 -B verify_incidence_layers19.py
uv run --python 3.12 verify_torus_units19.py --gp gp --lean lean
lake env lean -j1 MiddleIncidence19.lean
~~~
