# A retained prime restricts the divisors of the designated power

Let a positive primitive Beal equality have largest reduced exponent $p\ge5$. Isolate any term with that label. Absorb the signs into odd powers and extract all $p$-th powers from the other terms, obtaining

$$
                  a u^p+b v^p=w^p .
$$

Here $a,b$ are positive, coprime and $p$-th-power-free. The absolute values of the two terms still have their original exponents. Suppose an actual odd prime $\ell\ne p$ is retained, meaning $p\nmid v_\ell(XYH)$. Order the other terms so that $\ell\mid a$, and write $m=v_\ell(a)\in\{1,\ldots,p-1\}$. If this term is $A^r$, then $m\equiv r v_\ell(A)\bmod p$. The two companion labels enter through these actual coefficients. The comparison itself applies already to the compressed equation. The [diagonal test](DiagonalFreyPrime.md) gives cases in which this witness is guaranteed.

**Theorem.** For each such $p,a,b,\ell$ there is a positive-density Chebotarev set of primes $q\equiv1\bmod p$, disjoint from $2pab$, none of which can divide $w$. If $b\ne2^{p-4}$, the set can be chosen so that both local actions under comparison are nonidentity unipotents in the split case, yet their required Weil-pairing multipliers are incompatible. If $b=2^{p-4}$, scalar Frobenius at $q$ already gives a contradiction.

This excludes every designated base having even one of these divisors, with arbitrary further prime factors and multiplicities. The nonidentity case always applies when $w$ is even. The theorem applies at every height, in either sign placement, with fourth powers in either companion term, repeated labels and moving levels. Its set depends on the extracted coefficients and $p$. The equality does not force the base to meet this set.

## What the equality supplies at two places

