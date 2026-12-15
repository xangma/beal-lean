# Two square-target curves at the same exponent

Let $U,V,W$ be the terms of a primitive positive sum in any order, all greater than one, with $8\mid UVW$. Put $D=\operatorname{sf}(UVW)$, $b=\max(163,P(D))$, with $P(1)=1$. Suppose $U=x^p$ for a prime $p>b$. For $A=V,W$ put
$$
 R_A=\prod_{\substack{\ell\mid A,\ \ell\nmid 2D\\p\nmid v_\ell(A)}}\ell,\quad
 d_A=\operatorname{sf}(A),\quad M_D=2^8D_{\rm odd}^2 .
$$
Write $E_A$ for the Bennett–Skinner curve with $A$ as the **weighted power input** and the other companion as the square side. The following conclusions hold at every height.

* If $R_V,R_W>1$, the two $p$-division fields intersect in exactly $\mathbb Q(\mu_p)$. The joint image is the full group of pairs of matrices with equal determinant.
* If an odd prime $t<p$ divides $U$, each companion separately satisfies
  $$
  \prod_{\ell\mid R_A}(\ell+1)\ \ge
  \frac{12\log p}{\psi(M_D)\log(t+1+2\sqrt t)},\qquad
  \psi(n)=n\prod_{\ell\mid n}(1+1/\ell).                                      \tag{1}
  $$
  In particular, for one obstructing prime on each companion, **the smaller of the two primes plus one** satisfies this lower bound. All other depths and supports are free.

In a three-nonunit-power equality there is a term $U$ carrying an odd prime $t\le T_D=\max(3,P(D))$. Take an odd prime factor of $D$ if one exists. Otherwise both odd terms are squares. An odd term divisible by 3 qualifies. If both are units at 3, each is $1\bmod3$. Their sum is $2\bmod8$ whereas $8$ divides the even term. The even term is then their difference and qualifies at 3.

