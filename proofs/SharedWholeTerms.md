# Restoring the powers of two and three

Let $X+Y=H$ be a primitive positive equality in three nonunit powers, each labelled $4$ or an odd prime. Let $m_N$ be the gcd of the multiplicities on $N$ at its primes above three, with empty gcd zero. Suppose that every pair gcd exceeds two. The [pair theorem](PairedMultiplicities.md) gives nonempty supports and total gcd one at **every height**. If three is absent or belongs to the even term, the two odd terms already share a whole exponent greater than two. This includes the previously isolated depth-five case with two odd squares.

In the remaining placement, $U$ is even, $V$ is odd and divisible by three, and $W$ is prime to six. Write $\alpha=v_2(U)$, $\beta=v_3(V)$ and let $a,b,c$ be the pair gcds on $UV,UW,VW$, respectively. They exceed two and are pairwise coprime. Positive integers $x,y,z>1$, pairwise coprime and prime to six, satisfy
$$
 U=2^\alpha x^{ab},\qquad V=3^\beta y^{ac},\qquad W=z^{bc}=\sigma U+\tau V.
 \tag{1}
$$
The sign pairs $(+,+),(+,-),(-,+)$ place $H$ on $W,U,V$, respectively. The whole-pair gcds are $\gcd(a,\alpha,\beta),\gcd(b,\alpha),\gcd(c,\beta)$. A value greater than two is equivalent to a common reduced label.

## An exclusion at every height

**The odd pair gcd $c$ is odd, $3\nmid m_U$, and if $2\mid m_V$ then $b=5^j$ for some $j\ge1$.** In particular, failure of whole-pair transfer in this last case also requires $5\nmid\alpha$.

If $c$ were even, $W$ would be an odd square and $V$ would be $3^\beta$ times an odd square. Since $8\mid U$, (1) gives $1\equiv\tau3^\beta\bmod8$. This forces $\tau=+1$ and even $\beta$. The two odd terms would both be squares, which the pair theorem excludes in this split placement. If $3\mid m_U$, the cube-free part of $U$ is $1,2$ or $4$. The two odd terms would have pair gcd at most two. This already rules out the proposed multiplicities $(165,21,35)$ in a genuine equality. [Odd-pair and square-branch criteria](PairedMultiplicities.md)

If $2\mid m_V$, write $V=Cv^2$ with $C=1$ or $3$. Any prime $t\ge7$ dividing $b$ gives, on isolating $V$ and absorbing signs into odd powers,
$$
                       i^t+2^\alpha j^t=Cv^2 .
$$
Here $|i|^t=W$ and $|j|^t=U/2^\alpha$. Both bases exceed one in magnitude, $i,2j,Cv$ are pairwise coprime, and $\alpha\ge3$. Bennett–Skinner's Theorem 1.2 applies with $(C,\alpha_0)=(1,2)$ or $(3,2)$, with neither exception. At $t=7$ the Frey $j$ is nonintegral at an odd prime of $ij$ away from $2C$, excluding the two CM points on $X_0(14)$ in the irreducibility argument. Thus $b$ has no prime divisor at least seven. It is prime to three by $3\nmid m_U$, and odd since otherwise all three $m_N$ would be even. This proves the assertion. [Bennett–Skinner, Theorem 1.2](https://doi.org/10.4153/CJM-2004-002-2) · [Exponent-seven qualification](SquareProductDescent.md#which-labels-remain)

## The two roots of the same term

Put $S=x^a/z^c$ and $T=y^a/z^b$. The exact rational equations are
$$
             \sigma2^\alpha S^b+\tau3^\beta T^c=1,\qquad
             S^b/T^c=(x^b/y^c)^a .                              \tag{2}
$$
The first equation already synchronizes the denominators. For any positive rational point $S,T$ that are units at two and three, a negative valuation of either elsewhere forces $b v_\ell(S)=c v_\ell(T)<0$. Since $(b,c)=1$, the reduced denominators are $z^c,z^b$ for one unique positive integer $z$. The numerators are coprime to $z$ and to each other by the equation. Hence the second condition, $S^b/T^c\in\mathbb Q^{\times a}$, is exactly that both positive numerators are $a$th powers, since $(a,bc)=1$. Over an algebraic closure, at a point with $S=0$ the function $S^b/T^c$ has order $b$, prime to $a$, so it has no $a$th root in the function field. [Formal denominator lemma](../lean/PairedMultiplicities.lean)

This reconstructs (1). To recover the branch one checks $x,y,z>1$, the **exact** pair gcds, and the supplied labels $r,s,t$. These require $r\mid\alpha,\ s\mid\beta$ and, at every prime of the corresponding root,
$$
      r\mid ab\,v_\ell(x),\qquad s\mid ac\,v_\ell(y),\qquad
      t\mid bc\,v_\ell(z).
$$
These criteria include fourth powers and all extra multiplicities. At the full $V$ and $U$ the respective signed tests are
$$
 (z^c/x^a)^b\equiv\sigma2^\alpha\pmod V,\qquad
 (z^b/y^a)^c\equiv\tau3^\beta\pmod U .
$$
Both quotients are units at the indicated modulus, including any prime dividing an exponent.

## Two fixed divisors

There is an unconditional finiteness consequence. Fix $D$. Only finitely many heights in this branch have **two** of $a,b,c$ admitting reduced divisors $\le D$, with the original labels still free. For any two such divisors $d,f$ the term at their common vertex is a $(df)$th power away from six, and the other terms are $d$th and $f$th powers away from six. Restore two and three by keeping the remainders of their valuations modulo the respective exponents. This gives finitely many signed coefficient triples and primitive equations of signature $(d,f,df)$. Here $d,f\ge3$ are coprime and $1/d+1/f+1/(df)<1$. Darmon–Granville's Theorem 2 gives finiteness for each. There are finitely many choices of $d,f$ and vertices. This supplies neither an effective maximum nor the exclusion of an isolated point. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## What simultaneous congruences allow

