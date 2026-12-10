# A cubic extension for the degree-27 bitangent field

The field $E/K$ of the 27 bitangents contains an explicit field $F/K$ of degree nine, where $K=\mathbb Q(\sqrt5)$ and $[E:F]=3$. Its nine cubic fibres are **syzygetic triples**. Every middle descent class $c\in H^1(K,T^\perp/\langle T\rangle)$ therefore satisfies

$$N_{E/F}(c)=1\quad\text{in }F^\times/F^{\times2}.$$

For ordinary units this lowers the dimension of the norm-square candidate space from **28 to 18**. The remaining finite-place valuations, ideal classes, and local Kummer conditions enter the Selmer calculation separately. [Tower coefficients](../data/CubicTower19.json) · [Exact verifier](../scripts/verify_bitangent19_tower.py)

## Field equations

The data give $f,a,b\in\mathcal O_K[Z]$ of degrees $9,8,8$ in the basis $1,\phi=(1+\sqrt5)/2$, with coefficients in increasing degree. Put $F=K[z]/(f(z))$. Over $F$, the previously certified integral bitangent generator $\theta$ satisfies

$$\theta^3-z\theta^2+\frac{a(z)}{f'(z)}\theta-\frac{b(z)}{f'(z)}=0.$$

To verify the inclusion, write $M$ for the original monic polynomial of $\theta$, put $H(Z,X)=f'(Z)(X^3-ZX^2)+a(Z)X-b(Z)$, and $D=\operatorname{Res}(f,f')$. The verifier checks the exact identity

$$\operatorname{Res}_{Z}(f(Z),H(Z,X))=D\,M(X),\qquad D\ne0.$$

Both sides have degree at most 27, so equality at $X=0,\ldots,27$ suffices. The rational norm of $f$ is irreducible of degree 18. Since $M$ is irreducible of degree 27 over $K$, adjoining a root of the displayed cubic to $F$ gives $E$ with that root identified with $\theta$. In particular $z=\operatorname{Tr}_{E/F}(\theta)$. For a power-basis expression for the embedding, put $L(X)=D^{-1}[u]\operatorname{Res}_Z(f,H+u Z\partial_X H)$, where $[u]$ extracts the linear coefficient. Then $z=L(\theta)/M'(\theta)$ by differentiating the product over the nine roots of $f$. [Original generator and affine change of coordinates](../scripts/verify_bitangent19_field.py)

## The nine norm equations

At $(101,\sqrt5-56)$ the quartic has smooth reduction. At $z=17$, the cubic has three distinct roots $\theta=10,11,97$. The slope-generator change identifies their slopes as the set $20,48,50$. All 28 bitangent slopes remain distinct, and the transverse line $y_2=0$ excludes an ordinate pole. The corresponding lines $y_0=s y_1+t y_2$ have $(s,t)=(20,50),(48,10),(50,64)$. Along each, and along $y_0=0$, the quartic restricts to a scalar times the square of a separable quadratic. The eight conditions on the six coefficients of a conic through their contacts have rank five.