Use the dyadically normalized classical Frey curve $E$. Its determinant on $E[p]$ is cyclotomic, and the [full-image theorem](FreyDivisionFields.md) gives image $\mathrm{GL}_2(\mathbb F_p)$. Fix a global $\zeta_p$, a place over $\ell$, and inertia $\tau$ sending $\ell^{1/p}$ to $\zeta_p\ell^{1/p}$. Tame inertia surjects onto this group over the maximal unramified extension. In a Tate basis with the specified Weil pairing, $\rho_E(\tau)=U(2m)$, where $U(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$. Indeed the minimal discriminant has valuation $2v_\ell(XYH)$, and units have $p$-th roots over the maximal unramified extension. The unramified splitting twist has no effect on $\tau$. [Freitas–Kraus, Theorem 13](https://arxiv.org/pdf/1607.01218#page=19)

Suppose now that $q\mid w$, $q\nmid2pab$, and $q\equiv1\bmod p$. Inertia at $q$ is trivial on $E[p]$. Write $W=w^p,\ X=a u^p,\ Y=b v^p$ in the signed normalization. For a place giving a reduction of $\zeta_p$ at $q$, let $L_q(c)=\log_{\zeta_p}(c^{(q-1)/p}\bmod q)$ on units. The equality gives $L_q(a/b)=0$ since $X\equiv-Y$ and $-1$ is a $p$-th power. The reciprocal of

$$
j=2^8(X^2+XY+Y^2)^3/(XYW)^2
$$

has valuation $2v_q(W)$. Its unit after division by $q^{2v_q(W)}$ reduces to $(W/q^{v_q(W)})^2/(16X)^2$. The first numerator factor is a $p$-th power. The Tate parameter agrees with $j^{-1}$ modulo local $p$-th powers since their ratio is a principal unit. Therefore in a symplectic Tate basis the arithmetic Frobenius matrix is

$$
          \epsilon_q U(h_q),\qquad h_q=-2L_q(16a),
$$

where $\epsilon_q$ is the multiplicative split sign. This step uses the designated power and the actual two summands. At a removed prime $q\not\equiv1\bmod p$ the two Frobenius eigenvalues are distinct, and its centralizer admits both determinant square classes. At $q\equiv1\bmod p$ a nonzero $h_q$ distinguishes the two $\mathrm{SL}_2(\mathbb F_p)$-classes of nonidentity unipotents. [Freitas–Kraus–Sánchez-Rodríguez, Proposition 2.2 and Theorem 1.2](https://arxiv.org/html/2509.19938v2#S1)

The prime 2 itself gives a second ramified multiplicative comparison when $n=v_2(XYH)>4$ and $p\nmid n-4$, with minimal valuation $2(n-4)$. For $n=3$ or $4$ the normalized curve has additive or good reduction, respectively. For $n>4$ with $p\mid n-4$, the distinct Frobenius eigenvalues at the removed 2 give no multiplier there. The earlier [multiplicity test](JointMultiplicities.md) uses target valuations at retained places. The [common split-sign test](JointFreyComparisons.md) compares the scalar signs of the local characters.

## Forcing the incompatibility for every target

Put $K=\mathbb Q(\mu_p)$. Take the compositum $L$ over $K$ of the kernel fields of all representations into $\mathrm{GL}_2(\mathbb F_p)$ with full image, cyclotomic determinant, unramified outside $2pab$, and with $\tau$ acting as a nonidentity unipotent. This is a finite list up to conjugation by Hermite–Minkowski, since the degrees are bounded. An actual $E[p]$ belongs to it by the odd multiplicative valuations. One can instead use the matching candidates from the finite weight-two newspaces. Level lowering gives a form with a coefficient prime above $p$ and retains $p$ in weight two if the representation is not finite flat there. The dyadic levels are as above. Kraus gives an elliptic target of the exact level $N$ with full rational 2-torsion for $p>\max(5,K(N))$ in its prime-to-$p$ coefficient range. A matching rational newform also gives an elliptic isogeny class below the threshold. At growing levels the newform can have nonrational coefficients. An isomorphism after scalar extension still identifies kernels, so $L$ includes the field of every target that could match. [Hermite–Minkowski, Theorem 2.2](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf#page=52) · [Weight two and the place $p$, Theorem 2.14](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=61) · [Kraus, Theorem 4](https://doi.org/10.4153/CJM-1997-056-2)

The list can in principle be constructed before testing any base $w$. For $d=|\mathrm{GL}_2(\mathbb F_p)|$, every kernel field has absolute discriminant at most $\prod_{s\mid 2pab}s^{d(1+\lfloor\log_s d\rfloor)}$, with the product over primes. Locally, the derivative of an Eisenstein polynomial of a uniformizer over the maximal unramified subextension has valuation at most $e-1+e v_s(e)$ because its nonzero terms have distinct valuations modulo the ramification index $e$. Taking norms gives the bound. Hermite's finite enumeration at bounded degree and discriminant thus specifies the input fields independently of any list of rational points. [Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

Over $K$ each projected group is $\mathrm{SL}_2(\mathbb F_p)$. Its composition factors are $C_2$ and the nonabelian simple group $\mathrm{PSL}_2(\mathbb F_p)$. The compositum has no composition factor $C_p$. Indeed, inductively project its subdirect product onto all but the last coordinate. The kernel embeds as a **normal** subgroup of the last group, by surjectivity onto that coordinate. Consequently $L$ is linearly disjoint over $K$ from $M=K(2^{1/p},a^{1/p},b^{1/p})$, whose group is elementary abelian. This works also for duplicate or linked residual fields. [Simplicity of $\mathrm{PSL}_2$, Conrad](https://kconrad.math.uconn.edu/blurbs/grouptheory/PSLnsimple.pdf) · [Kummer theory, Milne, §5](https://www.jmilne.org/math/CourseNotes/FT.pdf)

Use additive notation for classes in $K^\times/K^{\times p}$. Rational classes inject by the norm since $[K:\mathbb Q]=p-1$. In the span of $[2],[a],[b]$, one has

$$
              [16a]\in\langle[a/b]\rangle\quad\Longleftrightarrow\quad b=2^{p-4}.
$$

Taking the valuation at $\ell$ forces the coefficient of $[a/b]$ to be 1, leaving exactly $[16b]=0$. Since $b$ is $p$-th-power-free, this proves both directions.

Otherwise select a Kummer functional $\lambda$ vanishing on $[a/b]$ such that $-\lambda([16a])/m$ is a nonsquare in $\mathbb F_p^\times$. By disjointness, choose the element of $\mathrm{Gal}(LM/K)$ given by $\tau|_L$ and $\lambda$ on $M$, using $\zeta_p$ to identify Kummer values. Both fields are Galois over $\mathbb Q$, so the rational conjugacy class of this element specifies a positive-density set by Chebotarev. For each prime in the class, take a place of $LM$ whose arithmetic Frobenius is **this element**. Thus $L_q$ on these rational classes is $\lambda$. If $q\mid w$, Frobenius and $\tau$ act by the *same matrix* on the actual $E[p]$. Their traces force $\epsilon_q=1$. Changing between the two local symplectic bases of this single $\mathbb F_p$-space has determinant one, so $h_q/(2m)$ must be a square. This contradicts the choice of $\lambda$. The argument takes the determinant on $E[p]$ even if the residue degree of a matching form is even and every prime-field unit becomes a square after extension. For an elliptic target the same calculation says that its valuations and its Frobenius require opposite square classes for one global multiplier. [Chebotarev, Milne, Chapter 8](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

In the exceptional case take $\lambda=0$. Then $\epsilon_q U(h_q)=\pm I$, whereas $\tau$ is nonidentity unipotent on $E[p]$. In fact here $h_q=0$ at every eligible divisor $q$ because $L_q(a/b)=0$. In the nonexceptional construction both local transvections have order $p$ and trace 2 in the split case, and are conjugate in $\mathrm{GL}_2(\mathbb F_p)$. Comparing traces or split signs separately loses the obstruction.

## Scope at moving levels and an exact check

The list of candidate fields can be nonempty at unbounded levels. For any $p\ge5$, any odd prime $\ell\ne p$, and an odd $A>1$ coprime to $p\ell$, choose even $C>A^r$ coprime to $A$ with $p\mid C$ and $C\equiv A^r+\ell\bmod\ell^2$. Then $A^{rp}+(C^p-A^{rp})=C^p$ is primitive with $v_\ell(C^p-A^{rp})=1$ and $p\nmid C^p-A^{rp}$. Its Frey curve supplies a genuine full-image target field at the exact lowered level $2\operatorname{rad}(a)$, where $a$ is the $p$-th-power-free part of the difference and $b=1$. These controls have two global powers. The difference has no imposed third label. For coprime odd outside labels $r,s$ prime to $p$, the condition $L_q(a/b)=0$ allows both outside powers locally at a selected $q>p$. Represent their bases by $\alpha U^p,\beta V^p$ with $[\alpha^r]=[a]$, $[\beta^s]=[b]$. In $\mathbb F_q^\times$ the powers of indices $rp,sp$ together generate the $p$-th powers. This solves the unit equation modulo $q$. Scaling $(U,V)$ by $(t^s,t^r)$ adjusts the split sign since $rsp$ is odd. Hensel lifts to the designated local power with $q\mid w$.

For example, in **every** $3u^7+125v^7=w^7$ with pairwise coprime nonzero terms and $w$ even one has $9157\nmid w$. This includes $(3^3 x^7)^5+(5y^7)^3=w^7$ at every height. The compressed equation itself has the solution $3+125=2^7$. The exact level 30 has one newform, represented by its curve $F:y^2=t(t-3)(t-128)$. At 3 both discriminant valuations are $2\bmod7$, forcing a square multiplier. At $q=9157$ the target has trace $-166\equiv2\bmod7$. For $\zeta=387\bmod q$, the Frey parameter is $h_q=5$. On $F[7]$ take a nonfixed point $Q$ and compute the Weil pairing $e_7((\mathrm{Frob}_q-1)Q,Q)$. Its exponent to base $\zeta$ represents the target Jordan parameter up to a nonzero square. The [PARI/GP check](../scripts/verify_witness_frobenius.gp) gives a square, while 5 is a nonsquare modulo 7. The split local condition for the three specified labels is realized at $x=1,\ y=14\bmod q$, and lifts by Hensel. This certificate uses the two local square classes directly. It requires no computation of the compositum $LM$. [Mixed criterion, Theorem 1.2](https://arxiv.org/html/2509.19938v2#S1) · [Level 30 and the retained-prime comparison](JointMultiplicities.md)

The pairing convention matters at 7. PARI uses $(-1)^p f_P(Q)/f_Q(P)$ for distinct nonzero points, with Miller functions normalized at the origin. On the Tate curve of period $t=s^p$ the functions for $\zeta,s$ are proportional to $(\theta(z/\zeta)/\theta(z))^p$ and $z^{-1}(\theta(z/s)/\theta(z))^p$. Normalizing at $z=1$ and using $\theta(1/z)=-\theta(z)/z$ gives $e_p(\zeta,s)=\zeta$, the basis convention used above. [PARI, ellweilpairing](https://pari.math.u-bordeaux1.fr/dochtml/html/Elliptic_curves.html#ellweilpairing) · [Tate basis, Proposition 2.2](https://arxiv.org/html/2509.19938v2#S2.SS1)

The [Lean certificates](../lean/ThreePowers.lean) verify the reciprocal-$j$ unit, the valuation argument for the Kummer span, and the determinant identity for a transvection. The local Galois arguments, disjointness and density are written proofs. A designated base supported outside the forbidden set, including a power of two, still needs a global obstruction.

## Retained primes from large exponent products

Let $X+Y=H$ be a primitive positive equality with independently reduced labels (each $4$ or an odd prime) and put $M=XYH$, $L=\log H$. Designate any occurrence of a prime label $p\ge5$. Let $h$ be the least label different from $p$ and $\lambda=ph/L$. If all three labels are $p$, Fermat's Last Theorem excludes the equality. All bases exceed one by the consecutive-power theorem. In particular $L\ge\max(p,h)\log2$, so $\lambda\le\min(p,h)/\log2$. [Reduction and unit cases](ThreePowers.md)

**Theorem.** If $\lambda\ge10{,}000$, some differently labelled term $N$ has an odd prime divisor $\ell\ne p$ with $p\nmid v_\ell(M)$. More quantitatively, for $0<\varepsilon<1$ take
$$
 \Lambda_0(\varepsilon)=\max\{T_0(\varepsilon),32/\varepsilon^2\},
$$
where $T_0$ is the effective absolute threshold in the large-prime theorem. For $\lambda\ge\Lambda_0(\varepsilon)$, some differently labelled $N$ satisfies
$$
 \prod_{\substack{\ell\mid N,\ \ell>\lambda^{1/4}\\
                    \ell\nmid 2p,\ p\nmid v_\ell(M)}}\ell^{v_\ell(N)}
       \ \ge\ H^{1-\varepsilon}. \tag{1}
$$
The cutoffs apply at every height, for all prime supports and multiplicities, including base-two Wieferich $p$. Only products involving the designated label enter $\lambda$. [Large-prime theorem and its threshold](BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary)

**Valuations.** For any differently labelled term $N=U^a$ and any $\ell\mid U$, primitivity gives $v_\ell(M)=a v_\ell(U)$, with $p\nmid a$. Furthermore
$$
  1\le v_\ell(U)\le \frac{L}{a\log\ell}
       \le \frac{p}{\lambda\log\ell}.
$$
Thus $\lambda\log\ell>1$ gives $p\nmid v_\ell(M)$. At $\lambda\ge2$ this holds at every prime of both differently labelled terms if there are two, and of the sole such term otherwise. At a $p$-labelled term all valuations are multiples of $p$.

**One occurrence of $p$.** At $\lambda\ge2$, absence of an odd witness away from $p$ is equivalent to the two other terms having supports $\{2\}$ and $\{p\}$, in either order. Necessity follows from the ceiling and their nonempty disjoint supports. Conversely, every prime divisor of $M$ outside $2p$ then belongs to the $p$-labelled term. In this configuration the two odd terms have exponents $p$ and some $a\ge h$. Denote their respective bases by $b,c$. Since the even term is a pure power of two, the dyadic height theorem in either placement gives
$$
 L<10{,}000\log b\log c\le \frac{10{,}000 L^2}{pa}.
$$
This gives $\lambda\le pa/L<10{,}000$ and excludes this configuration at the endpoint as well. [Pure dyadic height bound](ThreePowers.md#a-height-restriction-from-the-even-term)

For (1), choose either differently labelled $N$ coprime to $p$. At least one is available since the two supports are disjoint. If the remaining term has label $a'$, the companion product at $N$ is $T=pa'/L\ge\lambda$. Once $\lambda\ge T_0(\varepsilon)$, the full prime powers of $N$ above $T^{1/4}$ contribute at least $H^{1-\varepsilon}$. Each such prime exceeds $\lambda^{1/4}\ge2$, differs from $p$ and has the required valuation by the ceiling. Here $pa'/L$ is the only companion product used.

**Two occurrences of $p$.** The remaining term is $N=U^h$. Order the two $p$-th power bases as $x>y>1$. They are coprime. Set $z=-y$ if $N=x^p+y^p=H$, and $z=y$ if $N=x^p-y^p$ with $H=x^p$. Write
$$
 N=(x-z)\Phi,\qquad \Phi=\sum_{i=0}^{p-1}x^i z^{p-1-i}>0 .
$$
At opposite parities a single summand of $\Phi$ is odd, and at equal parities all $p$ summands are odd. Thus $2\nmid\Phi$. If $p\nmid x-z$, Fermat's little theorem gives $\Phi\equiv1\bmod p$. If $p\mid x-z$, write $x=z+d$. In $((z+d)^p-z^p)/d$ every term after $p z^{p-1}$ is divisible by $p^2$, and $p\nmid z$. Hence $v_p(\Phi)=1$ in this case.

Every other prime $\ell\mid\Phi$ is prime to $xz(x-z)$. Indeed $\gcd(x,z)=1$, and reduction at a divisor of $x-z$ gives $\Phi\equiv p z^{p-1}$. Thus $x/z\bmod\ell$ has order $p$, so $\ell\equiv1\bmod p$, and $v_\ell(\Phi)=v_\ell(N)$. These primes all exceed $p>\lambda^{1/4}$ since $\lambda\le p/\log2<2p<p^4$. Since $\ell>p$, the ceiling shows that every such prime is retained whenever $\lambda\log p\ge1$. Discarding the linear factor loses any powers of $2$ or $p$ in it. In $\Phi$ itself only a single factor $p$ can be lost.

In the sum case $x+y\le2H^{1/p}$, so $\Phi\ge H^{1-1/p}/2$. In the difference case $\Phi\ge x^{p-1}=H^{1-1/p}$. The retained product in (1) is therefore at least $H^{1-1/p}/(2p)$ for $\lambda\log p\ge1$. This exceeds one because $H\ge2^p$ and $2^{p-2}>p$ for integers $p\ge5$. Thus either designation has a witness whenever $\lambda\log p\ge1$, in particular at $\lambda\ge2$.

The fraction of $L$ lost in this bound is at most
$$
 \frac1p+\frac{\log(2p)}L
 \le \frac{2+\log p/\log2}{p}
 \le \frac4{\sqrt p}
 \le 4\sqrt{2/\lambda}.
$$
Here $\log p\le2(\sqrt p-1)$ and $\log2>1/2$. This proves (1) for the repeated case at $\lambda\ge32/\varepsilon^2$, even if $p^2/L$ is small. [Lean checks of the ceiling, dyadic threshold, signed cofactor and logarithmic loss](../lean/ThreePowers.lean)

**Conductor and forbidden divisors.** At each witness $\ell$, the normalized classical Frey curve has multiplicative reduction with $v_\ell(\Delta_{\min})=2v_\ell(M)$. Since $\ell\nmid2p$ and $p\nmid v_\ell(M)$, tame inertia on $E[p]$ is a nontrivial transvection. The prime-to-$p$ conductor of this representation, hence its minimal lowered level away from $p$, contains $\ell$ to exponent one. The estimate (1) counts the full integer valuations $v_\ell(N)$. [Tate inertia at a retained prime](#what-the-equality-supplies-at-two-places)

Extract the $p$-th powers from the two signed companion terms for the chosen designation. The extracted coefficients, $p$ and the actual witness $\ell$ now give the positive-density forbidden set of primes $q\equiv1\bmod p$ for the designated base. Its primes are away from $\ell$, which divides a companion coefficient. The argument applies to any prime label $p\ge5$, including either occurrence of a repeated label. The equality still has to supply a divisor $q$ of the designated base in this set to give a contradiction. Within this test, at $2\le\lambda<10{,}000$ a single occurrence can lack a witness only in the two-support configuration above. With a repeated $p$, witness failure requires $\lambda\log p<1$. In particular a label $3$ or $4$ forces $\lambda\le4/\log2$, below the $10{,}000$ range. [Forbidden-divisor theorem](#forcing-the-incompatibility-for-every-target) · [Changing the designation](#can-the-two-companion-powers-force-a-forbidden-divisor) · [Research record](../research/results/witness.md#retained-primes-from-large-exponent-products)

## A cube base supplies a retained prime

Let $A^r+B^s=C^u=H$ be a primitive positive equality with reduced labels, $R=\operatorname{rad}(ABC)$ and $M=A^r B^s C^u$. Consider the branch $H^{103}\le R^{156}$. The established partition supplies a cube label and a largest prime label $p=\max(r,s,u)\ge5$. It also gives $1/r+1/s+1/u\le71/105$. All bases exceed one, and the published height floor is $H\ge2^{80}$. These facts apply to any least counterexample and every placement of the terms. [Signature partition](ReciprocalRadical.md#the-partition) · [Height floor and unit cases](FullConjecture.md#a-height-estimate-that-would-suffice) · [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2)

For **each** cube-labelled term $U^3$, define

$$
 J(U)=\prod_{\substack{\ell\ {\rm prime},\ v_\ell(U)=1\\ \ell\nmid 6rsu}}\ell .
$$

Then $J(U)>H^{1/10}$. Write the companion terms as $V^a,W^b$ and let $Q$ be the product before deleting the primes of $6rsu$. Prime by prime, $\operatorname{rad}(U)^2\le UQ$. A prime occurring once gets its second copy from $Q$, and higher multiplicities supply both copies in $U$. We have $R\le\operatorname{rad}(U)VW$, $U\le H^{1/3}$ and $VW\le H^{1/a+1/b}\le H^{12/35}$, since $71/105-1/3=12/35$. Consequently

$$
 Q\ \ge\ H^{\,2(103/156)-2(12/35)-1/3}
   =H^{823/2730}>H^{3/10}.
$$

The deleted product divides $6ab$ because $6rsu=18ab$ has the same prime divisors. It is at most $6p^2$. A term with label $p$ has base at least two, so $p\le t=\log H/\log2$. At $t=80$ we have $6\cdot80^2=38\,400<2^{16}$. For $t\ge80$, $2^{t/5}/t^2$ increases since its logarithmic derivative is $(\log2)/5-2/t>0$. Thus $6p^2<H^{1/5}$ throughout the stated range. Dividing the two bounds proves the claim, also when one companion is a fourth power or when both cube labels occur.

**Size relative to the largest label.** Let $L$ be the largest prime in $J(U)$. Then $(\log H)/10<\log J(U)\le\vartheta(L)<1.01624L$, so $L>(\log H)/11$ throughout this range. For a term $Z^p$ carrying the largest label, let $P(Z)$ be the largest prime of $Z$ and apply the prime-growth theorem to this base. Its effective absolute constant $D\ge2$ gives

$$
 \log H\le D^{\omega(Z)}
   \left(P(Z)\prod_{\ell\mid Z}\log\ell\right)^2
 \le Z^K,\qquad K=4+\frac{\log D}{\log2}.
$$

Indeed $P(Z)\le Z$, $\prod_{\ell\mid Z}\log\ell\le\operatorname{rad}(Z)\le Z$ and $2^{\omega(Z)}\le Z$. Since $Z^p\le H$,

$$
 \frac{L}{p}>\frac{\log H}{11p}\ge\frac{\log Z}{11}
 \ge\frac{\log\log H}{11K}.
$$

The constants are uniform in the labels and supports. In particular $L/p>T$ for every $T>0$ once $H\ge\max\{2^{80},\exp(\exp(11KT))\}$. This threshold is effective and has not been evaluated numerically. [Prime-growth theorem, (P1)](PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions) · [Rosser–Schoenfeld, Theorem 9](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=8)

**The modular consequence.** Every $\ell\mid J(U)$ is odd, divides no label and has $v_\ell(M)=3$ by pairwise primitivity. If there are two cube-labelled bases, their witness sets are disjoint. For any prime label $p'\ge5$ this gives $\ell\ne p'$ and $p'\nmid v_\ell(M)$. The classical Frey curve has multiplicative reduction at $\ell$ and $v_\ell(\Delta_{\min})=6$, so inertia on $E[p']$ is nontrivial. In particular, when isolating $Z^p$, the coefficient from the cube has valuation $3$ after removing $p$th powers. This supplies the retained prime even when $2^{p-1}\equiv1\bmod p^2$. Hence every least counterexample either satisfies $R^{156}<H^{103}$ or meets the retained-prime hypothesis. In the second case the forbidden-divisor theorem excludes a set of primes $q\equiv1\bmod p$ from $Z$. These $q$ are distinct from $\ell$, which divides a companion coefficient. A contradiction would require the equality to force an actual divisor of $Z$ into that set. [Inertia calculation](#what-the-equality-supplies-at-two-places) · [Forbidden set](#forcing-the-incompatibility-for-every-target)

## Mod-three Frobenius at a prime of the cube base

On the branch $H^{103}\le R^{156}$ a least counterexample has full Frey mod-three image. Fix **any** cube-labelled term $U^3$ and any $\ell\mid J(U)$ from the preceding theorem. Isolate $U^3$ as $S+T=U^3$ with $S=ax^3$, $T=by^3$. Here $a,b>0$ are the coprime cube-free parts of the companion terms and $x,y$ carry their signs. This works with the cube in every position, including when a companion is another cube or a fourth power. Primitivity gives $\ell\nmid abxy$. Write $F=\mathbb Q(E[3])$, $K=\mathbb Q(\zeta_3)$, $M=K(\sqrt[3]{2},\sqrt[3]{a},\sqrt[3]{b})$. [Full-image alternative](ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves) · [Radical bound for the rational half](HalfRadical.md)

**Theorem.** The intersection is $D=F\cap M=K(\sqrt[3]{4ab})$. At $\ell\equiv1\bmod3$, the action on this common field determines the symplectic transvection parameter, including its sign. At $\ell\equiv2\bmod3$, the two distinct eigenvalues give one symplectic conjugacy class. Consequently, imposing the known projective splitting, the multiplicative split sign and the elementary cubic residues leaves no additional exclusion from this comparison. The field and local calculations apply to any primitive signed equality in this normalization with full mod-three image and $\ell>3$ dividing $U$, at any multiplicity.

**The common character and its orientation.** The model with ordered differences $S,T,S+T$ has discriminant
$$
         \Delta_{\rm raw}=16(STU^3)^2=(4ab)^2(xyU)^6.
$$
A change of Weierstrass coordinates multiplies it by a twelfth power and a quadratic twist by a sixth power. Hence the normalized discriminant $\Delta$ has cube class $[4ab]^2$. The field $D$ is also the splitting field of the cubic resolvent of the four Frey lines, since $XYH=ab|xyU|^3$. The determinant gives $\operatorname{Gal}(F/K)=\mathrm{SL}_2(\mathbb F_3)$. Its commutator is $Q_8$, and the fixed field of $Q_8$ is $K(\sqrt[3]{\Delta})=D$. In particular this is a nontrivial cubic extension of $K$. Since $M/K$ is abelian and contains $D$, the intersection is exactly $D$, regardless of relations among $2,a,b$ modulo cubes. The common quotient over $\mathbb Q$ is $S_3$. Over either ground field the joint Galois group is the full fibre product over the indicated common quotient, by restriction for finite Galois extensions. [Bisatt, Lemmas 6.3.2–6.3.3](https://kclpure.kcl.ac.uk/portal/files/100287607/2018_Bisatt_Matthew_David_1681190_ethesis.pdf#page=94) · [Cubic resolvent and local factorization](ConjugateHalfNorms.md#residue-degrees-at-the-actual-base-primes)

Fix a basis $P,Q$ with normalized Weil pairing $e_3(P,Q)=\zeta_3$. Write $N(h)=\left(\begin{smallmatrix}1&h\\0&1\end{smallmatrix}\right)$ in this basis. The map from $\bigwedge^2 E[3]$ to $\mathrm{SL}_2(\mathbb F_3)^{\rm ab}$ sends $P\wedge Q$ to the class of $N(1)$, which sends $Q$ to $Q+P$. Fukuda–Yoshikawa identify the three partitions of the four lines with the three cube roots of $\Delta$, equivariantly for this action and the normalized pairing. Hence $N(1)$ multiplies a cube root of $\Delta$ by $\zeta_3$. Its multiplier on a cube root of $4ab$ is $\zeta_3^{-1}$ because $[\Delta]=[4ab]^2$. The scalar $-I$ fixes both radicals. This fixes the orientation globally even if all the supplied primes have scalar Frobenius. [Fukuda–Yoshikawa, Proposition 3.10 and Remark 3.13](https://arxiv.org/html/1503.06449v1#S3.SS3) · [Theorem 5.1 and the normalized pairing](https://arxiv.org/html/1503.06449v1#S5)

**Local comparison.** At $\ell$ the curve has multiplicative reduction with $v_\ell(\Delta_{\min})=6v_\ell(U)$. Thus inertia acts trivially on $E[3]$. Write $\epsilon_\ell=1$ for split and $-1$ for nonsplit reduction of the actual normalized curve. In the raw model $y^2=t(t-S)(t+T)$ the tangent slopes at the node square to $S\bmod\ell$, so its split sign is the Legendre symbol of $S$. An unramified quadratic twist multiplies the sign by its local character. [Tate basis and splitting twist, Proposition 2.2](https://arxiv.org/html/2509.19938v2#S2.SS1)

If $\ell\equiv1\bmod3$, fix **one place** of $FM$ over $\ell$ and use arithmetic Frobenius there. For an $\ell$-adic unit $c$ set $L(c)=\log_{\bar\zeta_3}(\bar c^{(\ell-1)/3})$ and extend to valuations divisible by three by removing the uniformizer power. The signed equality modulo $\ell$ gives $L(a)=L(b)$. In a symplectic Tate basis Frobenius acts as $\epsilon_\ell N(h)$ with $h=-2L(16a)$ by the reciprocal-$j$ computation above. Independently, the Tate parameter has the same local cube class as $j^{-1}=\Delta/c_4^3$ since their ratio is a principal unit. With $e_3(\zeta_3,q_E^{1/3})=\zeta_3$ both calculations therefore give

$$
             h=-2L(16a)=2L(4ab)=-L(4ab)\quad\text{in }\mathbb F_3 .
$$

The equality in the middle also follows by expanding $L$ and using $L(a)=L(b)$. Reversing the primitive root reverses both digits. If $L(4ab)=0$, the four lines split and Frobenius is $\epsilon_\ell I$. The six nonscalar elements of $Q_8$ have trace zero and projective type $(2,2)$, already excluded by this splitting. If $L(4ab)\ne0$, the projective type is $(1,3)$. Every noncentral matrix with repeated eigenvalue $\epsilon_\ell$ has the shape $\epsilon_\ell N(t)$ in a symplectic basis adapted to its eigenline. Rescaling the eigenvector changes $t$ by a nonzero square, which here is always one. The two nonzero values belong to opposite cosets of $Q_8$. Indeed for **every** character $L$ from $\operatorname{Gal}(M/K)$ with $L(a)=L(b)$, either central sign times $N(-L(4ab))$ agrees with it on $D$ and hence occurs in the joint group. Prescribing the opposite nonzero digit at the same place violates the field intersection.

If $\ell\equiv2\bmod3$, every rational $\ell$-adic unit has a cube root in $\mathbb Q_\ell$ by Hensel's lemma, so the prime of $K$ above $\ell$ splits completely in $M/K$. Rational Frobenius has determinant $-1$ and matrix $\epsilon_\ell\left(\begin{smallmatrix}-1&h\\0&1\end{smallmatrix}\right)$. Its square is $I$. Distinct eigenvalues $1,-1$ allow an eigenbasis with determinant one after rescaling one vector. Thus both signs give the same symplectic conjugacy class and projective type $(1,1,2)$. Its elements restrict to all three reflections of $D/\mathbb Q$, since conjugation by $\operatorname{Gal}(D/K)$ cycles them and lifts to $\mathrm{SL}_2(\mathbb F_3)$. This also accounts for a fixed place in the joint field.

For the finite check, take $g\in\mathrm{SL}_2(\mathbb F_3)$ of trace two. Then $gN(-h)\in Q_8$ exactly when $g=N(h)$ or $gN(-h)$ has trace zero. Indeed trace zero is equivalent to squaring to $-I$, and $gN(-h)=-I$ would give $g$ trace $-2$. The [Lean certificates](../lean/ThreePowers.lean) check that this coset test is equivalent to conjugacy to $N(h)$ by a determinant-one matrix, and check the cubic-character identity. The field intersection and its pairing orientation are written proofs.

The companion coefficients determine $M$ and $D$ once $a,b$ are given. The field $F$ is that of the actual curve. The product bound for $J(U)$ specifies neither residue class of $\ell\bmod3$. Each such $\ell$ still supplies ramified inertia at every prime label $p\ge5$. A contradiction by that argument requires a different prime dividing the $p$-labelled base in its forbidden set.

## Can the two companion powers force a forbidden divisor?

A divisor theorem for a least counterexample would have to put **an actual prime of some designated base** into its forbidden set. Consider the factorization that uses both original integer roots. For coprime companion labels $r,s$, primitivity and the signs give coprime integers $x,y$ with $x^r-y^s=\pm w^p$. If a label is 4, place it first and use the sign of the odd power and the overall sign. Every placement of the even base is allowed.

**The common factor.** Put $R=\mathbb Z[U,V]/(U^s-x,V^r-y)$. There is a canonical isomorphism
$$
                    R/(U-V)\simeq \mathbb Z/(|w|^p).
$$
Indeed, in the quotient $T=U=V$ gives $x^r=y^s$. Both $x$ and $y$ are coprime to $w$, so $x,y,T$ are units there. Choose $si+rj=1$. Then $T=x^iy^j$. Conversely this monomial modulo $|w|^p$ has $s$th power $x$ and $r$th power $y$, giving the inverse map. Thus the equality selects one common root to full precision at **every** divisor of $w$, including those over $2prs$. This computation uses no irreducibility or maximal-order hypothesis.

**Reciprocity at each actual prime.** Suppose $p\ge5$ and $p\nmid rs$. Take $F=\mathbb Q(\mu_{\operatorname{lcm}(r,s)})$ and $D=F(x^{1/s},y^{1/r})$, containing every conjugate of both radicals. For each finite place $v$ of $D$ and *every* $\gamma,\eta\in D^\times$,
$$
                \prod_{z\mid v}(\gamma,\eta)_{z,p}=1,
                \qquad z\text{ a place of }D(\mu_p).
$$
In particular one can take the individual conjugate binomials $U_i-V_j$ and the Tate unit class $16x^r$ (the sign is a $p$th power). This holds even at $v\mid p$.

To prove it, set $J=D\cap\mathbb Q(\mu_p)$. Complex conjugation inverts $N=\operatorname{Gal}(D/F)\subseteq\mu_s\times\mu_r$ by its action on the multipliers of the two radicals of rational numbers. Thus the image of $N$ in the abelianization of $\operatorname{Gal}(D/\mathbb Q)$ has exponent dividing two. The abelian extension $FJ/\mathbb Q$ has $\operatorname{Gal}(FJ/F)\simeq\operatorname{Gal}(J/\mathbb Q)$ since the cyclotomic conductors are coprime. This last group is cyclic of order at most two, and is trivial if $r,s$ are odd since then $N$ has odd order. Hence $\operatorname{Gal}(D(\mu_p)/D)$ acts nontrivially on $\mu_p$. It permutes the places above $v$ and acts on their Hilbert symbols by the same cyclotomic action. Their product is fixed, so it is one. This argument also works when $p$ divides a companion cyclotomic degree. [Kummer theory, Milne, Chapter 5](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75) · [Hilbert symbol and local Artin map, Milne, III §4](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=122)

The ideal of each conjugate binomial is defined in $D$. Its extension to $D(\mu_p)$ has equal multiplicity at all places over each $v$. For an ideal prime to the conductor, the same cancellation holds for its Artin symbol in any extension obtained by adjoining $p$th roots of elements of $D$ to $D(\mu_p)$. The extended ideal is invariant, while conjugation acts on its Kummer group by the cyclotomic scalar, as one sees by evaluating on each radical. Thus even the contribution above a single prime of $w$ is trivial in this product. A rule retaining just one place would need a global relation for that partial ideal. Extending the common factor selects the full orbit.

**Changing the designated term.** Let $I$ be the set of distinct prime labels $p\ge5$ in the equality. For its Frey curve $E$, put $k=\mathbb Q(\mu_{\prod_{p\in I}p})$ and let $L$ be the compositum of its $\mathbb Q(E[p])$ for $p\in I$. The earlier full-image and disjointness proofs apply at every such label since $8\mid XYH$. They give $\operatorname{Gal}(L/k)=\prod_{p\in I}\mathrm{SL}_2(\mathbb F_p)$, a perfect group. For any finite solvable Galois extension $S/\mathbb Q$ containing $k$, one has $L\cap S=k$. Indeed the intersection group over $k$ is both perfect and solvable. One may include in $S$ all the companion radical fields for all orderings, their conjugates and any finite tower of Kummer extensions over them together with its conjugates. [Division fields of the same Frey curve](FreyDivisionFields.md)

Consequently any action on $S$ extends with **any** matrices on the actual $E[p]$ having the prescribed determinants, simultaneously for distinct $p\in I$. If the radical data prescribe a Tate digit $h$ and split sign $\epsilon$ at a candidate prime $q\equiv1\bmod p$, the matrix $\epsilon U(h)$ is among these choices. This is compatibility of Frobenius specifications at unramified primes. It gives no divisibility of $w$. Repeated labels contribute one matrix per distinct prime. If $p$ is also a companion label, $D$ already contains $\mu_p$ and the per-place product argument above does not apply. The solvable-field comparison still holds. Equal companion labels likewise require a separate factorization from the coprime common-root formula.

The forbidden-divisor theorem can be used at any label $p\in I$ with an actual odd retained $\ell\ne p$, by the same valuation and full-image proof. When $p$ alone is retained there is no such witness. A power of two has no candidate divisor $q\equiv1\bmod p$ at all. With arbitrary multiplicities, these identities leave open that every designated base misses its forbidden set. They give no height bound or descent. Lean verifies uniqueness of the common root in any commutative group and the orbit cancellation on additive symbol exponents. The field intersection and local reciprocity arguments are written proofs. [Lean certificates](../lean/ThreePowers.lean)

## When a ramified odd prime survives level lowering

Fix a positive primitive equality $X=A^r$, $Y=B^s$, $X+Y=H=C^u$ in nonunit bases. The labels independently range over 4 and the odd primes. Write $V=XYH$, $R=\operatorname{rad}(ABC)$, and $I$ for the set of distinct prime labels at least five. For Beal counterexamples the small-signature exclusions give $I\ne\varnothing$. Let $M$ be the product of the two odd terms and set $\delta=1$ for nonsquare $M$, $\delta=2$ for square $M$. The explicit real quadratic field $D=\mathbb Q(\sqrt{M^{1/\delta}})$ in the Frey 8-division field has at least one ramified prime $\ell\ge5$. Such primes are exactly the odd-term primes with $v_\ell(M)/\delta$ an odd integer. Primitivity gives $v_\ell(V)=v_\ell(M)$ at each. Call $\ell$ retained at $p\in I$ if $\ell\ne p$ and $p\nmid v_\ell(V)$. At a retained prime the Frey curve has multiplicative reduction and the inertia digit $2v_\ell(V)$ is nonzero modulo $p$. [Quadratic field and support](FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) · [Local representation](#what-the-equality-supplies-at-two-places)

**Two criteria with varying labels.** Choose any odd term $U^a$ with odd prime label $a$ and any $p\in I$ different from $a$. Let $b,c$ be the companion labels. Then $U=T^\delta$ for an odd positive integer $T$. Indeed, when $M$ is square both coprime odd terms are squares. Put
$$
 J=\prod_{\substack{\ell\ge5\ \mathrm{prime},\ \ell\ne p\\v_\ell(T)=1}}\ell,
 \qquad
 J>\frac{R^2}{3p\,H^{1/(\delta a)+2/b+2/c}}.                         \tag{2}
$$
Every prime of $J$ ramifies in $D$ and is retained at $p$, since its exact valuation in $V$ is $\delta a$. Prime by prime, $\operatorname{rad}(T)^2\le T\prod_{v_\ell(T)=1}\ell\le 3pTJ$. Only 3 and $p$ can be deleted here. The other two bases are at most $H^{1/b},H^{1/c}$ and $T\le H^{1/(\delta a)}$. At least one of the size bounds is strict because both summands are below $H$. Multiplication proves (2) and includes repeated companion labels and the label 4.

There is also a criterion using just the labels and height. Put $P=\prod_{p\in I}p$ and $t=\max I$. If $H<t^{\delta P/t}$, **every** ramified $\ell\ge5$ is retained for some $p\in I$. For if $\ell$ fails at every label, then when $\ell\in I$ the integer $v_\ell(V)/\delta$ is divisible by $P/\ell$. Consequently $\log H\ge v_\ell(V)\log\ell\ge\delta P(\log t)/t$, since $(\log x)/x$ decreases for $x\ge5$. When $\ell\notin I$ the entire $P$ divides $v_\ell(V)/\delta$, and $\log\ell\ge\log 5>(\log t)/t$. Here $\ell^{v_\ell(V)}$ divides a single term by primitivity. For three distinct labels $5\le e_1<e_2<e_3$ this rules out failure for $\log H<\delta e_1e_2\log e_3$ with unrestricted bases.

**Exact answer on the radical exceptions.** Suppose $H^{103}\le R^{156}$. A common prime exists precisely when the chosen presentation is outside the placement with even cube and odd labels $4,11$. The classification applies to every equality satisfying the displayed radical inequality. The published height floor gives $H\ge2^{80}$. The established signature partition leaves $(3,5,7)$, $(3,4,11)$ and the specified two-cube tail. If any cube-labelled term is odd, its base has a product $>H^{1/10}$ of simple primes away from $6rsu$. Each has valuation three, so $M$ is nonsquare and all these primes ramify in $D$ and are retained at every eligible label. This includes the entire two-cube tail. [Signature partition](ReciprocalRadical.md#the-partition) · [Cube-base theorem](#a-cube-base-supplies-a-retained-prime)

For $(3,5,7)$ with even cube use (2) on each odd term. For $a=5,p=7$ and $a=7,p=5$ the respective lower bounds, even using $\delta=1$ in the denominator, are
$$
                J_5>H^{153/910}/21>1,\qquad
                J_7>H^{101/910}/15>1 .
$$
Indeed $R^2\ge H^{103/78}$. Subtract $1/5+2/3+2/7$ or $1/7+2/3+2/5$ from $103/78$. At $H=2^{80}$ the numerators exceed $2^5$ and $2^4$, respectively. The two products have disjoint support.

For **every** prime $p\ge5$, consider a presentation with even cube and odd terms labelled $4,p$. The odd fourth power contributes no prime to the odd discriminant support in either case for $M$. Every ramified $\ell\ge5$ therefore lies on the odd $p$-th power, and $p\mid v_\ell(V)$. The only eligible label is $p$. This holds at every height and with the even term on either side. More generally, whenever $I=\{p\}$ and each odd term is a fourth or a $p$-th power, every ramified odd prime is on a $p$-th power. This also covers repeated labels and extra powers in the bases. The unrestricted claim for least counterexamples would thus require excluding that placement outright, and likewise any least counterexample with the stated placement for another $p$. No such counterexample is exhibited. [Lean valuation and rational-exponent checks](../lean/ThreePowers.lean)

In fact $M$ is nonsquare throughout $H^{103}\le R^{156}$, so this quadratic field already lies in the 4-division field. The odd-cube argument proves this whenever a cube is odd. If the cube is even and $M$ were square, each odd term would be a square. For $(3,5,7)$ this gives $R<H^{1/3+1/10+1/14}$. For $(3,4,11)$ it gives $R<H^{1/3+1/4+1/22}$. Both exponents are smaller than $103/156$.

## Local power conditions with disjoint prime sets

Here is a limitation with **three independently varying distinct** prime labels $a,b,c\ge5$. For either $\delta\in\{1,2\}$ and any prescribed finite set $S$ of rational primes, there are infinitely many primitive positive sums $U_1+W=U_2$ with exact odd powers of labels $a,b$ on $U_1,U_2$. Their largest integral power exponents are $\delta a,\delta b$. The even term $W$ is a $c$-th power in every $\mathbb Q_s$ for $s\in S$, at $2,a,b,c$, and at every prime of $U_1U_2$. Every proposed label has an odd retained prime distinct from itself. Yet the only primes $\ge5$ ramifying in the field from the two odd terms have multiplicities divisible by **all three** labels. A new prime divides $W$ exactly once, so these sums realize only two global powers.

Enlarge $S$ by $2,a,b,c$, put $k=\delta abc$, and choose a prime $\tau>\max S$. Take distinct odd primes $q,r,u,v$ outside $S\cup\{\tau\}$ and set
$$
 U_1=q^k u^{2\delta a},\qquad U_2=r^k v^{2\delta b},\qquad W=U_2-U_1 .
$$
For each $s\in S$ put $n_s=c+2v_s(c)+1$, and put $\eta_s=-1$ at $s=c$, $1$ elsewhere. Prescribe $q,u,v\equiv\eta_s\bmod s^{n_s}$. Prescribe $r$ congruent modulo $s^{n_s}$ to a local root of $Z^k=\eta_s^k+s^c$ reducing to $\eta_s\bmod s$. Hensel's lemma at $\eta_s$ applies since $c>2v_s(k)$. These choices give $W\equiv s^c\bmod s^{n_s}$. A second application at 1 to $Z^c-W/s^c$ proves that $W$ has a local $c$-th root, with $v_s(W)=c$. At $\tau$ prescribe $q,u,v\equiv1$ and $r\equiv1+\tau\bmod\tau^2$. Then $W\equiv k\tau\bmod\tau^2$. All these classes are units. The Chinese remainder theorem and Dirichlet's theorem give primes in the required classes, with $r$ arbitrarily large and $W>0$. The four primes are $-1\bmod c$ and $W$ is a unit at each, hence the $c$-power map on the residue field units is bijective and Hensel lifts the root. [Hensel's lemma, Theorem 1.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf#page=1) · [Dirichlet's theorem, formal statement](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/PrimesInAP.html)

The supports of $U_1,U_2$ are disjoint, so the sum is primitive. The gcds of their valuation pairs are $\delta a,\delta b$. In $M=U_1U_2$ the multiplicities at $q,r$ are $k$ and those at $u,v$ are $2\delta a,2\delta b$. Thus $M$ is nonsquare for $\delta=1$ and square for $\delta=2$, and both cases give exactly $D=\mathbb Q(\sqrt{qr})$. Its inclusion in the 8-division field uses the same halving identity when $\delta=2$, since both odd terms are squares and $8\mid W$. The prime $v$ is retained at $a$, $u$ at $b$, and both at $c$, while $q,r$ are removed at all three. This gives a family where the retained and ramified primes are disjoint even with local roots at any prescribed finite set. The global $c$-th power and the height or radical criteria above impose further hypotheses. On genuine equalities the simultaneous-singleton theorem concerns the full retained sets, and the large-exponent theorem controls their contributions. The additional condition here is membership in the discriminant support. Even in the cases with a common prime, the forbidden-divisor argument still needs a different prime on the designated base. [Simultaneous-singleton theorem](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) · [Large-exponent theorem](#retained-primes-from-large-exponent-products)
