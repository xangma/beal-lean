# A quadratic witness for the exponent-19 pairing

There exist $a,b,t\in F$, with $t\ne0$, such that
$$N_{D/F}(\gamma^2+a\gamma+b)=\kappa t^2.$$
Here $\gamma$ is the quartic generator, $F$ has degree 18 and $\kappa=-3(1+5\phi)$. **At least one of $a,b$ must generate $F$ over $\mathbb Q$.** Both assertions are unconditional and allow denominators. A pair gives the sign under $q=0$ by the existing conic evaluator. [Quartic field and pullback](QuarticNorm19.md) · [Pairing formula](NormConic19.md)

## Why a monic quadratic suffices

Write $e=\epsilon$ and $f(Z)=Z^3-s_1Z^2+s_2Z-1$, so $E=F[e]$. The conic $U^2-\kappa V^2=eW^2$ has an $E$-point. Here $W\ne0$ since $\kappa$ is nonsquare in $E$, and $U,V$ are linearly independent over $F$. Dependence would make $[e]$ a squareclass pulled back from $F$, contrary to the certified subfield list. Choose a nonzero $\lambda\in E$ annihilating the $e^2$-coefficients of both $\lambda U$ and $\lambda V$. These are two homogeneous linear conditions on a three-dimensional $F$-space. After scaling the point, write $U=u_0+u_1e$, $V=v_0+v_1e$ and $W=w_0+w_1e+w_2e^2$. For $eW^2=p_0+p_1e+p_2e^2$, comparison of the three coefficients gives
$$p_1^2-4p_0p_2=4\kappa(u_0v_1-u_1v_0)^2\ne0.$$
[Conic existence and subfields](NormConic19.md#fields-of-definition-of-the-three-points) · [Lean discriminant identity](../lean/NormConic19.lean)

Set $S=(\gamma^2-s_1)/2$. The universal polynomial identity
$$N_{D/F}\bigl(w_0-Sw_1-(\gamma+s_1S+s_2)w_2\bigr)=p_1^2-4p_0p_2$$
follows by taking the resultant with $Q(X)=X^4-2s_1X^2-8X+s_1^2-4s_2$. The verifier expands both sides with $s_1,s_2,w_0,w_1,w_2$ indeterminate. A constant has fourth-power norm and cannot give $[\kappa]$. A linear representative can be multiplied by $\gamma+s_2/2$, whose norm $Q(-s_2/2)=(s_2^2/4-s_1)^2$ is nonzero by irreducibility. Dividing by the leading coefficient changes the norm by a fourth power. This proves the assertion for a **square multiple** of $\kappa$. [Lean norm identity](../lean/NormConic19.lean) · [Symbolic resultant](../scripts/quadratic_norm19.gp)

For $H=X^2+aX+b$ put $A=-a^3+2ab+2s_1a-8$ and $B=b^2-a^2b+2s_1b+s_1^2-4s_2$. The remainder of $Q$ modulo $H$ is $AX+B$. Thus
$$N_{D/F}H(\gamma)=B^2-aAB+bA^2.$$
A single square test in $F$ decides each pair. The sparse search exhausted all **98,743,969** ordered pairs in which each of $a,b$ has at most two nonzero coordinates, each of magnitude at most four, in the power basis $1,y,\ldots,y^{17}$. All failed at one of 31 degree-one places over 15 rational primes through 181. At each simple residue root the sieve retains every square, including zero. [Finite sieve](../scripts/verify_quadratic_sieve19.py)

## The obstruction at 2

Let $K=\mathbb Q(\sqrt5)$ and let $v$ be the place of $F$ above 2 with ramification index eight. Write $K_2$ for the completion of $K$ at 2. For **every** nonzero polynomial $A+B X+C X^2$ over $K_2$, its norm in $D\otimes_F F_v$ has one of the two squareclasses $[1]$ and $[Q(0)]$. The local squareclass of $\kappa$ differs from both. Since $K$ and $\mathbb Q$ exhaust the proper subfields of $F$, this excludes every global pair in proper subfields. [Subfield enumeration](NormConic19.md#fields-of-definition-of-the-three-points)

Scale the first unit coordinate of a primitive triple to one. Put $R(A,B,C)=\operatorname{Res}(Q,A+B X+C X^2)$. The residue field of $K_2$ has representatives $0,1,\phi,1+\phi$, and its uniformizer is 2. The three projective charts give 21 centers. In each chart replace its free coordinates by their center values plus $2U,2V$ and expand $R$. The last column gives the minimum valuation of a nonconstant coefficient minus the valuation of the center norm, over all centers in the row.

| First unit | Centers | Center norm squareclass | Minimum difference |
|---|---:|---|---:|
| $A$ | 16 | $[1]$ | 26 |
| $B$ | 4 | $[Q(0)]$ | 22 |
| $C$ | 1 | $[1]$ | 20 |

For every integral lift, its norm divided by the center norm lies in $1+\mathfrak p_v^{17}$. Every such unit is square by Hensel's lemma since $v(2)=8$. The certificate checks the coefficients, all center classes and the distinctness of $[1],[Q(0)],[\kappa]$ in $F_v^\times/F_v^{\times2}$. [Dyadic disk certificate](../scripts/quadratic_norm19.gp)

## The linear subfamily

A linear representative over $F$ would give a point on the genus-one curve $Q(T)=\kappa u^2$. **This curve has a point over every completion of $F$.** The certificate gives $T$ with $\kappa Q(T)$ a nonzero square at both dyadic places. At the two primes where $v(k_0)$ is odd and at the real places, $Q$ has a local root. At every other odd place use a unit representative for $[\kappa]$. Over the residue field the reduction of $Q$ cannot be a square even over the algebraic closure. Its cubic coefficient is zero and its linear coefficient is $-8$. A squarefree reduction gives a smooth genus-one curve with a residue point by the Hasse bound. In the singular case the normalization is a smooth conic over the finite residue field. Of its $q_v+1$ points at most two lie over the repeated root. A smooth residue point lifts in either case. [Odd and real local factors](QuarticNorm19.md#the-exact-target-and-the-twelve-ideals)

There is an explicit elliptic-curve test for a global linear representative. On
$$J_\kappa:\quad Y^2=N_{E/F}(x+\kappa e)=x^3+\kappa s_1x^2+\kappa^2s_2x+\kappa^3,$$
seek an affine $F$-point with $[x+\kappa e]=[e]$ in $E^\times/E^{\times2}$. For a linear witness $Q(T)=\kappa u^2$, put $Z=2e-2T/e-s_1-T^2$. Then
$$eZ^2=4(T^3+s_2T^2+s_1T+1)+Q(T)e.$$
Dividing by $u^2$ gives $x$, and $Y=N_{E/F}(Z/u)$ since $N_{E/F}e=1$. Conversely, write $x+\kappa e=e(a+be+c/e)^2$. The $e^2$-coefficient is $2ab+s_1b^2+c^2=0$. If $b=0$, then $c=0$ and $\kappa=a^2$, impossible. With $T=-c/b$ this identity gives $a+be+c/e=bZ/2$, hence $Q(T)=4\kappa/b^2$. Global solubility of this curve remains open. [Lean identity](../lean/NormConic19.lean)

The local arithmetic also gives a starting lattice for searching $F$. The certificate stores one integral $T_*$ and the ideal $\mathfrak m=\mathfrak p_{2,8}^{19}\mathfrak p_{2,1}^{4}\mathfrak p_3^2\mathfrak p_{19}$, where the second dyadic index denotes ramification and the odd primes divide $(k_0)$. Every $T\in T_*+\mathfrak m$ has $\kappa Q(T)$ square at all four places. At each prime the verifier expands $Q(T_*+X)$ and checks that the change has valuation greater than $v(Q(T_*))+2v(2)$ whenever $v(X)\ge v(\mathfrak m)$. The modulus has absolute norm $108{,}297{,}497{,}289{,}424{,}896$. The interactive model exposes `quartic_slope_center` and `quartic_slope_modulus`. Other local or global conditions still apply. [Stored slope](../data/QuarticField19.json) · [Local arithmetic](../scripts/quadratic_norm19.gp)

## Reproduction

~~~sh
uv run --python 3.12 verify_quartic_norm19.py --gp gp
uv run --python 3.12 verify_quadratic_sieve19.py --gp gp
lake build NormConic19
~~~

To evaluate a pair, add `--quadratic pair.json` to the first command. Supply `[a,b]` as two arrays of one to eighteen rational coefficients in ascending powers of $y$. Write nonintegral entries as fraction strings. A successful pair is converted to the existing conic coordinates and passed to the pairing evaluator.