For **each** eligible $U$ put $p=e(U)$, its least actual reduced label. If $p>K(D)=\max(b,(1+b)^{2\dim S_2(\Gamma_0(M_D))})$, then $p$ is prime and the earlier removed-prime theorem gives $R_V,R_W>1$. At fixed $D$, (1) forces a prime to grow on **each** companion as such $p$ tends to infinity, since a product over a bounded set of distinct primes is bounded. An effective lower bound for the largest prime in each nonempty support is the first positive integer $y$ for which the product of $\ell+1$ over all primes $\ell\le y$ reaches the right side of (1). At most one of the products contains $p$. [Existence and bounded-level theorem](SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound) · [Open question](../research/results/squares.md#one-bounded-exponent-when-both-square-target-levels-grow)

## The two models on the same integers

Choose signed terms $u,v,w$ of magnitudes $U,V,W$ with $u+v+w=0$. For $E_V$, multiply $u,v$ by $-\operatorname{sgn}(w)$, so their sum is $W=Cz^2$, $C=d_W>0$. Extract the positive $p$th-power-free coefficient $B$ of $V$. Since $p$ is odd, the signed equation uses integer roots on both inputs. Put the resulting signed inputs in the integral model's order $I,J$. For $E_W$ interchange $v,w$. The input rooted at $U$ is nonunit, even if the extracted root on the weighted term is a unit. Pairwise coprimality is inherited. Write $h=Cz$ for the chosen sign of the square root, and $\tau=1,1/2,1/8$ for models $E_1,E_2,E_3$. Completing the square gives
$$
 y^2=x(x^2+2\tau h x+\tau^2 CJ),\qquad h^2=C(I+J),\qquad
 j=64(4I+J)^3/(IJ^2).
$$
In particular both invariants have the same rational parameter. For $s=v/u$ let $F(s)=64(4+s)^3/s^2$. They are respectively $F(s)$ and $F(-1-s)$, replacing the argument by its reciprocal when $U$ occupies $J$ on that curve. The factors $\tau,h,C,J$ retain the actual twists when comparing traces. [Bennett–Skinner, §2 and Lemma 2.1](https://doi.org/10.4153/CJM-2004-002-2)

At an odd $t\mid U,\ t\ne p$, both curves are multiplicative. On each, $p$ divides the minimal discriminant depth $v_t(I)$ or $2v_t(J)$. Its unramified residual trace is $\epsilon(t+1)$, where the tangent calculation gives
$$
 \epsilon=\left(\frac{\kappa\tau h}{t}\right),\qquad
 \kappa=-1\ (t\mid I),\qquad \kappa=2\ (t\mid J).                            \tag{2}
$$
Indeed the reduced cubic is $x(x+\tau h)^2$ in the first case and $x^2(x+2\tau h)$ in the second. The two actual roots $h_W=d_W z_W,\ h_V=d_V z_V$ obey
$$
 (h_W/h_V)^2\equiv \eta\,d_W/d_V\pmod {t^{v_t(U)}},
 \qquad \eta=+1\ \text{for a summand }U,\quad \eta=-1\ \text{for the height }U.
$$
This follows from $W\equiv\eta V\bmod U$. Thus (2) uses two specified signs. For example, their product is the quadratic character of $\kappa_V\tau_V\kappa_W\tau_W h_W/h_V$, with subscripts on $\kappa,\tau$ denoting the curves. For $t<p$ the unramified Frobenius has distinct eigenvalues $\epsilon,\epsilon t$ in $\mathbb F_p$. This determines the full local residual module on each curve, even if the original terms agree to much greater $t$-adic depth. The trace-degree estimate works for either product of signs.

The true companion powers give additional integer conditions. For an actual odd label $e$ on $A$, the base is $d_A v^2$, and $|z_A|=d_A^{(e-1)/2}v^e$. At $\ell\nmid2D$ the depth on $A$ is $2e\,v_\ell(v)$. For a fourth power it is $4v_\ell(v_4)$ with $v_4$ the actual fourth root, and $|z_A|=v_4^2$. Thus if $R_A=q$ the depth at $q$ is even, divisible by $e$, and indivisible by $p$. At all other primes outside $2D$ the depth is divisible by $\operatorname{lcm}(2,e,p)$, using $e=4$ in the fourth-power case. A companion which also carries $p$ has $R_A=1$. Coprimality places the two nonempty supports on different integers.

In particular the exact singleton problem has the following signed integer constraint. Set $L_A=\operatorname{lcm}(2,e_A)$ for an actual label on each companion, and take $A_0$ to be its entire part supported on $2D$. Then $A_0$ is an $e_A$th power, $\operatorname{sf}(A_0)=d_A$, and
$$
 x^p=\pm V_0 q_V^{L_V h_V'}v_0^{p L_V}
       \ \pm W_0 q_W^{L_W h_W'}w_0^{p L_W}.
$$
Here $h_A'=v_{q_A}(A)/L_A>0$ is prime to $p$. The remaining root on each side is prime to $2Dq_A$, and the original summand positions fix the signs. This follows prime by prime since $p\nmid L_A$. Conversely these factors recover the indicated companion powers and their single obstructing primes when the stated supports, coprimality and square classes hold. Both $A_0$ and the roots may vary at fixed $D$. This is the global condition on the two companions that the local trace tests below do not recover.

## Conductors and joint image

For $E_V$ the odd prime-to-$p$ conductor is $C_{\rm odd}^2\prod_{\ell\mid B,\ \ell\ {\rm odd},\ \ell\ne p}\ell$. At $p$ the torsion module is finite flat in the good reduction case. In the multiplicative case it is finite flat precisely when $p$ divides the discriminant depth, always true on $U$, and true on $V$ exactly when $p\nmid B$. In the latter test $p$ can divide the root without dividing $B$. If $p\mid B$, a weight-two comparison retains $p$ once. A prime-to-$p$ level in weight two would give a finite flat residual representation there. The opposite curve has good reduction at this same $p$ since $p\mid z_V,\ p\nmid d_V$. Good reduction at the residual characteristic does not supply the usual unramified Frobenius comparison.

Writing $k=v_2(UVW)\ge3$, the total residual conductor exponent at 2 on an even square side is 5 for even $k$ and 8 for odd $k$. For an even power input it is $5,3,3,0$ at $k=3,4,5,6$, respectively. At $k\ge7$ it is zero precisely when $p\mid k-6$, and one otherwise. Here the multiplicative minimal depth is $2(k-6)$. These rows and the finite-flat criterion follow from the integral models and Tate's parameter. For our bound it suffices that there is a comparison of weight two and trivial character at a level $N_V$ with $R_V\mid N_V\mid M_D R_V$, with the same statement for $W$. Indeed Bennett–Skinner's Lemma 3.3 gives the odd part just computed including the factor $p$ when $p\mid B$, and a dyadic exponent at most eight. Its hypotheses are a primitive solution, $p\ge7$ and input root product different from $\pm1$. In the exceptional depth $k=6+mp,\ m\ge1$, the bound allows a superfluous 2 in a comparison level. The residual exponent uses the full depth. Trivial character here is part of the weight-two theorem, also when a moving prime is $1\bmod p$. Thus $\gcd(N_V,N_W)\mid M_D$ and $t$ is omitted on both, even when $t\mid D$, since $t\mid U$ and $t\nmid BC$. [Local conductor and weight proof](SquareTargetLevels.md#the-residual-conductor-and-the-weight) · [Bennett–Skinner, Lemmas 3.2–3.3](https://doi.org/10.4153/CJM-2004-002-2)

At every $\ell\mid R_V$, $E_V$ is multiplicative with $p\nmid v_\ell(\Delta_{\min})$. Its inertia contains a transvection. Indeed over the unramified splitting extension with $\mu_p$ adjoined the Tate parameter still has valuation indivisible by $p$ because the ramification index is 1 away from $p$ and $p-1$ at $p$. Its $p$th root has ramification index $p$, giving a nonidentity upper unipotent in a Tate basis. Since $\ell\mid z_V$ and the discriminant of $E_W$ is a unit, $E_W$ has good reduction. For $\ell\ne p$ its reduction on the displayed chart is $y^2=x^3+\tau^2 C J x$. Its trace is zero when $\ell\equiv3\bmod4$, by pairing $x$ with $-x$. These roles reverse at every $\ell\mid R_W$. The opposite reduction types also preclude an isogeny over $\overline{\mathbb Q}$, by persistence of potentially good versus multiplicative reduction. [Tate uniformization](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf)

Each projection is ${\rm GL}_2(\mathbb F_p)$. Mazur excludes a rational invariant line for $p>163$. Conjugating a transvection by an element moving its unique fixed line gives two transvections with different lines. In a basis of those lines their powers give every upper and lower elementary matrix over the prime field. Those matrices generate ${\rm SL}_2$, and the determinant is the surjective cyclotomic character. Now at least one of the disjoint nonempty supports contains an $\ell\ne p$. Inertia there gives a pair $(u,1)$ with $u$ a transvection, after exchanging the curves if necessary. Its conjugates inside the joint image generate ${\rm SL}_2(\mathbb F_p)\times1$. Surjectivity onto the second factor and equality of determinants now give
$$
 {\rm im}(\bar\rho_V,\bar\rho_W)
 ={\rm GL}_2(\mathbb F_p)\times_{\mathbb F_p^\times}{\rm GL}_2(\mathbb F_p).
$$
Over $\mathbb Q(\mu_p)$ the image is the direct product of the two special linear groups. This proves the asserted field intersection, including when a support is the singleton $\{p\}$. [Mazur, Theorem 1](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=2)

## What the common removed prime bounds

For each comparison form $f_A$ take its own coefficient prime over $p$. By (2), $t+1-\epsilon_A a_t(f_A)$ has nonzero rational norm divisible by $p$ in the trace field. The norm is nonzero because each conjugate satisfies $|a_t|\le2\sqrt t<t+1$. This works with ramified coefficient primes. Consequently
$$
 \frac{\log p}{\log(t+1+2\sqrt t)}
 \le [\mathbb Q(a_t(f_A)):\mathbb Q]
 \le \dim S_2(\Gamma_0(N_A))\le\frac{\psi(M_D)}{12}\prod_{\ell\mid R_A}(\ell+1).
$$
The orbit lies in weight two with trivial character. The last inequality is the genus formula (at level greater than one there are at least two cusps), together with $N_A\mid M_D R_A$ and coprimality. In particular $p$ divides both signed Hecke determinants at $t$ on the respective newspaces. The intersection theorem explains why replacing those spaces by a single one at their level gcd cannot identify the residual representations. [Deligne, Théorème 8.2](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=31) · [Dimension formula, §6.1](https://wstein.org/msri06/stein/main.pdf#page=108) · [Earlier single-curve comparisons](WholeFreySpaces.md) · [Cutoff depending on a single level](SingleFreyPrime.md#the-exact-conductor-for-arbitrary-right-support)

## Controls for the two trace tests

Take $t=3$ and fix any prime $p>163$ and any two distinct odd primes $e_1,e_2\ne p$. By Dirichlet and CRT choose distinct primes $q_1,q_2>5$, both $-1\bmod pe_1e_2$, with $q_1\equiv7\bmod8,\ q_2\equiv3\bmod8$.

At each exact level $2q_i$, Ribet's theorem as proved by Yoo supplies a weight-two newform of trivial character with $U_2=+1,\ U_{q_i}=-1$ and residual semisimplification $1\oplus\chi_p$ at a coefficient prime. The squarefree level is prime to $p$, with one plus sign followed by one minus sign, and $q_i\equiv-1\bmod p$ is precisely the applicable condition. Hence at the same coefficient prime $a_3\equiv4$ and $a_{q_j}\equiv0\bmod p$ for $j\ne i$. The prime divisors common to the two signed newspace determinants at 3 are unbounded as the two singleton levels vary, even on these specified sign spaces and with the cross traces imposed. These particular forms have reducible residual representations. [Yoo, Theorem 2.2(2), also Theorem 5.1](https://arxiv.org/pdf/1409.8342#page=5)

For actual Frey curves take the earlier primitive identity at $D=2$, now with these moving primes. Choose odd $j\in\{3,5,7,9,11\}$ with $pj\equiv2\bmod5$, so $5\nmid j$. Put
$$
 k=2^{pj-2}c^{10p},\quad U=4k=(2^jc^{10})^p,\quad V=(k-1)^2,\quad W=(k+1)^2 .
$$
Choose positive odd $c$ with $v_t(c)=1$ for each $t\in\{3,5,e_1,e_2,p\}$ and
$$
 k\equiv 1+q_1^{e_1}\pmod{q_1^{e_1+1}},\qquad
 k\equiv-1+q_2^{e_2}\pmod{q_2^{e_2+1}}.
$$
At $q_1$ the element $2^{-(pj-2)}$ is a square. At $q_2$ its negative is a square since both $-1$ and 2 are nonsquares. Both specified residues modulo $q_i$ are fifth powers since $5\mid pj-2$. Thus they are tenth powers, and $p$-powering permutes the residue units. Hensel gives the displayed lifts ($q_i\nmid10p$), then CRT gives infinitely many $c$. These integers have $U+V=W$, are pairwise coprime, and $U$ has maximal exponent $p$ by its depths $pj,10p$ at 2 and 3. The indicated depths on $V,W$ are $2e_1,2e_2$. The two prescribed odd-companion labels hold locally at $2,3,5,p,e_1,e_2,q_1,q_2$. At $q_i$ powering by either label permutes units. At an odd prime $t\mid c$ both squares are $1\bmod t^2$, hence have local roots even when the label is $t$. Odd powering permutes dyadic units. Globally both odd terms have maximal exponent two, since $k>9$ is a fifth power and neither neighbour can be a proper power by Mihăilescu. [Prior control and coprimality](SquareTargetLevels.md#an-exact-additive-control-at-fixed-squarefree-part) · [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

Here $U$ is the only term with an odd prime divisor at most $T_D=3$. Both integral curves have $C=1$, $J=\pm U$, $\tau=1/8$ and $z_W=1+k,\ z_V=1-k$. Their comparison levels are exactly $2R_V,2R_W$, since $p\mid U,\ p\nmid v_2(U)-6$ and the odd square sides have coefficient one. Both curves are split at 2 (the tangent polynomial is $s^2+s=(z-1)/4=0\bmod2$) and at 3 by (2). At $q_i$ the curve with vanishing weighted input has tangent coefficient $-z/8\equiv-1/4$, a nonsquare since $q_i\equiv3\bmod4$. The other curve has trace zero. At a retained multiplicative prime away from $p$, the nontrivial inertia fixes a unique line, so the unramified quotient records the split sign. Thus on exact additive data the two irreducible comparisons can have arbitrarily large trace degrees at 3 with these signs. Their supports can have further obstructing primes. The singleton newforms certify the determinant assertion at the two specified levels. Their residual images cannot realize the Frey pair.

The missing step for the stated question is a restriction from **both global companion roots** that bounds one of the two trace degrees, bounds one obstructing product, or otherwise prevents simultaneous escape on all eligible terms of a single equality. Neither the two signed traces at the common removed prime nor the joint division-field intersection gives it. Even the genuine singleton case remains open. One bounded exponent would still leave the other labels and isolated counterexamples. [Arithmetic replay](../scripts/verify_paired_square_targets.py)
