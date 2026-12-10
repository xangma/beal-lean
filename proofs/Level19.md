# A genus-four curve for exponent 19

Consider a positive primitive solution of $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$. Put $K=\mathbb Q(\sqrt5)$, $t=-B^5/A^3$ and $s=t/(t-1)=B^5/C^{19}$. Such a solution would give a $K$-point on the explicit genus-four curve $X$ below. At **both** primes of $K$ above 11 it must lie near the same known cusp. We give a sufficient test for excluding this point. The local calculation now shows that any solution would require Mordell–Weil rank at least three. A global rank upper bound remains open. A sharp 2-Selmer bound amounts to two explicit tests. [Selmer lift criterion](SelmerLift19.md) · [Logarithm certificate](CuspLog19.md) [Divisibility and the cyclotomic line](EvenRightBase.md)

## Which exponent gives the smallest next curve?

At a coefficient prime above $p$ the geometric line cover acts on $\mathbb P^1(k)$, where $k$ is the residue field. In the coordinate $t$ its generators at $0,1,\infty$ act by

$$D(z)=-1/(z+u),\qquad U(z)=z-1-u,\qquad W(z)=1-1/z,\qquad u^2+u-1=0.$$

The traces and the fixed-vector basis argument determine this triple. At 13 and 17 the residue field is quadratic. The orbits on its projective line contain all 170 and 290 sheets, respectively, and the three cycle counts are $(34,14,58)$ and $(58,18,98)$. Riemann–Hurwitz gives genera 33 and 59. At 19 the coefficient prime splits, with $u=4,14$. Each action has 20 sheets. The orbit of $\infty$ contains $D(\infty)=0$ and $U$ translates this to every finite slope. In the coordinate $s$ the cycle lengths over $0,1,\infty$ are $5^4$, $3^6 1^2$ and $19\cdot1$, giving $2g-2=20-4-8-2=6$. [Frey monodromy](https://arxiv.org/html/2512.17845v1#S2.SS1) · [Matrix argument](IsogenyCover.md) · [Inert-prime orbits](../scripts/verify_cover19.py) · [Lean certificates](../lean/IsogenyCover.lean)

Among the remaining primes $p\ge13$ after excluding 19, **31 is the unique exponent with the smallest first-cover genus, six**. The other small levels follow from the same permutations on $\mathbf P^1(k)$.

| $p$ | Sheets | Cycles at $t=0,1,\infty$ | Genus |
| --- | ---: | --- | ---: |
| 23 | 530 | $(106,24,178)$ | 112 |
| 29 | 30 | $(6,2,10)$ | 7 |
| 31 | 32 | $(8,2,12)$ | 6 |

To bound all larger levels, put $Q=|k|$ and $d=Q+1$. The geometric projective action is transitive. For $r=3,5$ the generator of order $r$ fixes $f_r=2$ directions when $r\mid Q-1$ and zero otherwise, since its eigenvalues have order $r$. It has $(d+(r-1)f_r)/r$ cycles. The unipotent generator has $1+Q/p$ cycles. Riemann–Hurwitz therefore gives

$$15p(2g-2)=(7p-15)Q-p(8+12f_5+10f_3)\ge p(7p-67).$$

Here $Q\ge p$ and $f_3,f_5\le2$. For $p\ge37$ the bound gives $2g-2>12$, hence $g\ge8$. Milio supplies the modular equations for both split levels 29 and 31. [Projective monodromy](CompanionPrym.md#independence-of-the-two-covers) · [Lean genus calculations](../lean/IsogenyCover.lean) · [Milio’s modular polynomials](https://members.loria.fr/EMilio/modular-polynomials/)

## The equation and its identification

Substituting $x=253125s^2$, $y=375s$ into Milio’s level-19 Gundlach equation gives a primitive polynomial $P\in\mathbb Z[s,Y]$. The stored $G$ has bidegree $(40,20)$. Entry $[a,b]$ in row $j$, column $i$ gives $(a+b\sqrt5)s^iY^j$. Exact multiplication verifies $G G^\sigma=4P$ in all 41 coefficients. At $\sqrt5=244\bmod1009$ the reduction of $G$ retains its total degree, is irreducible and has a smooth rational point $(2,412)$. It follows that $G$ is geometrically irreducible in characteristic zero. We take $X$ to be its smooth projective normalization. [Coefficients](../data/IsogenyCover19.json) · [Archive and model check](../scripts/verify_cover19.py) · [Milio’s original archive](https://members.loria.fr/EMilio/files/PolQ5Gundlach-19.tar.gz) · [Milio–Robert](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf)

At $s=0$ the fibre is an irreducible quartic to the fifth power, with four smooth branches. At $s=1$ there are six smooth branches of index three and an ordinary node at $Y=253125$. Its two branches are defined over $K(\sqrt{-3})$. The sextic of the six other points is irreducible over $K$. At infinity the lower Newton polygon has vertices $(0,-40),(19,-32),(20,-24)$. The first edge gives total ramification of degree 19 and the second a degree-one branch. Both cusps are $K$-rational.

After scaling $F(s,Y)=G(s,253125Y)/253125^{20}$, its binary $Y$-discriminant is $c\,s^{16}(s-1)^{14}H(s)^2$ for a squarefree polynomial $H$ of degree 665 coprime to $s(s-1)$. The verifier reconstructs the discriminant at both embeddings modulo 311 split primes. Their product exceeds twice the Sylvester determinant coefficient bound $38!(20M)^{38}$, where $M$ bounds the coefficient row norms in both embeddings. It then verifies the square identity over $K$. At every root of the reduction of $H$ modulo 1009 the binary fibre has exactly one double root and otherwise simple roots. Full degree and squarefreeness are preserved in this reduction. The same Sylvester rank bound holds in characteristic zero, so the sole double root at each collision has discriminant valuation two. Its two branches are unramified over the strictly henselian base. This accounts for every possible branch value. [Discriminant certificate](../scripts/verify_cover19_discriminant.py)

To distinguish covers with these same cycle lengths, we continued the roots along positive loops around $s=0,1$ with rigorous complex balls. A Rouché inequality certifies containment along every segment in one of the two fibre charts. The two real embeddings required 567 and 785 outward segments. The ordered permutations have a unique simultaneous relabeling to $(D_4,W)$ and $(D_{14},W)$, respectively. These are the Frey generators for the same ordered loops. Riemann existence identifies the covers geometrically. Any deck transformation fixes the unique fixed sheet of the order-19 generator, hence all sheets by transitivity. The unique isomorphism therefore descends to $K$. As an independent check, both factors have the expected projective Frobenius cycle patterns on 183 separable fibres over five finite fields. [Certified continuation](../scripts/verify_cover19_monodromy.py) · [Lean relabelings](../lean/IsogenyCover.lean) · [Frey generator ordering](IsogenyCover.md) · [Riemann existence, Corollary 2.1.2](https://www2.math.upenn.edu/~harbater/patch35a.pdf)

## The Jacobian of the line cover

At each prime above 11 the reduction of $G$ has vertical content $(s-1)^4$ and one reduced irreducible horizontal component. Resolving its plane branches gives the same tame indices as in characteristic zero. The binary discriminant and fibre gcds exclude other ramification. The normalization has rational points, so this irreducible component is geometrically irreducible. Riemann–Hurwitz gives genus four. The normalized point counts are as follows. [Normalization and Frobenius certificate](../scripts/verify_cover19_reduction.py)

| $\sqrt5\bmod11$ | $\#X(\mathbb F_{11})$ | $\#X(\mathbb F_{11^2})$ | $\#X(\mathbb F_{11^3})$ | $\#X(\mathbb F_{11^4})$ | $\#\operatorname{Jac}(X)(\mathbb F_{11})$ |
|---|---:|---:|---:|---:|---:|
| 4 | 17 | 167 | 1340 | 14411 | 27720 |
| 7 | 11 | 119 | 1304 | 14363 | 13032 |

To identify this normalization with the stable fibre, pass to a finite extension giving semistable reduction and take a regular model dominating the plane and semistable models. The plane model is smooth over the valuation ring at the generic point of the horizontal component, since $G_Y$ is generically a unit there. Its geometric component survives base extension and resolution. A positive-genus component survives stabilization, and its genus already equals the generic genus. The genus formula leaves only rational trees, which contract. Inertia fixes the residue functions $s,Y$ generating the function field, hence acts trivially on the entire smooth stable fibre. Smooth proper base change and the good reduction criterion identify the Jacobian reductions with the Jacobians of the two normalizations, with Frobenius acting on these same residue functions. [Serre–Tate, good reduction criterion](https://annals.math.princeton.edu/1968/88-3/p05)

Newton’s identities give an irreducible degree-eight Frobenius polynomial $P_v$ at each place. The only cyclotomic factor of $\operatorname{Res}_y(P_v(y),P_v(Zy))$ is $(Z-1)^8$. Distinct roots therefore remain distinct under every positive power. The powered roots give eight conjugates, so the reduction stays simple over every finite extension. A geometric isogeny decomposition in characteristic zero would specialize after a finite extension. Consequently **$\operatorname{Jac}(X)$ is absolutely simple**. In particular $X$ admits no nonconstant map to a curve of genus one, two or three. Good reduction also bounds the order of its $K$-rational torsion by $\gcd(27720,13032)=72$. The reduction kernels are torsion-free because the formal logarithm is injective on $11\mathbb Z_{11}^{4}$. [Frobenius and resultant calculation](../scripts/verify_cover19_reduction.py)

## The remaining one-parameter test

Let $O$ be the width-one cusp at infinity. The toric line is the unique sheet fixed by the local unipotent monodromy. Twisted toric uniformization supplies this sheet near $t=1$, and its Frobenius eigencharacter distinguishes it from the quotient at 11. Thus the forced cyclotomic line specializes to $O$ at both places. Write $\tau=1/s=C^{19}/B^5$. In the chart $W=\tau^8Y$ the integral equation $\tau^{184}G(1/\tau,W/\tau^8)$ at $\tau=0$ reduces to $W^{19}(a+7W)$ with $a=1,3$ at the respective places. The simple roots $W=3,9$ give integral expansions at $O$ with uniformizer $\tau$. A solution has the **same rational value** of $\tau$ at both places, with $v_{11}(\tau)=19v_{11}(C)\ge19$. [Toric line at 11](EvenRightBase.md#the-line-that-remains) · [Cusp chart](../scripts/verify_cover19_reduction.py)

Embed $X$ in $J_X=\operatorname{Jac}(X)$ using $O$. Let $L$ be the $\mathbb Q_{11}$-span of the paired logarithms of $J_X(K)$ in the two four-dimensional Lie algebras. Suppose a pair of differentials annihilates $L$ and its pullback to the common $\tau$ parameter is $(b_0+b_1\tau+\cdots)\,d\tau$ with $b_i\in\mathbb Z_{11}$ and $v_{11}(b_0)<19$. A $K$-point in the prescribed disks must have integral from $O$ equal to zero. At nonzero $\tau$ of valuation $m\ge19$ the first term $b_0\tau$ has strictly smaller valuation than every higher term, since $(n-1)m-v_{11}(n)\ge m$ for $n\ge2$. Its integral cannot vanish. **One such differential pair would exclude the entire residual branch at $p=19$.** [Number-field Chabauty framework, Siksek](https://arxiv.org/abs/1010.2603)

A certified Mordell–Weil rank upper bound of seven would guarantee an annihilator in this eight-dimensional space. The two marked divisor classes give rank at least two. Since the rational 2-torsion has dimension one, a global 2-Selmer dimension of at most eight would supply the upper bound. In the explicit integral differential bases, the tangent test for a global annihilator is the single congruence $a_{4,3}+a_{7,3}\not\equiv0\bmod 11^{19}$. The coefficients are those of the fourth basis differential at each place. At the place where $\sqrt5\equiv7$, the two known classes already span a plane transverse to the cusp. A rank upper bound of two would therefore finish this case. [Logarithms and determinant](CuspLog19.md) [Integral bases and cusp tangent](Canonical19Local.md) · [Rational 2-torsion and descent](Descent19.md)

## A global point of infinite order

Let $R$ be the width-19 cusp and $D=[O-R]\in J_X(K)$. The two Jacobian orders above 11 are 27720 and 13032. At $\sqrt5=6\bmod31$ the canonical model is smooth. The reduced plane model has one irreducible horizontal component. Its normalization has rational points, so it is geometrically irreducible. The marked fibres have the same three partitions as in characteristic zero, which forces genus at least four by Riemann–Hurwitz. The generic genus bounds the component genus from above, as in the stable-fibre argument above. Thus the normalized point counts $22,942,30028,923170$ give the order $663558$ of the Jacobian over $\mathbb F_{31}$. Torsion injects at these unramified places, so the order of $J_X(K)_{\rm tors}$ divides $\gcd(27720,13032,663558)=6$. [Point counts](../scripts/verify_cover19_reduction.py) · [Smooth model at 31](Canonical19.md)

We check $6D\ne0$ in the smooth reduction at $\sqrt5=244\bmod1009$. Write $Q,C$ for the canonical quadric and cubic, and $H,L$ for their tangent planes at $O$. Both linear forms vanish there to order at least two. If a function $f$ had divisor $6R-6O$, then $g=fH^3$ and $h=fL^3$ would be nonzero global sections of $\mathcal O_X(3)$ with

$$gL^3=hH^3,\qquad \operatorname{ord}_R(g)\ge6.$$

The space of cubics modulo $(Q,C)$ has dimension 15 and that of sextics dimension 33. The linear equation for the pair $(g,h)$ has a three-dimensional kernel over $\mathbb F_{1009}$. In the computed basis, the constant, linear and quadratic coefficients of $g$ at $R$ give the matrix

$$\begin{pmatrix}967&832&598\\772&158&346\\849&537&924\end{pmatrix},\qquad \det=879\bmod1009.$$

Those three coefficients can all vanish only for the zero pair. Consequently $6D$ is nonzero on the special fibre, hence also over $K$. **The cusp difference has infinite order.** The Python certificate computes the canonical ring pieces, kernel and Taylor expansions. Lean checks the inverse matrix and the inference from the three reduction orders. [Cusp calculation](../scripts/verify_cusps19.py) · [Lean certificate](../lean/IsogenyCover.lean)

The fibre of $s=0$ gives a fifth root of this class. If $Z_0$ is its reduced degree-four divisor, then $(s)=5Z_0-19R-O$, so $5[Z_0-4R]=D$. Evaluation of the ratio of the two rational tritangent planes on $D$ gives squareclass $-19$. Thus $D$ is nonzero modulo $2J_X(K)$. The independent class $H=[E_1-3O]$ raises the lower bound to $\dim\operatorname{Sel}_2(J_X/K)\ge3$. The upper bound remains open. A cyclic cubic descent also detects $D$ modulo $3J_X(K)$ and sharpens the rational torsion group to $\mathbb Z/2$. [Tritangent functions and evaluation](../scripts/verify_tritangent19.py) · [2-descent](Descent19.md) · [Cubic descent and exact torsion](JointPoints19.md#two-cyclic-cubic-descents)

## Reproduce

The following checks use python-flint 0.8.0. The archive verifier checks the download’s SHA-256 before reading its coefficients. The Lean theorems check the finite branch cycles, their genus arithmetic and the two simultaneous relabelings.

~~~sh
curl -fL https://members.loria.fr/EMilio/files/PolQ5Gundlach-19.tar.gz -o /tmp/PolQ5Gundlach-19.tar.gz
uv run --python 3.12 verify_cover19.py --archive /tmp/PolQ5Gundlach-19.tar.gz --frobenius
uv run --python 3.12 verify_cover19_discriminant.py
uv run --python 3.12 verify_cover19_monodromy.py
uv run --python 3.12 verify_cover19_reduction.py
uv run --python 3.12 verify_cover19_reduction.py --prime 31
uv run --python 3.12 verify_canonical19.py
uv run --python 3.12 verify_canonical19_local.py
uv run --python 3.12 verify_cusps19.py
uv run --python 3.12 verify_tritangent19.py
uv run --python 3.12 verify_descent19.py
uv run --python 3.12 verify_tritangent19_classes.py
uv run --python 3.12 verify_logs19.py
uv run --python 3.12 verify_prym19.py
uv run --python 3.12 verify_bitangent19_field.py
uv run --python 3.12 verify_connecting19.py
uv run --python 3.12 verify_bitangent19_tower.py
uv run --python 3.12 verify_dyadic19.py
python3 -B verify_middle19.py
lake build
~~~

To regenerate all 756 coefficients from the original archive, run the modular factor reconstruction. Its output matches the stored file byte for byte.

~~~sh
uv run --python 3.12 recover_cover19.py /tmp/PolQ5Gundlach-19.tar.gz > /tmp/recovered-cover19.json
cmp /tmp/recovered-cover19.json IsogenyCover19.json
~~~
