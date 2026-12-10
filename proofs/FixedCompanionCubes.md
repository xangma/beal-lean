# Two fixed cube-free parts

In a positive primitive equality between three nonunit powers, designate any term and move signs into the cube coordinates of the other two. Write

$$
 F(x,y)=ax^3+by^3=Z^e=cw^3>0,\qquad
 a|x|^3=A^r,\qquad b|y|^3=B^s.
$$

Fix only the coprime positive cube-free integers $a,b$. The three reduced labels range independently over 4 and the odd primes. Primitivity gives $\gcd(ax,by)=\gcd(ab,Z)=1$. At $\ell\mid a$, writing $m=v_\ell(a)$, the equality gives $m+3v_\ell(x)=r v_\ell(A)$, hence $\ell\mid x$. The same holds for $b,y,s$. A label 3 requires its own coefficient to be 1.

**Finiteness of the heights for arbitrary fixed $a,b$ remains open.** For infinitely many pairs with $a,b>1$, both exact companion powers and every retained local representation are compatible with a non-CM rational comparison at the required level for arbitrarily large target exponents.

## The actual comparison

Take the twist $t=3$ in Bennett–Dahmen. The cubic covariants are $9abxy$ and $27ab(ax^3-by^3)$. Scaling their twisted equation by $(3^2,3^3)$ gives

$$
 E_{x,y}:Y^2=X^3+A_0X+D_0,\qquad
 A_0=3abxy,\quad D_0=ab(ax^3-by^3),\quad
 \Delta=-432(ab)^2F^2,\quad j=6912ab(xy)^3/F^2.
$$

For another of their twists $t\in\{\pm1,\pm3\}$, twist this normalized curve by the square class of $3t$, on both sides of a comparison. Exchanging the two signed companion terms twists both curves by $-1$. At $\ell\nmid6ab$ dividing $F$, the displayed model is minimal multiplicative with $v_\ell(\Delta)=2v_\ell(F)$, since $\ell\nmid xy$. Everywhere else outside $S=\{\ell:\ell\mid6ab\}$ it has good reduction. Thus this choice meets Proposition 4.2.

For an actual $F=Z^p$, $p>163$ prime, Proposition 8.1 supplies a newform of level $N_S(E)=\prod_{\ell\in S}\ell^{f_\ell(E)}$, where $f_\ell$ denotes the conductor exponent. Proposition 8.3 bounds $p$ effectively for a nonrational newform by (41), in terms of $S$. Unless $a=b=1$, the form is irreducible since $a/b$ is not a rational cube. Beyond (41), Theorem 8.4 then requires a **global** isomorphism on $p$-torsion to a specialization of this same twisted family at integral $(x_1,y_1)$, with $F(x_1,y_1)$ an $S$-unit and conductor exactly $N_S(E)$. At index 2 the companion family is identical. The theorem allows nonprimitive reference parameters, and common scaling of those coordinates amounts to a quadratic twist. [Bennett–Dahmen, §§4, 5.1 and 8, especially (36) and Theorem 8.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=26)

At $\ell\ge5$ dividing $a$, the actual depth $v_\ell(j)=m+3v_\ell(x)$ can be large. Take $\pi^6=\ell$ and adjoin $\mu_6$. Scaling by $(\pi^{2m},\pi^{3m})$ gives good reduction

$$
 \bar Y^2=\bar X^3-\overline{(ab/\ell^m)b}\,\bar y^3 .
$$

