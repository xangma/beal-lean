# The connecting class and a unique choice of middle lift

Let $V=J[2]$, $U=\langle T\rangle$, $W=U^\perp/U$ and $E=K[s]/P_{27}$. In the injection $H^1(K,W)\hookrightarrow E^\times/E^{\times2}$, the class $\beta=\bar\partial(1)$ has an explicit totally positive representative $B(s)$ of degree 26 and square norm to $K$. At the degree-one place $\mathfrak q=(71,\sqrt5-17,s-63)$, $B(s)$ is a unit with residue $21$, a nonsquare. Consequently, among the two middle lifts of a scalar-trivial Selmer class, **exactly one has square localization at $\mathfrak q$**. The lifts are unramified at 71 because inertia acts trivially on $V$ at this good odd place. A lift of an unramified cocycle also vanishes on inertia by injectivity of $U^\perp\to V$. [Genus-four descent](Descent19.md) · [Degree-27 field construction](Prym19.md)

Run `uv run --python 3.12 verify_connecting19.py`. Add `--output /tmp/connecting19.json` to export the integral coefficients in the original slope generator. The largest coefficient has 12,238 bits. The squareclass is also given by the following smaller expression. [Arithmetic verifier](../scripts/verify_connecting19.py)

## The boundary at every exceptional prime of the bitangent field

