# The middle Kummer condition at 3

Let $k=K_3=\mathbf Q_3(\sqrt5)$ and $J=\operatorname{Jac}(X)$. For the middle polarization $\lambda$ of $B=J/\langle T\rangle$, the Kummer image is exactly
$$M_3=H^1_{\rm unr}(k,W),\qquad \dim M_3=2.$$
Among classes of $H^1(k,W)$, this is equivalent to splitting at all three degree-one components of the bitangent algebra over $k$. These splitting conditions give two independent equations on the four-dimensional local cohomology group. This equality is unconditional.

## The special fibre

Write $w=\sqrt5\bmod3$, so $w^2=-1$. In the canonical equations use $x_i=z_i/3^{a_i}$ with $a=(0,3,6,8)$ and write $(x,y,z,v)$ for the new coordinates. Both equations have integral coefficients. Their special fibres are
$$q=x^2+xz-y^2-yz-z^2,\qquad D(x,y,z)+v L(x,y,z),\qquad L=x^2+xy-y^2+yz.$$
These forms are a regular sequence over the residue field, so the projective complete intersection over the DVR is flat. The quadric is a cone with vertex $P=[0:0:0:1]$. Its base satisfies $(x-y)(x+y+z)=z^2$. A parametrization using $[S:T]$ is
$$[x:y:z]=[2(S^2+T^2)+ST:2(T^2-S^2)+ST:ST].$$
Indeed the displayed factors become $S^2$ and $T^2$. Throughout the affine parameter chart put $s=S/T$. There
$$L=2(s-1)(s+1)(s^2+1),\quad D=D_0+wD_1,$$
$$D_0=s^5+2s^3+s^2+2,\qquad D_1=s^6+s^5+s^4+2s^2+1.$$
The four roots of $L$ are simple, lie in $\mathbf F_9$, and avoid infinity. The only common root of $L,D$ over the algebraic closure is $1$. Indeed $\gcd(L,D_0^2+D_1^2)=s-1$ and both $D_i(1)=0$. Away from $P$ the special fibre consists of the graph $G$ of $v=-D/L$ and the ruling $V$ at $s=1$. They meet transversely at one point because $L/(s-1)$ is a unit there. At each other root of $L$ the graph tends to the vertex.

Blow up the ambient three-dimensional projective space over the DVR at $P$. On $v=1$ the initial forms of the two equations at the maximal ideal $(x,y,z,3)$ are homogeneous quadrics in $(x,y,z,t)$, with $t$ the initial form of $3$. They cut out the exceptional curve $A$ by
$$q+t(x+y)=0,\qquad L+2tx=0.$$
For the twice-Gram matrices of these two quadrics the pencil determinant is
$$(h-1)(h+1)(h^2+h+2).$$
It is separable of degree four. In odd characteristic this gives a smooth complete intersection. A singular intersection point would be in the kernel of a pencil member and isotropic for both forms, forcing a multiple determinant root by the adjugate formula. Consequently $A$ is geometrically connected of genus one by the complete intersection genus formula and connectedness. The forms at $t=0$ meet transversely at the four points already identified by the parameter on $q$.

On each blowup chart divide each pulled-back equation by the square of the exceptional parameter. Their restrictions to the exceptional divisor are a regular sequence, so the exceptional parameter is a non-zero-divisor in the resulting complete intersection. This gives the strict transform. In the $3$-chart the special fibre is the smooth affine part of $A$. At a direction with $t=0$, take a chart in which a nonzero spatial direction has been normalized to one. Write the exceptional parameter as $u$ and the normalized uniformizer direction as $t'$, so $ut'=3$. The two transformed equations have independent derivatives in the two other spatial directions by transversality of $q,L$ on $t=0$. Eliminating these variables gives completed local equation $ut'=3$. Thus all four intersection nodes on $A$ have thickness one. The node at $s=1$ on $A$ joins $A$ to $V$. Each of the other three joins $A$ to $G$. Off $A$ the single node where $G$ meets $V$ has equation $uv=3^e$ up to a unit, for some $e\ge1$, by flatness and generic smoothness. The strict transform is therefore semistable. [Stacks Project, Lemma 53.20.11](https://stacks.math.columbia.edu/tag/0CBX)

## The scalar map and the middle image

The four paths between $A$ and $G$ have lengths $1,1,1,1+e$. Differences from the first path form an integral cycle basis. Their Gram matrix for the edge-length pairing is
$$\begin{pmatrix}2&1&1\\1&2&1\\1&1&e+2\end{pmatrix}.$$
Its upper $2\times2$ minor is $3$, so its cokernel has 2-rank at most one. Raynaud's component-group theorem identifies that cokernel with the geometric Néron component group $\Phi_J$. [Amini–Baker–Brugallé–Rabinoff, Theorem 8.2](https://www.math.ens.psl.eu/~amini/Publications/hmmcI.pdf)

Write $k^{\rm nr}$ for the maximal unramified extension. Hensel's lemma and surjectivity of doubling on the connected special fibre over the algebraic closure identify $J(k^{\rm nr})/2$ with $\Phi_J/2$. The class $H$ has scalar value $\delta_T(H)=-3$, which has odd valuation after every unramified extension. Hence $J(k^{\rm nr})/2$ has dimension exactly one and $\delta_T$ is injective on it. [Scalar evaluation](Descent19.md)

Write $b:B^\vee\to J$ for the dual of the quotient $\pi:J\to B$. The scalar map is the boundary for $b$, and $b\lambda\pi=[2]$. For $y\in B^\vee(k)$ we have $\delta_T(b(y))=0$, so $b(y)=2x$ with $x\in J(k^{\rm nr})$. Thus $y-\lambda\pi(x)\in\ker b$. The boundary of the generator of $\ker b$ under $\lambda$ is $\beta_3=0$, so both elements of $\ker b$ already lift through $\lambda$ over $k$. Hence every $\lambda$-Kummer class dies over $k^{\rm nr}$. Both $M_3$ and $H^1_{\rm unr}(k,W)$ have dimension two, proving equality. [Isogeny factorizations and Kummer dimension](SelmerLift19.md) · [Vanishing of the connecting class at 3](Connecting19.md) · [Unramified dimension](MiddleValuations19.md)

The three rational bitangent coordinates always have valuation zero. For every allowed tame decomposition action, their three unit characters range over $000,011,101,110$ on $H^1(k,W)$. The common kernel is exactly the unramified subspace. Each nonzero allowed local class has nonsquare unit character at four of the six remaining degree-four factors. The verifier checks all three simultaneous-conjugacy and Frobenius-lift cases in the certified spread stabilizer. [Tame decomposition data](MiddleValuations19.md) · [Exact arithmetic verifier](../scripts/verify_middle3_reduction19.py)

~~~sh
uv run --python 3.12 verify_middle3_reduction19.py
~~~