Let $D_0,D_1,D_2,D_3$ denote the four degree-two contact divisors and let $K_Y$ be the canonical class of the quartic. Their sum differs from $2K_Y$ by a two-torsion class. The conic gives equality in the special fibre by Bézout. Good reduction in odd characteristic injects geometric two-torsion under specialization, so the same equality holds in characteristic zero. Relative to the rational bitangent $D_0$, the three vectors $D_i-D_0$ therefore sum to zero. Transitivity on the nine roots of $f$ gives that relation for every triple. Under the pairing embedding into $\mathbb F_2[27]$, summing on these triples is zero on the middle module. On $H^1$, this sum induces $N_{E/F}$ by Shapiro’s lemma. [Bitangent correspondence and conic criterion, Bruin–Poonen–Stoll, Lemma 12.2](https://math.mit.edu/~poonen/papers/genus3.pdf) · [Prime-to-residue-characteristic torsion at good reduction, Serre–Tate](https://annals.math.princeton.edu/1968/88-3/p05)

Certified real-root isolation gives absolute signature $(6,6)$ for $F$, so its unit squareclasses have dimension $12$. The corresponding dimension for $E$ is $30$. Inclusion of units from $F$ followed by the cubic norm is cubing, hence the identity on squareclasses. The norm on unit squareclasses is surjective and its kernel has dimension $30-12=18$. [Bitangent field and original norm to $K$](Prym19.md)

Run `uv run --python 3.12 verify_bitangent19_tower.py` to reproduce the field, signature and incidence certificates.

## Maximal orders and primes above the support

The degree-18 field $F$ has a monic absolute equation with largest coefficient $700711$. The record `reduced_F` gives that equation and the trace generator $z$ in its power basis. Substitution verifies the original irreducible degree-18 equation. The two field discriminants are

$$\operatorname{disc}(F)=2^{24}3^8 5^9 19^{14},\qquad
\operatorname{disc}(E)=2^{72}3^{24}5^{27}19^{44}.$$

The relative discriminant of $E/F$ thus has absolute norm $19^2$. The table gives absolute local degrees and their associated field discriminant exponents as ordered pairs. A superscript denotes multiplicity. [Exact PARI verifier](../scripts/verify_bitangent19_arithmetic.gp)

| Rational prime | $F$ | $E$ |
|---|---|---|
| 2 | $(2,0),(16,24)$ | $(2,0)^3,(16,24)^3$ |
| 3 | $(2,0),(8,4)^2$ | $(2,0)^3,(8,4)^6$ |
| 5 | $(6,3)^3$ | $(18,9)^3$ |
| 19 | $(1,0),(3,2),(6,5),(8,7)$ | $(1,0),(2,1),(3,2),(6,5)^4,(8,7),(16,14)$ |

Each irreducible factor of an exact absolute polynomial over $\mathbb Q_p$ gives a completion. PARI computes the factors to precision $p^{1024}$. The verifier takes the reciprocal for a nonintegral root, normalizes the leading unit and lifts the monic factor to $h\in\mathbb Z[x]$. It checks $1024>2v_p(\operatorname{disc}h)$. Hensel's lemma at the roots, followed by Krasner's lemma, identifies the resulting local field. A $p$-maximal order gives its discriminant exponent. Other rational primes are unramified by the good reduction argument for the action on $J[2]$ outside $2,3,5,19$. Both signatures have an even number of complex pairs. This determines the signed field discriminants. At $\sqrt5\equiv-9\bmod19$ the nonic reduces to $(z+1)^3(z+7)^6$. Hensel factorization and the degrees in the table identify the two places over 19. [Support proof](Descent19.md#finite-support-of-the-scalar-descent) · [PARI local factorization](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html#factorpadic)

To recover each ring of integers, compute the index from the monic polynomial discriminant and the known field discriminant. Passing a partial factorization of this index, including its composite cofactor, to Buchmann–Lenstra produces an order. Its discriminant equals the field discriminant in each case, proving maximality. The verifier gives both bases in GP as `Fbasis` and `Ebasis`, relative to the two monic power bases. [PARI integral bases and the Buchmann–Lenstra algorithm](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#nfbasis)

There are 12 primes of $F$ and 27 of $E$ over $\Sigma=\{2,3,5,19\}$. The square-norm subspace of $\Sigma$-unit squareclasses therefore has dimension $(30+27)-(12+12)=33$. If $c_L=\dim\mathrm{Cl}(\mathcal O_{L,\Sigma})[2]$, the square-norm space of all squareclasses with even valuations outside $\Sigma$ has dimension $33+c_E-c_F$. This follows from the $\Sigma$-unit and ideal-class exact sequences since inclusion followed by norm is cubing. The incidence and local Kummer conditions impose further equations. The base field has class number one, so $c_F=0$. The rank $c_E$ remains open, and every nontrivial strict candidate fails the second norm. [Class-number proof](TorusClass19.md) [Certified base class number](RelativeClasses19.md#class-number-one-for-the-base) [Local dimensions and global lift test](SelmerLift19.md)

~~~sh
uv run --python 3.12 verify_bitangent19_tower.py --pari-input /tmp/beal19-fields.gp
gp -fq /tmp/beal19-fields.gp verify_bitangent19_arithmetic.gp </dev/null
~~~

## A compact bitangent field

The integral generator $\xi$ gives an absolute monic degree-54 equation with largest coefficient of **70 bits**. The earlier monic equation for $\theta$ needed 5,913 bits. The data express both the reduced generator $y$ of $F$ and $\theta$ as rational polynomials in $\xi$. Substitution checks the equation of $y$ and the cubic of $\theta$ over that particular copy of $F$. The two tower degrees give $[F(\theta):\mathbb Q]=54$, so this is an isomorphism. Summing the three conjugates of $\xi$ on each of the other syzygetic triples gives an irreducible degree-72 incidence equation with 141-bit coefficients. [Field data](../data/CompactBitangent19.json) · [Exact substitution](../scripts/verify_compact19.py) · [Incidence equations](MiddleIncidence19.md)

To find $\xi$, use $b_i\theta^j$ for an integral basis $(b_i)$ of $F$ and $0\le j<3$. Express the certified absolute maximal order in these 54 coordinates by reducing powers of $\theta$ with its cubic. Its index over $\mathcal O_F[\theta]$ has 5,906 bits. Hermite reduction followed by lattice reduction, first weighting the three powers by $1,2^{110},2^{220}$ and then using the archimedean embeddings, gives short integral elements. The smallest coefficient height among the primitive elements in the resulting basis was 70 bits. In the $\xi$ power basis the order index has 2,200 bits. Its maximal order can be rebuilt from the compact equation and the field discriminant.

The cubic discriminant satisfies $\Delta=-19h^2$, with $h\in F^\times$ given in the same certificate. Since $F$ has a real embedding, its quadratic resolvent is $F(\sqrt{-19})$. The Galois closure of the cubic is a cyclic cubic extension of this resolvent, unramified everywhere. Indeed the only ramified primes of $E/F$ lie above 19. The degree-one and degree-three places of $F$ there each have one unramified linear factor and one ramified quadratic factor, by the table above. These exhaust the relative discriminant of norm $19^2$. Their tame inertia acts as a transposition, which intersects the alternating subgroup trivially. The resolvent has no real places. Global class field theory therefore gives $3\mid h(F(\sqrt{-19}))$. The two-primary class group of this resolvent is cyclic of order four. The outstanding Selmer bound depends on the second norm on classes of $E$. [Splitting-field class groups](RelativeClasses19.md#what-the-cubic-splitting-field-contributes) [Hilbert class field theorem, Milne, Chapter V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

~~~sh
uv run --python 3.12 verify_compact19.py --pari-input /tmp/beal19-compact.gp
gp -fq /tmp/beal19-compact.gp verify_bitangent19_arithmetic.gp </dev/null
~~~
