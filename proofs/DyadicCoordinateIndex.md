# The index of the two integer coordinates at a dyadic target

Let $X=A^r$, $Y=B^p$, $X+Y=2^n$ be a primitive positive equality with $r,p$ odd primes, $n\ge3$. Write $X=Fx^2$, $Y=Gy^2$ with $F,G$ squarefree. Let $m$ be the order of a prime ideal above 2 in $\mathbb Q(\sqrt{-FG})$, let $e=2$ if $F,G>1$ and $e=1$ otherwise, and put $d=m/e$. The dyadic factorization gives an odd integer $w=(n-2)/d$. A generator at the smallest exponent $d$ gives coprime positive odd integers $S,T$ with $S+T=4\cdot2^d$, in the same respective square classes as $X,Y$. Both $X,Y$ exceed one. [Definition and ideal proof](UnmatchedDyadicPowers.md#the-class-and-the-two-coordinates)

**Theorem.** Either $w=1$ or $w$ is a single prime $t\ge11$ with

$$
            t>\max(r,p),\qquad d<t,\qquad n\le 2+t(t-1).
$$

In particular, $t$ must be the unique prime factor of $n-2$ exceeding $\sqrt{n-2}$. The only possible dyadic class orders are $e(n-2)$ and $e(n-2)/t$. If there is no such prime then $m=e(n-2)$. These statements allow arbitrary prime support and multiplicities on both sides, including the whole middle third with $\gcd(n,rp)=1$.

At least one of $S,T$ is already a power of its assigned outside exponent. When $w=t$ and $t\nmid ST$, both are such powers and give a smaller primitive equality at exponent $d+2$. If $t\mid S$ then $t^2S$ is an $r$-th power and $T$ is a $p$-th power, with the symmetric statement for $t\mid T$. Thus a single prime can repair the multiplicities of at most one of the two smallest coordinates. **All the complementary squarefree kernels in the preceding checkpoint are excluded**, including when squared factors account for almost all of both summands. The same test excludes fields having no complementary squarefree representation, as shown below.

## Extracting a prime divisor of the index

Fix a prime $t\mid w$ and write $h=(t-1)/2$, $c=2^{(n-2)/t}$. At the intermediate index $w/t$, equation (3) of the preceding note gives coprime positive odd coordinates $S',T'$ with $S'+T'=4c$. In the first coordinate the remaining factor is $V_t(S',c)$, where

$$
 V_t(W,c)=\frac{\alpha^t+\beta^t}{\alpha+\beta},\qquad
 (\alpha+\beta)^2=W,\quad\alpha\beta=c,\quad|\alpha|=|\beta|=\sqrt c.
$$

On the other side the signed factor is $V_t(T',c)=(-1)^h U_t(S',c)$, by replacing $(\alpha,\beta)$ by $(i\alpha,-i\beta)$. The sign disappears in the square. Choose either coordinate $W$ prime to $t$ and call its exponent $q$. At least one such choice exists since $t\nmid 4c$. We have $0<W<4c$ and $W V_t(W,c)^2$ is the corresponding $q$-th power. At each prime of $W$ the recurrence gives $V_t\equiv t(-c)^h$, a unit. Therefore

$$
                  W=s^q,\qquad V_t(W,c)=y^q                                  \tag{1}
$$

for coprime odd integers $s>0,y$, with the actual sign of $V_t$. In particular every prime of the quotient away from $2S'T'$ occurs to the required multiple of $q$. The second equality of (1) uses all those multiplicities at once.

As a polynomial in $W$, $V_t$ has leading term $W^h$ and all its other terms are multiples of $c$, so $y\equiv s^h\bmod c$ by injectivity of odd powering on dyadic units. Also $|V_t|\le t c^h$ by the geometric sum. Suppose $q\ge t$. Then $s^h<2\sqrt c$ and $|y|<2\sqrt c$. For $c\ge16$, $|y-s^h|<c$, hence $y=s^h$. Coprimality gives $s=y=1$, contrary to the original coordinate exceeding one. For $c\le8$ the only odd power $s^q>1$ below $4c$ is $27$ when $c=8,q=3$, which would give $t=3\mid W$. If $s=1$, then $|y|\ge3$ and $y\equiv1\bmod c$, so $|y|\ge\max(3,c-1)\ge(3/2)\sqrt c$. Now $|y|^q>t c^h$ since $(3/2)^t>t$ for $t\ge3$. Consequently **$q<t$ for every eligible choice**, and $3\nmid w$.

## Bounding the dyadic modulus by the index prime

Put $P(z)=V_t(W,c)/W^h$ at $z=c/W$. As a polynomial this is the $t$-th term of the recurrence $P_0=2$, $P_1=1$, $P_j=P_{j-1}-zP_{j-2}$. In particular $P(0)=1$ and $P'(0)=-t$. Its $h$ factors are $1-\lambda_i z$, with $\lambda_i=4\cos^2((2i-1)\pi/(2t))$, $1\le i\le h$. Indeed $V_t/c^h=\cos(t\theta)/\cos\theta$ for $W/c=4\cos^2\theta$. Thus $0<\lambda_i<4$.

Write $P(z)^{1/q}=\sum_{j\ge0}b_j z^j$ with constant term 1. Let $k=\lceil h/q\rceil$, $D_k=q^{k+v_q(k!)}$. The coefficients $\binom{1/q}{i}$ are integral at every prime $\ell\ne q$. In their numerator $\prod_{a=0}^{i-1}(1-aq)$ at least $\lfloor i/\ell^v\rfloor$ factors occur modulo $\ell^v$ in the zero class for every $v\ge1$, cancelling the corresponding valuation of $i!$. At $q$ their valuations are exactly $-i-v_q(i!)$. In the expansion in powers of $P-1$ the term with $i=j$ contributes $\binom{1/q}{j}(-t)^j$ to $b_j$. Its $q$-valuation is uniquely lowest because $q\ne t$. It follows that $D_k b_j$ is an integer for $0\le j\le k$, divisible by $q$ precisely for $j<k$.

Consider the **integer**

$$
 E=D_k s^{qk-h}y-\sum_{j=0}^k (D_k b_j)c^jW^{k-j}.                         \tag{2}
$$

At $q$, only the last term is a unit. Hence $E\ne0$, including when $q\mid s$. At 2 the series is integral and converges at $c/W$. Its $q$-th power equals $P(c/W)$, so its value equals $y/s^h$ by uniqueness of the odd root in $\mathbb Z_2^\times$. Truncation and multiplication by the odd integer $D_k W^k$ give $c^{k+1}\mid E$. This deals with possible coincidence with the approximating polynomial.

On the complex circle $|z|=1/4$, the branch with value 1 at zero is analytic and has absolute value at most $2^{h/q}$. Cauchy's formula gives $|b_j|\le4^j2^{h/q}$. The first term of (2) has absolute value at most $D_k4^kc^k$ since $t\le4^h$ and $|y|^q\le tc^h$. Hence

$$
 c\ \le\ D_k\left(4^k+\sum_{j=0}^k |b_j|4^{k-j}\right)
     \ \le\ (k+2)8^k D_k.                                                     \tag{3}
$$

**In all cases $c<2^t$.** For $q\ge5$, $q^{1/(q-1)}\le3/2$ by induction from $q=5$, and $12q\le2^{q+1}$. Legendre's factorial bound gives $8^kD_k\le(12q)^k$. For $k\ge3$, (3) is at most $2^{(q+2)k}<2^{2q(k-1)+3}\le2^t$. For $k=2$ use $256q^2<2^{2q+3}$, first at 5 and then by induction. For $k=1$ use $24q\le24(t-2)<2^t$ for $t\ge7$.

For $q=3$ one has $t\ge6k-1$ since the only smaller possible value $6k-3$ is divisible by 3 and cannot equal $t\ge5$. Also $v_3(k!)\le(k-1)/2$. For $k\ge5$, the square of the ratio of the last bound in (3) to $2^{6k-1}$ is at most $4(k+2)^2 27^k/(3\cdot64^k)<1$. The inequality holds at 5 and its left side decreases. For $k\le4$ the bound suffices except at the following three pairs. The actual coefficients in the first bound in (3) finish them.

| $(t,q)$ | $(D_kb_0,\ldots,D_kb_k)$ | Upper bound on $c$ | $2^t$ |
| --- | --- | ---: | ---: |
| $(5,3)$ | $(3,-5)$ | 29 | 32 |
| $(11,3)$ | $(9,-33,11)$ | 431 | 2048 |
| $(17,3)$ | $(81,-459,612,-85)$ | 20245 | 131072 |

The checker computes $P$ by the trace recurrence, recovers the coefficients from $q P B'=P'B$ and multiplies the truncated $B^q$ back out. It also checks (2) at both primes with $q\mid s$. [Exact certificate](../scripts/verify_dyadic_coordinate_index.py) · [Lean inequalities and congruence lemmas](../lean/ThreePowers.lean)

## Consequences for an actual equality

For the least prime $t\mid w$, (3) gives $d(w/t)=\log_2 c<t$. A composite $w$ would have $w/t\ge t$. Hence $w=t$, and $S',T'$ are the smallest coordinates $S,T$. For $t=5,7$ the inequality gives $n\le44$, already excluded by exact enumeration up to $2^{46}$. This proves $t\ge11$. [Small-height certificate](../scripts/verify_unmatched_dyadic.py)

If $t\nmid ST$, (1) gives $S=s^r,T=b^p$ and $t>\max(r,p)$. The equality $s^r+b^p=2^{d+2}$ is primitive and has positive bases above one by the same unit-base argument. Its index is 1. Its balance and the coprimality of $d+2$ to $rp$ require separate tests. If $t\mid S$, its quotient has valuation exactly one at $t$. Indeed the coefficients of $V_t(W,c)$ at $c^jW^{h-j}$ are $(-1)^j t\binom{t-j}{j}/(t-j)$. For $1\le j\le h$ all are divisible by $t$ and the last is $(-1)^h t$. At $W=S$ the other terms vanish modulo $t^2$ since $h\ge2$. Away from $t$ the factors are coprime. Consequently $S=t^{r-2}s^r$, $V_t(S,c)=t y^r$ for signed $y$, and $T=b^p$. The smaller exact equation in this case is $t^{r-2}s^r+b^p=2^{d+2}$. If $r\ge t$ this would give $t^{t-2}<4\cdot2^t$, impossible for $t\ge11$. Equation (1) on the $T$-side gives $p<t$. Exchanging the summands proves the other case.

There is a stronger restriction on a solution that fails to descend. If $r,p\ge31$ and $t\mid ST$, then **$t>rp$**. Write $q$ for the unaffected exponent and $b$ for the other. If $t\le bq$, then $k\le(b+1)/2$. Also $4(k+2)\le t$ since $q\ge31$ and $t>q$. Using $t>32$ and $q/(q-1)\le31/30$, (3) gives

$$
    t^{b-2}\le \max(S,T)<4c\le t^{1+(49/30)k}
          \le t^{1+49(b+1)/60}<t^{b-2}.
$$

Thus the least dyadic solution for fixed $r,p\ge31$, if any, has index 1 or a prime exceeding $rp$ that divides an outside base.

### Exclusions for the entire squarefree part

For $D=FG$, any known odd coprime representation $S_0+T_0=2^j$, $j\ge3$, with this squarefree part of $S_0T_0$ and both summands nonsquare, specifies the same unordered partition $F,G$ as any hypothetical equality. Its dyadic class contains the nonprincipal class of a ramified ideal, the unique element of order two in that cyclic group. Two such ramified classes coincide only for equal or complementary subsets of the prime divisors of $D$. A square summand in an actual equality would instead require an odd dyadic class order. Applying the odd-index coordinate factorization to the known representation gives $S\mid S_0$, $T\mid T_0$ after ordering, with the same squarefree parts. [Class and coordinate proof](UnmatchedDyadicPowers.md#kernels-whose-sum-is-a-power-of-two)

If **two distinct primes occur just once in $S_0T_0$**, they each occur just once in $ST$. Both would have to divide $w$, by the ramified-prime recurrence. This contradicts the index theorem. It excludes every primitive equality with that $D$ and odd left exponents, including arbitrary square factors on both sides. Complementary squarefree seeds $u+v=2^j$, $u,v>1$, always meet this test.

For examples beyond that family fix any odd $g\ge3$ and take $g^2u+v=2^j$ with $u,v>1$ squarefree and prime to $g$. Such pairs exist for all sufficiently large $j$, with $2^j/(3g^2)<u<2^j/(2g^2)$, and $uv$ can avoid any prescribed finite set of odd primes. In a fixed odd-unit progression for $u$ avoid $0$ and the residue giving $v=0$ at the prescribed primes. At each remaining odd prime $\ell$ the two square-divisibility conditions discard at most two residues modulo $\ell^2$. Their total fraction in the progression is bounded by $2\sum_{j'\ge1}(2j'+1)^{-2}+o(1)<1/2$, with counting error $O(2^{j/2})$ before division by the progression length. Primes of $g$ only require $u$ to be a unit. Coprimality of $u,v$ follows from their sum with coefficient $g^2$. Each side now supplies a prime of multiplicity one. For example, $45+19=64$ excludes $D=95$. For large $j$, $u+v=2^j-(g^2-1)u$ has valuation $v_2(g^2-1)$ and exceeds $2^{v_2(g^2-1)}$. Hence $u+v$ is no power of two. Any complementary squarefree representation would have to use precisely the unordered pair $u,v$ by class uniqueness. These exclusions therefore reach fields outside the preceding family. A fourth power on the left is already excluded for them because a square summand forces odd dyadic class order.

### Index one and other right bases

At $w=1$, $n=d+2$ and $(X,Y)=(S,T)$ up to ordering. Given $D$, the dyadic class order and its ramified class determine at most one unordered pair at that index. For even $m$ only the nonprincipal partition is possible. For odd $m$ the partition is $\{1,D\}$. Changing the orientation conjugates the generator and changing its unit changes its sign, preserving the squared coordinates. One can compute this candidate for each $D$. Both quotients are 1 and (2) has no terminal unit coefficient to test. The unsolved condition as $D$ varies is that both smallest coordinates are the prescribed integer powers. More generally, when $S,T>1$, (1) ensures at least one of $r,p$ divides the gcd of the nonzero valuations of its smallest coordinate. Bounding the odd prime divisors of both such gcds by a specified $Q$ gives an effective height bound $\max_{3\le q\le Q}L_q(2)$ by the fixed-exponent theorem. [Height bound](PerfectPowerGap.md)

Exact balanced norm pairs can have index one at unbounded heights with one prescribed coordinate already an integer power. Fix distinct odd primes $r,p$ and a modulus $M$ with $p\nmid\varphi(M)$. Take $n=2+2^j$ with $j\equiv1\bmod\operatorname{ord}_{rp}(2)$, so $\gcd(n,rp)=1$. Choose an odd prime $\ell\nmid 2rpM$ with $\ell\not\equiv1\bmod r$ (a prime factor of $(2rpM)!-1$ has this property). Choose $A\equiv3\bmod8$. At each odd prime of $M$ choose $A=\pm1$ so $Y=2^n-A^r$ is a unit. At $\ell^2$ choose $A^r\equiv2^n+\ell$ using invertibility of $r$ on units. Take $A$ in these classes immediately above $(2^{n-1})^{1/r}$. For large $j$ both true shares tend to $1/2$. The summands are $3,5\bmod8$, hence nonsquares. Their odd index divides $2^j$, so it is 1. The unit $Y$ is a $p$-th power modulo $M$ and $v_\ell(Y)=1$. This constructs nonsolutions passing the quotient tests, with the second global coordinate condition failing at an explicitly supplied prime.

For $H=4C_0^b$ with $C_0$ even, the earlier ideal factorization uses the product of the oriented primes of $C_0$. For an available odd index and extracted $t$ put $c=C_0^{b/t}$. The coprimality step to (1) works since the extracted coordinates divide the original coprime summands. If $t\mid c$ both coordinates are prime to $t$. For $q\ne t$ the full-modulus argument (2)–(3) works if $q\nmid c\varphi(c)$, since odd $q$-powering is then injective on units modulo $c^{k+1}$ and the denominators are units there. If $H/4$ has no common power exponent above one, the norm relation still selects the oriented ideal and its generator, but the index is one and no prime $t$ is available. Independently, fixing a single squarefree part $F$ and the right support still bounds the height effectively. Write $H=W_0D_0^2$ and use $W_0-F(x/D_0)^2=D_0^{-2}B^p$ in the ring obtained by inverting the primes of $H$. Here $W_0$ is squarefree and $x/D_0$ is reduced by primitivity. The quadratic has two simple roots, the coefficient on the right is a unit, and $B>1$ is a nonunit. Theorems 2.2 and 2.1(ii) of Bérczes et al. first bound $p$ and then the reduced denominator $D_0$. Their constants depend on $F$ and the right support, including when $F=1$ for a fourth power. The index theorem itself needs an odd prime divisor of each outside exponent, which can be selected before absorbing the quotients into the bases. [Bérczes et al.](https://arxiv.org/pdf/2310.09704#page=4)

The proof of (3) is a written argument for the varying trace polynomial. Bilu–Hanrot–Voutier give existence of primitive divisors, without the valuation required by (1). The perfect-power result of Bugeaud–Luca–Mignotte–Siksek concerns their specified binary sequence. Neither result is needed here. Lean checks dyadic cancellation, the terminal coefficient implication, the integer size bound, the prime-index deduction and the cubic estimates. [Bilu–Hanrot–Voutier](https://oskar-bordeaux.fr/handle/20.500.12278/166397) · [Bugeaud et al., Theorem 1](https://samirsiksek.github.io/siksek.github.io/papers/blmsfinal4.pdf) · [Lean proofs](../lean/ThreePowers.lean)
