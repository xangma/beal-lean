# The pointed Prym twist and its marked prime at 23

Let $X$ be the genus-four plus curve over $K=\mathbf Q(w)$, where $w^2=5$ and $\phi=(1+w)/2$. Let $Y$ be the plane quartic in `Prym19.json` and $P$ the Prym of the étale double cover of $X$ split above $O$. As principally polarized abelian varieties over $K$,

$$P\simeq \operatorname{Jac}(Y)^{(d)},\qquad d=2937+777\phi=3(4+\phi)(244+3\phi).$$

The norm $N_{K/\mathbf Q}(d)=9\cdot19\cdot60259$ is nonsquare. A $K$-line cutting out $D+D^\sigma$ with $\deg D=2$ over $K(\sqrt d)$ therefore supplies the point $[D-\Theta]\in P(K)$, where $\sigma$ is the nontrivial automorphism and $2\Theta$ is the rational bitangent section. Indeed $D+D^\sigma\sim 2\Theta$, so $\sigma[D-\Theta]=-[D-\Theta]$. The marked prime at 23 tests whether this point is independent of the known cusp. [Pointed cover and cusp](JointPoints19.md#a-torsion-free-prym-with-a-known-cusp-class)

## Descending the trigonal correspondence

Write $G$ for twice the Gram matrix of the canonical quadric and $M(x)$ for twice the matrix of the ternary conic in the symmetroid. The stored equations identify $Y$ with the pullback of the dual quadric. The quadric is smooth and the Jacobian of $X$ is absolutely simple, so the bielliptic exception is excluded. These are the hypotheses of the general case in Bruin–Sertöz. Their Theorem 5.1 describes the quartic, Theorem 5.3 identifies its two tetragonal pencils, and the proof in §5.1 chooses a ruling to obtain the Prym identification. Remark 1.7 discusses the distinguished twist. Section 6.6 descends the unordered pair of pencils when they are conjugate. To determine the character of the pointed Prym one must also descend the correspondence for a chosen ruling. [Model verification](Prym19.md) · [Bruin–Sertöz, Remark 1.7, p. 3](https://arxiv.org/pdf/1808.07881#page=3) · [Theorems 5.1 and 5.3, pp. 16–17](https://arxiv.org/pdf/1808.07881#page=16) · [Proposition 6.6, pp. 24–25](https://arxiv.org/pdf/1808.07881#page=24)

First form the double cover $C_{\rm fac}$ labelling the two line factors of $M(x)$. It is the geometric cover for the tritangent difference $T$. At $O=(0:0:0:1)$ the first row and column vanish and the other binary block is nonsingular. Its lines split over $K(\sqrt\delta)$, where, with indices starting at zero,

$$\delta=M_{12}(O)^2-M_{11}(O)M_{22}(O).$$

The twist of $C_{\rm fac}$ by $\delta$ is the unique cover for $T$ with split fibre over $O$. The deck involution acts by $[-1]$ on its Prym. [Bruin–Sertöz, §3.6 and Theorem 4.2, pp. 10–12](https://arxiv.org/pdf/1808.07881#page=10)

Next put $\Delta=\det G$. The two rulings of the quadric, and hence of its dual, are defined over $K(\sqrt\Delta)$ and exchanged by the discriminant character. For a generic $(x,\ell)\in C_{\rm fac}$ and ruling $i$, the four points of the tetragonal fibre are partitioned by the two factors of $M(x)$. Let $B_i(x,\ell)$ be the two on $\ell$. Taking the other ruling gives the complementary divisor on the **same** line, so $B_1(x,\ell)+B_2(x,\ell)=\ell\cdot Y\sim K_Y$. The two induced homomorphisms $\Psi_i\colon J(C_{\rm fac})\to J(Y)$ sum to zero. This is the sign contributed by conjugating the rulings. [Bruin–Sertöz, §5.1 and Lemma 5.7, pp. 17–18](https://arxiv.org/pdf/1808.07881#page=17)

For completeness let $\Phi_i$ be the transpose correspondence. It takes a generic tetragonal point to the three pairs containing it. Pushing them down to $X$ gives the entire trigonal fibre, so $\Phi_i(J(Y))$ lies in the Prym. Sending the three pairs back gives twice the original point plus the tetragonal fibre, hence $\Psi_i\Phi_i=[2]$ on $J(Y)$. The restricted Jacobian polarization on the Prym is twice its principal polarization. Transposing with the Jacobian polarizations and cancelling $2$ shows that $\Phi_i$ pulls the Prym polarization back to the principal polarization of $J(Y)$. Both varieties have dimension three, so this is a polarized isomorphism. Its Galois conjugate for the other ruling is $-\Phi_i$. Thus the cover whose Prym is $J(Y)$ is the $\Delta$-twist of the raw factor cover. The pointed cover instead twists the latter by $\delta$, giving $[d]=[\Delta\delta]$. The verifier extracts an exact square root of $4d\Delta\delta$ in $\mathbf Z[w]$. [Bruin–Sertöz, §2.2, pp. 4–5](https://arxiv.org/pdf/1808.07881#page=4) · [Mumford, *Prym Varieties I*, §3, Corollary 2, p. 333](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1974a--PrymVar-I-NC.pdf#page=9)

Two smooth reductions independently check both characters. The cover column counts lifts under $s^2=(L_1/L_2)/(L_1/L_2)(O)$ using the original tritangents. At these places no rational point meets either tritangent. In each row $\#X-\#\widetilde X=\chi(d)(p+1-\#Y)\ne0$.

| $(p,w\bmod p)$ | $\#X$ | $\#\widetilde X$ | $\#Y$ | $\chi(\Delta)$ | $\chi(\delta)$ |
|---|---:|---:|---:|---:|---:|
| $(199,123)$ | 207 | 210 | 197 | $-$ | $+$ |
| $(149,81)$ | 168 | 170 | 148 | $+$ | $-$ |

## The three labelled tests at 23

Work in $k=\mathbf F_{23}[w]/(w^2-5)$. Here $d=2+9w=(2+8w)^2$ is a unit, so the twist splits over $K_{23}$. The two identifications differ by $[-1]$ and give the same Kummer class modulo $2$. Put $u=y_0/y_2$, $t=y_1/y_2$, and write $F(u,t)=F(u,t,1)$ for the quartic. The reference bitangent is $u=0$, and the row labelled $h$ uses $u=b t+c$. The verifier follows the characteristic-zero maps from the compact generator $\xi$ through the nonic embedding and $\theta$ to the bitangent slope and ordinate. Every denominator used is invertible at its row. In particular $w=9+3\xi$ on the first row. [Compact field](CubicTower19.md#a-compact-bitangent-field) · [Marked Frobenius profiles](MiddleReciprocity19.md)

| $h(\xi)$ | $\xi$ in $k$ | $b$ | $c$ | $C_0$ |
|---|---|---|---|---|
| $\xi^2+6\xi+11$ | $20+8w$ | $6+w$ | $17+5w$ | $5+13w$ |
| $\xi^2+8\xi+17$ | $19+20w$ | $12+8w$ | $15+18w$ | $11+3w$ |
| $\xi^2+8\xi+19$ | $19+21w$ | $8+18w$ | $16+11w$ | $11+17w$ |

Let $f=(u-bt-c)/u$. Its divisor is $2(\Theta_h-\Theta)$, so evaluating $f$ on a degree-zero divisor gives the Weil-pairing coordinate of its Kummer class at $h$. At shared support use the norm of the leading unit with respect to a local parameter. Even orders make its squareclass independent of that parameter, and Weil reciprocity gives the same squareclass as moving the divisor. [Bruin–Poonen–Stoll, §6.2, Proposition 6.4](https://math.mit.edu/~poonen/papers/genus3.pdf#page=14)

More explicitly $F(0,t)=aH_0^2$, with $a=14+19w$ and $H_0=t^2+(11+16w)t+22w$ irreducible. Write $N_0$ for the norm from $k[t]/H_0$. The derivative $F_u(0,t)$ is nonzero at the contacts. There $H_0$ is a parameter and $u/H_0^2=-a/F_u(0,t)$ in the residue field. Thus the denominator contributed by $\Theta$ is

$$C_0=N_0\!\left((bt+c)F_u(0,t)/a\right).$$

For the first row the polynomial inside the norm reduces to $(9+15w)t+12+11w$, giving $C_0=5+13w=(3+6w)^2$. The marked contact has $F(bt+c,t)=a_m H_m^2$, where $a_m=13+6w$ and $H_m=t^2+(9+6w)t+11+18w$ is irreducible. Its leading unit for $f$ is $-a_m/((bt+c)F_u(bt+c,t))$, of norm $C_m=15+18w$. Consequently the reference divisor itself has marked squareclass $1$, and the marked divisor gives $C_m/C_0=4+7w$, also square. Irreducibility of both degree-two contacts implies that any $k$-line sharing their support is the corresponding bitangent. The verifier checks geometric smoothness of $Y$ at 23 by the span of its Jacobian ideal in degree seven.

For a secant write its parameter as $(y_0,y_1,y_2)=(mS+nT,S,T)$, and let $H(S,T)$ be the quadratic factor defining $D$. Provided its support avoids the two contacts, the row is the squareclass

$$\boxed{\displaystyle f(D-\Theta)=\frac{H(c-n,m-b)}{H(-n,m)C_0}\quad\bmod k^{\times2}.}$$

This is the ratio of the two binary resultants. For an arbitrary projective parametrization use $H(-v_T,v_S)/H(-u_T,u_S)$, where $v_S S+v_T T$ and $u_S S+u_T T$ are the restricted marked and reference linear forms, then divide by $C_0$. The homogeneous formula includes points at infinity. At smooth odd reduction the $2$-Kummer class specializes to the finite-field evaluation. For disjoint support the resultants are units, and their residues directly determine their local squareclasses. Once a global conjugate factorization is known, reduce either factor using either root of $d$ at 23. The two choices are opposite divisor classes and have identical bits.

For a local example take $y_0=-2y_1-4y_2$. Its affine section factors as $(7+11w)H_1H_2$ with

$$H_1=t^2+(1+6w)t+20+9w,\qquad H_2=t^2+(12+8w)t+13+20w.$$

The factors are distinct and irreducible, so Hensel lifts both local divisors. The norms of their three coordinates to $\mathbf F_{23}$ are $(14,9,20)$ and $(19,3,5)$ respectively. Both give the full **101** profile, with $1$ denoting nonsquare. The same rational line has irreducible monic section $t^4+27t^3+5t^2+24t+6$ modulo $(29,w-11)$, where $d=1$ in the residue field. It therefore cannot supply a global quadratic factor over $K(\sqrt d)$. Lean independently checks coefficient matching at 29. [Lean certificate](../lean/IsogenyCover.lean)

For a **global** $D$ the first nonsquare bit proves that its class lies outside $Q^\vee+\langle\beta\rangle$, since the strict characters and the cusp class $\beta$ all split at that prime. Its Kummer image and the nonzero cusp image are then independent mod $2$. A primitive integral relation between the two points would give a nontrivial relation mod $2$, since $P(K)$ is torsion-free. Such a global divisor would consequently prove $\operatorname{rank}P(K)\ge2$. The local example verifies that the required profile occurs in this family at 23. [Selmer profiles](MiddleReciprocity19.md) · [Cusp and torsion](JointPoints19.md#a-torsion-free-prym-with-a-known-cusp-class)

Run `uv run --python 3.12 verify_prym_twist19.py` from the repository root.

## An integral model at 2

The change of plane coordinates in `Prym19.json` reduces the largest absolute coefficient to **13,870** in the basis $(1,\phi)$. The verifier substitutes the matrix into the original quartic and checks proportionality over $K$. In these coordinates the reference bitangent is $5y_0=(6-7\phi)y_1+(-1+2\phi)y_2$. The projective tangent of the Abel–Prym map at $O_0$ is $[-2:\phi:1]$. Indeed each of the two Recillas divisors varies on its factor line in the canonical plane of $Y$. The sum of the two divisors is a fibre of the fixed tetragonal pencil. Their derivatives are opposite and lie on both factor lines, whose intersection is the conic kernel. At $(29,\sqrt5-18)$ each of the two factor lines cuts four distinct points, and the two ruling quadratics multiply to the quartic restriction up to a unit. This checks transversality at the cusp over $K$. The new matrix sends the displayed point to the stored cusp kernel $[1:0:0]$. [Matrix and equations](../data/Prym19.json) · [Exact substitution](../scripts/verify_prym_sections19.py) · [Recillas incidence](#descending-the-trigonal-correspondence)

Write $F$ for the small quartic and $q,h$ for the two stored quadratics. All coefficients of $g=(F-q^2-2qh)/4$ are integral. The equations $q=2z$, $z^2+hz+g=0$ in weights $(1,1,1,2)$ give a smooth proper model over the integers of $K_{(2)}$. They recover $F=0$ in characteristic zero and avoid the weighted-projective vertex. The complete intersection is flat by the fibre dimensions. On the special fibre, put $a=\bar\phi$, $b=1+a$. The conic $q=0$ is smooth. With $D=aU+bV$ and $N=bU^2+UV+V^2$, the three quadratics $(UD,N,N+VD)$ parametrize it. They have no common zero, and $x_0/(x_1+x_2)=U/V$ generically. On this conic, translating $z$ by $aU^4$ gives the special curve with affine equation
\[
 Y^2+(t+a t^3)Y=a t^7+t^2+b,\qquad t=U/V .
\]
At $t=0,a,\infty$ the derivative in the parameter of the corresponding chart is $a$. Away from these three points the coefficient of $Y$ is nonzero. This proves smoothness, including the unique point at infinity. Adjunction gives the canonical sheaf $\mathcal O(1)$, so the three small plane coordinates give an integral canonical basis up to a common unit. Since $d\equiv\phi^2\bmod8$, Hensel gives a dyadic square root of $d$. The model therefore computes the reduction of the pointed Prym itself. [Weighted equation and smoothness checks](../scripts/verify_prym_sections19.py)

The counts over $\mathbf F_4,\mathbf F_{16},\mathbf F_{64}$ are $7,23,103$. Newton’s identities and reciprocity give the Weil polynomial $(T+2)^2(T^2-T+4)^2$ and group order 144. Frobenius is central in its semisimple rational endomorphism algebra, so $(T+2)(T^2-T+4)$ annihilates it. Its value at $1$ shows that 12 kills every rational point. The two unit roots with multiplicity give geometric 2-rank two. The 2-primary group of order 16 and exponent dividing four is therefore $(\mathbb Z/4)^2$, and the 3-primary group of order nine is $(\mathbb Z/3)^2$. In particular $\mathcal P(\mathbf F_4)\simeq(\mathbb Z/12)^2$. [Point counts and Frobenius](../scripts/verify_prym_sections19.py) · [Tate, §3](https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf)

Two explicit divisors generate the reduction modulo its odd part. Use $D_1=[(1,0)-\infty]$ and $D_2=[Z-2\infty]$, where $Z$ is cut out by $t^2+t+a=0$, $Y=t+1$. Write $W_r=(r,a)$ for $r=0,a$. The verifier checks functions $A(t)+B(t)Y$ with zeros $6(1,0)+W_0$ and $6Z+W_a$, respectively, and sole pole at infinity. Thus $6D_1=[W_0-\infty]$ and $6D_2=[W_a-\infty]$. These are distinct nonzero 2-torsion classes, since $t-r$ has divisor $2W_r-2\infty$ and distinct degree-one points are inequivalent. This provides two reduction lifts for the finite computation in the cusp disk. [Divisor identities](../scripts/verify_prym_sections19.py) · [Dyadic tangent test](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym)

## The two columns modulo 8

Let $P_j$ be the $j$th reduction kernel, $L$ the integral Lie lattice, and $a=\bar\phi$, $b=1+a$. For any lifts $G_1,G_2$ of the two divisors $D_i$ above, $6G_i$ differs from a lift of $[W_r-\infty]$ by a point of $P_1$. Doubling this difference twice puts it in $P_3$. To compute $\log([24]G_i)/4$ modulo $2L$, it is therefore enough to compute $2[\widetilde W_r-\widetilde\infty]$ in $P_1/P_2$ and double once more. The special-fibre function $t-r$ has divisor $2W_r-2\infty$. Lift the function by $n_r/d$ with $n_r=x_0-r(x_1+x_2)$ and $d=x_1+x_2$.

Use $x_1=1$, $(X,Y)=(x_0,x_2)$ and uniformizer $s=Z-Z_0$ for the weighted coordinate $Z$. The three reduced triples $(X,Y,Z)$ are $(0,a,a),(0,1,1),(b,1,1)$ at $W_0,W_a,\infty$. The verifier supplies the two integral power series $X,Y$ modulo $(4,s^8)$ in each chart. Substituting them in $q-2Z=Z^2+hZ+g=0$ and checking the $(X,Y)$ Jacobian determinant is a unit certifies the unique jets for those lifted $Z_0$. The small-plane canonical differentials are $\omega_j=x_j\,ds/\det J$ by complete-intersection adjunction. The sign of the residue orientation disappears in characteristic two.

For a section $f$ reducing to $s^m\bar U(s)$ with $\bar U(0)\ne0$, divide its first $m$ integral Taylor coefficients by $2$ to obtain the polynomial $B(s)$ over the residue field. The principal part of the Čech class is $s^{-m}(B/\bar U\bmod s^m)$. This follows by writing $f/(s^m U)=1+2h$ modulo $4$ on the punctured disk, where $U$ is the integral tail of $f$ starting in degree $m$. Changing the lift of the unit adds a regular function. The quotient $n_r/d$ subtracts the denominator cocycle, which equals addition in characteristic two. In particular the common support at $W_a$ contributes to both sections. The nonzero principal parts, written as $s^m h_{<0}$, are

| Disk | Section | $m$ | $s^m h_{<0}$ |
|---|---|---:|---|
| $W_0$ | $n_0$ | 2 | $b$ |
| $W_a$ | $n_0$ | 2 | $1+s$ |
| $W_a$ | $n_a$ | 4 | $1+s+as^2$ |
| $W_a$ | $d$ | 2 | $b+bs$ |
| $\infty$ | $d$ | 2 | $a$ |

Serre duality gives $v_j=\sum\operatorname{Res}(h\omega_j)$ and $F(v)_j=\sum\operatorname{Res}(h^2\omega_j)$. Since $(1+2h)^2=1+4(h+h^2)\bmod8$, the column for $24G_i$ divided by $4$ is $v+F(v)$. Terms of degree at least zero have no residue in either calculation. The largest polar order after squaring is eight, so differential coefficients through $s^7$ suffice.

| $i$ | $v=12G_i/2$ | $F(v)$ | $24G_i/4$ |
|---|---|---|---|
| 1 | $(1,a,1)$ | $(1,b,0)$ | $(0,1,1)$ |
| 2 | $(0,a,1)$ | $(0,1,a)$ | $(0,b,b)$ |

These columns span $\mathbf F_4(0,1,1)$. The certificate checks the two weighted equations and all five principal parts directly. [Dyadic residues](../scripts/verify_prym_sections19.py) · [Conditional exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym)

## A bounded search for conjugate quadratic sections

For each of the original and small quartics take all lines
\[
 n y_0=(u+v\phi)y_1+(r+s\phi)y_2,\qquad
 1\le n\le8,\quad |u|,|v|,|r|,|s|\le14,\quad
 \gcd(n,u,v,r,s)=1 .
\]
There are 5,442,001 lines in each coordinate system. For **both** $e=d$ and $e=-19d$, the reference bitangent is the only one whose four-point section can be written $D+D^\sigma$ for an effective quadratic divisor over $K(\sqrt e)$. The odd-degree isogeny identifies the second twist's Mordell–Weil classes modulo two with those of the first. [Twist isogeny](JointPoints19.md#an-isogeny-to-the-twist-pointed-over-the-other-cusp)

At a squarefree specialization and an unramified prime, Frobenius must preserve a pair of the four points when $e$ splits and must exchange the two pairs when $e$ is inert. The first condition requires a quadratic factor or two linear factors, the second requires all cycles to have even length. These are necessary by specializing the conjugate divisors, or by Hensel lifting the distinct projective roots. The sieve retains degenerate reductions and counts a simple root at infinity. The only survivors in the two boxes represent the same rational bitangent. Its contact pair is irreducible at 23, where both $e$ are squares. It remains irreducible over either quadratic field and supplies just the zero class $[\Theta-\Theta]$. A second global Prym point could lie outside these boxes or outside this family of divisors. [Bounded verifier](../scripts/verify_prym_sections19.py) · [Reference contact](#the-three-labelled-tests-at-23) · [Boundary and pointed fibres](PrymBoundary19.md)

The small quartic also has index two over $K$. On translating $y_1=(\phi-1)y_0+U$, $y_2=V$, its degree-four part in $U,V$ reduces modulo 3 to $\bar\phi(U^4+U^3V+U^2V^2+2UV^3+2V^4)$. The dehomogenization after removing $\bar\phi$ is irreducible over $\mathbf F_3$ and has no roots in an odd extension of $\mathbf F_9$. Any point over such a residue extension must reduce to $U=V=0$, so take $y_0=1$. The constant has valuation two over $K_3$, and the coefficients of degrees one, two and three are divisible by $9,3,3$. In an extension of ramification index $e$, with $m=\min(v(U),v(V))>0$, comparing valuations forces $2m=e$. Otherwise the constant or quartic is the unique term of least valuation. Thus no odd-degree local extension admits a point. Every odd-degree global extension has an odd-degree completion there, while the rational bitangent contact has degree two. [Index certificate](../scripts/verify_prym_sections19.py)

Run `uv run --python 3.12 verify_prym_sections19.py` for the dyadic model and the two columns. Add `--bounded` to verify both boxes.
