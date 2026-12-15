# Common division fields of the classical Frey curve

Let $X+Y=H$ be a least-height positive primitive Beal counterexample. Write $L_j=\mathbb Q(E[j])$ for $E:y^2=x(x-X)(x+Y)$, with $L_1=\mathbb Q$. Let $p\ge5$ be the largest reduced prime exponent and $m$ the lcm of the other labels coprime to $p$. A label is 4 or an odd prime. Repetitions add no factor to $m$. Write $s^*=(-1)^{(s-1)/2}s$ for an odd prime $s$.

**Theorem.** The image on $E[p]$ is $\mathrm{GL}_2(\mathbb F_p)$. If $m$ is odd, then $L_p\cap L_m=\mathbb Q$. If $m=4t$, then $t=1$ or $t$ is one smaller odd prime. In this case

$$
L_p\cap L_m =
\begin{cases}
\mathbb Q(\sqrt{p^*}) & \text{if an odd-labelled base is }p z^2\text{ or }pt z^2,\quad z\in\mathbb Z,\\
\mathbb Q & \text{otherwise}.
\end{cases}
$$

Here an odd-labelled base means a base with odd **exponent**. It may be even. The base need not carry the label $p$. The result allows every placement and arbitrary multiplicities.

## The equality supplies a transvection

In fact let $X+Y=H$ be any positive primitive sum with $8\mid XYH$, and fix any prime $s\ge5$. The full rational 2-torsion makes $E[s]$ irreducible. A rational $s$-line could be transported to $E/H_1$ for an order-two subgroup $H_1$. For another such subgroup $H_2$, the composite $E/H_1\to E\to E/H_2$ has cyclic kernel of order four, since the dual first map sends $(E/H_1)[2]$ onto $H_1$. Together the two kernels would give a rational cyclic $4s$-isogeny, excluded by the classification. [Chiloyan–Lozano-Robledo, Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8)

Some odd prime $\ell\mid XYH$ satisfies $s\nmid v_\ell(XYH)$. Otherwise reorder $X,Y,-H$ with the even term in the middle and absorb signs into the odd powers. They would give

$$
a^s+2^k b^s+c^s=0,\qquad n=v_2(XYH)\ge3,\quad k=n\bmod s,
$$

