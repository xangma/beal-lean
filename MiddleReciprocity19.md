# The middle Selmer dimension at exponent 19

Let $K=\mathbf Q(\sqrt5)$, let $J$ be the level-19 genus-four Jacobian, and put $M=\operatorname{Sel}^{\lambda}(B)$ for the middle polarization of $B=J/\langle T\rangle$. Let $Q$ be the strict ideal quotient of the bitangent field $E$ and $q=\dim_{\mathbf F_2}Q$. Then **unconditionally**
$$\boxed{\dim_{\mathbf F_2}M=q+2.}$$
The quotient $M/Q^\vee$ is distinguished by two Frobenius values. If the Hecke $L$-functions of its nontrivial characters have no zeros in $5/8<\operatorname{Re}s<1$, $|\operatorname{Im}s|<110$, the strict-class certificate gives $q=0$ and $M$ has dimension exactly two. GRH for those characters suffices. [Strict ideal quotient](StrictClasses19.md) · [Finite zero-free condition](StrictZeros19.md)

Write $\beta$ for the boundary class. There is a unique coset $\eta\bmod Q^\vee$ with the following values. A plus sign means split and a minus sign means nonsplit. The prime labels use the compact generator $\xi$ and give the factor of its equation modulo the rational prime.

| Class | $23,\ X^2+6X+11$ | $23,\ X^2+8X+17$ | $23,\ X^2+8X+19$ | $71,\ X+56$ |
|---|---:|---:|---:|---:|
| $\beta$ | $+$ | $+$ | $+$ | $-$ |
| $\eta$ | $-$ | $+$ | $-$ | $+$ |