Indeed $A_0/\pi^{4m}$ has positive valuation and $D_0/\pi^{6m}$ is a unit. The descent action on the reduction scales the two coordinates by the corresponding powers of $\sigma\pi/\pi$, with the residue-field action. Good reduction identifies prime-to-$\ell$ torsion equivariantly and preserves the Weil pairing. Consequently the representation depends at most on the residue square class of the unit $y$ for fixed $a,b$, because multiplying $\bar y$ by a square rescales the constant by a sixth power over the residue field. At $\ell\mid b$ interchange the roles, with constant $+\overline{(ab/\ell^m)a}\,\bar x^3$. The tame inertia order is $6/\gcd(6,m)$ and $f_\ell=2$. In particular a simple divisor of $a$ excludes the unscaled opposite axis $(1,0)$, whose curve has constant $a^2b$ of valuation 2 and inertia of order 3. The actual inertia has order 6 (still detectable for $p>163,\ p\ne\ell$). A simple divisor of $b$ excludes $(0,1)$ in the same way. [Serre–Tate, good reduction and torsion](https://annals.math.princeton.edu/1968/88-3/p05)

## A nonaxis rational comparison

Take any squarefree $a>1$ with $a\equiv1\pmod{72}$ such that $b=512a-1$ is squarefree. There are infinitely many. Among $a\le M$ in this progression, each prime $\ell\ge5$ forbids two residue classes modulo $\ell^2$, discarding at most $2M/(72\ell^2)+O(1)$. Only $\ell\le\sqrt{512M}$ occur, and $2\sum_{j\ge5}j^{-2}<1$. Neither 2 nor 3 divides $ab$. Thus a positive proportion of the progression remains. For each such pair both unscaled axes are excluded as above.

**Theorem.** Fix any one of these pairs. For every two odd prime labels $r,s\ge5$, including $r=s$, and every prime $p>163$ outside $S$, there are primitive nonzero signed $x,y$ with both absolute companion powers exact, $F>1$ a local $p$-th power throughout $S$, and symplectic isomorphisms

$$
 E_{x,y}[p]|_{G_{\mathbb Q_\ell}}\simeq E_{8,-1}[p]|_{G_{\mathbb Q_\ell}}
 \quad(\ell\in S),\qquad N_S(E_{x,y})=N(E_{8,-1})=108(ab)^2.
$$

Each coefficient-prime valuation of its occupied cube coordinate can be prescribed independently throughout the progression permitted by its original label. If also $p\nmid rs$ and $\gcd(rs,p-1)=1$, the local power and the symplectic match can hold at $p$ as well. This includes infinitely many $p$ for each $r,s$, by Dirichlet with $p\equiv2\pmod{\operatorname{lcm}(r,s)}$. The controls may be chosen in each positive additive placement with a prime of valuation one in $F$. In this family the first companion is even, and the second companion and the designated value are odd.

**Reference and the two small places.** Write $E_*=E_{8,-1}$. It has $F(8,-1)=1$, $A_*=-24ab$, $D_*=ab(1024a-1)$ and $j_*=-2^{17}3^3ab$. Its negative rational $j$-invariant has 2-adic valuation 17, absent from the list of rational CM invariants. It has good reduction away from $S$. [Rational CM invariants, Daniels–Lozano-Robledo, p. 1](https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2014/01/Daniels_and_Lozano-Robledo_2.pdf#page=1)

* At 2 take $4\mid x,\ y\equiv-1\pmod8$. Then $v_2(A_0)\ge2$, $D_0\equiv1\pmod8$. Put $d^2=D_0$ in $\mathbb Q_2$, $\pi^3=2$. The change $X=\pi^2 U,\ Y=\pi^3 V+d$ gives $V^2+dV=U^3+(A_0/\pi^4)U$, reducing to $V^2+V=U^3$. Over the splitting field of $\pi$, the semilinear action scales $U$ by $(\sigma\pi/\pi)^2$ and fixes the coordinate $V$ apart from residue Galois. It is the same for the reference and the actual curve. Inertia has tame order 3, hence $f_2=2$.
* At 3 take $x\equiv8,\ y\equiv-1\pmod9$. Then $A_0,D_0$ agree with $A_*,D_*$ modulo 9, both of valuation one. The reference polynomial $f_*(X)=X^3+A_*X+D_*$ is Eisenstein. For a root $\alpha$, $v_3(\alpha)=1/3$, and each difference of distinct roots has valuation $1/2$ because the three unordered pairs are conjugate and the polynomial discriminant has valuation 3. In a common Galois extension splitting $f_*$ and $\pi^4=3$, put $X=\pi^2 U+\alpha,\ Y=\pi^3 V$. The quadratic coefficient $3\alpha/\pi^2$ vanishes in the residue field, the linear coefficient $(3\alpha^2+A_0)/3$ reduces to $\overline{A_*/3}\ne0$, and the constant $(\alpha^3+A_0\alpha+D_0)/\pi^6$ has positive valuation. Both reductions are the smooth curve $V^2=U^3+\overline{A_*/3}\,U$. The descent on $U,V$ has scale factors $(\sigma\pi/\pi)^{2,3}$ and translation $(\sigma\alpha-\alpha)/\pi^2$ on $U$, the same for both curves including wild inertia. The original minimal discriminant has valuation 3, and Tate's algorithm at the singular origin with $v_3(D_0)=1$ gives type II and conductor exponent 3. [Tate's algorithm, Cremona §3.2](https://johncremona.github.io/book/fulltext/chapter3.pdf#page=5)

Thus the reduced curves with descent give local symplectic matches on all prime-to-place torsion at 2 and 3. Together with the tame calculation they give the claimed conductor and the same possible pairing multiplier 1 everywhere in $S$. Twisting both local representations by the same quadratic character preserves the matches.

**Simultaneous construction.** Take $0<i<r,\ 0<j<s$ with $3i+1=hr,\ 3j+1=ks$. Set $x=a^i U^r,\ y=b^j V^s$. Then $ax^3=(a^h U^3)^r,\ by^3=(b^k V^3)^s$, with signs allowed. Use the following independent conditions.

* At $\ell\mid a$ prescribe $v_\ell(U)\ge0$ arbitrarily and take $V\equiv(-1)^{j+1}\bmod\ell$. Since $b\equiv-1$, this gives $y\equiv-1$. At $\ell\mid b$ prescribe $v_\ell(V)\ge0$ arbitrarily and take $U\equiv8^h\bmod\ell$. Since $8^3a\equiv1$, this gives $x\equiv8$. The nonvanishing coordinate therefore agrees with the reference in each reduced curve. The allowed depths on the occupied coordinates are exactly $i+r\mathbb Z_{\ge0}$ and $j+s\mathbb Z_{\ge0}$.
* Take $U$ even and $V\equiv(-1)^{j+1}\pmod8$. At 3 the maps on units modulo 9 with powers $r,s$ are bijective, so impose the required residues for $x,y$. At every $\ell\in S$ we now have $F\equiv1\pmod\ell$, hence $F\in\mathbb Q_\ell^{\times p}$.
* Under the extra hypothesis at $p$, powering by $r,s$ is bijective on $\mathbb Z_p^\times$. We may approximate $(8,-1)$ arbitrarily closely with the same power parametrization. Taking $F\equiv1\pmod{p^3}$ gives a local $p$-th power by Hensel's lemma. For the torsion, over the characteristic-zero open set $F\ne0$, the scheme of pairing-preserving isomorphisms from $E_*[p]$ to the family's $p$-torsion is finite étale. It has the rational identity above $(8,-1)$. Étale openness on $\mathbb Q_p$-points supplies the symplectic match throughout some neighbourhood. This step includes the action at the residual characteristic. [Česnavičius, §2.8](https://arxiv.org/pdf/1405.2009#page=10)

To specify a global defect, choose a prime $w_0\nmid 3rs$ outside $S\cup\{p\}$ with $w_0\equiv2\pmod{3r}$. Put $V\equiv1\bmod w_0^2$. Raising to $3r$ is bijective on $\mathbb F_{w_0}^\times$, so $a^{3i+1}U^{3r}+b^{3j+1}V^{3s}$ has a simple unit root modulo $w_0$. Choose a lift different from its unique root modulo $w_0^2$. The Chinese remainder theorem realizes all conditions. Fix either variable first, then require the other to be a unit at its additional prime divisors. At the already prescribed places the conditions guarantee coprimality. Choose both signs and take the positive companion large enough for $F>1$ (both positive are also allowed). Thus $\gcd(ax,by)=1$, both original companion powers hold globally, and $v_{w_0}(F)=1$. Indeed this last prime distinguishes the two global representations in the controls. The control has multiplicative reduction of discriminant valuation 2 while $E_*$ has good reduction there. The equality would instead give $p\mid v_q(F)$ at **every** prime of its designated base.

## Unit coefficients and the finiteness gap

For a genuine designated power there is a further distinction at the small primes. If $q\in\{2,3\}$ divides $Z$, primitivity gives $q\nmid abxy$ and

$$
 v_q(j)=v_q(6912)-2p\,v_q(Z),\qquad v_2(6912)=8,\quad v_3(6912)=3.
$$

For $p>163$ this valuation is negative and indivisible by $p$. Over a Tate splitting extension of degree at most two, the valuation is multiplied by at most two. Thus the Tate parameter has valuation indivisible by $p$, and inertia on $E[p]$ contains an element of order $p$, since the radical has ramification degree $p$ over the maximal unramified field. This excludes every comparison with integral $j$ at that same $q$, including all axes and the displayed nonaxis reference. The constructed controls have $F$ prime to 6. For other rational specializations, a negative $q$-adic valuation of their own $j$ can survive this test. [Tate uniformization, Silverman, Appendix C §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456) · [Bennett–Dahmen, §6](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=20)

There is a global test for every axis, including its scalings and twists. For a genuine $F=Z^p,\ Z>1,\ p>163$, any prime $q\mid Z$ gives $v_q(j)=v_q(6912)-2p\,v_q(Z)<0$ by primitivity, so the actual curve is non-CM. The axis curves have $j=0$. For $p\equiv1\bmod3$ their mod-$p$ images normalize a split Cartan (the CM action splits), impossible for this actual curve by Bilu–Parent–Rebolledo. Bennett–Dahmen's Theorem 13.2 uses this type of argument when the complete nonzero coprime $S$-unit list has $v_2(F)\in\{1,4\}$. Here $F(8,-1)=1$ escapes that hypothesis, and the target is non-CM. Its local matches at $p$ can even include $p\equiv1\bmod3$, by combining the two prime progressions. [Bilu–Parent–Rebolledo, Theorem 1.1 and Corollary 1.3](https://www.numdam.org/item/10.5802/aif.2781.pdf#page=4) · [Bennett–Dahmen, Theorem 13.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=51)

If $b=1<a$, the axis $(0,1)$ gives $F=1$ and $E_*:Y^2=X^3-a$. For any reduced $r\ne3$ choose $3i+1=hr$ and take $x=a^i U^r$ and $y=V^s$ for any reduced $s$. With $U$ highly divisible and $V$ close to 1 at every place of $S\cup\{p\}$, these two genuine powers approximate the axis simultaneously for every fixed prime $p>163$ outside $S$. One may take $U,V>0$ coprime with $\gcd(a,V)=1$. The étale argument gives the symplectic matches even at $p$, and Hensel gives local $p$-th powers. At each place of $S$ both curves have integral $j$ and potentially good reduction. Their finite inertia images on prime-to-place torsion have order dividing 24. At $p>163$ averaging over each ramification group preserves invariant dimensions on reduction modulo $p$, hence determines the characteristic-zero conductor exponents from these local representations. Thus the truncated conductor equals the conductor of $Y^2=X^3-a$, computable by Tate's algorithm. Interchanging the companions treats $a=1<b$. This axis calculation asserts local compatibility for these parameters. [Serre–Tate, §2](https://annals.math.princeton.edu/1968/88-3/p05)

If $a=b=1$, the cubic factors over $\mathbb Q$, and both companions can carry label 3. The published signed two-cube results exclude every $3\le e\le10^9$. The remaining prime labels have $e>10^9,\ e\equiv1\bmod3$ outside Chen–Siksek's four residue lists. Jaswal's version 2 preprint claims the whole two-cube result. We use the published range. [Chen–Siksek, Theorems 1–2](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3) · [Freitas, Theorem 3](https://arxiv.org/pdf/1601.06361#page=2) · [Preprint status and precise ranges](ReciprocalRadical.md#what-the-newer-inputs-would-change)

For all $a,b$, the fixed-product theorem handles $e=3$ since $c=1$. Every fixed $e\ge4$ is finite by Darmon–Granville for the fixed coefficients and hyperbolic signature $(3,3,e)$. In particular the finitely many designated primes dividing $6ab$ cause no unbounded-exponent case. If a specified $q\ge5$ divides $Z$, the removed-prime comparison bounds $e$ in terms of $a,b,q$. The universal cube-free prime may divide $ab$, and a divisor of $Z$ can grow. Designating a term carrying a fixed divisor of $ab$ puts the free coefficient $c$ into the other pair, so the bound then depends on $c$. Beyond these cases the missing implication is a global obstruction to the rational residual match at the actual $F=Z^p$, or a separate bound for $p$. The local theorem excludes the two unscaled axes on its squarefree family and explains precisely why that does not suffice to bound heights there. [Fixed-product and removed-prime results](CubicSupport.md#the-comparison-at-a-divisor-of-the-designated-power) · [Darmon–Granville](https://doi.org/10.1112/blms/27.6.513)

**Verification.** Run `gp -fq < verify_fixed_companion_comparison.gp`. At $a=145, b=74239, (r,s,p)=(5,7,317)$, it checks both integer powers, coprimality, $F\equiv1\bmod317^3$, $v_{47}(F)=1$, and the conductor exponents of both curves at every $\ell\mid6ab$. The reference conductor is $12514802105054700$. The modulus at 317 in this replay certifies the local power. The torsion assertion there uses an unspecified sufficiently small neighbourhood in the proof. The three Lean declarations prefixed `fixed_companion_` check the power parametrization and the two coordinate changes. The conductor, descent, CRT and infinite-family arguments are written proofs. [PARI replay](../scripts/verify_fixed_companion_comparison.gp) · [Lean source](../lean/ThreePowers.lean)
