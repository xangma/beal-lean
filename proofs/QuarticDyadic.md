# Dyadic descent settles the septic trace at 127

[Classification record](../research/results/descent.md#dyadic-descent-at-127) · [Selmer record](../research/results/descent.md#dyadic-detection-in-the-septic-field) · [Replay](../scripts/verify_quartic_dyadic.py) · [Lean](../lean/QuarticDyadic.lean)

**Theorem.** The only positive integers satisfying
$$
 V^4+127Y^2=Z^7,\qquad 2\mid Z,\qquad \gcd(V,127Y)=1
$$
are $(V,Y,Z)=(1,1,2)$.

**Corollary.** For pairwise coprime integers $V,U,Z>1$, even $Z$, $a\ge3$ and squarefree part $W=\operatorname{sf}(U^a)<128$, there is no solution of $V^4+U^a=Z^7$. The [previous comparison](QuarticSecond.md) left only 127. Writing $U^a=WY^2$ forces $W\mid Y$ by prime valuations. At 127 this contradicts $Y=1$.

**How halving replaces a rank calculation.** On the direct elliptic curve over the degree-seven trace field $F$, a global half of $P$ means a point $Q$ defined over $F$ with $2Q=P$. The general strategy of combining Selmer classes and division appears in [Stoll's work](https://arxiv.org/abs/1506.04286). Here the three nonzero basis classes can be distinguished at the unique place above two, using orders 5, 7 and 9. This forces a global half whenever the scaled abscissa $X$ satisfies $v(X)\le-10$, with $v(2)=7$.

A second trace direction would give a point with $v(X)=-10-14n$ for some $n\ge0$. Each halving either reduces $n$ by one or leads to the [impossible integral case](#descent-to-the-last-possible-half). Lean verifies the valuation argument given the field and Selmer inputs detailed in the [verification boundary](#verification-boundary).

## The curve and the local field

Keep the **unscaled** $A_1,B_1$ of the [septic construction](QuarticSeptic.md#trace-classes-and-elliptic-maps). Here $s^2=-127$, $\lambda=(1+s)/(1-s)$, $\beta^7=\lambda$, $j=5$, $k=3$ and
$$
 F=\mathbb Q(\xi),\quad \xi=2(\beta+\beta^{-1}),\quad
 \xi^7-28\xi^5+224\xi^3-448\xi+252=0.
$$
Write $L=\beta^3+\beta^{-3}$, $M=s(\beta^3-\beta^{-3})$, $T=M-L$. There is just one surviving trace class $u$ (index 0). The equation gives
$$
 V^2\pm Ys=\lambda^3(A_1+sB_1)^7,\qquad
 t=LA_1+MB_1,\qquad 2t=u r^2,\quad r\in F^\times .
$$
We use the direct curve $E_u:y^2=x^3+14ux^2+49u^2x+49u^3$ over $F$. The trace point has
$$
 X=x/u=-7(A_1^2+127B_1^2)/t^2 .
$$

Write $v$ for the integral order at the unique place over two in $F$, or its extension to the cyclic cubic splitting field $K/F$. The local indices $(e,f)$ over $\mathbb Q_2$ are $(7,1)$ and $(7,3)$ respectively. Thus $v(2)=7$. The [trace orders](QuarticTraceUnits.md#the-finite-symbols) give $v(t)=1$. Indeed in the oriented splitting at two the two summands of $t=b+Z/b$ have orders 1 and $7v_2(Z)-1\ge6$, since $b^7=V^2\pm Ys$ has order 7.

Take $\pi=\xi^4/2$, $d=1+\pi^2$, $U_0=u/d^2$ and $w=1+\pi^6$. The following are exact inputs of the replay.

| Element | $\xi$ | $\pi$ | $L$ | $T$ | $u$ | $U_0-1$ | $1+128L/T-w^2$ |
|---|---|---|---|---|---|---|---|
| Order | 2 | 1 | $-15$ | 22 | 0 | 5 | 13 |

In particular $d,w$ are units. With $H=y/(ud)$ the normalized equation is
$$
 H^2=U_0 f(X),\qquad f(X)=X^3+14X^2+49X+49.
$$
For integral $X\in F$ the value $f(X)$ is a unit, since $X^3+X+1$ has no root in $\mathbb F_2$. The reference direction $1:-1$ gives a global point $G$ with $X_0=-7\cdot128/T^2$, $v(X_0)=5$ and $v(H_0)=0$. The replay also verifies $-T/u$ is square in $F$.

## Detecting the Selmer classes

For either local field, a square cannot differ from 1 by an element of **odd order below 14**. In $a^2-1=(a-1)((a-1)+2)$ both factors have the same order if $v(a-1)<7$, and otherwise both have order at least 7. Multiplication by a unit equal to 1 to strictly higher order preserves the first nonzero order of the difference from 1.

Let $e$ be the root of the cubic of $E_u$ used in the [first descent](QuarticSeptic.md#descent-results), with conjugates $e',e''$. The 2-Selmer group has dimension three. Take the Kummer class $z_0=uX_0-e$ and the first two direct representatives $z_1,z_2$ in the [cover data](../data/quartic_second.json) under key 127. The [second descent](QuarticSecond.md#constructing-the-covers) and the present replay verify membership. Here is a small certificate of their local independence.

For a mask $m$ with low-to-high bits $m_0,m_1,m_2$, set $[m]=m_0+m_1e+m_2e^2$. Given the list in each row put $q=\sum_i[m_i]\pi^i$, numbering the list from zero. Each $q$ is a unit. Replace $z$ by the representative $a=z/(\pi^{n/2}q)^2$.

| $z$ | $n=v(z)$ | Masks | $v(z/\pi^n-q^2)=v(a-1)$ |
|---|---|---|---|
| $z_0$ | 0 | 6, 0, 6 | 5 |
| $z_1$ | 6 | 6, 7, 7, 0, 6 | 9 |
| $z_2$ | 2 | 7, 0, 6, 7 | 7 |

In every nonempty product the smallest order occurs just once, so the product differs from 1 by order 5, 7 or 9. It is nonsquare even locally. This proves independence and gives a basis by the dimension bound. Moreover no such product times a unit congruent to 1 modulo $\pi^{10}$ can be square.

**Halving criterion.** If $P\in E_u(F)$ has $v(X)\le-10$, then $P=2Q$ for some $Q\in E_u(F)$.

Indeed its Kummer class is $x-e$, which equals $(x-e')(x-e'')$ modulo squares because the product of all three is $y^2$. Divide the pair by $x^2$. Since the roots are units the result is 1 modulo $\pi^{10}$. This rules out every nonzero Selmer class, so $x-e$ is square globally in $K$.

For clarity one can see the halving directly. Choose a square root of $x-e$ and let $a,b,c$ be its three conjugates. Put $l=a+b+c$, $p=ab+bc+ca$ and $h=abc$, all in $F$. The identity
$$
 (Z+a^2)(Z+b^2)(Z+c^2)-(h-lZ)^2=Z(Z-p)^2
$$
gives a rational tangent at abscissa $x+p$ whose third intersection is above $x$. This holds also for triple contact. Choose the sign to double to $P$.

## Descent to the last possible half

We claim that **no global affine point** has
$$
 v(X)=-10-14n,\qquad n\in\mathbb N .
$$
Take a global half by the criterion and let $R$ be its normalized abscissa. Duplication on $E_u$ gives
$$
 4f(R)X=N(R),\qquad
 N(R)=(R^2-49)^2-4\cdot49(14+2R).
$$
If $v(R)<0$, the leading terms give $v(f(R))=3v(R)$ and $v(N(R))=4v(R)$. Hence $v(R)=v(X)+14$, reducing $n$ by one. This negative case cannot occur when $n=0$.

If $R$ is integral, then $v(f(R))=0$ and $v(N(R))\ge0$. Thus $n=0$ and $v(N(R))=4$. Writing $h=R-7$ gives $R^2-49=h(h+14)$. The correction to its square in $N$ has order at least 14, so $v(h)=1$. But
$$
 f(7+h)-(1+h)^2=h^3+2(710+195h+17h^2)
$$
has order 3. The factor $U_0$ differs from 1 by order 5, so $U_0f(R)/(1+h)^2$ differs from 1 by order 3. This contradicts the ordinate equation. The claim follows by induction.

## The only direction

Set $S=A_1+B_1$. Suppose $S\ne0$. In $t=LS+TB_1$, the finite orders of the summands are $-15+7v_2(S)$ and $22+7v_2(B_1)$. They are distinct modulo seven. Only the second can equal 1, so $B_1\ne0$, $v_2(B_1)=-3$ and $v_2(S)\ge3$. Put
$$
 \delta=S/B_1,\quad i=v_2(\delta)\ge6,\quad r_*=-8B_1.
$$
Here $r_*$ is an odd rational unit. From the two squares $2t/u$ and $-T/u$ it follows that
$$
 r_*(1+\delta L/T)=-8t/T
$$
is square in $F$.

The order of $r_*-1$ is either 7 or at least 14, allowing infinity. If $i=6$ then $v(\delta L/T)=5$ contradicts squareness. If $i=7$ then $v(\delta-128)\ge56$. Consequently $1+\delta L/T$ differs from $w^2$ by order 13, since the perturbation from $128L/T$ has order at least $56-37=19$. Dividing the proposed square by $w^2$ gives a difference from 1 of order 7 or 13, again impossible. Thus $i\ge8$.

Now
$$
 X=\frac{-7(\delta^2-2\delta+128)}{(T+\delta L)^2},\qquad
 X-X_0=\frac{7\delta\left(2T(T+128L)+\delta(128L^2-T^2)\right)}
                    {T^2(T+\delta L)^2}.
$$
Both $T+128L$ and $T+\delta L$ have order 22. The two terms in parentheses have orders 51 and $7i+19$. Thus $v(X-X_0)=7i-37\ge19$. In particular the points have different abscissas. Since $X,X_0$ are integral, $v(H^2-H_0^2)\ge19$. One of $H+H_0,H-H_0$ has order exactly 7, since their difference has order 7 and their product has order greater than 14. Take the corresponding chord with $G$ or $-G$. Its sum is a global affine point with normalized abscissa
$$
 \frac{(H\pm H_0)^2}{U_0(X-X_0)^2}-(14+X+X_0)
$$
of order $14-2(7i-37)=-10-14(i-7)$. This is forbidden by the descent. It follows that $S=0$.

Finally $\lambda^3(s-1)^7=128^3(s-1)$ since $s^2=-127$. Comparing coefficients in $V^2\pm Ys=B_1^7\lambda^3(s-1)^7$ gives $V^2=Y$. Primitivity forces $V=Y=1$ and then $Z=2$. These values work.

## Verification boundary

Run the following from the workspace root.

```sh
uv run scripts/verify_quartic_septic.py
uv run scripts/verify_quartic_second.py
uv run scripts/verify_quartic_dyadic.py
lake build QuarticSeptic QuarticSecond QuarticDyadic
```

The first two replays supply the earlier rank bounds, trace data and cover classes. The dyadic replay checks the three Selmer representatives against the local images again. It verifies the orders by prime ideals, norms and power basis coefficients. With a common denominator of order $h$, a numerator term $n\xi^j e^k$ contributes order $7v_2(n)+2j-h$. For $0\le j<7$ the offsets are distinct modulo seven. For each fixed $j$ the least terms cannot cancel because $1,e,e^2$ reduce to a basis over $\mathbb F_2$. The order is therefore the minimum. The replay matches the reduced coefficient lists to the Lean file, discarding only terms of order higher than the one tested.

Lean checks these finite order tests and proves the valuation argument in a field with an additive valuation into $\mathbb Z\cup\{\infty\}$. Its main theorem `onlyDirection` derives $A_1+B_1=0$ under explicit trace, Kummer, and curve hypotheses. In the structure `Inputs`, $P$ denotes membership in the set of normalized abscissas of global affine points, $b,c$ are $e'/u,e''/u$ and $U$ is $U_0$. The field can be taken to be $K$, with global coordinates restricted to $F$. Separate Lean theorems check the conjugate product identity, tangent, doubling, reference identity and final coprimality step.

The construction of the trace field and curve, the Selmer upper bound and local images, the translation from field elements to the coefficient lists, and the identification of the curve operations with the hypotheses remain in the written proof and exact replays. This is a partial Lean formalisation. The exact ranks at 127 remain open and are unnecessary for this classification.