Take **any six distinct primes $a,b,c,r,s,t>11$**. Set
$$
       n_U=abr,\qquad n_V=acs,\qquad n_W=bct.
$$
Choose positive $\alpha\equiv3\bmod ab$ divisible by $r$, and positive $\beta\equiv2\bmod ac$ divisible by $s$. The Chinese remainder theorem gives arbitrarily large such depths. Use the three terms
$$
        U=2^\alpha u^{n_U},\qquad V=3^\beta v^{n_V},\qquad W=w^{n_W}.
$$
Their two roots of $W$ are always $w^{ct}$ and $w^{bt}$. For **any** intended largest term $H$, any modulus $M\ge1$ and any $k\ge1$, there are positive primitive integer data of these forms such that, for the two summands $X,Y$,
$$
 H>X+Y,\qquad H\equiv X+Y\pmod {M(XY)^k}.
 \tag{3}
$$
Their outside gcds are exactly $n_U,n_V,n_W$ and their maximal whole exponents are $r,s,n_W$. Every outside pair gcd exceeds two and every whole-pair gcd is one. The supports can have arbitrarily many primes. The strict inequality certifies the missing hypothesis.

**Local points.** First take the positive identity $8L+L=9L$ with $L=2^i3^j$. Require
$$
\begin{aligned}
 i&\equiv\alpha-3\pmod {n_U},& i&\equiv0\pmod{\operatorname{lcm}(n_V,n_W)},\\
 j&\equiv\beta-2\pmod {n_V},& j&\equiv0\pmod{\operatorname{lcm}(n_U,n_W)} .
\end{aligned}
$$
The compatibility gcds are $ab$ and $ac$. Take $i,j$ large. Then $8L,9L,L$ have exactly the displayed *forms* $2^\alpha u_0^{n_U},3^\beta v_0^{n_V},w_0^{n_W}$ with integral roots supported on two and three. This gives unit solutions at every prime above three, including all exponent primes. Signs of the roots can be changed there because all three exponents are odd. The integer point is imprimitive at two and three. Its primitive normalization is $8+1=9$.

At two and three take $u=v=1$ and solve $w^{n_W}=\sigma2^\alpha+\tau3^\beta$ in units. The power map is bijective on both unit groups by Hensel, so the exact prescribed depths and both compatible roots occur in every ordering. At $q_U=5,q_V=7,q_W=11$, prescribe the corresponding root to equal $q_i$, a second root to equal $1$, and solve for the remaining unit. Every $n_i$ is prime to $q_i(q_i-1)$, and the signed right side for the unknown is a unit. Thus only the designated root has valuation one at its prime. At the real place choose a positive solution by solving for the intended largest term. This proves simultaneous locally primitive solubility for the same coefficients and labels everywhere.

**Integral controls with the full summand moduli.** Let $S$ contain the primes of $M$, two, three, the three markers, and all primes of $n_H$. At $q\in S$ let $d_q$ be the valuation of the product of the local summands just constructed. Approximate each local root modulo $q^{h_q}$, where $h_q\ge\max(2,v_q(M)+k d_q)$. All $d_q$ are fixed by the prescribed owners and marker valuations. For each summand choose its root as its marker times a product of two distinct new primes outside $S$. To match the local roots, the product must represent a unit $R_q$ modulo $q^{h_q}$, obtained by dividing the local root by the marker in $\mathbb Q_q$. For $q\mid n_H$, choose the first prime's residue modulo $q$ different from $0,1,R_q$. Prescribe the second prime's class as $R_q$ divided by the first modulo $q^{h_q}$. Both are then different from one modulo each divisor of $n_H$. At other $q\in S$ use any unit first class. CRT and Dirichlet's theorem give distinct primes in these reduced progressions, disjoint for the two summands. Arbitrarily many extra pairs of primes that are $-1$ modulo $\prod_{q\in S}q^{h_q}$ preserve these properties. [Dirichlet's theorem on primes in progressions](https://link.springer.com/book/9780387950976)

For every new summand prime $\ell$, raising to $n_H$ is bijective on $\mathbb Z_\ell^\times$, since $(n_H,\ell(\ell-1))=1$. Both the coefficient of $H$ and $X+Y$ are units there. Solve for the root of $H$ modulo $\ell^{k v_\ell(XY)}$. At $S$ retain the prescribed local root of $H$. CRT now gives arbitrarily large positive roots of $H$, prime to both summands. Additional fresh prime factors can be prescribed on this root too. Pairwise primitivity follows at every place. Exact valuation one at each marker computes the outside gcds without factoring the other roots. The conditions on $\alpha,\beta$ give the stated whole gcds. Taking $H>X+Y$ proves (3). [Focused arithmetic replay](../scripts/verify_shared_whole_terms.py)

For $H=W$, (3) checks both binomials with their **actual** roots modulo the full $U,V$. For another largest term it checks the full two summands. In positive data $X,Y<H$, testing the signed defect modulo the largest term itself with the actual values already tests exact equality, since $|X+Y-H|<H$. The remaining implication concerns a single primitive rational point of (2) satisfying all three power conditions and the exact depths. The local points, imprimitive identity and controls in (3) do not decide its existence. Least height supplies no smaller three-power equality in this calculation.
