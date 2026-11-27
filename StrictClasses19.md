# A class-group test for the exponent-19 rank calculation

**The strict ideal quotient has dimension $q=0$ under GRH for the Hecke $L$-functions of its nontrivial characters.** Unconditionally, 587 explicit principal ideals prove that every prime ideal of the bitangent field $E$ of norm at most 4,314 outside $2,3,5,19$ has zero image in the ordinary $S$-class group modulo 2. These include all 416 conditional generators of $Q$. A finite count of quartic fields characterizes $2^q-1$. Determining this count remains open. [Full-rank certificate](#the-full-rank-principal-ideal-certificate) · [Generation theorem](ClassGenerators19.md) · [Finite zero-free condition](StrictZeros19.md)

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

## The full-rank principal-ideal certificate

Let $\mathcal P$ be all prime ideals $P$ outside $\Sigma$ with $NP\le4314$. For each rational prime $p\le4314$ outside $\Sigma$, PARI decomposes $p$ in the certified maximal order of $E$, keeping precisely those residue degrees $f$ with $p^f\le4314$. This gives $|\mathcal P|=587$, including primes where the defining polynomial has repeated factors modulo $p$. [Compact field](MiddleIncidence19.md) · [Maximal orders](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [PARI verification](verify_strict_class_span19.gp)

The certificate stores 587 nonzero integral elements $a_i$ in a common basis with first vector 1. Its reference matrix $D$ represents multiplication by the compact generator $\xi$, one column per basis element. To interpret it in PARI’s basis, form $P(D)=[e_1,De_1,\ldots,D^{53}e_1]$ and the same matrix $P(D')$ for PARI’s multiplication matrix $D'$. Both matrices express the powers of $\xi$ in the respective bases. The verifier checks the characteristic polynomial and verifies that $P(D')P(D)^{-1}$ is integral with determinant $\pm1$. This makes the elements independent of PARI’s choice of integral basis. [Field elements and basis](StrictClassSpan19.json)

For each $a_i$, remove the rational prime factors in $\Sigma$ from its absolute norm. At every remaining factor $p$, the verifier computes $v_P(a_i)$ for all $P\in\mathcal P$ above $p$ and checks

$$\sum_{P\in\mathcal P,\ P\mid p} f(P/p)\, v_P(a_i)=v_p(|N_{E/\mathbb Q}a_i|).$$

Integrality makes all valuations nonnegative, so the equality accounts for the entire ideal outside $\Sigma$. Let $A_{iP}=v_P(a_i)\bmod2$. Each row gives $\sum_P A_{iP}[P]=0$ in $C_E/2C_E$. The verifier constructs a binary matrix $B$ and Lean’s kernel checks that $AB=I_{587}$. Since $A$ is square, its rows span the entire coordinate space and each $[P]$ is zero. This proves the asserted vanishing using principal ideals alone. Under the generation theorem, the image of these classes is all of $Q$, so $q=0$. [PARI and Lean driver](verify_strict_class_span19.py) · [The 416 generators](ClassGenerators19.md)

Run the following from the repository root with PARI/GP and the pinned Lean toolchain on the path. The driver accepts `--gp` and `--lean` for explicit executable paths.

```sh
python3 -B verify_strict_class_span19.py
```

## The ambient squareclass space

The finite zero test applies to every nontrivial quadratic character of $C_E$. Assuming zero-freeness in its stated rectangle for this larger family, the entire finite group $C_E$ has odd order. Under that hypothesis, every $a\in E^\times$ with even valuations outside $\Sigma$ is an $S$-unit times a square. Indeed its ideal outside $\Sigma$ is $\mathfrak a^2$, and $[\mathfrak a]\in C_E[2]=0$. Dirichlet’s $S$-unit theorem then gives dimension $6+24+27=57$ for this space modulo squares, using six real places, 24 complex pairs and 27 inverted primes. These 57 dimensions precede the two norm tests and the local Selmer conditions. [Hecke zero test](StrictZeros19.md) · [Places above the support](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Selmer conditions](MiddleValuations19.md)

## Computing the ideal relations

For a rational prime $p$ where the compact point and both compact trace polynomials are separable, factor them modulo $p$. A degree-$d$ trace factor defines a prime $\mathfrak r$ and a cubic in its residue field. If a point factor $g$ of degree $e$ has greatest common divisor of degree $k$ with that cubic, its ideal exponent in the pushed-forward relation is $dk/e$. Indeed each of the $d$ conjugate triples contains $k$ points from the orbit of $g$, and each of its $e$ conjugate points occurs equally often. The nine spread triples give extension of ideals from $F$, and the 36 residual triples give $N_{I/E}j_{R,I}$. This computation only needs finite fields. [Compact cubic equations](MiddleIncidence19.md#equations-and-verification) · [Verifier and relation export](verify_class_relations19.py)

At 23 there are three degree-two and six degree-eight primes of $E$. Every character in $Q^\vee$ is trivial on all six octic primes, and its values on the three quadratic primes have even parity. At 73 it is trivial on all five primes. Lean checks the four possible sign patterns at 23 from the 15 verified relations. [Lean certificate](MiddleIncidence19.lean)

At norm bound 4,314 the separable models cover 534 prime ideals at 189 rational primes outside $\Sigma$. On these columns the cubic relations alone have binary rank 81. Both norm maps together give rank 148 after eliminating primes of higher norm. A separate explicit-formula argument shows that the 416 sampled primes of norm at most 3,500 generate $Q$ under GRH for its nontrivial quadratic Hecke characters. The averaged explicit formula gives $q\le17$ under that assumption and $q\le11$ when GRH is also assumed for $\zeta_E$. [Generator certificate](ClassGenerators19.md) · [Dimension bound](ClassAverage19.md)

## Principal ideal relations

Eleven integral elements supply eleven further independent relations across rational primes. Each element is encoded as $G(\xi)/f'(\xi)$, where $f$ is the compact defining polynomial and $G$ is the stored integer polynomial in ascending coefficient order. PARI verifies integrality in the certified maximal order. It factors the absolute norm and computes the valuation at every prime above each factor outside $\Sigma$. The residue-degree-weighted valuations recover the exponent in the absolute norm. Every resulting parity row vanishes on characters of $Q$, since the ideal is principal. [Field elements](Principal19.json) · [Arithmetic verifier](verify_bitangent19_arithmetic.gp)

For example, let $P_{p,a}=(p,\xi+a)$ at a simple linear factor $X+a$ of $f\bmod p$. One witness gives the following relation in $Q$.

$$[P_{109,72}]+[P_{229,45}]+[P_{619,459}]+[P_{881,184}]+[P_{991,715}]+[P_{1669,1598}]=0.$$

Its absolute norm is $2^8\,3^2\,19\cdot109\cdot229\cdot619\cdot881\cdot991\cdot1181^2\cdot1669$. The prime $P_{1181,818}$ occurs twice and the primes above $2,3,19$ are inverted.

With these eleven witnesses, the combined matrix has 534 sampled columns and ten additional prime ideals occurring in the principal factorizations. Its rank is 159. Eliminating the ten additional columns leaves 151 independent relations on the original 534 primes, with 113 supported on the 416-column subset.

```sh
uv run --python 3.12 verify_class_relations19.py --output /tmp/beal19-relations.json
python3 -B verify_principal19.py /tmp/beal19-relations.json
```

The second command uses PARI/GP. At the separable sample primes it identifies each ideal by the residue polynomial of $\xi$. Other primes are identified within the same decomposition throughout the verification. Their ordering does not affect any reported rank.
