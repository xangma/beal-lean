# A class-group test for the exponent-19 rank calculation

**The strict ideal quotient has dimension $q=0$.** Its dual injects into the two-torsion of a torus class group of order one. Thus every nonprincipal two-torsion class fails the second norm, and there are zero eligible quartic fields over $F$. The degree-18 base field has class number one, so the first norm admits every order-two ideal class of the degree-54 field $E$. [Class-number certificate](TorusClass19.md) · [Nonprincipal classes and the second norm](RelativeClasses19.md) · [Quartic correspondence](#counting-the-strict-characters-by-quartic-fields)

## The quotient

Put $\Sigma=\{2,3,5,19\}$ and write $C_L=\mathrm{Cl}(\mathcal O_{L,\Sigma})$ for the ordinary ideal class group after inverting these primes. In the bitangent tower $E/F$ and marked-triple tower $I/R$, let $j_{L,L'}$ denote extension of ideals from $L$ to $L'$. Set

$$Q= C_E\big/\big(2C_E+j_{F,E}C_F+N_{I/E}j_{R,I}C_R\big),\qquad q=\dim_{\mathbf F_2}Q.$$

An unramified quadratic character of $E$ split at the real places and above $\Sigma$ is a character of $C_E$. For such characters corestriction to $F$ is dual to extension of ideals. Restriction to $I$ followed by corestriction to $R$ is dual to $N_{I/E}j_{R,I}$. Thus $Q^\vee$ is exactly the subgroup of $H^1(K,W)$ whose bitangent coordinates are everywhere unramified and split at all these places. This uses the global equality with the simultaneous kernel of both norms. [Global norm proof](MiddleIncidence19.md#the-global-cohomology-argument) · [Artin reciprocity and transfer, Milne, Chapter V §3](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Let $M=\operatorname{Sel}^{\lambda}(B)$, $m=\dim_{\mathbf F_2}M$, and $M_0$ its subgroup with zero $W$-localization above $\Sigma$. Away from $\Sigma$ the isogeny has good reduction in odd residue characteristic, so the Kummer subgroup consists of the unramified classes. Inertia acts trivially on $W$ and on the permutation module $P$. The injection $W\hookrightarrow P$ stays injective on homomorphisms from inertia, so unramified coordinates imply an unramified $W$-class there.

At 2, 3 and the place $\sqrt5\equiv-9\pmod{19}$, the map on local cohomology into bitangent coordinates is injective. The local group at 5 and the real local groups vanish. At the other place above 19 the kernel is an unramified line. Consequently $M_0$ is the kernel of the localization of $Q^\vee$ to that one line. In particular

$$\dim M_0=q-\epsilon,\quad \epsilon\in\{0,1\},\qquad \max(1,q)\le m\le q+12.$$

For the lower bound, the known class $\beta\in M$ is detected at 2 and is independent of $M_0$. The upper bound uses the local Kummer dimensions $8+2+1+1$. The reciprocity calculation sharpens these bounds to $m=q+2$ by determining the quotient of $M$ by $Q^\vee$. [Exact dimension](MiddleReciprocity19.md) · [Dyadic injectivity](DyadicMiddle19.md) · [Odd-place kernels](MiddleValuations19.md)

## Counting the strict characters by quartic fields

There are exactly $2^q-1$ isomorphism classes over $F$ of quartic fields $T$ satisfying the following conditions.

- The Galois closure over $F$ has group $S_4$, the cubic resolvent is $E/F$, and $|\Delta_T|=2^{96}3^{32}5^{36}19^{58}$.
- At every real place and every place above $2,3,5,19$, the local algebra is $F_v\times(E\otimes_F F_v)$.
- Let $M/E$ be the quadratic extension obtained by choosing one pair in a partition of the four roots into two pairs. Write $M=E(\sqrt\alpha)$. Then $N_{I/R}(\alpha)$ is a square in $R$, using the inclusion $E\hookrightarrow I$.

To prove the count, write $U$ for the even-sum subspace of $\mathbf F_2^3$. The permutation module on the three embeddings of $E/F$ is the direct sum of $U$ and the constant line. Shapiro’s lemma therefore identifies the quadratic characters of $E$ with trivial corestriction to $F$ with $H^1(F,U)$. The image on the three embeddings is $S_3$ since the cubic has discriminant squareclass $-19$ and $F$ has real places. Its order-three subgroup has zero invariants on $U$, so $H^1(S_3,U)=0$. A nonzero class restricts nontrivially to the cubic splitting field. The translation image is then the full irreducible module $U$. The resulting affine action on its four elements has group $U\rtimes S_3=S_4$. Conversely the four roots recover this affine action from their three partitions, and selecting one pair recovers the character under Shapiro. The cubic has no nontrivial $F$-automorphism, so specifying its identification with the resolvent adds no multiplicity. [Cohen and Thorne, Theorem 2.2, for the correspondence over $\mathbf Q$](https://link.springer.com/article/10.1007/s40993-015-0001-y) · [Cubic discriminant](QuarticNorm19.md)

The permutation representation on six pairs splits into the representation on three partitions and $\operatorname{Ind}_{E/F}\chi$. The latter is also the complement to the constants on the four vertices. Hence $\zeta_T=\zeta_F L_E(s,\chi)$ and $|\Delta_T|=|\Delta_F\Delta_E|\,N_{E/\mathbf Q}\mathfrak d_{M/E}$ by the conductor–discriminant formula. The displayed discriminant is exactly the unramified case. Locally a fixed vertex makes the cocycle a coboundary, so the displayed local algebra is equivalent to splitting of the quadratic character on all the coordinates there. It gives signature $(12,30)$ for $T$. The remaining norm condition imposes precisely the residual incidence relation defining $Q^\vee$. [Field discriminants](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Permutation-character identity](QuarticNorm19.md) · [Global norm conditions](MiddleIncidence19.md#the-global-cohomology-argument)

Every candidate also has $T\otimes_F F_v\simeq F_v\times(E\otimes_F F_v)$ at **each** finite place with $Nv\le4314$. Outside the exceptional primes its cocycle is unramified and takes values in $U/(g-1)U$ for cubic Frobenius $g$. A three-cycle has zero coinvariants. For a transposition the fixed coordinate detects the one-dimensional quotient, and for the identity all three coordinates detect it. Each fixed coordinate is a prime of $E$ of norm $Nv$, so the principal-ideal certificate makes its sign positive. This supplies local tests for an exhaustive quartic enumeration. The previously constructed pairing quartic has an extra factor $2^{24}$ in its discriminant and fails the first test. The enumeration at the required discriminant is open. [Principal ideals](NormUnits19.md) · [Pairing quartic](QuarticNorm19.md)

## Excluding the unit quartics

Let $U_E$ and $U_F$ be the ordinary unit groups. Their squareclass dimensions are 30 and 12 by the signatures $(6,24)$ and $(6,6)$. Inclusion from $F$ followed by norm back to $F$ is cubing, so the cubic norm on unit squareclasses is onto. Its 18-dimensional kernel gives $2^{18}-1=262{,}143$ distinct $S_4$ quartic fields by the correspondence above.

Thirty degree-one principal primes $P$ of $E$, all of norm at most 311, detect every unit squareclass. At a probe above $p$, use the quadratic residue of $a/p^{v_P(a)}$. Since $P$ is unramified of residue degree one, this defines a character of $E^\times/E^{\times2}$ and agrees with the ordinary residue symbol on units. Append the 30 symbols to the 614 valuation parities of the 700 principal divisors and 12 units in the existing certificate. The joint binary rank is 644. The integral divisor rows span $\mathbf Z^{614}$, so every combination with even valuations becomes an ordinary unit after division by a square. Those combinations realize all 30 residue words. Dirichlet's theorem then makes the residue map on unit squareclasses an isomorphism. An everywhere unramified quadratic character split at infinity is trivial on every principal prime by Artin reciprocity. This excludes all 262,143 fields. [Integral principal divisors](NormUnits19.md#principal-ideals) · [Probe list](../data/NormUnit19.json) · [PARI and Lean rank verifier](../scripts/verify_norm_units19.py)

This also finishes the $\Sigma$-unit family. Inverting $2,3,5,19$ gives squareclass dimensions 57 in $E$ and 24 in $F$, since there are 27 and 12 inverted primes, respectively. Cubing again proves surjectivity of the norm. Of the $2^{33}-1=8{,}589{,}934{,}591$ corresponding quartics, exactly $2^{18}-1$ come from ordinary units. Every other quadratic pair field ramifies at an inverted prime. Indeed, if the valuations of a $\Sigma$-unit are all even, the square root of its ideal is supported on the 27 principal primes and has a generator. Dividing by the square of that generator gives an ordinary unit. [Signatures and exceptional primes](CubicTower19.md#maximal-orders-and-primes-above-the-support)

In fact **each ordinary order-two ideal class gives exactly one unramified quadratic extension of $E$ split at infinity**. Include the trivial character and the identity ideal class. Write a character as $E(\sqrt\alpha)$, with $(\alpha)=\mathfrak a^2$, and send it to $[\mathfrak a]$. This is well-defined on squareclasses. Its kernel consists of unit squareclasses, which the probes just excluded. Artin reciprocity identifies its domain with $\operatorname{Hom}(\mathrm{Cl}(E),\{\pm1\})$, of the same order as $\mathrm{Cl}(E)[2]$. Hence it is bijective. To recover the character from $\mathfrak a$, choose a generator of $\mathfrak a^2$ and multiply by the unique unit squareclass making all 30 residue symbols positive. Surjectivity proves that this correction gives the unramified character. All the primes above $2,3,5,19$ are principal, so they split in it. [Kummer ideal-class sequence, Dummit and Voight §3](https://jvoight.github.io/articles/Dummit_Voight__2-Selmer_Group_and_Signatures_of_Units__PLMS_accepted_5_19_2018.pdf)

The map to ideal classes commutes with the cubic norm. Corestriction preserves being unramified and split at infinity. Over $F$ a unit defining such a character becomes an unramified unit character over $E$ and is therefore a square there, hence also in $F$ by odd degree. It follows that $N_{E/F}(\alpha)$ is a square exactly when $N_{E/F}[\mathfrak a]=1$. An order-two class in this kernel cannot be extended from $F$. Indeed, if $[\mathfrak a]=j(c)$ then $c^3=N[\mathfrak a]=1$, incompatible with $j(c)$ having order two. The residual norm also requires $N_{I/R}(\mathfrak a\mathcal O_I)$ to be principal, by taking ideals in $N_{I/R}(\alpha)\in R^{\times2}$. The square test on the corrected $\alpha$ imposes the full residual condition. The class number of $F$ is one, so before the second test there are exactly $2^{r_E}-1$ quartics, where $r_E=\dim_{\mathbf F_2}\mathrm{Cl}(E)[2]$. [Base class number](RelativeClasses19.md#class-number-one-for-the-base) · [Exact tests on a radicand](MiddleIncidence19.md)

## Bounding the remaining radicands

Put $H_1(h)=\sum_\sigma|\sigma h|$ and $T_2(h)=\sum_\sigma|\sigma h|^2$, counting all 54 embeddings. **Every surviving squareclass has an integral representative $h$ with $86.4<H_1(h)<795.692$.** The upper bound covers all squareclasses with $(\alpha)=\mathfrak a^2$. Embed the lattice $\mathfrak a^{-1}$ with squared length $\sum_\sigma|\sigma\alpha|\,|\sigma x|^2$. Its covolume is $\sqrt{|\Delta_E|}$, since the ordinary Minkowski metric counts each complex place twice and $N(\mathfrak a^{-1})\sqrt{|N\alpha|}=1$. A shortest nonzero vector $x$ gives $h=\alpha x^2\in\mathcal O_E$. Blichfeldt's bound for the Hermite constant gives

$$H_1(h)\le\gamma_{54}|\Delta_E|^{1/54}
  \le \frac{2}{\pi}(28!)^{1/27}|\Delta_E|^{1/54}<795.692,
  \qquad |\Delta_E|=2^{72}3^{24}5^{27}19^{44}.$$

For $(h)=\mathfrak b^2$, the arithmetic–geometric mean inequality gives $N\mathfrak b\le (H_1(h)/54)^{27}<3.52\cdot10^{31}$. Remove principal prime factors of $\mathfrak b$ to represent the same class by an ideal with at most eight prime factors, counted with multiplicity. Each remaining factor has norm greater than 4,314, and $4314^9>3.52\cdot10^{31}$. This second representative preserves the norm bound. [Blichfeldt's inequality, equation (2)](https://www.cs.mcgill.ca/~chang/pub/WenCW19.pdf) · [Field discriminant](CubicTower19.md#maximal-orders-and-primes-above-the-support)

Only primes of relative degree one are needed. Every prime of $F$ is principal, so an inert prime of $E/F$ is principal. For splitting type $(1,2)$ the two primes multiply to a principal ideal. Replace the degree-two prime by the inverse class of the degree-one prime, which has smaller norm. All ramified primes were already removed. Thus each candidate class is a signed sum of at most eight relative degree-one prime classes, with the product of their norms below the same cap. [Base class number](RelativeClasses19.md#class-number-one-for-the-base)

For the lower bound, exact enumeration finds **21 elements up to sign** in $\mathcal O_E$ with $T_2(h)\le400$. Ten, including zero, lie in $F$. There $N_{E/F}h=h^3$, so a nonzero $h$ with square norm is already a square. Each of the other eleven has both positive and negative real embeddings, excluding both signs. The verifier changes the certified integral basis by a unimodular matrix, encloses the embedding Gram matrix with complex balls, and bounds it below by a rational triangular form using exact positive-definiteness. Integer recursion visits 1,265,901,072 nodes. Each output is checked against the true $T_2$ bound, the rational span of $F$ and the real embeddings. [Lattice certificate](../data/HunterLattice19.json) · [Interval and field verification](../scripts/verify_hunter_lattice19.py) · [Integer enumeration](../scripts/verify_hunter_lattice19.cpp)

For a survivor, $\mathfrak b$ is nonprincipal, so $|Nh|=(N\mathfrak b)^2>4314^2$. Suppose $H_1(h)\le S=86.4$. Put $b=1.3$, $t=12.5$, $r_\sigma=|\sigma h|/b$, and $f(r)=r-1-\log r$. Then

$$\sum_\sigma f(r_\sigma)<S/b-54-2\log4314+54\log b<f(1+t).$$

All terms are nonnegative, so $r_\sigma<1+t$. The quotient $f(r)/(r-1)^2=\int_0^1u/(1+u(r-1))\,du$ is decreasing, with its continuous value at 1. Hence $\sum_\sigma(r_\sigma-1)^2<t^2$ and $T_2(h)<2bS-54b^2+(bt)^2=397.4425<400$. The enumeration excludes that possibility.

Even after requiring total positivity and discarding $F$, there are **more than $7\cdot10^{19}$ integral elements with $H_1<795$** before the norm tests. To see this, take $[0,2)^6$ in the real coordinates and $2\sum_{j=1}^{24}|z_j|\le337.5$ at the complex places. Averaging over translates gives a translate containing at least its volume divided by the lattice covolume, namely $2^6\pi^{24}(337.5)^{48}/(48!\sqrt{|\Delta_E|})$ lattice points. Fix one such point $x_0$. Each $2+x-x_0$ is integral, totally positive and has $H_1<108+12+675=795$. At most $9^{18}$ of these elements belong to $F$. Indeed, a nonzero difference $d$ between two in $F$ has six real moduli below 2 and the sum of its six complex moduli is at most $675/6$, because each complex place of $F$ occurs three times in $E$. Hence $|N_{F/\mathbf Q}d|<2^6(75/4)^{12}<9^{18}$, so these elements are distinct modulo $9\mathcal O_F$. The lower bound counts elements before the square-ideal and norm conditions. The torus calculation excludes every nonprincipal candidate after the second norm is imposed. [Torus class number](TorusClass19.md) [Blichfeldt’s lattice-point principle](https://doi.org/10.1090/S0002-9947-1914-1500976-6)

~~~sh
uv run --python 3.12 verify_norm_units19.py --gp gp --lean lean
uv run --python 3.12 verify_hunter_lattice19.py
~~~

## The full-rank principal-ideal certificate

Let $\mathcal P$ be all prime ideals $P$ outside $\Sigma$ with $NP\le4314$. For each rational prime $p\le4314$ outside $\Sigma$, PARI decomposes $p$ in the certified maximal order of $E$, keeping precisely those residue degrees $f$ with $p^f\le4314$. This gives $|\mathcal P|=587$, including primes where the defining polynomial has repeated factors modulo $p$. [Compact field](MiddleIncidence19.md) · [Maximal orders](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [PARI verification](../scripts/verify_strict_class_span19.gp)

The certificate stores 587 nonzero integral elements $a_i$ in a common basis with first vector 1. Its reference matrix $D$ represents multiplication by the compact generator $\xi$, one column per basis element. To interpret it in PARI’s basis, form $P(D)=[e_1,De_1,\ldots,D^{53}e_1]$ and the same matrix $P(D')$ for PARI’s multiplication matrix $D'$. Both matrices express the powers of $\xi$ in the respective bases. The verifier checks the characteristic polynomial and verifies that $P(D')P(D)^{-1}$ is integral with determinant $\pm1$. This makes the elements independent of PARI’s choice of integral basis. [Field elements and basis](../data/StrictClassSpan19.json)

For each $a_i$, remove the rational prime factors in $\Sigma$ from its absolute norm. At every remaining factor $p$, the verifier computes $v_P(a_i)$ for all $P\in\mathcal P$ above $p$ and checks

$$\sum_{P\in\mathcal P,\ P\mid p} f(P/p)\, v_P(a_i)=v_p(|N_{E/\mathbb Q}a_i|).$$

Integrality makes all valuations nonnegative, so the equality accounts for the entire ideal outside $\Sigma$. Let $A_{iP}=v_P(a_i)\bmod2$. Each row gives $\sum_P A_{iP}[P]=0$ in $C_E/2C_E$. The verifier constructs a binary matrix $B$ and Lean’s kernel checks that $AB=I_{587}$. Since $A$ is square, its rows span the entire coordinate space and each $[P]$ is zero. This proves the asserted vanishing using principal ideals alone. Under the generation theorem, the image of these classes is all of $Q$, so $q=0$. [PARI and Lean driver](../scripts/verify_strict_class_span19.py) · [The 416 generators](ClassGenerators19.md)

Run the following from the repository root with PARI/GP and the pinned Lean toolchain on the path. The driver accepts `--gp` and `--lean` for explicit executable paths.

```sh
python3 -B verify_strict_class_span19.py
```

## The ambient squareclass space

The finite zero test applies to every nontrivial quadratic character of $C_E$. Assuming zero-freeness in its stated rectangle for this larger family, the entire finite group $C_E$ has odd order. Under that hypothesis, every $a\in E^\times$ with even valuations outside $\Sigma$ is an $S$-unit times a square. Indeed its ideal outside $\Sigma$ is $\mathfrak a^2$, and $[\mathfrak a]\in C_E[2]=0$. Dirichlet’s $S$-unit theorem then gives dimension $6+24+27=57$ for this space modulo squares, using six real places, 24 complex pairs and 27 inverted primes. These 57 dimensions precede the two norm tests and the local Selmer conditions. [Hecke zero test](StrictZeros19.md) · [Places above the support](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Selmer conditions](MiddleValuations19.md)

## Computing the ideal relations

For a rational prime $p$ where the compact point and both compact trace polynomials are separable, factor them modulo $p$. A degree-$d$ trace factor defines a prime $\mathfrak r$ and a cubic in its residue field. If a point factor $g$ of degree $e$ has greatest common divisor of degree $k$ with that cubic, its ideal exponent in the pushed-forward relation is $dk/e$. Indeed each of the $d$ conjugate triples contains $k$ points from the orbit of $g$, and each of its $e$ conjugate points occurs equally often. The nine spread triples give extension of ideals from $F$, and the 36 residual triples give $N_{I/E}j_{R,I}$. This computation only needs finite fields. [Compact cubic equations](MiddleIncidence19.md#equations-and-verification) · [Verifier and relation export](../scripts/verify_class_relations19.py)

At 23 there are three degree-two and six degree-eight primes of $E$. Every character in $Q^\vee$ is trivial on all six octic primes, and its values on the three quadratic primes have even parity. At 73 it is trivial on all five primes. Lean checks the four possible sign patterns at 23 from the 15 verified relations. [Lean certificate](../lean/MiddleIncidence19.lean)

At norm bound 4,314 the separable models cover 534 prime ideals at 189 rational primes outside $\Sigma$. On these columns the cubic relations alone have binary rank 81. Both norm maps together give rank 148 after eliminating primes of higher norm. A separate explicit-formula argument shows that the 416 sampled primes of norm at most 3,500 generate $Q$ under GRH for its nontrivial quadratic Hecke characters. The averaged explicit formula gives $q\le17$ under that assumption and $q\le11$ when GRH is also assumed for $\zeta_E$. [Generator certificate](ClassGenerators19.md) · [Dimension bound](ClassAverage19.md)

## Principal ideal relations

Eleven integral elements supply eleven further independent relations across rational primes. Each element is encoded as $G(\xi)/f'(\xi)$, where $f$ is the compact defining polynomial and $G$ is the stored integer polynomial in ascending coefficient order. PARI verifies integrality in the certified maximal order. It factors the absolute norm and computes the valuation at every prime above each factor outside $\Sigma$. The residue-degree-weighted valuations recover the exponent in the absolute norm. Every resulting parity row vanishes on characters of $Q$, since the ideal is principal. [Field elements](../data/Principal19.json) · [Arithmetic verifier](../scripts/verify_bitangent19_arithmetic.gp)

For example, let $P_{p,a}=(p,\xi+a)$ at a simple linear factor $X+a$ of $f\bmod p$. One witness gives the following relation in $Q$.

$$[P_{109,72}]+[P_{229,45}]+[P_{619,459}]+[P_{881,184}]+[P_{991,715}]+[P_{1669,1598}]=0.$$

Its absolute norm is $2^8\,3^2\,19\cdot109\cdot229\cdot619\cdot881\cdot991\cdot1181^2\cdot1669$. The prime $P_{1181,818}$ occurs twice and the primes above $2,3,19$ are inverted.

With these eleven witnesses, the combined matrix has 534 sampled columns and ten additional prime ideals occurring in the principal factorizations. Its rank is 159. Eliminating the ten additional columns leaves 151 independent relations on the original 534 primes, with 113 supported on the 416-column subset.

```sh
uv run --python 3.12 verify_class_relations19.py --output /tmp/beal19-relations.json
python3 -B verify_principal19.py /tmp/beal19-relations.json
```

The second command uses PARI/GP. At the separable sample primes it identifies each ideal by the residue polynomial of $\xi$. Other primes are identified within the same decomposition throughout the verification. Their ordering does not affect any reported rank.