with nonzero coprime signed roots and $v_2(b)=\lfloor n/s\rfloor$. Fermat's last theorem excludes $k=0$. Ribet's Theorem 3 excludes $2\le k<s$. For $k=1$, the inequality $n\ge3$ forces $b$ even, so the second assertion of the same theorem applies. If $s$ is a label, the witness $\ell$ divides a term with a different label. This gives a direct proof of the nonempty odd support used in the earlier level argument. [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3) · [Modularity over $\mathbb Q$](https://doi.org/10.1090/S0894-0347-01-00370-8) · [Earlier multiplicity test](ThreePowers.md#a-modular-restriction-on-prime-multiplicities)

At each odd $\ell\mid XYH$, the displayed model has $\Delta=16(XYH)^2$ and $c_4=16(X^2+XY+Y^2)$ a unit. It is minimal and multiplicative there, with good reduction at all other odd primes. At the witness, pass to an unramified extension to split the torus and adjoin $\mu_s$. The ramification index is one for $\ell\ne s$ and divides $s-1$ for $\ell=s$. Thus the Tate parameter still has valuation prime to $s$, since its original valuation is $2v_\ell(XYH)$. Adjoining its $s$th root gives a totally ramified cyclic extension of degree $s$. In the Tate basis of $E[s]$ its generator acts by a nonidentity transvection. This also covers a witness at the residual characteristic itself. [Tate uniformization, Silverman, Appendix C §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456)

Irreducibility gives a conjugate transvection with a different fixed line. In a basis of the two lines their powers exhaust the upper and lower elementary matrices, since $\mathbb F_s$ is prime. These generate $\mathrm{SL}_2(\mathbb F_s)$. The Weil pairing gives the full determinant and hence the asserted full image. In particular, at every $s\ge5$ a classical CM newform, even after a scalar twist or coefficient-field extension, cannot realize this residual representation. Its residual representation over a splitting coefficient field is induced from a character of a quadratic field. Its projective image lies in a group of order prime to $s$ consisting of diagonal classes and their swaps. The Frey transvection has projective order $s$. [Bennett–Skinner, proof preceding Lemma 4.7](https://doi.org/10.4153/CJM-2004-002-2)

## The intersection

For a smaller odd prime $j<p$, the order $j(j-1)^2(j+1)$ of $\mathrm{GL}_2(\mathbb F_j)$ is prime to $p$. The image at 4 is a 2-group since it acts trivially modulo 2. By the Chinese remainder theorem $p\nmid[L_m:\mathbb Q]$. Restriction to $J=L_p\cap L_m$ therefore kills all order-$p$ elementary matrices in the full image at $p$. They generate the determinant kernel, so $J\subseteq\mathbb Q(\zeta_p)$. For every odd $j$ with full image, $L_j^{\rm ab}=\mathbb Q(\zeta_j)$, where the superscript denotes the largest abelian subfield over $\mathbb Q$. Indeed conjugation by $\mathrm{diag}(-1,1)$ inverts each elementary matrix, putting it in the commutator subgroup in odd characteristic.

Even if the image at 3 is reducible, $L_3^{\rm ab}$ is unramified at every prime $s\ge5$. At good $s$ the whole field is unramified. At multiplicative $s$ inertia on $E[3]$ is trivial or generated by a transvection by the Tate description. In the latter case an irreducible group is full by the two-line argument above. In a reducible group, use the stable line to triangularize. A matrix of determinant $-1$ acts by inversion on the unipotents because its diagonal ratio equals its determinant in $\mathbb F_3^\times$. Again inertia dies in the abelianization.

It follows by induction that the division fields at **any finite set of distinct odd primes** are jointly linearly disjoint for every primitive sum above with $8\mid XYH$. Adjoin the primes in increasing order. At each new $s\ge5$ the smaller fields have product Galois group by induction, so their maximal abelian subfield is the compositum of their abelian subfields. All are unramified at $s$. Their intersection with $L_s$ lies in $\mathbb Q(\zeta_s)$ by the prime-to-$s$ argument. Every nontrivial subfield of $\mathbb Q(\zeta_s)$ ramifies at $s$, proving the induction step.

Now take $m=4t$. The halves of the rational order-two points give

$$
L_4=\mathbb Q(i,\sqrt X,\sqrt Y,\sqrt H).
$$

For $t=3$, a fourth power anywhere in a least counterexample forces full mod-3 image by the marked-half theorem. This is the only use of least height. For every allowed $t$ we consequently have $L_t^{\rm ab}=\mathbb Q(\zeta_t)$. The commutator of $\mathrm{Gal}(L_4L_t/\mathbb Q)$ maps trivially to the abelian first factor and onto the commutator of the second. Thus $(L_4L_t)^{\rm ab}=L_4\mathbb Q(\zeta_t)$ even if the lower fields intersect. [González-Jiménez–Lozano-Robledo, Corollary 2.5](https://arxiv.org/pdf/1511.08578#page=4) · [Full mod-3 image with a fourth power](ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves)

Since $\mathbb Q(\zeta_t)\cap\mathbb Q(\zeta_p)=\mathbb Q$, the cyclic extension $J$ keeps its degree over $\mathbb Q(\zeta_t)$. There it lies in a multiquadratic extension, so $[J:\mathbb Q]\le2$. The unique candidate is $\mathbb Q(\sqrt{p^*})$. By the formula for $L_4$ it occurs exactly when $[p^*]$ is in the rational squareclass span of $-1,X,Y,H$ and, for $t>1$, $t^*$. Indeed $[t^*]$ generates the kernel on rational squareclasses after adjoining $\zeta_t$. Removing signs, a product of selected positive squarefree parts of $X,Y,H$ must equal $p$ or $pt$. Their prime supports are disjoint. The selected part containing $p$ must itself equal $p$ or $pt$, and either value suffices. A fourth power has squarefree part one and an odd power has the square class of its base. This proves the criterion.

The joint image is the product of the two actual images when $J=\mathbb Q$. In the exceptional case it is exactly the index-two subgroup of pairs acting alike on $\sqrt{p^*}$, with the $p$-side character given by the Legendre symbol of the determinant. Within the lower level $4t$ for $t>1$, the same argument gives $L_4\cap L_t=\mathbb Q(\sqrt{t^*})$ precisely when an odd-labelled base has squarefree part $t$, and $\mathbb Q$ otherwise. Comparison representations that realize the individual torsion actions inherit these relations. This test leaves full-image non-CM targets and gives no additional exclusion of primitive equalities by their bases. [Earlier comparison of traces and signs](JointFreyComparisons.md)

Both intersection degrees already occur with two exact powers. For any prime $p\ge5$ and $k\ge1$, take $Y=2^{4k(p-1)}$. With $X=p^p$ the field $L_4$ contains $\sqrt{p^*}$, whereas with $X=3^p$ we have $H=X+Y\equiv4\bmod p$ and $p\nmid XYH$, giving $L_p\cap L_4=\mathbb Q$. Both sums are primitive. These controls impose no power condition on $H$.

Lean checks the dyadic coefficient and parity, the vanishing of every prime-to-$p$ quotient of $\mathrm{SL}_2(\mathbb F_p)$, the chord identity for the halves, and the squarefree-carrier divisibility step. The local, Galois and modular-form arguments above are written proofs. [Four certificates](../lean/ThreePowers.lean)

## A prime away from six after removing fourth powers

**Theorem.** In every positive primitive three-power equality $X+Y=H$, some prime $\ell\ge5$ has $4\nmid v_\ell(XYH)$. The three labels may independently be $4$ or any odd prime, with repetitions and arbitrary base multiplicities. If $U^d$ is the unique term divisible by this prime, then $v_\ell(XYH)=d\,v_\ell(U)$. Thus $d$ is odd and $4\nmid v_\ell(U)$.

Suppose every prime $\ell\ge5$ occurs in $XYH$ to a multiple of four. The terms are pairwise coprime. Extracting fourth powers writes each term as $2^i3^j t^4$ with $0\le i,j<4$. For each of $2,3$ the remainder is zero or has one of three nonzero values on a single term. These are the 100 ordered coefficient assignments before imposing the equation. Let $W$ be the unique even term. Its original label gives $8\mid W$. After ordering the two odd terms, they are $x^4$ and $3^jz^4$, with $x,z$ positive, odd and coprime. Here $j=0$ also covers a nonzero remainder at three on $W$.

Every odd fourth power is $1\bmod16$. If $W=H$, its residue modulo eight would be $1+3^j$, either $2$ or $4$. Thus $W$ is a summand, and the two odd terms agree modulo eight. This forces $j=0$ or $2$. For $j=0$ their positive difference $W$ is an exact power of exponent at least three. The difference of two coprime positive fourth powers cannot be a perfect power of exponent at least two. This disposes of either order of the pure fourth powers, whatever the factorization of $W$. [Bennett, *Integers represented by \(x^4-y^4\) revisited*, opening of §1](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1)

For $j=2$, primitivity at the term $9z^4$ gives $3\nmid xW$. Thus $W=2^i y^4$ with $3\nmid y$. Both $9-1$ and $1-9$ are $8\bmod16$, so $v_2(W)=3$, $i=3$ and $y$ is odd. In particular the even term must have label three, and $y$ must be a cube since $8y^4$ is a cube. The ordering $x^4=9z^4+8y^4$ fails modulo three because $3\nmid xy$ and $1\ne2\bmod3$. The remaining ordering is

$$ x^4+8y^4=9z^4. $$

Lucas's *Remarque I* on printed page 415 states that $9z^4-w^4=8v^4$, taken separately, requires equal positive variables. Put $w=x$ and $v=y$. Primitivity gives $x=y=z=1$, so the original terms would be $1+8=9$. The even term is a cube. The first summand is a unit, and the valuation $v_3(9)=2$ precludes every permitted label on the right even if unit bases are allowed. [Lucas, *Nouvelles annales de mathématiques* 16 (1877), Remarque I](https://www.numdam.org/article/NAM_1877_2_16__409_1.pdf#page=8)

**Ramification on $E[8]$.** For $E:y^2=x(x-X)(x+Y)$ and an odd $\ell\mid XYH$, the discriminant is $16(XYH)^2$ and $c_4=16(X^2+XY+Y^2)$ is an $\ell$-adic unit by primitivity. The model is minimal and multiplicative. After at most an unramified quadratic extension it is a split Tate curve with parameter $q_E$ of valuation $2m$, where $m=v_\ell(XYH)$. The maximal unramified field contains $\mu_8$ and eighth roots of all units by Hensel's lemma. Over it the $8$-division field is generated by $q_E^{1/8}$, equivalently by $\ell^{1/e}$ with $e=8/\gcd(8,2m)$, on reducing the fraction $2m/8$ and using Bézout. The latter radical has degree $e$ by Eisenstein. Thus inertia has order $4/\gcd(4,m)$, which is four for odd $m$ and two for $m\equiv2\bmod4$. How to exclude an equality exhibiting this ramification remains open. [Tate, *A review of non-archimedean elliptic functions*, “Points of finite order”](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf#page=18)

## Height from one fourth-power factor

Let $S$ be the primes at most an integer $B_0\ge5$, and write $n_{>B_0}=\prod_{\ell>B_0}\ell^{v_\ell(n)}$ for the part of $n$ supported above $B_0$, with multiplicity. Take any positive primitive sum $X+Y=H$ with $K_4(XYH)$ supported on $S$. For each $T\in\{X,Y,H\}$ there is a positive integer $w_T$ with $w_T^4=T_{>B_0}$, since a prime divides at most one term. Set $m=\min_T w_T$.

**Theorem.** Positive integers $K,D$ computable from $B_0$ alone satisfy
$$
                         m^4\le H\le K m^D.
$$
In particular $H\le K$ if any one term has all its prime divisors in $S$. Even when all three terms contain larger primes, $w_T^{2D}\le H$ for one term implies $H\le K^2$. Above $K^2$, the prime powers above $B_0$ in **each** term have product $w_T^4>H^{2/D}$. In particular even the smaller summand must exceed $H^{2/D}$. The result holds in every placement and uses no bound on the original exponents.

**Finiteness at fixed $B_0$.** Write $T=a_T z_T^4$, $a_T=K_4(T)$. Each prime of $S$ has ten assignments to the ordered coefficients, either unused or on one term to one of three exponents. All $a_T$ are at most $M=(\prod_{\ell\in S}\ell)^3$. Each resulting diagonal plane quartic is smooth, since its three partial derivatives have no common projective zero. It has genus three. A positive rational point has just one positive primitive integer representative. Darmon and Granville's fixed-coefficient finiteness theorem therefore gives finitely many heights. Along every sequence of primitive Beal equalities with $H\to\infty$ this gives $P_4\to\infty$. It supplies no stopping rule for a search for the last height. [Darmon–Granville, introduction, p. 513](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=1)

**Effective comparison.** Choose any target $T=c z^4$. Write its two companions as $a x^4,b y^4$. If $T=H$, use $f(U,V)=aU^4+bV^4$. If $T$ is either summand, put $H=a x^4$ and use $f(U,V)=aU^4-bV^4$. In both cases $f(x,y)=T>0$. Write $z=s w_T$ with all primes of $s$ in $S$. Homogeneity gives
$$
           f(x/s,y/s)=c w_T^4,\qquad x/s,y/s\in\mathbb Z[S^{-1}].
$$
Bugeaud–Evertse–Győry, Proposition 6.1, bounds the absolute logarithmic heights of both coordinates for an arbitrary nonzero integer value $b'$. For $f=aU^4+\sigma bV^4$, its splitting field $L_f=\mathbb Q(i,\sqrt[4]{-\sigma b/a})$ has degree at most eight. The four distinct linear factors $U-\alpha V$ are permuted by Galois. Any pair is independent and any three have a dependence with all coefficients nonzero. This gives rank two and one triangularly connected component, as required by (2.12) and (2.13), including when $f$ is reducible over $\mathbb Q$. [Binary-form hypotheses (2.12)–(2.13)](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=12) · [Integral height bound, Proposition 6.1 and (6.2)](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=32)

For each form take the set $\mathcal P_f$ of all prime ideals of $L_f$ above $S$, its size $t$, and $P'=\max_{\mathfrak p\in\mathcal P_f}N\mathfrak p$. Take integers $J,V\ge1$ strictly larger, respectively, than the following two quantities across all forms in the finite list and both signs.
$$
 c_4(f)^t\frac{P'}{\log P'}\prod_{\mathfrak p\in\mathcal P_f}\log N\mathfrak p,
 \qquad
 c_5(f)+\sum_{\mathfrak p\in\mathcal P_f}\log N\mathfrak p .
$$
Here $t\le8|S|$, $P'\le B_0^8$. The proposition gives computable $c_4,c_5$ from the form, including its splitting-field regulator. Thus all field, prime and coefficient data for choosing $J,V$ can be computed before seeing the point. Applying (6.2) gives $\max(h(x/s),h(y/s))<J(V+\log(c w_T^4))$. Primitivity gives $\gcd(x,s)=\gcd(y,s)=1$, so these heights are $\log\max(x,s)$ and $\log\max(y,s)$. In either placement $H\le2M\max(x,y)^4$. Since $c\le M$, one may take
$$
                  K=2 M^{1+4J}3^{4JV},\qquad D=16J .
$$
Indeed $H\le 2M e^{4JV}c^{4J}w_T^{16J}\le K w_T^D$ for each target. The lower bound follows from $w_T^4\mid T\le H$. If $w_T^{2D}\le H$, then $H\le K\sqrt H$, giving the second cutoff.

**What the three integer roots supply.** If $T=U^d$ with odd label $d$, then at each $\ell>B_0$ the valuations satisfy $d\,v_\ell(U)=4v_\ell(w_T)$. Coprimality of $4,d$ gives $U_{>B_0}=g^4$ and $w_T=g^d$ for the same integer $g$. In particular an odd-labelled base that is fourth-power-free has $w_T=1$. It also suffices that the largest prime of that base has multiplicity indivisible by four, since then that largest prime is at most $P_4$. For $d=4$, one has $c=1$ and $w_T=U_{>B_0}$, with arbitrary multiplicities. The prime supplied by the witness theorem can have larger primes of four-divisible multiplicity in the same base. These statements allow repeated labels and leave both companions unrestricted.

At every prime $\ell\mid w_T$, dividing by the *full* $z$ gives both $x/z$ and $y/z$ valuation $-v_\ell(z)<0$, by primitivity. Such a denominator persists in every number field extension. The fully normalized point is $S$-integral precisely when $w_T=1$. Partial normalization leaves the input height $\log c+4\log w_T$ in (6.2), even when $w_T=g^d$. An effective upper bound for $m$ on the actual three-power points would give the requested $F(B_0)$ by this theorem. Conversely $m^4\le H$ makes such a bound necessary. The three power identities give no upper estimate for $g$ in this calculation. The unrestricted cutoff remains open.

The signed normalization, the recovery of $H$ from the numerators, and the coprime valuation identity are checked in Lean. The integral-point estimate, field hypotheses and finiteness argument have written proofs above. [Lean declarations](../lean/ThreePowers.lean) · [Effective comparison record](../research/results/division.md#quartic-height-from-one-outside-fourth-power-factor) · [Unrestricted height question](../research/results/division.md#effective-height-from-the-fourth-power-free-part)

## A fourth-power witness on an odd term

**Theorem.** Let $X+Y=H$ be a positive primitive integer sum. Suppose its even term $W$ is a perfect power of exponent at least two and $8\mid W$. Unless the sum is $1+8=9$ up to exchanging summands, some prime $\ell\ge5$ on an **odd** term $O$ satisfies $4\nmid v_\ell(O)$. The odd terms may be arbitrary integers.

Suppose both odd terms have fourth-power-free parts supported at three. By coprimality they are $x^4$ and $3^jz^4$ in some order, with odd positive coprime $x,z$ and $0\le j<4$. Their sum is $2$ or $4\bmod8$, so $W$ is a summand. Their difference is divisible by eight, giving $j=0$ or $2$. For $j=0$ a difference of coprime positive fourth powers would be a perfect power, excluded for every exponent at least two. [Bennett, opening of §1](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1)

For $j=2$, $3\nmid x$ and $W=|9z^4-x^4|\equiv8\bmod16$. Its exponent divides $v_2(W)=3$, so $W=(2y)^3$ for an odd positive $y$. Put
$$
 F=\frac{|3z^2-x^2|}{2},\qquad G=\frac{3z^2+x^2}{4}.
$$
Both are positive integers since odd squares are $1\bmod8$ and $3z^2\ne x^2$. In both orders, $\{2G-F,2G+F\}=\{x^2,3z^2\}$. Thus $\gcd(F,G)=1$ since a common divisor would divide the two coprime members on the right. Also $FG=W/8=y^3$, so $F=a^3$ and $G=b^3$ for positive coprime $a,b$. Multiplying the two members of the unordered pair gives $a^6+3(xz)^2=4b^6$. Hence
$$
              (a^3+xz)^3+(a^3-xz)^3=(2ab^2)^3 .
$$
Fermat's theorem for exponent three over the integers forces $a^3-xz=0$, since the first base and the right base are positive. Substitution gives $a=b$, hence $a=b=1$. Now $xz=1$, $y=1$ and the only sum is $1+8=9$. This sum has no permitted exponent on $9$. [Formal cube descent](../lean/ThreePowers.lean) · [Mathlib's proof of Fermat's theorem for three](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/FLT/Three.html)

Lucas's uniqueness theorem on p. 414 requires $2v^2-u^2$ to be a **fourth** power while $2v^2+u^2=3z^2$. His square example $(u,v,w,z)=(23,37,47,33)$ on p. 413 satisfies $2v^2-u^2=w^2$. His example gives $FG=(23\cdot37)^2$. The cube condition $FG=y^3$ above comes from the actual even term and resolves both orderings. [Lucas, pp. 413–414](https://www.numdam.org/article/NAM_1877_2_16__409_1.pdf#page=6)

## The quadratic field from the two odd terms

Let $E:y^2=x(x-X)(x+Y)$ and $L_n=\mathbb Q(E[n])$. In any primitive Beal equality, let $M$ be the product of the two odd terms. The following **real quadratic field** inside $L_8$ ramifies at a prime $\ell\ge5$ on an odd term with $4\nmid v_\ell(XYH)$:
$$
 D=
 \begin{cases}
 \mathbb Q(\sqrt M), & M\text{ is nonsquare},\\
 \mathbb Q(\sqrt[4]{M}), & M\text{ is square}.
 \end{cases}
$$
In either case $D\cap L_3=\mathbb Q$. The statement holds at every height, with independent or repeated reduced labels and arbitrary base multiplicities.

If $M$ is nonsquare, the odd terms are equal or opposite modulo eight, so $M\equiv1$ or $7\bmod8$. If every prime $\ell\ge5$ had even valuation in $M$, then $M$ would be three times an odd square, which is $3\bmod8$. Thus some $\ell\ge5$ has odd valuation, and every such prime ramifies in $\mathbb Q(\sqrt M)\subseteq L_4=\mathbb Q(i,\sqrt X,\sqrt Y,\sqrt H)$. [Yelton, Theorem 1(a)](https://arxiv.org/pdf/1704.06190#page=1)

If $M$ is square, coprimality makes both odd terms squares. Their sum is $2\bmod8$, so the even term is a summand and the odd terms are $H=u^2$ and the summand $v^2$, with $u>v>0$. The preceding theorem supplies some $\ell\ge5$ with $v_\ell(M)\equiv2\bmod4$. Thus $v_\ell(uv)$ is odd, and $\mathbb Q(\sqrt{uv})$ ramifies at every such $\ell$. It remains to place this particular square root in the division field.

Order the summands with $X=v^2$ and $Y=W$. Swapping them gives an isomorphism $(x,y)\mapsto(-x,iy)$ of the two Frey curves over $\mathbb Q(i)$. Both 8-division fields contain $i$ by the Weil pairing, so they coincide inside a fixed algebraic closure. At the root $e=v^2$ the coordinate $h=x-e$ gives
$$
 y^2=h(h+v^2)(h+u^2)=h(h^2+A h+B),\qquad A=u^2+v^2,\quad B=u^2v^2.
$$
For a point $R$ with $y(R)\ne0$, the tangent slope $(3h^2+2Ah+B)/(2y)$ gives
$$
                  h(2R)=\left(\frac{h(R)^2-B}{2y(R)}\right)^2 .
$$
The point $Q$ with $(h,y)=(uv,uv(u+v))$ lies on this curve. The formula gives $2Q=(e,0)$ in the original coordinates, so $Q$ has order four. Choose any half $R$ of $Q$ over the algebraic closure. It has order eight and $y(R)\ne0$. The same formula gives an element of $L_8$ whose square is $h(Q)=uv$. This puts $D=\mathbb Q(\sqrt{uv})$ in $L_8$ over $\mathbb Q$. Here $L_4=\mathbb Q(i,\sqrt W)$ is unramified at $\ell$ because $\ell$ is odd and coprime to $W$. Thus this character first appears at level eight, and the order-two inertia at $\ell$ acts faithfully on $D$. [Duplication and point identities in Lean](../lean/ThreePowers.lean)

At the supplied prime, $v_\ell(XYH)=v_\ell(M)$ by primitivity. Its odd term must carry an odd prime label, and its original base has multiplicity indivisible by four there. The Frey curve has multiplicative reduction at $\ell\ne3$, so inertia on $E[3]$ is trivial or unipotent of order three. Every quadratic subfield of $L_3$ is unramified there, giving $D\cap L_3=\mathbb Q$. The explicit field proves that the indicated inertia survives in a quadratic quotient. An equality exhibiting this ramification is still open. [Division field at three](#the-intersection) · [Quadratic ramification record](../research/results/division.md#quadratic-ramification-at-a-forced-fourth-power-prime) · [Odd-term witness record](../research/results/division.md#fourth-power-witness-on-an-odd-term)

## The common exponent outside two and three

**Theorem.** Let $X=A^r$, $Y=B^s$, $H=C^u=X+Y$ be a primitive positive equality with $A,B,C>1$ and each label independently $4$ or an odd prime. Set $T=XYH$. At every height,
$$
             G=\gcd_{\substack{\ell\mid T\\ \ell\ {\rm prime},\ \ell\ge5}}
                    v_\ell(T)\ \in\ \{1,2\}.
$$
The cube-free theorem gives a nonempty set of primes in this gcd and $3\nmid G$. The fourth-power-free theorem gives $4\nmid G$. Suppose that an arbitrary prime $p\ge5$ divides $G$. Put $k=v_2(T)$. Primitivity gives exactly one even term, and its label divides $k$, so $k\ge3$. [Cube-free theorem](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) · [Fourth-power-free theorem](#a-prime-away-from-six-after-removing-fourth-powers)

**Dyadic depth $k\ge4$.** Reorder $(X,Y,-H)$ as $(a,b,c)$ with $b$ even and $a\equiv-1\bmod4$. The odd residues are opposite modulo four since $a+c=-b$. For $E:y^2=x(x-a)(x+b)$, the substitution $x=4x'$, $y=8y'+4x'$ gives the integral model
$$
  y'^2+x'y'=x'^3+\frac{b-a-1}{4}x'^2-\frac{ab}{16}x',
  \qquad c_4=a^2+ab+b^2,\qquad \Delta=\frac{T^2}{2^8}.
$$
Its $c_4$ is odd and is a unit at every odd $\ell\mid T$ by pairwise coprimality. The model is minimal, with good reduction at $2$ if $k=4$ and multiplicative reduction of discriminant valuation $2k-8$ if $k>4$. Each odd $\ell\mid T$, including $3$ when present, is multiplicative of discriminant valuation $2v_\ell(T)$. All other primes are good. Thus every bad prime occurs once in the conductor $N_E$. [Normalized Frey curve](FullLevelFreyCongruences.md#the-condition-at-a-retained-prime)

Full rational two-torsion makes $E[p]$ irreducible for every $p\ge5$. A rational $p$-line would transport to a quotient by a rational two-line. On that quotient the dual isogeny followed by quotienting $E$ by a different two-line has cyclic kernel of order four. The two kernels together would give the excluded cyclic degree $4p$. Absolute irreducibility follows since complex conjugation has the distinct rational eigenvalues $1,-1$, so any invariant line over $\overline{\mathbb F}_p$ would already be rational. The curve is modular over $\mathbb Q$. [Cyclic kernel argument](#the-equality-supplies-a-transvection) · [Isogeny degree classification, Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1)

At a multiplicative $\ell\ne p$, Tate inertia on $E[p]$ is trivial exactly when $p\mid v_\ell(\Delta)$, including for nonsplit reduction by an unramified quadratic twist. At a good $p$, $E[p]$ extends to a finite flat group scheme. If $E$ is multiplicative at $p$, then $p\mid T$ and the assumption on $G$ gives $p\mid 2v_p(T)=v_p(\Delta)$. The Tate parameter is then a unit modulo $p$th powers. Its Kummer extension of $\mathbb Z/p$ by $\mu_p$ extends to a finite flat group scheme over $\mathbb Z_p$, as does its unramified quadratic twist. This gives the local hypothesis for lowering at $p$ in weight two.

Over $\mathbb Q$, the ramification index at $p$ is $1<p-1$ and $[\mathbb Q(\zeta_p)^+:\mathbb Q]=(p-1)/2>1$, including at $p=5$. Freitas–Siksek's Theorem 7 therefore gives a characteristic-zero weight-two eigenform new at the conductor with every prime $t\parallel N_E$ satisfying $p\mid v_t(\Delta)$ removed. Every prime $\ge5$ disappears. The exact level is
$$
        2^{[\,k>4\ \mathrm{and}\ p\nmid(2k-8)\,]}
        3^{[\,p\nmid v_3(T)\,]},
$$
where brackets denote indicators. At every divisor of $6$, the only even character is trivial. Already $X_0(6)$ has index $12$ for its modular group, four cusps and no elliptic points, giving genus $1+12/12-4/2=0$. Pullback from each divisor of $6$ gives zero weight-two cusp space there as well. This contradicts the eigenform. [Freitas–Siksek, Theorem 7 and (11)](https://arxiv.org/pdf/1307.3162#page=7)

**Dyadic depth $k=3$.** The even term has label $3$ and equals $z^3$ with $z>0$ and $v_2(z)=1$. Isolate it. The signed odd terms are the two summands when $H$ is even, and $H$ minus the other summand when $H$ is odd. If $3$ divides an odd term, write that term as $3^\alpha y^p$ with $0\le\alpha<p$ its valuation modulo $p$. Otherwise put $\alpha=0$ and use either odd term here. This includes $3\mid z$. Every prime $\ell\ge5$ in either odd term has depth divisible by $p$, and signs pass into the roots since $p$ is odd. We obtain
$$
                    x^p+3^\alpha y^p=z^3.
$$
The terms $x,3^\alpha y,z$ are pairwise coprime. Both $x$ and $y$ are odd and nonzero, and $|x|^p$ is an entire original nonunit term, so $|xy|>1$ even if $|y|=1$. Apply Bennett–Vatsal–Yazdani's Theorem 1.5 with $C=1$, $\beta=0$ and $p>4$. Its only exception at $C=1$ has $(|x|,|y|,\alpha,p,|z|^3)=(2,1,1,7,125)$, realized by $2^7-3=5^3$. It requires an odd cube and an even $x$, in either overall sign. This rules out $p\mid G$ also at depth three and completes the proof. [Bennett–Vatsal–Yazdani, Theorem 1.5, p. 1400](https://doi.org/10.1112/S0010437X04000983)

For each actual label $d$, some $\ell\ge5$ has $d\nmid v_\ell(T)$. Every prime on a $d$-labelled term has multiplicity divisible by $d$, so the witness lies on a differently labelled term, even for repeated labels. In particular at least two bases have a prime divisor above three. The witness may equal a prime label under test, and its multiplicity is always divisible by the label of its own term. The theorem leaves the cases $G=1,2$ open for Beal. [Finite arithmetic checks](../scripts/verify_common_multiplicity.py) · [Research record](../research/results/division.md#common-exponent-of-multiplicities-outside-two-and-three)
