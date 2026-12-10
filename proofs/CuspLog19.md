# An exponent-19 solution would force Jacobian rank at least three

Let $X/K$ be the genus-four level-19 curve, with $K=\mathbb Q(\sqrt5)$, Jacobian $J$, and cusps $O,R$ of widths 1 and 19. Write $E_1$ for the cubic contact divisor of the first rational tritangent. Two independent classes are

$$D=[O-R],\qquad H=[E_1-3O].$$

**Every $P\in X(K)$ distinct from $O$ that reduces to $O$ at $v=(11,\sqrt5-7)$ gives a third independent class $[P-O]$ in $J(K)$ modulo torsion.** A positive primitive solution of $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$ would give such a point. Consequently an upper bound of two for the Mordell–Weil rank would exclude this entire branch. An upper bound of three for the dimension of the full 2-Selmer group would suffice, since $\dim J(K)[2]=1$. Both upper bounds remain open. [Forced residue disk](Level19.md#the-remaining-one-parameter-test) · [Rational two-torsion and scalar descent](Descent19.md)

## The logarithms and the determinant

Use the integral differential basis $\eta_0,\ldots,\eta_3$ on each smooth model at 11. For $n_v=\#J(\mathbb F_{11})$ at the indicated place, the entries are the residues of $\log_v(n_v D)/11$ and $\log_v(n_v H)/11$. Multiplying by $n_v$ puts both classes in the kernel of reduction. [Integral models and basis](Canonical19Local.md) · [Point counts](Level19.md#the-jacobian-of-the-line-cover) · [Logarithm verifier](../scripts/verify_logs19.py)

| $\sqrt5\bmod11$ | $n_v$ | $D$ column | $H$ column |
|---:|---:|---|---|
| 4 | 27720 | $(1,1,3,2)$ | $(6,6,7,1)$ |
| 7 | 13032 | $(8,2,9,8)$ | $(6,8,4,5)$ |

At the second place $n_v\equiv8\bmod11$ is a unit. Dividing the columns by $n_v$ gives $(1,3,8,1)$ and $(9,1,6,2)$ for $\log_v(D)/11$ and $\log_v(H)/11$. Their first two coordinates have determinant $7\bmod11$. This already proves the independence of $D,H$ over $\mathbb Q$ modulo torsion.

For a distinct point in the residue disk write $u=z_2/z_3$, $m=v_{11}(u)\ge1$ and $a=u/11^m\bmod11\ne0$. The implicit minor at $O$ is a unit, so $u$ parametrizes the disk. Integration of the differentials gives $\log_v([P-O])/11^m\equiv(0,0,0,2a)\bmod11$. Indeed all integral terms of degree $j\ge2$ have valuation at least $jm-v_{11}(j)>m$. The determinant of coordinates 0, 1 and 3 of the three normalized logarithms is therefore

$$
\det\begin{pmatrix}1&9&0\\3&1&0\\1&2&2a\end{pmatrix}
\equiv 3a\ne0\pmod{11}.
$$

The determinant is nonzero over $\mathbb Q_{11}$, so no rational linear relation among the three classes can give torsion. The width-one cusp has $s=\infty$ while the Beal parameter $s=B^5/C^{19}$ is finite. Only the second place and the first logarithm digit are needed for this implication. Lean verifies the residue identity and nonvanishing for every integral matrix lifting it. [Lean certificate](../lean/IsogenyCover.lean) · [Cusp differential](Canonical19Local.md) · [Chabauty over number fields](https://arxiv.org/abs/1010.2603)

## Computing the digits modulo 121

Put $D_0=2K_X$, a divisor class of degree 12. In the canonical ring of the smooth quadric-cubic intersection, sections of $kK_X$ are degree-$k$ forms modulo the two equations. Represent $[A-D_0]$, for effective $A$ of degree 12, by the nine-dimensional space $W_A=H^0(2D_0-A)$. The following divisor arithmetic uses the exact ring $\mathbb Z/121$. Every row operation selects a unit minor, checks its inverse, and verifies equality with the claimed free row space. [Khuri-Makdisi, *Linear algebra algorithms for divisors on an algebraic curve*](https://arxiv.org/abs/math/0105182)

Given $W_A,W_B$, their products span $H^0(4D_0-A-B)$ by inclusion and the verified rank 21. Requiring a section of $3D_0$ to multiply $H^0(D_0)$ into this space gives $U=H^0(3D_0-A-B)$ of rank nine. For a section $f\in U$ with nonzero reduction, set $F=\operatorname{div}_{3D_0}(f)-A-B$. Then $W_F$ consists precisely of the sections $g$ of $2D_0$ with $gU\subset fH^0(2D_0)$. After removal of the fixed divisor, the residual system of degree 12 is basepoint-free. This explains the division test and gives $[F-D_0]=-[A-D_0]-[B-D_0]$. A signed binary chain supplies the required multiples.

To initialize $-D=[R-O]$, take a quadric vanishing at $O$ and nonzero at $R$. Its residual zero divisor after removing $O$, together with $R$, has the desired class after subtracting $D_0$. For $-2H$ use $2E_1\sim K_X$ and the representative $6O+\operatorname{div}(z_3)$. A six-term implicit expansion at $O$ imposes the required multiplicity on cubics. Multiplication by $z_3$ gives their quartic representatives. Division by 2 in the final digit recovers the logarithm of $H$.

To read a digit for a class $P'$ in the kernel of reduction, take $F$ representing $-P'$. Choose four distinct smooth residue points with independent canonical evaluation vectors, lift them to the curve, and call their sum $B$. Then $h^0(K_X-B)=0$ and $h^0(B)=1$ on the special fibre. Choose a quadric with divisor $B+B_0$, having simple zeros at the four points. Take a quartic $h$ vanishing on $F$ and $B_0$. The code requires their common space of quartics to have rank one modulo 11. These divisors are disjoint there, since overlap of length $e$ would give the system for their union dimension at least $1+e$ by Riemann–Roch. Thus the residual four points $G$ of $h$ satisfy $[G-B]=P'$. Their reduction equals $B$ by $h^0(B)=1$.

At each lifted point choose a free affine coordinate $t$. The displacement is $\Delta=-h/(dh/dt)\bmod121$, with derivative a verified unit. Substitution checks the moved point against both curve equations and $h$. Summing $(\Delta/11)(\eta_i/dt)\bmod11$ gives the logarithm digit. As a normalization check the same arithmetic recovers $(0,0,0,2)$ for a displacement of 11 in the cusp parameter at each place. At the second place it also combines the divisors before multiplication, using $n_v/2$ on a representative of $2(D+H)$ to cross-check the sum of the two digits. [Certificate code](../scripts/verify_logs19.py)

~~~sh
uv run --python 3.12 verify_logs19.py
~~~
