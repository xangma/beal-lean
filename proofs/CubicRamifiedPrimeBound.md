# A cubic exponent bound from one prime of the selected term

[Record](../research/results/cubic-units.md#cubic-exponent-from-one-ramified-prime) · [Checks](../scripts/verify_cubic_norm_exclusion.py) · [Sharper moving family](CubicNormExclusion.md)

## Statement

Take positive pairwise coprime integers $N,V,Z>1$ with $V^3-\varepsilon N=\delta Z^m$, either sign in both positions and $m\ge5$ prime. Choose **any** prime $q\mid N$ with $3\nmid v_q(N)$. This requires $N$ noncubic. Set
$$
 F=\mathbb Q(\sqrt[3]N),\quad
 H=\tfrac13\log\max(N,V^3),\quad X=\tfrac13\log N,\quad
 \lambda=\frac{v_q(N)\log q}{\log N}.
$$
Assume $3\nmid Z$ and $m$ does not divide the class number of $F$. Let $g$ be any norm-one unit generating the ordinary units of $F$ modulo $m$th powers. A positive fundamental unit works, since $F$ has signature $(1,1)$ and $m$ is odd. Write $B=\max(1,h(g),\log q)$ in absolute logarithmic height and $T=10+\log m$. Then
$$
 \boxed{m\le 240000 B^2 T^2/\lambda.}                                  \tag{1}
$$
Moreover if $m>240000 B T^2/\lambda$ then $H\le40000 B^2 T^2/\lambda$.

For example, suppose $N=U^a$ with $U>1$ cube-free and $3\nmid a$. The field is $\mathbb Q(\sqrt[3]U)$ and the weight $\lambda=v_q(U)\log q/\log U$ is independent of $a$. Fixing $U$ and a positive fundamental unit gives an effective exponent cutoff on the $3\nmid Z$ branch, adding the prime divisors of the class number as possible exceptions. This applies even if the three terms are comparable. The [earlier fixed-field estimate](CubicUnitHeights.md) used a size deficit. Here the ramified prime measures part of the height even when that deficit is small.

## One identity at two places

For $m=5$ the first bound is automatic and the second hypothesis impossible. Hence take $m\ge7$. Write $\alpha=\varepsilon\sqrt[3]N$ and $f=V-\alpha$. Then $\mathrm N f=\delta Z^m$. At every prime dividing $Z$ the three conjugates have unit pair differences by primitivity and $3\nmid Z$. Exactly one has positive valuation, divisible by $m$. This gives an $m$th ideal power for $(f)$ in the splitting field and hence in $F$ by the quadratic norm. By the class and unit hypotheses $f=g^i c^m$ with $c\in F^\times$. Write $3i=t+mj$ with $|t|<m/2$ and put
$$
 W=f^3/(\delta Z^m)=g^t y^m,\qquad y=c^3g^j/(\delta Z).
$$
The [cubic norm factor](CubicNormFactor.md) has a nonzero valuation over $Z$ by the same factorization, so $y$ and $g$ are multiplicatively independent. Both are positive at the real place and have norm one. Since $W$ is the product of the ratios of $f$ to each other conjugate, integral projective coordinates give
$$
 h(y)\le A=2(H+\log2)/m+B/2\le 3H/m+B/2\le6BH/m .
$$
Here $H\ge(m-1)\log2/3\ge2\log2$ by $Z^m\le2e^{3H}$.

The two local quantities are $D=H-X$ at infinity and $v_q(W-1)$ at the unique place over $q$. Indeed the denominator of $v_q(\alpha)$ forces total ramification. With $\ell=\log q$ the identity $f^3-\delta Z^m=-3V\alpha f$ implies
$$
 v_q(W-1)\ell=v_q(3)\ell+\lambda X,\qquad
 \lambda H\le D+v_q(W-1)\ell .
$$
This includes $q=3$. At the chosen $q$, $g$ is a unit and $y$ is a local unit by the identity for $W$. Both reduce to cube roots of unity, since the three conjugates of each have the same reduction and their product is one.

## Bounds independent of the unknown phases

Suppose $t\ne0$. The two powers have exponents $|t|,m$ and logarithmic height parameters $B,A$. The field degree is three because the nontrivial norm-one unit $g$ is irrational. Thus
$$
 b'=\frac{|t|}{3A}+\frac{m}{3B}\le2m/(3B).
$$
For $D>4$, $0<|\log W|\le8e^{-D}$ as in the [real comparison](CubicNormExclusion.md#a-real-comparison-without-choosing-complex-phases). If the contributions $t\log g,m\log y$ have the same sign, then $|\log W|\ge|\log g|=3h(g)$. Here $g$ has two nonreal conjugates of modulus $g^{-1/2}$. Since $\mathrm N(1-g)$ is a nonzero integer, $|\log g|>1/10$ (otherwise $|1-g|<0.11$ and the other two factors have modulus less than $2.1$). This gives $D\le\log80$. For opposite signs invert bases as necessary. The parameters dominate $1/3$ and the absolute real logarithms divided by three. [Laurent's bound, Lemma 3.1](https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9) gives, including the small cases,
$$
 D\le 5+17.9\cdot3^4 BA T^2.
$$

At $q$, apply [Bugeaud–Laurent, Théorème 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4) to $(g^{\operatorname{sgn}(t)})^{|t|}-(y^{-1})^m$. Its valuation is that of $W-1$. The degree divided by the residue degree is three, both height parameters dominate $\ell/3$ and the common residue order is at most three. Since $\ell\le B$, the theorem's maximum of $\log b'+\log\ell+0.4$, $10\ell/3$ and $10$ is at most $T\max(1,\ell)$. Therefore
$$
 v_q(W-1)\ell
 \le24\cdot2\cdot3\cdot3^4 BA T^2\frac{\max(1,\ell)^2}{\ell^3}
 \le 24\cdot2\cdot3\cdot3^4\cdot3.1 BA T^2 .
$$
The last factor uses $(\log2)^{-3}<3.1$.

For $t=0$, $y\ne1$ reduces to one since its order divides both $3$ and $m$. When $q=m$, the depth of $y-1$ is at least $1/3>1/(q-1)$, and otherwise $m$ is a local unit. Thus
$$
 v_q(W-1)\ell\le3(A+\log2)+\ell .
$$
Also $D\le 5+3(A+\log2)$ by applying the real height inequality to $1-y$ when $D>4$ as in the linked proof.

In all cases $\lambda H\le40000 BA T^2$. Substituting $A\le6BH/m$ yields (1). Using $A\le3H/m+B/2$ instead and absorbing the first term for $m>240000BT^2/\lambda$ proves the second assertion.

The unit height can be large as the field varies. For general $N$ the weight of every ramified prime can be small. The argument does not remove the class hypothesis or handle $3\mid Z$, and does not bound all heights in (1).
