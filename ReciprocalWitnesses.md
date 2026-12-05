# Reciprocal witnesses away from the designated prime

Let $X+Y=H$ be a primitive positive equality in three nonunit powers, with each reduced label independently 4 or an odd prime. Write $R=\operatorname{rad}(XYH)$, $m_N=\gcd_{q\mid N,\ q\ge5}v_q(N)$ and $G=\gcd(m_X,m_Y,m_H)$. An empty gcd is zero. We allow every reduced label of the **whole integer** $N$.

**Theorem.** If $H\le R^3$, or if $G=2$ and $H\le R^5$, there are distinct terms $U,V$ and actual labels $p,e$ on them with $p\ge5$ prime, and primes
$$
 \ell\mid V,\quad q\mid U,\quad \ell,q\ge5,\quad
 \ell\ne p,\quad p\nmid v_\ell(V),\quad e\nmid v_q(U).
$$
Within $H\le R^5$ some designation always has a retained prime above 3 distinct from its label. Only finitely many heights in this range can fail the reciprocal test. Each such failure must have $G=1$, $R^3<H$, and the signed equation and whole-label restrictions below. These claims hold at every height without assuming a prescribed divisor or minimality.

## Which term supplies each witness

Let $m_N^{[p]}$ omit the prime $p$ from $m_N$. For specified $U,V,p,e$ the exact test is
$$
                     p\nmid m_V^{[p]},\qquad e\nmid m_U.                 \tag{1}
