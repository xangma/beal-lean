# Detecting common exponents on two terms

Let $X+Y=H$ be a primitive positive equality in three nonunit powers with independent reduced labels $4$ or odd primes. Write $E$ for the even term, $k=v_2(E)\ge3$, and $m_N=\gcd_{\ell\mid N,\ \ell\ge5}v_\ell(N)$, with empty gcd zero. The established three-term gcd is $G\in\{1,2\}$. **At every height, if $G=2$, some pair has gcd exactly two.** If $G=1$ and both odd terms are squares, some pair has gcd one or two unless $k=5$ and $3\mid E$. There is also an all-height criterion for either $G$ using only the cube-free part of $E$. [Three-term theorem](FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

If some $m_N=0$, the other two already give $G$. Otherwise, assume every pair gcd exceeds two. For $N_1=X,N_2=Y,N_3=H$, put $d_{ij}=\gcd(m_{N_i}/G,m_{N_j}/G)$. These three integers exceed one and are pairwise coprime. A prime common to two would divide all three normalized multiplicities. Each $N_i$ away from six is consequently a $(Gd_{ij}d_{ik})$th power. A successful pair has nonempty supports on both members, since every positive $m_N$ is divisible by its own label. It gives on each member a prime above three of multiplicity indivisible by the partner's label.

## When the two odd terms suffice

**Proposition.** If the positive cube-free part of $E$ belongs to $\{1,2,3,4,9\}$, the **two odd terms** have gcd of multiplicities one or two.

Write $g$ for their gcd. It is positive since two coprime odd nonunits cannot both be supported on three. The odd-term fourth-power witness gives $4\nmid g$. The hypothesis makes $3\mid m_E$, so $3\nmid g$ by the three-term theorem. If a prime $t\ge5$ divided $g$, isolate the even term and absorb signs into the odd $t$th roots. For cube-free part $1,2,4$, this gives
$$
                         x^t+3^\alpha y^t=2^\beta z^3 .
$$
Here $\beta=0,1,2$ respectively. Use the **full** $3$-valuation of the odd multiple of three as $\alpha$, or zero if there is none. A positive $\alpha$ is at least three because that whole term is a genuine Beal power. For cube-free part $3,9$ the odd terms are prime to three and the equation is $x^t+y^t=3^\beta z^3$ with $\beta=1,2$. Either placement of $E$ gives a positive right side. The roots are nonzero and pairwise coprime, and a whole odd term prime to three ensures $|xy|>1$. Bennett–Vatsal–Yazdani's Theorem 1.5 applies with $C=2$ or $3$. Its possible $(\alpha,C)=(1,2)$ is avoided by keeping the full depth, and its exceptional target $125$ is odd. This excludes $t$. [Theorem 1.5](https://doi.org/10.1112/S0010437X04000983) · [Odd-term fourth-power witness](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

The same odd pair suffices if **neither odd term contains three** and the squarefree part $d$ of $E$ is in $\{1,2,3,5,6,10,11,13,17\}$. Now each odd prime $t\mid g$ is a power exponent of both *whole* odd terms. For $t\ge5$, isolating $E=d b^2$ gives $x^t+y^t=d b^2$ with odd, coprime, signed nonunit roots. Bennett–Skinner's Theorem 1.1 excludes these inputs. Its odd-exponent exceptions have a unit root at $d=2$ or an even root at $d=11$. For $t=3$, a primitive signed sum of two cubes cannot have an even Beal-power target. Chen–Siksek's Theorem 2 covers the small labels and Proposition 2.1(i) forces an odd target base at every prime label at least 17. Its parity normalization is automatic here. In both tests the odd fourth-power witness still gives $4\nmid g$. [Bennett–Skinner, Theorem 1.1](https://doi.org/10.4153/CJM-2004-002-2) · [Exponent-seven qualification](SquareProductDescent.md#which-labels-remain) · [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

## What the two halves detect

When both odd terms are squares their sum is $2\bmod8$, so $E$ is a summand. Write $H=c^2$, $A=a^2=H-E$ with $c>a>1$ odd. The integers $(c+a)/2,(c-a)/2$ are positive and coprime since a common factor divides $a,c$. Denote the odd half by $O$ and the even one by $D$. Then
$$
      4OD=E,\qquad v_2(D)=k-2,\qquad c=O+D,\qquad a=|O-D|.
$$
For an odd prime $t\mid\gcd(m_E,m_U)$ and $U=A$ or $H$, every prime above three in $OD\sqrt U$ has valuation divisible by $t$. Indeed the odd part of $4OD$ comes from $E$, and halving the valuations of $U$ preserves divisibility by odd $t$. Either sign gives a primitive additive sum with terms $O,D,\sqrt U$. These smaller terms need not all be powers.

* At **$k\ge6$**, no such shared $t\ge5$ is possible. The smaller sum has dyadic depth at least four. The semistable part of the three-term proof applies to *any* primitive additive sum at that depth. If all valuations above three were divisible by $t$, its irreducible weight-two Frey representation would lower to a divisor of six, including when $t$ divides a term. All four cusp spaces are zero. [Proof at dyadic depth at least four](FreyDivisionFields.md#the-common-exponent-outside-two-and-three)
* At **$k=5$ with $3\nmid EU$**, no odd prime $t$ can be shared. Now all odd valuations in the smaller sum are multiples of $t$. Its even term is eight times an odd $t$th power. For $t\ge5$, absorb signs and apply Ribet's Theorem 3 with coefficient exponent $3<t$. For $t=3$ the eight is a cube, giving Fermat's theorem for three. This argument works with either $O+D$ or $|O-D|$. [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3)
* Still at **$k=5$**, if $3\nmid EA$ then $4$ cannot divide $\gcd(m_E,m_A)$. Otherwise $a=x^2$, $O=u^4$, $D=8v^4$ for odd positive integers. The order $D>O$ would give $x^2\equiv7\bmod8$. In the other order $u^4-x^2=8v^4$. The positive halves of $u^2\pm x$ are coprime by $\gcd(u,x)=1$. Their product is $2v^4$, so they are an odd fourth power and twice an odd fourth power. Their sum is $u^2$, but is $3\bmod16$. This contradiction uses the complete odd parts of the coprime factors. Here $A$ is specifically the **smaller** odd square. [Exact residue checks](../lean/PairedMultiplicities.lean)

## Proof for the two values of the total gcd

For $G=2$ the odd terms are squares. Their product has squarefree part $1$ or $3$, while the signed equality and $8\mid E$ give residue $1$ or $7\bmod8$. This rules out squarefree part three. Coprimality gives the two individual squares, and $E=d b^2$ with $d\in\{1,2,3,6\}$. [Square-class reduction](SquareProductDescent.md)

If neither odd term contains three, the squarefree criterion gives the odd pair. This includes $3\mid E$ and $3\nmid XYH$.

It remains that three divides an odd term, so $3\nmid E$. If $3\mid m_E$, the even term is a cube times $1,2$ or $4$, and the proposition applies. Hence a failure requires $3\nmid m_E$. At $k=3$ the genuine even term is a cube, already covered. At $k=4$ it is a fourth power and all three terms are squares. The earlier all-square fourth-power exclusion holds at every height. At $k\ge6$ the two normalized pair gcds incident to $E$ exceed one, are coprime and are prime to three. At least one has a prime divisor $t\ge5$, contradicting the first half-sum test. At $k=5$, $3\nmid E$ and $G=2$ give $E=2b^2$. Reduction of $c^2=a^2+2b^2$ modulo three puts **three on $c$**, since $3\mid a$ would make $c^2\equiv2$. Thus $3\nmid EA$. The last two half-sum tests give $\gcd(m_E,m_A)=2$. This proves the theorem for $G=2$ without using minimality. [All-square fourth-power exclusion](SquareProductDescent.md#the-split-descent)

For $G=1$ with both odd terms squares, $m_E$ is odd in any failure. At $k\ge6$ the two incident pair gcds are coprime odd integers greater than two, so at least one has a prime divisor $t\ge5$. The first half-sum test excludes it. Depth three gives a genuine cube and depth four would make every term a square. At depth five with $3\nmid E$, choose an odd square $U$ prime to three and use the second half-sum test. In the remaining placement $2^5\parallel E$, $3\mid E$, and the actual even label is five. Here the smaller sums have depth three with three on one of their two common halves. The level-dividing-six argument requires depth at least four, and three can obstruct absorbing the entire odd part into a $t$th power.

## The remaining global equation

Only $G=1$ remains for the least-height question. In a failure both criteria for the odd pair must fail. Either the odd terms are not both squares, or the depth-five placement just described occurs. In the latter case their pair gcd cannot be divisible by four, three (two whole odd cubes), or five (the even term is a fifth power). It therefore contains a prime $t\ge7$. Since the two odd terms are squares prime to three, the remaining equation includes $x^{2t}-y^{2t}=(2\cdot3^b w)^5$ with $x>y>1$, $b\ge1$, and $x,y,w$ prime to six. It still has the other two pair-gcd requirements.

In general put $n_i=d_{ij}d_{ik}$, so all $d_{ij}\ge3$. The remaining signed equation is
$$
 \sum_{i=1}^3 \epsilon_i\,2^{\alpha_i}3^{\beta_i} x_i^{n_i}=0,\qquad
 \epsilon=(1,1,-1),\qquad x_i>1,\quad \gcd(x_i,6)=1 .
$$
The $x_i$ are pairwise coprime. Exactly one $\alpha_i$ is positive and at most one $\beta_i$ is positive. The two owners can coincide. Each actual label $e_i$ divides $\alpha_i,\beta_i$ and every $n_i v_\ell(x_i)$ for $\ell\mid x_i$, precisely the whole-term power requirement. To recover the exact pair data take $m_i=n_i\gcd_{\ell\mid x_i}v_\ell(x_i)$ and retain the specified gcds. No upper bound on these depths is supplied.

Dropping the coefficients produces three odd terms, which cannot add in any signed ordering. A common rational scale can absorb the coefficients into rational $n_i$th powers only when each coefficient is already an $n_i$th power. At a prime on term $i$ alone, the valuation of the scale has to be divisible by both $n_j$ and $n_k$. Their lcm is divisible by $n_i$. Thus it cannot repair a missing divisibility at $i$. Even with all small valuations divisible as required, the triangle exponents have total gcd one. The original equality would still have to exclude the integer points, or supply a different descent when the odd square roots do not exist.

For a control take any three distinct primes $r,s,t\equiv1\bmod20$, $X=14^{rs}$, $Y=51^{rt}$ and $H=X+Y$. The sum is primitive, $m_X=rs$, $m_Y=rt$, and the complete depths of two and three on $X,Y$ are $rs,rt$. Both odd terms are $3\bmod8$. The unit $H$ has an $st$th root at two and three by Hensel's lemma, since $st$ is prime to six and is odd. Globally $H\equiv14+51\equiv15\bmod25$ by Euler's theorem, so $v_5(H)=1$. This control realizes addition and two global powers for unbounded labels (by Dirichlet’s theorem) and fails the third global power. It gives no counterexample to the pair criterion. [Arithmetic replay](../lean/PairedMultiplicities.lean)
