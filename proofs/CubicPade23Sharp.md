# A stronger cubic exclusion at exponent 23

[Research record](../research/results/phase.md#cubic-pade-exclusion-at-23) · [Earlier exponent 11/8](CubicPade23.md) · [Rational checks](../scripts/verify_cubic_family.py)

Put $P=2^{23}-1=47\cdot178481$. Let $N=P^a d^3$, $d\ge1$, $a\ge2$, $3\nmid a$ with integral parameters. For all pairwise coprime positive $N,V,Z$ satisfying $V^3-\varepsilon N=\delta Z^{23}$ with either sign in each position,
$$
 \boxed{\max(N,V^3)>P^{201a/100}.}                                     \tag{1}
$$
If $d\le P^{101a/300}$ this forces $V^3>P^{201a/100}$ and excludes $N=V^3+Z^{23}$. For $d=1$ the cube exceeds $N^{2.01}$. The result includes Beal terms $N=(P^s t^3)^r$ with $sr=a$, $d=t^r$, $r>2$ and $3\nmid sr$.

## A complex coefficient estimate

Keep the [cubic field and comparison](CubicPade23.md#the-cubic-class). Write $\theta=\sqrt[3]P$, $g=1+\theta$, $\sigma(\theta)=\zeta\theta$ for a primitive cube root $\zeta$, $M=1+\theta$, $L=\log\theta$ and $H=\log\max(N,V^3)/3$. At any complex embedding the two values $X,Y$ of $\sigma g,g$ satisfy
$$
 |X|,|Y|\le M,\qquad |X+Y|\le2+\theta=M+1.
$$
Indeed the sum of two distinct cube roots of unity has modulus one. For $|t|\le1/M$ this gives
$$
 |(1+Xt)(1+Yt)|\le
 \tfrac12(|1+Xt|^2+|1+Yt|^2)\le3+1/M.
$$
The homogeneous form $P_n^*(X,Y)$ in the [previous proof](CubicPade23.md#local-contact-and-global-cost) is the coefficient of $t^n$ in
$$
 (1+Xt)^{n+\nu}(1+Yt)^{n-\nu},\qquad \nu=i/23,\quad 0<|i|\le11 .
$$
Use the analytic branches with value one at zero on $|t|<1/M$. For $n\ge1$ the modulus is at most $(3+1/M)^{n-|\nu|}4^{|\nu|}$, by separating out the common exponent $n-|\nu|$. Cauchy's coefficient estimate on radii increasing to $1/M$ yields
$$
 \max(|P_n^*(X,Y)|,|Q_n^*(X,Y)|)\le
 \sqrt{4/3}\,(3M+1)^n.
$$
Interchanging $X,Y$ gives the second bound. Both forms are one at $n=0$. The gain over $(4M)^n$ uses the actual relative arguments of the conjugates.

## Closing the inequalities

Suppose $H\le (201/100)aL$. In the [class calculation](CubicPade23.md#the-cubic-class), the case $i=0$ would imply $aL\le(H+\log2)/23+\log2$, impossible. Otherwise use the same nonzero $T_n$ with $2n+1\le a\le2n+4$. All finite estimates and the determinant remain unchanged. The new coefficient bound gives
$$
 (2n+1)L\le nC+
 \frac{(201/100)(2n+4)L+11\log M+\log2}{23}
 +\log2+\tfrac12\log(4/3),\qquad
 C=\log(3M+1)+\tfrac{23}{22}\log23 .
$$
Since $203<\theta<203.2$, the [rational series estimates](../scripts/verify_cubic_family.py) give
$$
 5.314<L<5.3142,\quad \log M<5.32,\quad
 C<9.6974,\quad \log2<0.694,\quad \tfrac12\log(4/3)<0.144.
$$
Thus $10.628n+5.314<10.627n+5.271$, a contradiction for every $n\ge0$. This proves (1). It leaves the range of still larger cubes open.