$$
Primitivity identifies each valuation here with its valuation in $XYH$. The reverse witness $q$ may equal $e$. A pair with gcd one or two supplies both witnesses before deleting $p$, for any labels on its terms. It can have only small labels, or its only witness on $V$ for $p$ can be $p$. In the latter case all valuations on $V$ outside $6p$ are multiples of $ep$ when $e\ne p$. If the pair has an eligible label on each term and fails in both directions, each such label divides the opposite term and is its only witness there. These statements give no corresponding divisibility on the third term. The three-term theorem gives $G\in\{1,2\}$, and some pair has gcd at most two whenever $H\le R^5$. [Three-term theorem](FreyDivisionFields.md#the-common-exponent-outside-two-and-three) · [Pair theorem](PairedMultiplicities.md) · [Fifth-power bound](BoundedRadicalQuality.md#the-fifth-power-exclusion)

Write $S_p=\{q\ge5:q\mid XYH,\ p\nmid v_q(XYH)\}$, with $q$ prime. It is nonempty since $p\nmid G$. Hence $S_p=\{p\}$ exactly when $p\mid m_N^{[p]}$ on **all three terms**. In that case a unique term contains $p$ to multiplicity indivisible by $p$. The earlier simultaneous-singleton theorem also counts 3. For $S_p=\{p\}$ its one-label hypothesis therefore requires $p\mid v_3(XYH)$, counting a missing prime as valuation zero. The large-exponent-product theorem supplies an odd forward witness for $ph/\log H\ge10{,}000$, with $h$ the least different label. At its larger effective threshold it supplies witnesses above $(ph/\log H)^{1/4}$. The reverse in (1) still concerns the specific term chosen. When $p$ occurs twice and the third label is $e\ne p$, the earlier cyclotomic cofactor gives a witness greater than $p$ on the third term when $(pe/\log H)\log p\ge1$. Since $e\nmid G$, one of the two $p$-terms supplies the reverse witness. [Simultaneous singletons](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) · [Retained-prime theorem and repeated-label cofactor](FreyWitnessFrobenius.md#retained-primes-from-large-exponent-products)

**Selection at arbitrary height.** Take any pair $I,J$ with gcd at most two, and fix the third term's label $f$. A zero pair gcd would make both supports empty and the third gcd, zero or a positive multiple of its own label, equal to $G$. Hence the pair gcd is positive. Since $f\ge3$, at least one of $m_I,m_J$ is indivisible by $f$. That member detects the labels on **both** companions. If it carries a prime label $p\ge5$ with $S_p\ne\{p\}$, any $\ell\in S_p\setminus\{p\}$ gives (1) on the term containing it. In particular, if both members carry eligible labels and **every** choice on the triple fails, then one must have $S_p=\{p\}$ for every eligible label $p$ on at least one member. The selected partner can be the third term. This step uses no size estimate. [Formal gcd lemma](ReciprocalWitnesses.lean)

With just one eligible label in a presentation and both other labels small ($3$ or $4$), the $p$-term detects **both** other labels. For equal small labels this follows from $G\in\{1,2\}$. For unequal ones the $p$-term is prime to 6 by the signed cube-and-fourth theorem. Divisibility of its $m_N$ by 3 or 4 would make it a whole cube or fourth power and give the excluded signed signatures $(3,3,4)$ or $(3,4,4)$. Thus in this presentation $S_p\ne\{p\}$ suffices at every height. [Cube and fourth power](MixedPowerAssignments.md#a-cube-and-a-fourth-power) · [Published signed exclusions](ReciprocalRadical.md#the-partition)

## The radical comparison

From here suppose $H\le R^5$ and (1) fails for every choice. We use $R>10^7$, $H\ge 2^{80}$, and that every presentation contains a prime label at least seven. For each term whose valuations outside a specified prime set are multiples of $n_i$, its radical there is at most its $n_i$-th root. Hence $R<6DH^{\sum1/n_i}$ when the exceptional primes other than 2 and 3 have product $D$. The strict inequality uses both summands being less than $H$. [Height and support inputs](FullConjecture.md#what-the-complete-support-tables-decide) · [Label at least seven](BoundedRadicalQuality.md#the-fifth-power-exclusion)

Put $Z=R^{1/7}>10$. All labels are at most $5\log_2 R\le12Z$ by monotonicity of $(\log Z)/Z$ and $10^7<2^{24}$. In particular $6p\le72Z<\sqrt R$. For distinct prime labels $p,t\ge5$, put $u=\min(p,t)$, $v=\max(p,t)$. These labels satisfy
$$
               6pt R^{\,10/(pt)+5/(3u)}<R.                              \tag{2}
$$
The logarithm of the left side is convex separately in $\log u$ and $\log v$, so its maximum on $[5,12Z]\times[7,12Z]$ occurs at a corner. At $(5,7)$ the complementary exponent $1-10/(uv)-5/(3u)$ is $8/21$, and $210<Z^{8/3}$. With one upper endpoint it is at least $13/20>4/7$, and $6uv\le504Z<Z^4$. At the two upper endpoints it exceeds $5/7$, and $6uv=864Z^2<Z^5$.

**Every presentation has an eligible label $p$ with $S_p=\{p\}$.** Otherwise draw an arrow from each large-labelled term to a companion containing a witness above 3 different from its label. Failure of (1) makes the companion's label divide the source's $m_N$. With three large labels both members of a pair of gcd at most two have eligible labels, so the selection lemma applies. With one large label the small-label argument above applies. With two equal large labels the small label would divide all three $m_N$.

With distinct large labels $p,t$ and a small label $e$, choose the $p$-term so $e\nmid m_N$, possible since $e\nmid G$. Its arrow must go to the $t$-term, so $t$ divides $m_N$ on the $p$-term and $p$ does not divide $m_N$ on the $t$-term. The latter's arrow must then go to the $e$-term. Thus the first two terms share $t$ outside six and the last two share $e$. Only the first and last can be the pair of gcd at most two. The $e$-term has a witness for $p$, necessarily $p$ itself by (1). Up to this point the pair hypothesis suffices at any height. Applying the radical bound now gives $R<6pH^\rho$, with
$$
                     \rho=1/(pt)+1/(et)+1/(ep).
$$
For $p\le13$ we have $\rho\le1/7$ and $6p\le78<R^{2/7}$. For $p\ge17$ we have $\rho\le5/51<1/10$ and $6p<\sqrt R$. Both contradict $H\le R^5$.

## Locating the witness and both small primes

Choose a label $p$ on $U$ with $S_p=\{p\}$, and write $V$ for the term with $p\nmid v_p(V)$. If $V$ has a prime label $t\ge5$, it differs from $p$. Its prime divisor $p$ detects the label on every whole $p$-term. Therefore (1) forces $t\mid m_N^{[t]}$ on each such term. Outside $6pt$, $U,V$ now have orders divisible by $pt$. The third term has order divisible by $pt$ if labelled $p$, and by $pf$ otherwise, for its label $f\ge3$. This contradicts (2). Thus $V$ has only labels $e\in\{3,4\}$.

If both other terms were whole $p$-th powers, their signed sum would be a cube or a square. Isolate $V$ positively and absorb the signs into the two odd-exponent roots. Darmon–Merel applies to these nonzero coprime roots with $p\ge5$, for the cube using modularity over $\mathbb Q$. Thus the third term $W$ has a label $f\ne p$. Using $S_p=\{p\}$ on the whole product gives
$$
                      R<6pH^{(1+1/e+1/f)/p}.                              \tag{3}
$$
At $p\ge17$ the exponent after substituting $R^5$ is at most $25/(3p)<1/2$. At $p=11,13$ the two companions cannot both be cubes by Chen–Siksek, so the numerator in (3) is at most $19/12$ and $6p\le78<R^{37/132}$. Hence $p=5$ or $7$. At both, two small companion labels are already excluded in all placements by the signed $(3,3,p),(3,4,p),(4,4,p)$ results. Write $t\ge5$, $t\ne p$, for the label on $W$. A second distinct label $s$ with $S_s=\{s\}$ would give order $ps$ on all three terms outside $6ps$, contradicting (2) for $p,s$. [Darmon–Merel, Main Theorem (2)–(3)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Modularity](https://math.stanford.edu/~conrad/papers/tswfinal.pdf) · [Chen–Siksek, Theorem 2](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=2) · [Signs and other small-signature inputs](ReciprocalRadical.md#the-partition)

Write $\alpha=v_2(W),\ \beta=v_3(W)$, allowing zero for now. Then $W=2^\alpha3^\beta z^{pt}$ for $z$ prime to $6p$. If $p\mid\alpha,\beta$ then $W$ is a whole $p$-th power, already excluded. Since $v_p(V)\ge e$ and $U=x^p$, the actual signed equality gives $W\equiv\pm x^p\bmod p^2$. Raise to $p-1$, with all factors units at $p$. For $F_p(s)=(s^{p-1}-1)/p$ this gives $\alpha F_p(2)+\beta F_p(3)\equiv0\bmod p$. The residue pairs are $(3,1)$ at five and $(2,6)$ at seven. Consequently
$$
                  \beta\equiv2\alpha\pmod p,\qquad p\nmid\alpha\beta.   \tag{4}
$$
In particular both 2 and 3 lie on $W$. The full odd witness set for $p$ is exactly $\{3,p\}$. The prime 3 survives at $p$ but falls below the required cutoff five. This use of the signed equality requires whole powers on $U,V$. At any height the same argument locates both primes if $S_p=\{p\}$, the term divisible by $p$ has label 3 or 4, and $p\nmid F_p(2)F_p(3)$.

## The remaining signed equation

The argument applies to every genuine presentation. It always puts the small label on the odd term containing the sole prime of $S_p$ and the other large label on the even term. The label with $S_p=\{p\}$ is unique by (2), so the three terms keep their roles in every presentation. The only reduced label on $U$ is $p$. All labels of $V$ are small and all labels $t$ of $W$ are primes at least five different from $p$. For each choice of $e,t$ the three absolute terms have the form
$$
             U=x^p,\qquad V=p^{eh}y^{ep},\qquad
             W=2^\alpha3^\beta z^{pt},                                    \tag{5}
$$
where $h\ge1$, $p\nmid h$, $t\mid\gcd(\alpha,\beta)$ and (4) holds. The pairwise coprime $x,y,z$ are prime to $6p$, $x>1$, $y,z\ge1$. Isolating $W$ gives $U+V$, $U-V$ or $V-U$ according to the original largest term.

For each $t$ on $W$ a prime above 3 different from $t$ on $U$ detects $t$. Otherwise the orders on $U,W,V$ outside $6pt$ would include $pt,pt,pe$, contrary to (2). The reverse with $p$ fails on $W$. For **every** $t$ on $W$ and $e$ on $V$, the exact remaining condition is
$$
 e\mid m_W\quad\text{or}\quad
 t\mid V,\quad t\nmid v_t(V),\quad t\mid m_V^{[t]}.                    \tag{6}
$$
Indeed if $e\nmid m_W$ then (1) forces $t\mid m_V^{[t]}$. But $t\nmid m_V$ because $V$ is prime to 6 and has no such whole label. Conversely (5), its stated whole-label lists and (6) block every orientation of (1). Both odd terms are prime to six. A common gcd above two would supply them with a shared reduced label, so the odd pair itself has gcd at most two. This is precisely how that pair can lose its only forward witness when $p$ is deleted.

Put $i=eh\bmod p$, $j=\alpha\bmod p$, $k=2j\bmod p$ in $\{1,\ldots,p-1\}$. Absorbing the signs and whole $p$-th powers into the roots gives proper solutions of
$$
                  A^p+p^i B^p=2^j3^k C^p .
$$
The three coefficient-times-root products are pairwise coprime since the original terms are. There are $4^2+6^2=52$ coefficient choices. Since $3/p<1$, Darmon–Granville gives finitely many proper solutions. Each fixes $H=\max(|A|^p,p^i|B|^p,2^j3^k|C|^p)$. Which solutions retain all labels and (6) is an independent integer-point question. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## Two ranges with a reciprocal pair

Use (5)–(6) first with $H\le R^3$. For $p=7$, even (3) gives $R<42H^{23/105}$, requiring $H^{4/35}<42$, impossible at $H\ge2^{80}$. For $p=5$ we have $t\ge7$.

* If $e\mid m_W$, the orders on $U,V,W$ outside $6p$ include $p,pe,pet$. Restoring $p$ at $V$ costs at most $p^{1-1/p}$, since $v_p(V)\ge e$ and $V^{1/(pe)}$ already includes $p^{1/p}$. Hence $R<6\cdot5^{4/5}H^{29/105}$. This would give $H^{2/35}<6\cdot5^{4/5}$, whereas $6^{35}5^{28}<2^{160}$.
* If $e\nmid m_W$, the orders outside $6pt$ include $p,pet,pt$. Here $et\mid v_p(V)$, by (6) and the actual label $e$. Restoring $p$ costs at most $5^{4/5}$ and restoring $t$ costs at most $t$. Thus $R<22tH^{(1+1/t+1/(et))/5}$, with $5^{3t}\le H$. For $t=7$, the exponent is at most $5/21$ and $H^{2/21}>154$. For $t\ge11$, it is at most $37/165$ and $H^{6/55}\ge5^{18t/55}>22t$. The last inequality holds at 11 since $242^5<5^{18}$ and persists at each next integer since $5^{18/55}>5^{1/4}>12/11$.

Finally let $G=2$, $H\le R^5$, and write $d=\operatorname{lcm}(2,e)\ge4$. For $p=7$ the three outside orders off $6p$ include $2p,pd,2pt$. Their reciprocal sum is at most $17/140$, and $42<R^{11/28}$. For $p=5$, if $e\mid m_W$ the orders off $6p$ include $2p,pd,ptd$. Their sum of reciprocals is at most $11/70$, and $30<R^{3/14}$. Otherwise the orders off $6pt$ include $2p,ptd,2pt$, with reciprocal sum at most $17/140$. Since $dt\mid v_p(V)$, we have $2^{8t}<5^{4t}\le H\le R^5$. Thus $t<3Z/2$ and $30t<45Z<Z^{11/4}=R^{11/28}$. Each contradicts the radical bound in its case. [Exact endpoint and residue checks](ReciprocalWitnesses.lean)

Outside the stated ranges, (1) and the unrestricted tests above still apply. At $H\le R^5$ an isolated least counterexample among the residual points would suffice to defeat the universal implication. Throughout $H\le R^5$ some designation therefore has a retained prime above 3 different from the label, even in (5), where each $t$ on $W$ has one on $U$. One such prime supplies the retained-prime hypothesis of the classical comparison. Even a reciprocal pair leaves open whether a prime of $w$ has the forbidden Frobenius for that designation. [Classical comparison](FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places)
