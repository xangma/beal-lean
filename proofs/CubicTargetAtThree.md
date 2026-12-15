# A target power divisible by three

Write a primitive three-power equality as
\[
 A+B=Z^p,\qquad A=ax^3,\quad B=by^3,\quad 3\mid Z,\quad Z>1.
\]
Here \(a,b\) are fixed positive coprime cube-free integers other than the pair \((1,1)\), \(x,y\) are signed, \(\gcd(ax,by)=1\), and \(p>3\) is prime. The absolute companion terms are nonunit powers with independently reduced labels. Any designated term can occupy this position since moving a companion to the other side changes the sign of its cube coordinate. Primitivity gives \(3\nmid abxy\). Reduction modulo 9 gives \(a^2b\equiv\pm1\bmod9\). [Cubic norm at three](CubicNormFactor.md#the-complete-obstruction)

## An effective bound from the retained companion primes

Put \(D=\prod_{\ell\mid ab,\,\ell\ge5}\ell\) and take the square-free product
\[
 R=\prod_{\substack{\ell\ge5,\ \ell\nmid ab,\ \ell\mid xy\\
                      p\nmid v_\ell(xy)}}\ell .
\]
All products here are over rational primes. **For every such equality**
\[
                 12\log p\ \le\ (8DR+1)\log(4+2\sqrt3).                 \tag{1}
\]
When \(Z\) is even the factor 8 can be replaced by 2. In particular, bounding just the primes in \(R\) bounds \(p\) effectively, with arbitrary multiplicities and arbitrary prime divisors of \(Z\). For fixed \(a,b\) this leaves finitely many heights by the fixed-signature theorem, since \(2/3+1/p<1\). This last finiteness gives no effective maximum height. [Darmon–Granville, Theorem 2](https://doi.org/10.1112/blms/27.6.513)

**Exact classical level.** Set \(V=|AB|Z^p,\ t=v_2(V)\). The genuine powers give \(t\ge3\). Permute the signed triple and, if needed, negate all three terms to obtain \(u+v+w=0\), \(v\) even, \(u\equiv-1\bmod4\). Use \(E:Y^2=X(X-u)(X+v)\). At every odd \(\ell\mid V\) it has multiplicative reduction and \(v_\ell(\Delta_{\min})=2v_\ell(V)\). At 2 the possibilities are additive of conductor exponent 3 for \(t=3\), good for \(t=4\), and multiplicative of discriminant valuation \(2(t-4)\) for \(t>4\). Extract the full \(p\)-th powers from each signed term. The remaining coefficients are pairwise coprime with each valuation in \([0,p-1]\), so Dieulefait–Soto's condition (2) holds, including when \(p\) divides a coefficient. Their irreducibility lemma covers the additive and semistable cases. Oddness makes the irreducibility absolute, by the two distinct rational eigenspaces for complex conjugation. Their exact-level theorem gives a weight-two newform \(g\) of trivial character and a coefficient prime \(\lambda\mid p\) realizing \(E[p]\). [Dieulefait–Soto, Proposition 3.1, Lemmas 3.2–3.3, Theorem 3.4 and Proposition B.1](https://arxiv.org/pdf/1811.05957#page=11) · [Dyadic normalization](JointFreyComparisons.md#the-two-lowered-levels)

More precisely, define
\[
 D_p=\prod_{\substack{\ell\mid D\\p\nmid v_\ell(ab)+3v_\ell(xy)}}\ell,
 \qquad N_{\rm cl}=2^\sigma D_pR,\qquad
 \sigma=\begin{cases}
 3&t=3,\\
 0&t\equiv4\bmod p,\\
 1&\text{otherwise}.
 \end{cases}                                                        \tag{2}
\]
This is the level of \(g\). At odd \(\ell\ne p\) the residual representation retains a multiplicative prime exactly when \(p\nmid v_\ell(V)\). At \(p\) the criterion is finite flatness over \(\mathbb Z_p\). Good reduction gives finite flatness. At multiplicative reduction, the Tate parameter gives finite flatness exactly when \(p\mid v_p(V)\), also after the unramified quadratic extension for nonsplit reduction. In the other case \(p\) occurs once in (2). Thus every prime of \(Z\) is removed, including \(p\) if it divides \(Z\). At \(\ell\ge5\) outside \(ab\) dividing \(xy\), \(v_\ell(V)=3v_\ell(xy)\), also for \(\ell=p\). A prime of \(ab\) uses the full valuation in \(D_p\). For even \(Z\), \(t=pv_2(Z)\) gives \(\sigma=1\). For odd \(Z\) the three cases of (2) apply to the even companion. [Exact level at the residual characteristic](https://arxiv.org/pdf/1811.05957#page=21)

At 3 the semisimplified Tate trace is \(4\epsilon_3\), with \(\epsilon_3=1\) for split reduction and \(-1\) for nonsplit. Since \(3\nmid N_{\rm cl}p\), \(a_3(g)\equiv4\epsilon_3\bmod\lambda\). Write \(d=[\mathbb Q(a_3(g)):\mathbb Q]\). The norm of \(4-\epsilon_3 a_3(g)\) is a positive integer divisible by \(p\), as seen by contracting \(\lambda\) to the trace field. Every conjugate is bounded above by \(4+2\sqrt3\) and below by \(4-2\sqrt3>0\). Hence \(p\le(4+2\sqrt3)^d\). The conjugate newforms at the **exact** level give \(d\le\dim S_2^{\rm new}(\Gamma_0(N_{\rm cl}))\). Martin's Theorem 2 bounds this dimension by \((N_{\rm cl}+1)/12\). This proves (1), with \(8DR\) replaceable by \(2^\sigma D_pR\). [Removed-prime norm proof](ModularDegree.md#what-one-lowered-eigenform-detects) · [Martin, Theorem 2](https://personal.math.ubc.ca/~gerg/papers/downloads/DSCFN.pdf#page=5)

## When the residual prime divides a companion

**For fixed \(a,b\) there is a computable set \(\mathcal E(a,b)\) of natural density zero among primes such that \(p\mid xy\) in a solution implies \(p\in\mathcal E(a,b)\).** It applies even if \(p\mid v_p(xy)\). The two companion powers enter the conductor list through \(v_2(V)\ge3\). For a primitive cubic equation without this depth hypothesis the same density assertion follows using all conductors dividing Bennett–Dahmen's \(2^8 3^5D^2\).

Use the cubic covariant with the fixed twist \(t_0=3\) of Bennett–Dahmen,
\[
 J:Y^2=X^3+3abxyX+ab(A-B),\qquad
 \Delta_J=-432(ab)^2 Z^{2p},\qquad j_J=6912AB/Z^{2p}.
\]
It is semistable outside \(S=\{\ell:\ell\mid6ab\}\). At \(\ell\notin S\) dividing \(Z\) the reduction is multiplicative of discriminant valuation \(2p v_\ell(Z)\), including finite flatness when \(\ell=p\). Everywhere else outside \(S\) it has good reduction. For \(p>163\) the residual representation is absolutely irreducible. Proposition 8.1 supplies a comparison of level \(N_1=\prod_{\ell\in S}\ell^{f_\ell(J)}\), where \(f_\ell(J)\) is the conductor exponent. On our branch \(N_1=2^\tau 3^2D^2\), as calculated below. Beyond the effective cutoff in Proposition 8.3 the target is rational. For example, one may take the enlarged cutoff
\[
       P_0=\max\left(163,\ \left(144\prod_{\ell\mid D}\ell(\ell+1)\right)^{10368D^2}\right)
\]
from the last two inequalities in that proof. It exceeds every prime in \(S\). We use just the resulting elliptic curve \(J_*/\mathbb Q\) of conductor \(N_1\) with \(J_*[p]\simeq J[p]\). For rational elliptic curves the isomorphism over \(\overline{\mathbb F}_p\) descends to \(\mathbb F_p\) by absolute irreducibility and base change for the space of intertwining maps. [Twisted model](FixedCompanionCubes.md#the-actual-comparison) · [Bennett–Dahmen, Propositions 8.1, 8.3 and (41)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=25)

Here \(v_3(j_J)=3-2p v_3(Z)<0\). After the at-most-quadratic splitting extension, the Tate parameter has valuation \(e(2p v_3(Z)-3)\) with \(e\in\{1,2\}\). It gives projective inertia of order divisible by \(p\). Potentially good elliptic reduction has finite inertia image of order at most 24 on prime-to-3 torsion. Thus \(v_3(j_{J_*})<0\) and \(J_*\) is non-CM. The classical curve has trivial residual inertia at 3. Even scalar twists preserve this discrepancy in projective inertia. The two \(j\)-invariants satisfy \(27j_Ej_J^2=(6912-j_J)^3\), by substituting \(AB/(A+B)^2\). The bounded coefficient degree belongs to the cubic comparison. This identity provides no transfer of that degree to \(a_3(g)\). [Serre–Tate, §2](https://annals.math.princeton.edu/1968/88-3/p05)

Take one representative of each rational elliptic isogeny class of conductor \(2^\tau 3^2D^2\), \(\tau\in\{1,2,3,4,6\}\), with \(v_3(j)<0\), forming a finite list \(\mathcal J\). One way to compute it is to compute the rational weight-two newforms at those levels by modular symbols. Enumerating integral elliptic models of those conductors until every rational newform is represented terminates by Eichler–Shimura and modularity. Finitely many good Hecke coefficients distinguish the forms by multiplicity one. Potentially multiplicative reduction and good-prime traces are isogeny invariant. Only the common good trace of the isogeny class is used in the test.

Include all primes up to \(P_0\) in \(\mathcal E(a,b)\). For \(p>P_0\) include \(p\) if for some \(J_*\in\mathcal J\) its trace \(a_p(J_*)\), up to sign, equals the trace of at least one of
\[
       C_x:Y^2=X^3-ab^2,\qquad C_y:Y^2=X^3+a^2b.                         \tag{3}
\]
All these curves have good reduction at this \(p\). If \(p\mid x\), then the reduction of \(J\) is \(Y^2=X^3-ab^2y^3\), the twist of \(C_x\) by the unit \(y\). If \(p\mid y\), it is the twist of \(C_y\) by \(x\). The actual multiplier of the trace is \((y/p)\) or \((x/p)\), respectively.

To compare **at the residual characteristic**, extend the isomorphism of generic \(p\)-torsion to the finite flat group schemes over \(\mathbb Z_p\) by Raynaud's Corollary 3.3.6, since \(1<p-1\). Their special fibres have the same geometric \(p\)-torsion and Frobenius action. In the ordinary case this space is a line on which Frobenius acts by \(a_p\bmod p\), by its quadratic equation. With trivial geometric \(p\)-torsion the trace is zero modulo \(p\). Indeed, a nonzero trace modulo \(p\) would give \(p\mid\#E(\mathbb F_{p^{p-1}})\) by the trace recurrence. The two traces are congruent modulo \(p\), and Hasse bounds their difference by \(4\sqrt p<p\). They are equal as integers. This uses good reduction of *both* cubic-comparison curves at \(p\). The classical curve can be non-finite-flat there. [Raynaud, Corollary 3.3.6](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=29)

At every other \(\ell\mid xy\) outside \(6abp\), the same axis specialization gives the corresponding signed trace of (3) modulo \(p\) by good reduction. It must equal \(a_\ell(J_*)\) as an integer whenever \(4\sqrt{\ell}<p\). One and the same \(J_*\) must pass this test at all these primes, even those of \(p\)-divisible multiplicity. Thus a companion divisor outside \(6ab\) for which every reference misses both signed axis traces gives the effective alternative \(p\le P_0\) or \(p\le4\sqrt{\ell}\).

**Density.** For \(p\equiv2\bmod3\) cubing permutes \(\mathbb F_p\), so both traces in (3) are zero. For \(p\equiv1\bmod3\) Frobenius commutes with the automorphism \((X,Y)\mapsto(\zeta_3X,Y)\). On the rational 2-adic Tate module this automorphism has irreducible polynomial \(T^2+T+1\), hence a two-dimensional centralizer. Injectivity of the map from endomorphisms tensored with \(\mathbb Q_2\) shows the rational centralizer is precisely \(\mathbb Q(\zeta_3)\). The integral Frobenius has norm \(p\), so its trace \(h\) satisfies \(h^2-4p=-3v^2\) for an integer \(v\), by writing it in \(\mathbb Z[\zeta_3]\). Either sign in (3) gives the same discriminant. [Tate, endomorphisms over finite fields](https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf#page=1)

For a fixed non-CM \(J_*\), Serre's open image theorem gives full joint \({\rm GL}_2(\mathbb F_l)\) images at any finite collection of distinct auxiliary primes \(l\) outside a fixed finite set. Chebotarev makes the corresponding conjugacy-stable tests independent in natural density. Trace zero has density zero: modulo \(l\) there are at most \(l^3\) trace-zero matrices out of \((l^2-1)(l^2-l)\) invertible ones. For the discriminant test take \(l\equiv1\bmod3,\ l\ge7\), so \(-3\) is a square. A nonsplit characteristic polynomial fails the test. Such matrices have proportion \(l/(2(l+1))>1/3\), by counting the \((l^2-l)/2\) irreducible monic quadratics and their centralizers of order \(l^2-1\). Testing \(k\) such primes bounds the upper density by \((2/3)^k\). Let \(k\) grow and take the finite union over \(\mathcal J\). This proves density zero. Membership in the stated exceptional set uses only finitely many point counts for a supplied \(p\). [Serre, adelic open image theorem](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=2)

### Conductor of the cubic comparison

Write \(J:Y^2=X^3+LX+M\) with \(L=3abxy,\ M=ab(A-B)\). At each \(\ell\mid D\), \(v_\ell(M)=v_\ell(ab)\in\{1,2\}\), \(v_\ell(\Delta)=2v_\ell(ab)\), and the reduction is additive potentially good and tame, of conductor exponent 2. At 3 the square class of \(-c_6=864M\) gives the torus character. Its valuation is 3 since \(A-B\) is a unit. The character is tamely ramified and the twisted Tate representation has conductor exponent 2. In general a ramified quadratic twist of a Tate representation has exponent twice the conductor exponent of the twisting character, by the inertia invariants and Swan conductor.

For even \(Z\), \(abxy\) is odd and \(v_2(j_J)=8-2p v_2(Z)<0\). The torus character is the square class of the odd unit \(d=27ab(A-B)/2\). If \(d\equiv1\bmod4\) this character is unramified and \(\tau=1\). If \(d\equiv3\bmod4\) its conductor exponent is 2 and \(\tau=4\).

For odd \(Z\), let \(m=v_2(ab)\) and \(M_0=M/2^m\), odd. The even companion has depth at least 3, so \(xy\) is even, \(v_2(L)\ge m+1\), and the displayed model is minimal of discriminant valuation \(4+2m<12\). Tate's algorithm gives the following values.

| \(m\) | Condition | Kodaira type | \(\tau\) |
|---|---|---|---:|
| 0 | \(M\equiv3\bmod4\) | II | 4 |
| 0 | \(M\equiv1\bmod4,\ v_2(L)=1\) | III | 3 |
| 0 | \(M\equiv1\bmod4,\ v_2(L)\ge2\) | IV | 2 |
| 1 | all | II | 6 |
| 2 | \(M_0\equiv3\bmod4\) | \(\mathrm I_0^*\) | 4 |
| 2 | \(M_0\equiv1\bmod4\) | \(\mathrm{IV}^*\) | 2 |

For \(m=0\), shift \(Y\) by 1. The successive tests use \(a_6=M-1,\ b_8=-L^2,\ b_6=4M\). For \(m=1\), \(v_2(a_6)=1\) already gives II. For \(m=2\), shift \(Y\) by 2. The residual cubic is \(T^3+(M_0-1)/2\) modulo 2. When its constant is odd it has three distinct geometric roots. Otherwise it has a triple root at zero and \(v_2(b_6)=4\) gives \(\mathrm{IV}^*\). The conductor entries follow from the minimal discriminant and the number of geometric components. [Tate's algorithm, §§6–7](https://wstein.org/Tables/antwerp/tate/tate.pdf#page=15)

For \(p>P_0\), reduction modulo \(p\) preserves the indicated exponents at \(S\). At the potentially good places the finite inertia image has order prime to \(p\), so taking fixed vectors of every ramification group commutes with reduction. At the potentially multiplicative places the projective Tate class remains ramified since \(v_3(j_J)\equiv3\bmod p\), and \(v_2(j_J)\equiv8\bmod p\) for even \(Z\). The quadratic torus character keeps its conductor. At \(p\) the bounded-level comparison omits \(p\) in both the good and finite-flat multiplicative cases described above.

## What must grow

Along any sequence at fixed \(a,b\) with \(p\to\infty\), (1) forces \(R\ge(12\log p/\log(4+2\sqrt3)-1)/(8D)\). Thus primes of unbounded size must occur in the companions with \(p\nmid v_\ell(xy)\). At such a prime the original companion label \(h\) still satisfies \(h\mid3v_\ell(xy)\), so that term cannot also have label \(p\). If the primes in \(R\) other than \(p\) stay bounded, eventually \(p\mid xy,\ p\nmid v_p(xy)\) and \(p\in\mathcal E(a,b)\). Outside that set the lower bound holds with \(p\) omitted from the product. If \(\mathcal J\) is empty, \(p\le P_0\) outright.

When \(p\) is retained, the right side of (1) can already grow linearly in \(p\). The fixed-curve trace match at such a \(p\) has no established upper cutoff. When the other retained companion primes grow, (2) allows the classical trace degree to grow. Neither branch yields the proposed \(P_3(a,b)\). These restrictions apply in particular to a least-height counterexample, irrespective of either companion label, both placements of parity and the cube-free part of \(Z\).

The Lean file checks the shared \(j\)-identity, the integral trace lift in the Hasse interval, the Eisenstein discriminant, and the earlier norm inequality. The PARI/GP replay checks the conductor table on its dyadic residue classes and the signed local models described in the record. The modular, finite-flat and density arguments are written proofs. [Lean source](../lean/ThreePowers.lean) · [Conductor replay](../scripts/verify_cubic_target_conductors.gp) · [Evidence record](../research/results/cubes.md#moving-target-prime-dividing-a-cubic-companion)
