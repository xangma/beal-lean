# The unramified middle Kummer line at the positive place above 19

Let $k=K_{(19,\sqrt5-9)}$. Then $M_k=H^1_{\rm unr}(k,W)$, the one-dimensional kernel of the map to the bitangent squareclasses. In particular every $\lambda$-Kummer class at this place has square coordinates. This result is unconditional. [Local coordinate kernel](MiddleValuations19.md) · [Exact graph and inertia checks](../scripts/verify_middle19_plus.py)

## Two cycles in the reduction graph

Use the original canonical coordinates $[a:b:c:d]$ and write $Q=q(a,b,c)+dL(a,b,c)$. Projection from the cusp $[0:0:0:1]$ is an isomorphism on the open $L\ne0$. Its inverse sends $[a:b:c]$ to $[aL:bL:cL:-q]$. Divide the pullback of the cubic by $L$ to obtain an integral quintic $F$. The cusp makes the coefficient of $d^3$ vanish, so every substituted cubic term contains a factor of $L$. Its quotient has integral polynomial dependence on the original coefficients. Computing the base embedding modulo $19^3$ therefore suffices even on the chart where we divide by $19^2$. On the special fibre $L=11a+5b$ and, up to a nonzero constant,
$$F=(a^2+13ab+5ac+14b^2)(a+8b+14c)(a+2b+13c)^2.$$
Denote the smooth conic by $D$, the simple line by $B$ and the doubled line by $N$. Work on $b\ne0$ with $s=a/b$ and $h=s+2+13c/b$. On $N$ the conic vanishes at the distinct roots $s=2,9$ and the line $B$ vanishes at $s=0$. The simple components $D,B$ meet transversely at $s=15$ away from $N$. The four parameters $0,2,9,15$ all belong to $L\ne0$.

Blow up the ideal $(19,h)$ on this open. With $[a:b:c]=[13s:13:-s-2+19j]$, the $h=19j$ chart of the strict transform gives $F/19^2=16s A(s,j)\bmod19$ where
$$
\begin{aligned}
A(s,j)={}&(17s^2+3s+2)j^2+(4s^3+13s^2+11s+17)j\\
 &+s^4+10s^3+9s^2+8s+10 .
\end{aligned}$$
The three coefficients are coprime. Its discriminant times $16^2$ is $7s^3(s-9)(s-3)^2$. The odd orders at $0,9$ make $A=0$ geometrically irreducible. This gives two multiplicity-one components $A$ and $Z=\{s=0\}$. They meet at the unique finite point $(s,j)=(0,10)$.

In the other chart write $19=hy$. If $F(s,h)=\sum f_i(s)h^i$ uses the same $[13s:13:-s-2+h]$, the first chart proves $19^2\mid f_0$ and $19\mid f_1$. Divide by $h^2$ to give the strict equation
$$ (f_0/19^2)y^2+(f_1/19)y+f_2+h f_3+\cdots=0.$$
At $h=y=0$ it reduces to $6s(s-2)(s-9)$. Its three simple roots allow elimination of $s$, giving nodes of thickness one. The branch $y=0$ is the old simple component through the point on $N$. The branch $h=0$ is read from $16s y^2A(s,1/y)$. Thus $D$ meets $A$ at $s=2,9$, while $B$ meets $Z$ at $s=0$. Combining these nodes with the finite $A,Z$ junction and the $D,B$ crossing gives three distinct paths between $D$ and $A$. Two are single edges. The third passes through $B$ and $Z$.

These paths bound the toric rank on a regular normal crossings model. To see that they survive resolution, compactify the blowup by blowing up the closure of its centre in the projective model, taking the strict transform and normalizing. On the indicated opens the total space is a flat complete intersection. Its generic fibre is smooth and every local special-fibre component is generically reduced, so it is normal there by Serre's criterion, also after strict henselization. A proper regular normal crossings resolution preserves the four strict component transforms. Above each indicated junction its geometric fibre is connected by the connectedness theorem for a proper birational morphism to a normal surface. The exceptional subgraphs over distinct junctions are disjoint. Contracting each of these connected subgraphs therefore recovers the displayed three paths in the graph, giving first Betti number at least two. The toric rank $t$ equals the first Betti number of the graph of a regular strict normal crossings model, including for a fibre with arbitrary multiplicities. The cusp supplies a degree-one divisor. [Lorenzini, *Groups of components of Néron models of Jacobians*, Corollary 1.4](https://www.numdam.org/article/CM_1990__73_2_145_0.pdf)

## Passage to the Kummer condition

Tame inertia on the 27 singular points has cycle partition $1,2,8,8,8$. Each of the 324 elements of the certified spread stabilizer with this partition fixes exactly two vectors in $W$, including zero. Thus $\dim W^I=1$. The filtration of $V=J[2]$ with successive factors $U,W,U^\vee$ gives $\dim V^I\le3$. [Tame inertia data](MiddleValuations19.md)

Over the maximal unramified extension $k^{\rm nr}$, the subgroup $J^0(k^{\rm nr})$ specializing to the Néron identity component is 2-divisible. The connected special fibre is divisible by two over the algebraic closure, and the formal reduction kernel is uniquely 2-divisible since the residue characteristic is odd. If the abelian rank is $a$, then $\dim J^0(k^{\rm nr})[2]=2a+t$ by the same reduction map. Writing $\Phi$ for the geometric component group now gives
$$\dim_{\mathbf F_2} J(k^{\rm nr})/2
=\dim_{\mathbf F_2}\Phi[2]
=\dim V^I-2a-t\le1.$$
The scalar evaluation $\delta_T([O-R])=-19$ has odd valuation, hence $\delta_T$ is injective on $J(k^{\rm nr})/2$. [Scalar evaluation](Descent19.md)

For any $y\in B^\vee(k)$, the scalar boundary of $b(y)$ vanishes because $b:B^\vee\to J$ defines that boundary. Therefore $b(y)=2x$ for some $x\in J(k^{\rm nr})$. Since $b\lambda\pi=[2]$, the difference $y-\lambda\pi(x)$ belongs to $\ker b$. Its generator has boundary $\beta$, which vanishes on inertia at this place. Hence $y\in\lambda B(k^{\rm nr})$. This proves that the local Kummer condition is contained in the unramified subgroup. Both have dimension one, proving equality. [Isogenies and dimensions](SelmerLift19.md) · [Inertia restriction of the connecting class](Connecting19.md)

~~~sh
uv run --python 3.12 verify_middle19_plus.py
~~~