The quadratic extension of $E$ defined by $\beta$ splits at **all 21 primes over 3, 5 and 19**. Its behaviour at the six dyadic primes is as follows. Degrees are over $\mathbb Q_2$. [Compact field](CubicTower19.md#a-compact-bitangent-field) · [PARI verifier](../scripts/verify_bitangent19_arithmetic.gp)

| Degree | Primes | Quadratic algebra given by $\beta$ |
|---:|---:|---|
| 2 | 1 | Split |
| 2 | 2 | Unramified quadratic field |
| 16 | 3 | Ramified quadratic field |

At the odd primes the representative has even valuation and square unit residue. At 2 all six residue fields are $\mathbf F_4$. The reduction of $\phi=(1+\sqrt5)/2$ has trace one to $\mathbf F_2$. Thus $X^2-X-\phi$ gives the unramified quadratic extension, whose squareclass is $d=1+4\phi=3+2\sqrt5$. Testing $\beta$ and $d\beta$ for local squareness distinguishes the three rows. In particular $\beta$ is detected in the dyadic Kummer image. The table describes squareclasses in $E_w$. At $\sqrt5\equiv9\pmod{19}$ the map from local $W$-cohomology has a one-dimensional kernel. [Local image dimensions](MiddleValuations19.md) · [PARI local power tests](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#nfislocalpower)

~~~sh
uv run --python 3.12 verify_connecting19.py --output /tmp/beal19-boundary.json
uv run --python 3.12 verify_compact19.py --boundary /tmp/beal19-boundary.json --pari-input /tmp/beal19-boundary.gp
gp -fq /tmp/beal19-boundary.gp verify_bitangent19_arithmetic.gp </dev/null
~~~

The local $W$-class $\beta_v$ vanishes above 3 and at $\sqrt5\equiv-9\pmod{19}$, since the coordinate map there is injective. At $\sqrt5\equiv9\pmod{19}$ it is unramified. Indeed the one-dimensional unramified subgroup maps to zero and exhausts the kernel. The place above 5 already has $H^1(K_v,W)=0$. [Tame cocycle calculation](MiddleValuations19.md#odd-place-calculation)

## The pair of tritangents

Let $D_1,D_2$ be the reference tritangent contacts. A nonzero singular $u\in W$ corresponds to two odd theta characteristics $D_1+z$ and $D_1+z+T$, where $z\in U^\perp$ lifts $u$. Choose $e\in V$ with $\langle e,T\rangle=1$. The connecting cocycle is $\sigma e-e$ modulo $U$. For any $\sigma$ fixing $u$ we have

$$\langle\sigma e-e,z\rangle=\langle e,\sigma^{-1}z-z\rangle.$$

This equals one precisely when $\sigma$ interchanges the two tritangents. Shapiro’s lemma therefore identifies the $E$-squareclass with the quadratic extension that separates the pair over a bitangent. The geometric construction below gives a Galois-equivariant bijection from the 27 bitangents to these pairs. The bijection is unique. Frobenius at $(71,\sqrt5-17)$ has cycle lengths $1,2,8,8,8$ on the bitangents. Any equivariant permutation must fix its unique fixed point, and then fixes its entire Galois orbit. Thus the construction agrees with the identification used in the pairing injection. [Weil-pairing injection](Prym19.md#the-injection-and-local-conditions) · [Frobenius check](../scripts/verify_connecting19.py)

Write $H$ for twice the symmetric Gram matrix of the canonical quadric and $R=\operatorname{adj}(H)$. The stored four conics $q_i(y)$ give a symmetric cubic representation. On the bitangent $y_0=s y_1+t y_2$ write $t=n/d$ and put

$$q(sU+nV,U,dV)=aU^2+bUV+cV^2,\qquad \eta=(a^tRb)^2-(a^tRa)(b^tRb).$$

An explicit representative for $\beta$ is **$\det(H)\eta$**. The verifier computes $n,d\in K[s]$ from the two binary-quartic square conditions and verifies both identities modulo $P_{27}$. Its smaller power-basis representative $B(s)$ is the remainder modulo $P_{27}$ multiplied by a rational square. [Symmetroid and quartic](../data/Prym19.json)

To see the formula, put $P=(a\ b\ c)$ and $D=P^tH^{-1}P$. Let $K_0$ be the Gram matrix of $z_0z_2-z_1^2$. The bitangent square identity and the equation of the Veronese conic give $D=krr^t+\mu K_0$ for a vector $r$ with first entry one, where $k=D_{00}$ and $\mu=\eta/(\det(H)\,a^tRa)$. Thus $\mu H-PK_0^{-1}P^t$ has rank at most two since on the columns of $H^{-1}P$ its image has dimension at most one. The check at $\mathfrak q$ gives rank exactly two and $\det D\ne0$. Its two planes cut out the two components of the cone $(b^tx)^2-4(a^tx)(c^tx)=0$ on $Q$. The vertex misses both planes since $\det D\ne0$. Each therefore meets the ruling $a^tx=b^tx=0$ in one point. Restricting $H$ to this line gives quadratic discriminant $\det(H)\eta$ up to squares, by the complementary-minor identity. Its two points distinguish the two planes. [Bruin–Sertöz, §7](https://arxiv.org/abs/1808.07881)

These planes are tritangents for this specific curve. On $C$ the adjugate of the cubic symmetric matrix has rank one generically and is proportional to $vv^t$, where $v$ is its verified vector of Prym-canonical sections. The discriminant of any restriction of a symmetric ternary quadratic to a line with coefficient vector $\ell$ is proportional to $\ell^t\operatorname{adj}(M)\ell$, by the minor identity. The ratio of the envelope cone to the reference cone on $C$ is therefore the square of the ratio of the corresponding Prym-canonical sections, up to a nonzero constant. The reference cone is proportional modulo $Q$ to the product of the two known tritangents. The divisor cut out by our two planes is thus twice the divisor of the bitangent’s section of $K_C+T$. Their common line misses $C$, certified by coprime restrictions of the canonical quadric and cubic modulo $\mathfrak q$. Each plane consequently has an even contact divisor, and the contact halves differ by $T$. Distinct bitangents yield distinct divisors in the complete Prym-canonical system. [Prym-canonical section verification](../scripts/verify_prym19.py)

The verifier independently checks positivity at all six real embeddings and the exact relative norm. For $P_{27}=P_0+\sqrt5P_1$ and $B=B_0+\sqrt5B_1$, it evaluates $\operatorname{Res}_s(P_0+zP_1,B_0+zB_1)$ at $z=\sqrt5$ using 54 integer specializations and verifies a square root in $K$. The resultant differs from $N_{E/K}(B)$ by the 26th power of the leading coefficient of $P_{27}$. The localization at 71 selects the middle representative. Membership in the global Selmer image still requires the remaining local conditions and liftability through $U^\perp$. [Arithmetic verifier](../scripts/verify_connecting19.py)
