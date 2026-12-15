# Two controlled remainders at fixed squarefree support

[Median finiteness](../research/results/remainders.md#finiteness-from-the-median-of-cube-and-fourth-power-remainders) · [Two bounded labels with a whole fourth power](../research/results/remainders.md#two-bounded-labels-with-a-whole-fourth-power)

**Theorem.** Let $X+Y=H$ be primitive and positive, each term a nonunit integer power with an independently chosen exponent greater than two. Put $D=\operatorname{sf}(XYH)$, the squarefree part modulo squares. Write $P(n)$ for the largest prime divisor, $P(1)=1$, and
$$
 P_d(W)=\max\big(\{1\}\cup\{\ell\text{ prime}:d\nmid v_\ell(W)\}\big),
 \qquad m(W)=\min(P_3(W),P_4(W)).
$$
For every integer $L\ge5$ there are only finitely many heights satisfying
$$
 P(D)\le L,\qquad \operatorname{med}_{W=X,Y,H}m(W)\le L. \tag{1}
$$
The two terms can use different choices of 3 or 4. There is no condition on their least prime divisors above three, the original labels, the size of the radical or the position of the even term. The proof works at all heights.

Primitivity makes the three terms pairwise coprime. Consequently $P(D)\le L$ makes **every** term a square outside $L$, meaning that all its depths at primes above $L$ are even. The median condition lets us select two terms each of which is also a cube or a fourth power outside $L$. If one uses a cube, the indices outside $L$ can be taken as $(6,6,2)$ or $(6,4,2)$, with reciprocal sums $5/6$ and $11/12$. The only boundary is $(4,4,2)$, of sum one.

## A whole fourth power gives two bounded labels

Here we need only $P(D)\le L$. Suppose **any** term $I$ is a whole fourth power, regardless of its original presentation. It supplies label 4. We claim a different term supplies an odd prime label $r\le F(L)$, for the [explicit quartic function (1)](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). In particular the median least reduced label is at most $F(\max(5,P(D)))$ on this entire branch.

We use one implication of [the quartic comparison](QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes), also [in the all-placement statement](MedianTarget.md). If an odd target $T$ is not a fourth power, has an odd prime divisor $\le L$, and has a companion $I$ with $P_4(I)\le L$, its least reduced label is an odd prime $\le F(L)$. Indeed label three is immediate. For any prime label at least five put $I$ in the first coefficient position and the remaining term in the second. The second term's squarefree support is through $L$. The first term's odd depths and depths two modulo four are through $L$ too. The signed order is valid with either summand or the height as target. The supplied target divisor is distinct from the coefficient primes by primitivity, and 3 is eligible. In the contradiction range above $F(L)$ the characteristic exceeds $L$.

Choose an odd term $T\ne I$, which exists since exactly one term is even.

* If $T$ is nonsquare it has an odd prime divisor of odd depth. This prime divides $D$, so the preceding implication applies with $P_4(I)=1$.
* If $T$ is square, the [fourth power and second square theorem](FourthPowerAndSquare.md) forces the **remaining** term to be an even cube, supplying $r=3$. Here the square root is a proper power. In the fourth-power presentation the root is a square, and for an odd label the root retains that label by halving all depths. The theorem forces $I,T$ odd and on opposite sides. In particular this alternative is impossible with $I$ even or both specified terms summands.

Thus if both other least labels exceeded $F(L)$, the chosen odd term would have to be a square, and the resulting cube would contradict the second large label. The bounded label need not be on $T$ in the square case. This argument needs no bound on $\operatorname{med}m$. With the odd label on a term $U$, the indices $(2r,4,2)$ on $U,I$ and the remaining term work outside $L$ because $r$ is odd and every depth on $U$ outside $L$ is even.

## Two fourth powers outside the cutoff

Now assume (1) and no whole fourth power. If a chosen pair uses two fourth powers outside $L$, at least one member $U$ is odd. Because $U$ fails to be a fourth power on the integers, some prime at depth indivisible by four divides it. This prime is odd and at most $L$, even if there is no prime in $[5,L]$ on $U$. The other chosen member has $P_4\le L$. Thus the same quartic implication gives an actual odd prime label $r\le F(L)$ on $U$.

At every prime above $L$ the depth on $U$ is divisible by both 4 and $r$, hence by $4r$. This holds also when the base has repeated prime factors. We can keep $(4r,4,2)$ or relax to $(2r,4,2)$ as in the whole-fourth case. The latter already suffices and uses fewer possible coefficients. This resolves the boundary using just one bounded odd label. It requires no second bounded label in this case.

## A finite list of proper equations

Order the slots according to one of the triples $(n,m_0,2)$ above. Write $W_i=A_i x_i^{n_i}$ with $n_i$ the index in that slot, by taking the residue of each depth modulo $n_i$ in $A_i$ and its quotient in $x_i$. All $A_i$ are positive and supported on primes through $L$. The roots are positive and may be one. In the $2r$ slot we had $W_i=b^r$ as a whole term. Writing $b=d u^2$ with $d$ squarefree gives
$$
 W_i=d^r u^{2r},\qquad d=\operatorname{sf}(W_i).
$$
Thus the only possible nonzero coefficient depth in this slot is $r$, including at small primes that also divide $u$.

Each prime through $L$ contributes a nonzero residue to at most one coefficient. Counting also the all-zero choice gives the following upper bounds. The $r=3$ case fits the second row.

| Indices | Nonzero depth options per slot | Choices per prime |
| --- | --- | ---: |
| $(6,6,2)$ | $5,5,1$ | 12 |
| $(6,4,2)$ | $5,3,1$ | 10 |
| $(2r,4,2)$ for prime $5\le r\le F(L)$ | $1,3,1$ | 6 |

With $\pi$ the prime counting function, at most
$$
 3\left(12^{\pi(L)}+10^{\pi(L)}+
              (\pi(F(L))-2)\,6^{\pi(L)}\right) \tag{2}
$$
equations suffice. Indeed let $\epsilon_i=-1$ on the height and $+1$ on the two summands. All three possible height slots are counted. In each case the equation is exactly
$$
 \epsilon_1 A_1 x_1^n+\epsilon_2 A_2 x_2^{m_0}
           =-\epsilon_3 A_3 x_3^2 .
$$
It has fixed nonzero signed integer coefficients. Swapping the names of the summands needs no new sign choice. Each $x_i$ divides its own original term and the full terms are pairwise coprime. Hence the roots in different slots are coprime, even at 2 and 3 and regardless of overlap with their own coefficients. In particular $(x_1,x_2)=(1)$ as an ideal.

Since $n\ge6$ and $m_0\ge4$,
$$
 \frac1n+\frac1{m_0}+\frac12\le\frac{11}{12}<1 .
$$
[Darmon–Granville, Theorem 2, p. 515](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) therefore gives finitely many proper solutions. The [properness convention, p. 518](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=6) suffices directly. A fixed ratio $x_1/x_2$ of coprime positive integers fixes both coordinates. Even if one uses the weighted ratio $x_1^n/x_2^{m_0}$, the two powers are coprime and again determine both roots. The equation fixes $x_3^2$ and all three positive magnitudes, hence the height. We need only containment in these solution sets. An arbitrary proper solution need not have the three original powers.

This proves finiteness under (1). The same argument with just the whole-fourth case gives finitely many heights with $P(D)\le L$ and a whole fourth power anywhere, whether or not (1) holds.

## Consequences for unbounded heights

On every sequence of primitive three-power equalities with $H\to\infty$,
$$
 \max\{P(D),\operatorname{med}m\}\longrightarrow\infty .
$$
Otherwise some fixed cutoff satisfies (1) at arbitrarily large heights. The analogous statement for an unbounded set of heights is unboundedness of this maximum. When $P(D)$ stays bounded, in particular for fixed $D$, the following hold.

* For every fixed cutoff, eventually **at least two distinct terms** each have a prime beyond it of depth indivisible by 3 and a prime beyond it of depth indivisible by 4. Both tests hold on each of the two terms at the same height. The pair can change, and the two primes on one term can coincide. This strengthens the [one-term conclusion](CommonPowerFreePrimes.md#what-must-grow-on-one-term) on this scope.
* Eventually no whole fourth power occurs, and at most one term is a cube. On each of the two indicated terms all reduced labels are primes at least five. Dividing the depths by such a label preserves both divisibility tests, so the conclusions hold in the corresponding actual bases as well.

The function $F$ and the bound (2) for the number of equations are computable. The use of Darmon–Granville gives no algorithm here to bound their solution heights. In particular this proof does not give a computable median-label bound from $D$ alone. It leaves possible isolated equalities, growth of both types of primes on two terms at fixed $D$, and unrestricted growth of $P(D)$.

## Verification

`lake env lean lean/RemainderMedian.lean` checks [six lemmas](../lean/RemainderMedian.lean) on the odd prime supplied by a missing whole power, the two divisibility upgrades, the coefficient depth for $2r$, the cleared reciprocal inequality, coprimality of roots and uniqueness of the reduced ratio. The modular comparison and the fourth-power classification are cited inputs. The case split, finite list, application of Darmon–Granville and sequence consequences are written proofs. No exponent or height search is used.
