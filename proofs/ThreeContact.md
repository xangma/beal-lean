# Three simultaneous divisibilities in every degree

[Record](../research/results/polynomials.md#three-divisibilities-in-every-degree) · [Lean](../lean/ThreeContact.lean) · [Height target](FullConjecture.md#a-height-estimate-that-would-suffice)

Can we improve the height estimate for a **single** primitive equality by using high degree and forcing divisibility at each of the three terms? For the following coefficient constraints the exact price of keeping one more coefficient independent is $H/R$, at every degree. The calculation includes the full prime multiplicities. It also explains precisely how much changes when the auxiliary polynomial uses the power bases directly.

## The test and the exact minimum

Let $X+Y=H$ with $X,Y$ positive coprime integers. Choose arbitrary positive divisors $A\mid X$, $B\mid Y$, $C\mid H$ and write $D=ABC$, $P=XY$. Work with integral homogeneous binary forms $F(U,V)$ of degree $n$. Require
$$
 F\in (A,U)^n\cap(B,V)^n\cap(C,U+V)^n.                    \tag{1}
$$
For example, the coefficient of $U^iV^{n-i}$ must be divisible by $A^{n-i}B^i$. For the third test, expand in $U+V,V$ and impose $C^{n-i}$ on the coefficient of $(U+V)^i V^{n-i}$. These are constraints on the whole form, stronger than a divisibility test just at its value. They give $D^n\mid F(X,Y)$.

Measure size by the maximum absolute coefficient of the **specified** polynomial
$$
 f(T)=F(X(T+1),YT).
$$
Its coefficient of $T^n$ is $F(X,Y)$. A nonzero form gives a nonzero polynomial, and degree $k$ means exact order $n-k$ of vanishing along $YU-XV=0$. The norm depends on the input. It is especially suited to measuring all the Taylor coefficients at this one candidate, since $T^n F(X+X/T,Y)=f(T)$.

**Theorem.** For $D\ge P$, the minimum size at each degree $0\le k\le n$ is
$$
 \boxed{\delta_k=P^{n-k}D^k.}                              \tag{2}
$$
The minimum size allowing $k+1$ independent forms (over $\mathbb Q$) is also $\delta_k$. The minimum uses no asymptotic loss or unspecified constant.

To see the relevance for height, put $R=\operatorname{rad}(XYH)$ and take
$$
 A=X/\operatorname{rad}X,\quad B=Y/\operatorname{rad}Y,\quad C=H/\operatorname{rad}H.
$$
Now $DR=PH$, and each ratio $\delta_{k+1}/\delta_k$ equals $H/R$. On the [remaining Beal inputs](FullConjecture.md#a-height-estimate-that-would-suffice) $R^{105}<H^{71}$, so this ratio exceeds $H^{34/105}$. Every polynomial smaller than $D^n$ has zero value. Even keeping a nonzero derivative of lower order costs precisely the corresponding step of (2). The sufficient height estimate $H^6\le2^{96}R^7$ would bound the sixth power of this step ratio by $2^{96}R$. The congruences (1) by themselves supply no such upper bound.

## Proof

Choose $a,b\in\mathbb Z$ with $aX+bY=1$. Make a unimodular change
$$
 E=YU-XV,\qquad G=aU+bV,\qquad U=bE+XG,\quad V=-aE+YG.
$$
The three ideals before taking powers become $(A,E),(B,E),(C,E)$. For example $E=HU-X(U+V)$ and $U+V=(b-a)E+HG$. The analogous identities for the other two follow directly. In the basis $E^{n-i}G^i$, (1) requires the coefficient at $i$ to be divisible by $A^i,B^i,C^i$. Since the three divisors are pairwise coprime this means exactly $D^i$. An integral basis is therefore
$$
 E^{n-i}(D G)^i,\qquad 0\le i\le n.
$$
After substitution its rows are
$$
 M_i(T)=P^{n-i}D^i(T+aX)^i.
$$
The highest nonzero row index in any combination is its degree, so the leading coefficient is a nonzero multiple of $\delta_k$. To attain the bound start with $M_k$. For $i=k-1,\ldots,0$, subtract an integer multiple of $M_i$ to put coefficient $i$ in $[0,\delta_i)$. This preserves higher coefficients. Since $\delta_i\le\delta_k$, the result has the claimed size. The resulting rows through $k$ are independent. Conversely $k+1$ independent rows cannot all have degree below $k$.

This also gives the exact determinant of the entire coefficient lattice, $(PD)^{n(n+1)/2}$. The product of the $n+1$ minima attains that determinant. A volume estimate based on this determinant has no additional factor to spend.

## Using the three roots

Suppose $X=x^r$, $Y=y^s$, $H=z^u$ for positive nonunit bases and exponents at least three. Keep the radical choice of $A,B,C$. Give the variables $\alpha,\beta,\gamma$ weights $1/r,1/s,1/u$ in the ring
$$
 \mathbb Z[\alpha,\beta,\gamma]/(\alpha^r+\beta^s-\gamma^u).
$$
Each homogeneous component splits uniquely into blocks
$$
 \alpha^i\beta^j\gamma^\ell F(\alpha^r,\beta^s),
 \qquad 0\le i<r,\quad 0\le j<s,\quad 0\le\ell<u .
$$
Indeed the ring is free over $\mathbb Z[U,V]$ by successively adjoining roots of the monic polynomials $\alpha^r-U,\beta^s-V,\gamma^u-U-V$. Within a block $F$ is homogeneous of an integer degree $n$. For pairwise coprime labels every nonzero homogeneous component uses **only one** block. Multiply the equality of two weights by $rsu$ and reduce modulo each label to see this.

Set $S=x^iy^jz^\ell$. Impose (1) on **$S F$**, the actual block after evaluating the three residual powers. This allows the residual powers to pay for divisibility. In particular, at $p\mid x$, the coefficient $c_h$ of $U^h V^{n-h}$ must satisfy
$$
 v_p(c_h)+ i v_p(x) \ \ge\ (n-h)(r v_p(x)-1).
$$
The tests at $y,z$ use the other two coordinates as before. Measure the same coefficient maximum for $S f(T)$. No conditions on other forms, or on cancellations between different weights, are imposed in this calculation.

**Root version.** Since $S\mid D$, the only change to the lattice basis is to replace $M_0$ by $S M_0$. Indeed in the $E,G$ basis the coefficients must be divisible by both $S$ and $D^h$. For $h>0$, $D^h$ already supplies $S$. The degree-zero minimum is $SP^n$. For positive degree $k$ the lower bound $\delta_k$ still holds and is sharp whenever
$$
 S\le (H/R)^k .
$$
The same reductions work because the altered first diagonal entry is at most $\delta_k$. In particular this is automatic for **every $k\ge8$** under $R^{105}<H^{71}$. In fact $R^7<H^5$, so $(H/R)^7>H^2\ge P$ and $(H/R)^8>D\ge S$. The number eight concerns the degree of the auxiliary polynomial only. No exponent or base cutoff enters.

Consequently at $n\ge8$ even the optimal nonvanishing row in a fixed block has size exactly $D^n$. The obstruction here concerns this norm and this family of congruences. A mixed-weight construction, or one using cancellations between blocks for repeated labels, is a different question. A useful test for such a construction is whether it gives a **nonzero** value while reducing the coefficient cost at a single point. Small rows with zero value already occur abundantly.

## Verification

`lake build ThreeContact` checks the coordinate identities, root residue and combined divisibility lemmas, arbitrary triangular elimination, the minima `sharp` and `rootSharp` for the explicit coefficient tables, and `crossing` for the radical threshold. The identification with ideals of forms, interpretation of independent rows, and application to the existing radical restriction are written arguments.
