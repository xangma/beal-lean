# Mixing weights at one power equality

[Orders record](../research/results/polynomials.md#mixed-weights-and-transverse-orders) · [Inverse record](../research/results/polynomials.md#three-inverses-for-a-unit-transverse-derivative) · [Lean](../lean/MixedContact.lean) · [Single weight](ThreeContact.md)

Does cancellation across different weighted degrees make a small auxiliary polynomial possible at a single candidate? In the norm below the minimum at each order stays unchanged. Prescribing a unit transverse derivative costs more, by an amount controlled within a factor of $7/2$ by three modular inverses.

## Setting and cost

Suppose $X=x^r,Y=y^s,H=z^u=X+Y$ with pairwise coprime positive nonunit bases and **pairwise coprime** labels $r,s,u\ge3$. Put
$$
 R_X=\operatorname{rad}X,\quad R_Y=\operatorname{rad}Y,\quad R_H=\operatorname{rad}H,\quad
 R=R_X R_Y R_H,\qquad P=XY,\qquad D=PH/R.
$$
Then $R\le xyz\le H^{1/r+1/s+1/u}<H$, so $P<D$. Fix a depth $n\ge1$. In $\mathbb Z[\alpha,\beta,\gamma]/(\alpha^r+\beta^s-\gamma^u)$ put $U=\alpha^r,V=\beta^s$. Use sums $\Phi$ of blocks
$$
 \alpha^p\beta^q\gamma^\ell F_d(U,V),\quad 0\le p<r,\ 0\le q<s,\ 0\le\ell<u,\ 0\le d\le n,
$$
with $F_d$ integral homogeneous of degree $d$. Combine identical indices $\lambda=(p,q,\ell,d)$. The [monic presentation](ThreeContact.md#using-the-three-roots) gives uniqueness. The weights $w_\lambda=d+p/r+q/s+\ell/u$ are distinct by reduction modulo each label after multiplication by $rsu$.

Write $S=x^py^qz^\ell$. Then $S\mid D$. As in the [single weight test](ThreeContact.md#proof), require **each** $SF_d$ to lie in
$$
 (X/R_X,U)^n\cap(Y/R_Y,V)^n\cap(H/R_H,U+V)^n.
$$
Measure $B$ by **summing over blocks** the maximum absolute coefficient of $SF_d(X(T+1),YT)$. These are choices of auxiliary constraints and norm. They keep terms of unlike weight separate when charging for their coefficients, while allowing all cancellations at the point.

Choose $a_0X+b_0Y=1$ in integers. Put $E=YU-XV$, $G=a_0U+b_0V$. By the unimodular change of variables each of the three ideals becomes the corresponding integer generator together with $E$. Hence the tests are equivalent to
$$
 SF_d=\sum_{j=0}^d c_{\lambda j}D^{n-j}E^jG^{d-j},\qquad c_{\lambda j}\in\mathbb Z.
$$
The right side must still have content divisible by $S$. Take $\Phi\ne0$ and let $i$ be the first index $j$ used anywhere, extending $c$ by zero. In the chart $E=P,G=T+a_0X$. Reading coefficient $d-i$ in each block with $d\ge i$ gives
$$
 B\ge \Delta_i\sum_\lambda |c_{\lambda i}|,\qquad \Delta_j=P^jD^{n-j}. \tag{1}
$$

## Orders and cancellation

Use $a=\alpha/x,b=\beta/y,c=\gamma/z$ on $Xa^r+Yb^s=Hc^u$ at $(1,1,1)$. Choose $hH+lX=1$ in integers. The transverse coordinate
$$
 \tau=(a^r-b^s)/H=h(a^r-b^s)+l(c^u-b^s)
$$
is integral since $X(a^r-b^s)=H(c^u-b^s)$. Now $E=PH\tau=DR\tau$. Thus $\Psi=\Phi(xa,yb,zc)/D^n$ is integral on the scaled surface, with a common factor $R^i\tau^i$.

**Theorem.** If $\Psi$ has order $k\le n$ in the local ring over $\mathbb Q$, then $i\le k$ and the minimum cost at order $k$ is $\Delta_k$. If $m=k-i>0$, then
$$
 B\ge 2m\Delta_i=2m(H/R)^m\Delta_k. \tag{2}
$$
If the leading homogeneous term is $J\tau^k$ then $J\in R^i\mathbb Z$. In particular $J=1$ at positive order requires $B\ge 2kD^n$.

For (2), use parameters $t-1,v$ with $L=rsu$ and
$$
 a^r=t^L(1+v),\qquad b^s=t^L,\qquad c^u=t^L(1+Xv/H).
$$
The roots with constant term one exist over the formal power series ring over $\mathbb Q$ and the change is invertible to first order. Since $\tau=t^Lv/H$, the coefficient of $v^i$ is
$$
 (R/H)^i\sum_\lambda c_{\lambda i}t^{Lw_\lambda}.
$$
It must vanish to order at least $m$ at one. For $m>0$ multiply by $t^{-Lw_*}$ for one positive coefficient (both signs occur by evaluation at one). Applying $(t\,d/dt)^j$ for $0\le j<m$ gives equal moments on two lists of integers $L(w_\lambda-w_*)$, with multiplicities $|c_{\lambda i}|$ separated by sign. The lists have equal length, and only the positive list contains zero. If that length were less than $m$, Newton's identities would give equal products, a contradiction. Apply (1). For $i=k$ use (1) directly. The single block $D^{n-k}E^k$ attains $\Delta_k$ with $\Psi=R^k\tau^k$.

For divisibility choose an integral tangent $(A,B_1,C)$ with $rA-sB_1=H,\ uC-sB_1=X$ by CRT on $sB_1$ modulo $r,s,u$. Then $d\tau=1$ along it. The gradient $(rX,sY,-uH)$ is primitive since any prime divides at most one base and one label. Lift the tangent to any finite order by cancelling the next error with an integral linear combination of the gradient entries. On this arc the order-$k$ coefficient is $J$ and inherits the factor $R^i$.

Lower divisibility is achievable in a range. For $m=k-i<\min(r,s,u)$ put
$$
 \ell_1=h[r(a-1)-s(b-1)]+l[u(c-1)-s(b-1)].
$$
Then $D^{n-i}E^i\ell_1^m$ is allowed. For $m>0$ every residual denominator divides $D$ and $n-i\ge1$, with no exponent reaching its label. For $m=0$ no denominator occurs. The normalized leading term is $R^i\tau^k$. This establishes attainability of that coefficient, without asserting equality in (2).

## The cost of one unit derivative

Let $M$ be the largest absolute value among the three least absolute residues
$$
 H^{-1}\pmod {R_X},\qquad -X^{-1}\pmod {R_Y},\qquad X^{-1}\pmod {R_H}.
$$
**Theorem.** Over all allowed $\Phi$ with $\Psi(1,1,1)=0$ and $d\Psi=d\tau$,
$$
                   2M D^n\le B_{\min}\le 7M D^n. \tag{3}
$$

For the lower bound put $b_\lambda=c_{\lambda 0}$. Their sum is zero. Write
$$
 A=\sum b_\lambda p/r,\qquad B_0=\sum b_\lambda q/s,\qquad C=\sum b_\lambda\ell/u,\qquad J=A+B_0+C.
$$
On tangents put $t=s\,db,\ v=d\tau$, so $r\,da=t+Hv,\ u\,dc=t+Xv$. Then $dG=t+Qv$ for $Q=a_0 XH$. The $t$ coefficient gives $J=-\sum b_\lambda d$, so each of $A,B_0,C$ is integral by pairwise coprimality of the denominators. The $v$ coefficient gives
$$
 1=A H+C X-JQ+R\sum_\lambda c_{\lambda 1}. \tag{4}
$$
Here $Q$ is zero modulo $R_X,R_H$ and equals $H\equiv X$ modulo $R_Y$. Thus $A,B_0,C$ represent the three residues. Subtracting $1/2$ from each fraction in their sums bounds each absolute value by $\sum |b_\lambda|/2$. Apply (1) at $i=0$, forced by the unit derivative.

For the upper bound take centered representatives $A,B_0,C$ and again $J=A+B_0+C$. Choose integers $gX+g'Y=D$ with $0\le g<Y$. Set $G_D=gU+g'V$. Then $g=Da_0+k'Y$ for an integer $k'$, so $Q'=gXH/D=Q+k'R$. By the three residues and CRT there is an integer $m'$ with
$$
 1-AH-CX+JQ'=m'R.
$$
Use $M$ layers. In layer $j=1,\ldots,M$ select from $(a,b,c)$ the variables whose corresponding entry of $(A,B_0,C)$ has absolute value at least $j$, grouping them by sign into $I_+,I_-$. With labels $r_a=r,r_b=s,r_c=u$ write
$$
 F(I)=\prod_{v\in I} v^{r_v-1}+\prod_{v\in I} v,\qquad
 L_j=F(I_+)-F(I_-)+|I_+|-|I_-|.
$$
Empty products equal one. Choose
$$
 \Phi=D^n\sum_j L_j +D^{n-1}(-J G_D+m'E).
$$
Each residual denominator divides $D$. Also $G_D=DG+k'E$, so the degree-one block passes all tests. The constant values cancel. Each selected variable contributes its signed label to the derivative of the layer, giving $d\Psi=d\tau$ by (4) with $Q',m'$.

In units of $D^n$ the layer with group sizes $p',n'$ costs at most
$$
 2[ p'>0]+2[n'>0]+|2[p'=0]-2[n'=0]+p'-n'|.
$$
For $p'+n'\le3$ this is at most $5$ and at most $6-|p'-n'|$. Thus all layers together cost at most $\min(5M,6M-|J|)$. The remaining chart is exactly
$$
 -JT+(1-AH-CX)/H.
$$
Its cost is at most $\max(|J|,2M)$ since $X\le H-1$ and $M\ge1$. Adding proves (3).

## Scope

The estimates are uniform in $n$, prime support and the pairwise coprime labels. They do not bound $H/R$ or force an upper bound on $M$ independent of the input. To extract a height contradiction one still needs an independent construction with smaller cost, or extra arithmetic information relating the residues to height. Other norms and divisibility imposed only after summing the blocks remain separate questions.

`lake build MixedContact` checks the integral coordinate and tangent identities, coefficient divisibility and attainment for polynomial arcs, Newton identities on lists, the moment cost inequality, the centered lower bound, residue tests, derivative correction and the layer and combined chart budgets. The passage from the coordinate ring to these data, including formal parameters, arc lifting, CRT and the assembly of the auxiliary polynomial, is written here.
