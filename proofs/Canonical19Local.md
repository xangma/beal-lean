# Smooth canonical models at 11 and the paired cusp tangent

Write $Q,C$ for the stored quadric and cubic in $x=(x_0,x_1,x_2,x_3)$. At each of the two places above 11 we obtain an integral smooth complete intersection in new coordinates $z=(z_0,z_1,z_2,z_3)$. The following formulas determine all coefficients to arbitrary 11-adic precision. [Canonical equations](../data/Canonical19.json) · [Exact local verifier](../scripts/verify_canonical19_local.py)

* At $w\equiv4$, set $x=z$ and $L=-57z_0-2z_1+44z_2-33z_3$. Use $Q_4=Q$ and $C_4=(C-LQ)/121$.
* At $w\equiv7$, substitute $x=(z_0,-5z_0+11z_1,z_0+11z_2,z_0+11z_3)$ and use $Q_7=Q(x)/1331$, $C_7=C(x)/1331$.

Hensel lifting $w^2=5$ proves integrality coefficient by coefficient. The generic fibres are isomorphic to the original curve. Over each residue field, the equations and their Jacobian minors span all 84 monomials of degree six in their homogeneous ideal. Thus the special fibres are smooth complete intersections and the models are smooth over $\mathbb Z_{11}$. Direct enumeration gives 17 and 11 points. In these coordinates the width-one cusp $O$ reduces to $[0:0:0:1]$ at both places. The width-19 cusp $R$ reduces to $[1:3:4:4]$ and $[1:1:7:5]$, respectively.

On $z_3=1$ set $u=z_2/z_3$ and $\tau=1/s$. The two highest weights $i+8j$ in the forward map occur uniquely at $(i,j)=(30,18)$ and $(29,18)$. Their coefficients are the same scalar times the fourth and third coordinate vectors, respectively. Consequently $x_2/x_3=\tau+O(\tau^2)$ and $x_0/x_3=O(\tau^2)$. At the second place $u=(x_2-x_0)/(x_3-x_0)$, so $du/d\tau=1$ at both copies of $O$. [Forward map coefficients](../data/Canonical19Map.json)

The coordinate expansions are integral on this disk. The common forward-map denominator has 11-adic valuation one. The verifier checks that every numerator coefficient in the frame $x$ at the first place and $(11x_0,x_1+5x_0,x_2-x_0,x_3-x_0)$ at the second is divisible by 11. After division by that denominator, multiply by $\tau^{174}$ and substitute the integral unit $\tau^8X$ from the unramified cusp chart. The resulting fourth coordinate has unit constant term by the unique top monomial. Thus each $z_i/z_3$ lies in $\mathbb Z_{11}[[\tau]]$, as do the coefficients of the differentials below. [Integral cusp chart](Level19.md#the-remaining-one-parameter-test)

Let $J_v=\det\bigl(\partial(Q_v,C_v)/\partial(z_0,z_1)\bigr)$ in this affine chart. Adjunction gives an integral differential basis with $\eta_{v,i}=(z_i/z_3)\,du/J_v$. Exact differentiation at $O$ gives the same integer at both places,
$$J_4(O)=J_7(O)=-513780914524428054157184079549660527549593448638916015625000\equiv6\pmod{11}.$$
Thus a differential pair $\sum_i a_{v,i}\eta_{v,i}$ has leading coefficient $(a_{4,3}+a_{7,3})/J_4(O)$ along the common rational parameter. For an integral pair annihilating the global Mordell–Weil logarithms, the remaining tangent condition is exactly
$$a_{4,3}+a_{7,3}\not\equiv0\pmod{11^{19}}.$$
This computes the tangent functional independently of the global annihilator calculation. [One-parameter exclusion criterion](Level19.md#the-remaining-one-parameter-test)

~~~sh
uv run --python 3.12 verify_canonical19_local.py
~~~