In particular, $M/Q^\vee$ maps isomorphically to $\mathbf F_2^2$ by the first and last columns. At 2, with the rotation specified by $\sqrt{-19}=\sqrt5\,v$ and $v=1\bmod4$, the normalized class is the rotated boundary times $-1$ at the two octics with $\xi=0,\phi$ in the residue field. The two directions also differ at 3. The boundary is locally zero there, while $\eta$ gives the nonsquare unit in four of the six relative degree-four factors. Their images at 2 are independent as well. In particular the global middle characters are split at all primes over 19 and their finite conductors divide $4\mathcal O_E$. [Dyadic conductor bound](MiddleValuations19.md#a-finite-modulus-for-the-remaining-characters)

## Principal divisors and the 93 local signs

Set $W=T^\perp/\langle T\rangle$ inside the filtration of $J[2]$. Put $S=\{2,3,5,19\}$, and let $A\subset H^1(K,W)$ consist of the classes unramified outside $S$. At every finite place outside $S$ this is the usual good-reduction Kummer condition. The global coordinate map injects $H^1(K,W)$ into the quadratic characters of $E$ and identifies its image with the common kernel of two norm maps. All such characters split over 5 and at the real places. Over 3 their restrictions to $E$ are unramified even for ramified $W$-classes. [Both norm maps](MiddleIncidence19.md) · [Local coordinate maps](MiddleValuations19.md)

At the six dyadic primes take all local quadratic characters. Their total dimension is $\sum_{P\mid2}([E_P:\mathbf Q_2]+2)=66$. Over 3 retain one Frobenius bit at each of nine primes. Over 19 retain two bits per prime, the value on a uniformizer and the value on a nonsquare residue unit. Throughout the calculation a bit of one means character value $-1$. These $66+9+18=93$ bits describe the visible exceptional localizations.

For each of the 587 existing integral witnesses $a_i$, every exterior prime divisor lies among the 587 primes $P$ outside $S$ of norm at most 4,314. Let $D_{iP}=v_P(a_i)\bmod2$. Put $h_P=\chi_P(\operatorname{Frob}_P)$ in bit notation. Hilbert reciprocity for the global character $\chi$ says
$$\sum_{P\notin S} D_{iP}h_P=\sum_{P\mid 2,3,19}\chi_P(a_i).$$
Write the right side as $L_i x$ in the 93 unknown bits $x$. The matrix $D$ is invertible. It follows that the values at all 587 exterior primes are determined by $x$, namely $h=D^{-1}Lx$. [Principal ideal certificate](StrictClasses19.md#the-full-rank-principal-ideal-certificate) · [Quadratic reciprocity via the global Artin map, Milne, Chapter V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

At each good separable prime the two norm identities impose relations on $h$. Local corestriction of an unramified character evaluates on the extended prime ideal. For the marked-triple norm, first extend that ideal to the incidence field and take its ideal norm back to $E$. This gives precisely the same exponents as for the strict characters, since the characters in $A$ are unramified at these good primes. The 148 previously verified relations supported on the sample give a matrix $N$ on the 587 columns. Define $C=\ker(ND^{-1}L)$ inside the 93-dimensional space. Every class of $A$ has visible profile in $C$. [Good-prime relations and their elimination](StrictClasses19.md#computing-the-ideal-relations)

The exact matrix calculations give the following dimensions. The second and third rows use the eight independent dyadic Kummer generators as coordinates.

| Conditions on the visible coordinates | Ambient dimension | Rank of equations | Kernel dimension |
|---|---:|---:|---:|
| Reciprocity and the two good-prime norms | 93 | 81 | 12 |
| Also require the dyadic Kummer image | 35 | 30 | 5 |
| Also require the Kummer condition at 3 | 35 | 32 | 3 |
| Also require both Kummer conditions at 19 | 35 | 33 | 2 |

At 3 the local Kummer subgroup is the unramified subgroup of $H^1(K_3,W)$. The three rational bitangent factors over $K_3$ detect its quotient, so the third row sets their three Frobenius bits to zero. The kernel in the second row has a member with nonzero visible localization at $19^+$, the place $\sqrt5\equiv9$. The kernel in the third row has zero visible localization at $19^+$ throughout. Its projection at $19^-$ is a single line. [Dyadic Kummer basis](DyadicMiddle19.md) · [Reduction and Kummer image at 3](Middle3Reduction19.md)

The nonzero character on that line is ramified at both degree-six factors with $\xi\equiv8$, and takes value $+1$ on the uniformizer $\xi-8$ in both. It is unramified and nonsplit at the factor with $\xi\equiv6$, and split at the factors with residues 4 and 12. The actual nonzero Kummer class at $19^-$ is obtained by lifting the contact divisor $H$. Its squareclass at both ramified factors is $\xi-8$, so its value on that uniformizer is $-1$. The two lines intersect in zero. At $19^+$ the actual Kummer group is exactly the kernel of the coordinate map. Therefore every profile in the third row satisfies the positive condition, and the negative condition removes exactly one dimension. [Positive-place reduction graph](Middle19Plus.md) · [Negative-place divisor evaluation](Middle19Minus.md)

## Why the two remaining profiles are attained globally

Let $U=\bigoplus_{v=2,3,19^+,19^-}H^1(K_v,W)$ and $G=\operatorname{loc}(A)\subset U$. The four summands have dimensions $16,4,2,2$. The Weil pairing makes $W$ self-dual. For the relaxed conditions at these four places and the unramified self-dual conditions elsewhere, Poitou–Tate duality gives $G=G^\perp$ under the sum of the local Tate pairings. Indeed the annihilator of the relaxed localization image is the localization of global dual classes satisfying the orthogonal conditions outside these four places, which are the same conditions defining $A$. Thus $\dim G=12$. [Local dimensions](SelmerLift19.md#the-local-middle-conditions) · [Poitou–Tate, Milne I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf)

Let $P:U\to\mathbf F_2^{93}$ be the visible coordinate map. Its kernel is a single line $D_+$ supported at $19^+$, namely the unramified subgroup there. We know $P(G)\subset C$ and $\dim C=12$. If $G\cap D_+=0$, the dimensions give $P(G)=C$. If $D_+\subset G$, then $\dim P(G)=11$. The unramified line pairs with itself to zero because the cup product inflates from the finite residue field, of cohomological dimension one. Its annihilator in the two-dimensional local group is therefore itself. Orthogonality to $D_+$ forces every element of $P(G)$ to vanish at $19^+$. The second row of the table supplies an element of $C$ nonzero there, so the subspace $C^{+0}$ with that component zero has dimension at most 11 in this case. Hence $P(G)=C^{+0}$. In either case **every member of $C^{+0}$ occurs globally**. [Local kernel calculations](MiddleValuations19.md) · [Dyadic injectivity](DyadicMiddle19.md)

In particular all four surviving profiles occur. For every such global lift, its local $W$-classes at 2, 3 and $19^-$ satisfy the Kummer conditions by injectivity of the coordinate maps at those places. Its localization at $19^+$ lies in $D_+=M_{19^+}$. These lifts belong to $M$. The kernel of the visible map on $M$ consists precisely of the unramified characters in both norm kernels split at every prime over $S$ and every real place. Conversely each such character gives a global $W$-class by the two-norm theorem, unramified outside $S$ by injectivity on inertia there. Its exceptional localizations satisfy the same Kummer conditions. This identifies the kernel with $Q^\vee$ and proves the dimension formula. The displayed Frobenius values follow by applying $D^{-1}L$ to the two surviving directions and choosing the representative modulo $\beta$ split at the linear prime above 71.

## Arithmetic and kernel checks

At a dyadic prime of ramification index $e$, let $t$ be PARI's fixed anti-uniformizer. Write a field element $a$ in coordinates consisting of $v_P(a)\bmod2$ and the unit logarithms of $a t^{v_P(a)}$ modulo $P^{2e+1}$, reduced modulo two. Hensel's lemma makes these squareclass coordinates. PARI computes the full unit group and checks that its number of even cyclic factors is $1+e f$, where $f$ is the absolute residue degree. At odd primes use the same multiplicative unit-part convention. In particular, for $P\mid19$ with $v_P(\xi-8)=1$ the value on $\xi-8$ includes both the uniformizer bit and the bit from its unit part. [PARI number-field arithmetic](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#nfeltval)

For each of the eight dyadic generators the verifier computes its Hilbert character on these coordinates. For a unit $b$ it lifts a square root digit by digit over the residue field $\mathbf F_4$. A quadratic defect greater than $2e$ gives a square, and defect exactly $2e$ gives the nontrivial unramified character by reduction of the quadratic Artin–Schreier equation. For odd defect $m<2e$ with $v(b-a^2)=m$, put $z=(a+\sqrt b)t^{(m-1)/2}$. Its norm has valuation one. The verifier takes the squareclass words of $N(z)$ and $N(1+c z^j)$ for $c=1,\phi$ and $1\le j\le4e$. The trace and norm recurrences are evaluated modulo $P^{2e+1}$ for the unit norms. Their checked span has codimension one. The norm subgroup of a quadratic local extension has index two, so its unique nonzero annihilator is the Hilbert character. The dyadic rotation of $\beta$ uses the existing Hensel error bound at each prime. [Dyadic rotation](DyadicMiddle19.md#squareclass-in-field-coordinates) · [PARI verifier](verify_middle19_reciprocity.gp)

Python supplies the finite-field norm relations, prime matching and the proposed substitutions and kernel vectors. Lean checks $DD^{-1}=I$, $D(D^{-1}L)=L$, the ranks in the first three rows, the projected line and its two-dimensional kernel in the last row, and both Frobenius patterns. The field arithmetic and the geometric and duality arguments are separate parts of the proof. The following command regenerates the field data and runs the kernel checks using the pinned Lean version. The individual local proofs above each have their own reproduction command. [Driver](verify_middle19_reciprocity.py) · [Lean checks](MiddleReciprocity19.lean)

```sh
uv run --python 3.12 verify_middle19_reciprocity.py --gp gp --lean /opt/lean/bin/lean
```

## The remaining pairing can be evaluated at 2

The full descent has $\dim\operatorname{Sel}_2(J/K)=q+5-2r$, where $r$ is the rank of the single Cassels–Tate row $P_1(\kappa,-)$. Its value on $\beta$ vanishes because $\beta$ lifts through the dual isogeny. If $q=0$, the entry on the class $\eta$ in the table is the only one needed. Value $1/2$ gives full 2-Selmer dimension three and Mordell–Weil rank two, excluding this exponent-19 branch. Value zero gives full 2-Selmer dimension five and leaves the rank undecided. [Scalar class and pairing formula](SelmerLift19.md) · [Rank obstruction for a Beal solution](CuspLog19.md)

Assume $q=0$. Let $S_K$ consist of the infinite places and the primes of $K$ above $S$, and let $G_{K,S}$ be the Galois group of the maximal extension unramified outside $S_K$. There is a global lift of $\kappa$ to $H^1(G_{K,S},J[2]/\langle T\rangle)$ satisfying the local Kummer conditions at every place away from 2. Here a lift uses the sequence
$$0\longrightarrow W\longrightarrow J[2]/\langle T\rangle\longrightarrow\mathbf F_2\longrightarrow0.$$
To see this, the obstruction in $H^2(G_{K,S},W)$ vanishes locally at $S_K$. At each such place a local scalar Kummer representative lifts by the composed isogeny $b\lambda$. Poitou–Tate identifies the kernel of localization in degree two with the dual of the kernel in degree one for the self-dual $W$. That degree-one kernel embeds in $Q^\vee$, so vanishes. This gives an initial lift unramified outside $S_K$. At good odd places unramified classes satisfy the isogeny Kummer condition. [Scalar lifts](SelmerLift19.md#the-pairing-that-decides-selmer-liftability) · [Poitou–Tate, Milne I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf)

Let $U_o$ be the sum of the local $W$-cohomology groups at $3,19^+,19^-$, and $M_o$ the sum of their Kummer subgroups. Exact local isogeny sequences express the defects of the initial lift at those places as a tuple in $U_o/M_o$. The freedom to change the global lift includes the image of $G$ in this quotient. Its annihilator in $M_o$, under local duality, is
$$G^\perp\cap(0\oplus M_o)=G\cap(0\oplus M_o).$$
An element of this intersection comes from a class of $M$ vanishing at 2. The verified dyadic projections of $\beta,\eta$ are independent, and under $q=0$ they form a basis of $M$. Thus the intersection is zero. The map $G\to U_o/M_o$ is surjective, so one can correct all odd-place defects at once. The local $W$-groups at 5 and the real places already vanish.

For such a global lift $x$, take $x_2=\delta_{b\lambda}([P-O])$ using the existing Hensel point with scalar value $1+4\phi$. This equals $\kappa_2$ in squareclasses. Represent the difference $x|_2-x_2$ by $d_2\in H^1(K_2,W)$. The remaining entry is
$$P_1(\kappa,\eta)=\operatorname{inv}_2(d_2\cup_W\eta_2).$$
An odd-place Kummer correction pairs trivially with the local middle Selmer class, and two unramified classes have zero invariant at every good odd place. The local point comes from the simple root $Y=1$ of the reduced dyadic fibre. [Dyadic scalar representative](Descent19.md#an-explicit-fourth-candidate-for-the-full-descent)

Concretely, choose $e\in J[2]/\langle T\rangle$ above $1\in\mathbf F_2$. The boundary $b_\sigma=\sigma e-e$ represents $\beta$. Writing $x_\sigma=c_\sigma+\kappa(\sigma)e$ gives the equation
$$c_{\sigma\tau}=c_\sigma+\sigma c_\tau+\kappa(\tau)b_\sigma,\qquad c_\sigma\in W.$$
The scalar transfer now identifies this equation with three squareclass norm tests, with explicit odd-place restrictions. Its dyadic reference sign is $-1$. The global factor remains open. [Scalar transfer and reference evaluation](ScalarTransfer19.md) [Cassels–Tate cochain formula, Morgan–Smith, Definition 3.2](https://arxiv.org/pdf/2103.08530)
