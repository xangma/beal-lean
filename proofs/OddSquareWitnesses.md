# Reciprocal prime witnesses on two odd squares

**Theorem.** Let a primitive positive sum consist of three nonunit integer powers with reduced labels $4$ or odd primes. If both odd terms are squares, there are distinct terms $U=w^p,V=z^f$ with actual reduced labels, $p\ge5$ prime, and primes
$$
 \ell\mid V,\quad q\mid U,\quad \ell,q\ge5,\quad
 \ell\ne p,\quad p\nmid v_\ell(V),\quad f\nmid v_q(U).
$$
This holds at every height, with arbitrary base multiplicities and squarefree part. We may choose the presentation. The reverse prime may equal $f$. [Research record](../research/results/squares.md#reciprocal-witnesses-with-two-odd-square-terms)

Write $m_T=\gcd_{\ell\mid T,\ \ell\ge5}v_\ell(T)$ with empty gcd zero. Say that $T$ detects $t$ if $t\nmid m_T$. For $G=\gcd_T m_T=2$ the theorem already holds in every reduced presentation. The collective gcd theorem leaves $G=1$. The two odd squares already guarantee an ordinary pair with multiplicity gcd at most two. To delete $p$ from the forward support, we will choose between the two companions of the same $U$. If both detect $p$, their coprimality ensures that one has a witness different from $p$. If $U$ detects the label of each companion, the chosen companion retains its reverse witness. On a term prime to six, divisibility of $m_T$ by a label is exactly the whole-term power condition. [Collective gcd](FreyDivisionFields.md#the-common-exponent-outside-two-and-three) · [Ordinary pair](PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd) · [Last ordinary-pair placement](ShallowSquarePairs.md#two-odd-squares-with-both-small-primes-on-the-even-term) · [Selection and the $G=2$ theorem](ReciprocalWitnesses.md#all-heights-on-the-square-branch)

## The powers on the signed halves

The even term $E=B^e$ is divisible by eight, whereas two odd squares sum to $2\bmod 8$. Write the equality as $J_1+E=J_2$ with $J_1=a^2,\ J_2=c^2,\ c>a>1$. On $G=1$ the even term cannot be square, since then all multiplicities would be even. Thus $e$ is an odd prime. The odd and even members $O,K$ of $(c+a)/2,(c-a)/2$ are positive and coprime. For some sign $\tau$,
$$
 c=O+K,\qquad \tau a=O-K,\qquad
 O=v^e,\qquad K=2^{e-2}u^e,\qquad B=2uv,\quad \gcd(v,2u)=1 .
$$
Indeed $4OK=B^e$ and each odd prime belongs to just one half. The formula includes the entire dyadic valuation and allows either $u$ or $v$ to be one. Write $n=v_2(E)=e\,v_2(B)$.

An odd prime label on $J_i$ also labels its integer square root. Label three there would give a sixth power against the other odd square and the signed term $\pm B^e$. Proposition 13 of Bennett–Chen–Dahmen–Yazdani excludes both signs since its sixth-power base must have absolute value one. If an odd term is a fourth power, the fourth-power and second-square theorem forces the third term $E$ to admit only label three, and the other odd square has a prime label at least eleven. Consequently there is always an eligible odd label, and when $e\ge5$ each odd term has only prime labels at least five. If $e=5$, a fifth power on either odd term gives a signed sum of two fifth powers equal to the other square, excluded by Darmon–Merel. Thus both odd labels are at least seven in this case. These deductions impose no restriction on the square class of $E$. [Proposition 13](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10) · [Fourth power and second square](FourthPowerAndSquare.md) · [Darmon–Merel, Main Theorem (2)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2)

**Even cube.** Now $O=v^3,\ K=2u^3$. If $3\nmid uv$, the two cubes are $\pm1\bmod9$. One of $O+K,O-K$ has valuation exactly one at three. Both $c$ and $a$ are proper integer powers, so $3\mid E$ and the odd terms are prime to six. They cannot share any prime label $t\ge5$, since their signed difference would give $x^t+y^t=B^3$ with coprime nonunit inputs (Bennett–Vatsal–Yazdani, Theorem 1.5, $C=1,\alpha=0$). They cannot both be fourth powers either.

Choose an odd term $J$ with label $p\ge5$ and write $\sqrt J=d^p$. The other odd term detects $p$, and $J$ detects its label as well as three. It remains to show that $E$ detects $p$. Otherwise $O=3^\gamma y^p$ with $\gamma=v_3(O)$ divisible by three, including zero. Solving for $K$ in the two half equations gives
$$
  x^p+3^\gamma y_1^p=2u^3,\qquad
  (x,y_1)=(d,-y)\ \text{if }J=c^2,\qquad
  (x,y_1)=(-\tau d,y)\ \text{if }J=a^2 .
$$
The terms are pairwise coprime, also at two and three, and $|xy_1|>1$ since $d>1$. Theorem 1.5 applies for $p>\max(2,4)$ with $C=2$ and target coefficient exponent one. Its possible $\gamma=1$ exception is absent, and the exceptional target $125$ is odd. Hence $E$ detects $p$. Apply the selection rule to $U=J$, including $p=5$ and a fourth-power partner. [Bennett–Vatsal–Yazdani, Theorem 1.5](https://doi.org/10.1112/S0010437X04000983) · [Modulo-nine and selection lemmas](../lean/SquareBranchWitnesses.lean)

**Even label $e\ge5$ with $n\ge6$.** For each $J_i$, the half-sum theorem excludes every prime $t\ge5$ from $\gcd(m_E,m_{J_i})$. A common $t$ would divide all valuations above three in the primitive signed sum $O,K,\sqrt{J_i}$, whose even term has depth $n-2\ge4$. Take $t=e$ and then the actual label of $J_i$. Both odd terms detect $e$, and $E$ detects each odd label. Select with $U=E$. This uses both signed sums even if the two odd labels agree. [Half-sum theorem](PairedMultiplicities.md#what-the-two-halves-detect)

## The even fifth power at depth five

The remaining possibility is $n=e=5$, so $O=v^5,\ K=8u^5$ with $u,v$ odd. Write $h_i\ge7$ for an actual prime label of $J_i$.

**A forward prime for five.** Suppose that every prime of non-five-divisible depth on either odd square belongs to $\{3,5\}$. Neither square is a fifth power, so coprimality assigns three to one square and five to the other, both at depths indivisible by five. The former is $J=3^\beta x^5$ with $5\nmid\beta$ and $5\nmid xB$. The latter is zero modulo 25 because it is a square. The original equality gives $3^\beta x^5\equiv\pm B^5\bmod25$. Taking fourth powers yields $3^{4\beta}\equiv1\bmod25$. But $3^4\equiv6=1+5\bmod25$ has order five, forcing $5\mid\beta$. Thus some odd square supplies a forward witness $\ell\ge7$ for five. This argument in fact uses only that $E$ is a whole fifth power and the two odd terms are squares in the original equality. [Formal congruence for signed units](../lean/OddSquareWitnesses.lean)

If $3\nmid E$, then $E$ detects **each** $h_i$. Otherwise all its odd depths are divisible by $h_i$. We would have $O=d^{h_i}, K=8b^{h_i}$ and $\sqrt{J_i}$ an $h_i$th power. Either signed half equation gives $x^{h_i}+2^3 y^{h_i}+z^{h_i}=0$ with nonzero coprime integers. Ribet's Theorem 3 excludes $2\le3<h_i$, including unit half factors. Designate $E$ and take the reverse witness for the label of the odd square just selected. This argument permits three on that odd square. [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3)

Suppose $3\mid E$. Both odd terms are prime to six and detect five. If they share an actual prime label $t$, use that label on the odd square supplying the off-five witness. Since $t\mid m_{J_1},m_{J_2}$ and $G=1$, $E$ detects $t$. This gives the reverse witness with $U=E$.

It remains that the odd terms have disjoint label sets. Each detects the other's chosen label. We show $h_1\nmid m_E$ or $h_2\nmid m_E$. If both divided $m_E$, the two signed inputs and square targets would be
$$
 (I,J)=(J_1,E)\quad\text{at }h_1,\qquad
 (I,J)=(J_2,-E)\quad\text{at }h_2,\qquad I+J\text{ a square in both cases}.
$$
These inputs satisfy the hypotheses of the existing depth-five square-target comparisons. In each ordering $I$ is a genuine $h_i$th power and the valuations of $J$ at primes greater than three are multiples of that same $h_i$, even if $h_i\mid E$. There is a prime greater than three on $I>1$, giving multiplicative reduction for the irreducibility check at seven. Away from the characteristic each input prime greater than three lowers away. At the characteristic the comparison uses good reduction or finite flatness in the multiplicative case. The weight is two, the character trivial, and the level is 8 or 24 according to divisibility of $v_3(E)$ by $h_i$. The former has no form. At the latter the unique form has trace $-2$ at five. If five divides any term it divides an input in at least one ordering, giving the incompatible trace $\pm6\bmod h_i$. Otherwise the two odd squares are distinct nonzero squares modulo five, since $5\nmid E$. The previously proved two-square trace identity gives $+2$ in one ordering, again incompatible for $h_i\ge7$. The two divisibilities on $E$ supply these comparisons in their respective characteristics. [Lowering and irreducibility](SquarePairDetection.md#the-modular-comparison-and-its-stopping-point) · [Depth-five models and trace comparison](ShallowSquarePairs.md#two-odd-squares-with-both-small-primes-on-the-even-term) · [Complete trace check](../lean/ShallowSquarePairs.lean)

Choose $U=J_i$ for a label $h_i$ detected by $E$. Both $E$ and the other odd term now detect $h_i$, while $J_i$ detects five and the other odd label. Selection keeps a forward prime different from $h_i$ and its matched reverse witness. This exhausts the dyadic depths.

Primitivity identifies each witness depth with its full valuation in $XYH$. The forward prime supplies the retained companion prime for the classical Frey comparison at this designation. That comparison still needs a forbidden divisor on $w$. The reverse prime has no prescribed Frobenius there. At unrestricted height the theorem leaves open the geometry with a nonsquare odd term. [Classical comparison](FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places)
