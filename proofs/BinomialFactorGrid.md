# Two factorizations of the same power and their common refinement

[Structure record](../research/results/binomial.md#independence-in-a-binomial-factor-grid) · [Local obstruction](../research/results/binomial.md#finite-logarithm-test-for-rectangles) · [Checks](../scripts/verify_binomial_grid.py) · [What a relation would give](BinomialGridHeight.md)

## The grid

Take distinct odd primes $r<s<p$ and nonzero pairwise coprime rational integers with
$$
 B^s-A^r=C^p,\qquad |A|,|B|,|C|>1 .
$$
Signs allow every placement. Set $n=rs$, $D=(r-1)(s-1)$, $X^s=A$, $Y^r=B$ with real roots, $z=X/Y$, $K=\mathbb Q(\mu_n,X,Y)$ and $M=K(\mu_p)$. Choose primitive roots $\omega,\eta$ of orders $r,s$. The $r$ rows and $s$ columns are indexed modulo the respective primes. Put
$$
 T_{ij}=\omega^i Y-\eta^j X,\qquad
 \prod_j T_{ij}=\omega^{is}Y^s-A,\qquad
 \prod_i T_{ij}=B-\eta^{jr}X^r.
$$
The total product is $C^p$. The two margins recover exactly the [two earlier orderings](RadicalOrientations.md#the-two-orderings-in-each-designated-characteristic). The extra test uses every rectangle
$$
 R_{ih;jl}=\frac{T_{ij}T_{hl}}{T_{il}T_{hj}},\qquad i\ne h,\ j\ne l .
$$
Call the test positive if **all** these ratios are $p$th powers in $K$. Passing to $M$ does not change it by norm descent. All classes below are multiplicative classes modulo $p$th powers, written additively.

## Independence when both radicals are irrational

For this section assume $A$ is not an $s$th power and $B$ is not an $r$th power. The grid classes split into three independent subspaces, each either zero or of the indicated full dimension.

| Generating elements | Full dimension |
|---|---:|
| Row products | $r-1$ |
| Column products | $s-1$ |
| Rectangle ratios | $D$ |

In particular **one** rectangle being a $p$th power suffices for the positive test here. If the rectangle space is nonzero, adjoining its roots gives degree $p^D$ even after adjoining all the margin roots to $M$.

Indeed each real radical generates a nonnormal field of its prime degree, so it cannot lie in the abelian field $\mathbb Q(\mu_n)$. Over that field their degrees are $s,r$ by the prime-order Kummer action and multiply by coprimality. The index action is the full product of the two affine groups. Translation comes from the two radicals and the multipliers are independent by the Chinese remainder theorem. The map from arrays over $\mathbb F_p$ to classes sending each coordinate to $[T_{ij}]$ is equivariant. The constants die by the total product. Taking row means, column means and the overall mean shows the other summands are row functions of sum zero, column functions of sum zero and arrays with every row and column sum zero. The last space is spanned by rectangles by subtracting off the first row and column.

Over an algebraic closure of $\mathbb F_p$ the translations have distinct simultaneous character lines. The multiplier orbits of the nonconstant lines have frequency supports respectively $(a,0)$, $(0,b)$ and $(a,b)$ with $a,b$ nonzero. A stable kernel is a sum of whole orbits. Each nonzero rectangle vector therefore generates the third summand. This proves the assertions over $K$ and hence $M$. The degree claim follows by [Kummer theory](https://stacks.math.columbia.edu/tag/09I6), or by noting that a proper multiplier subgroup fixes a nontrivial monomial.

**Consequence for counting primes.** If all three spaces are nonzero, over $M$ the ratios $T_{ij}/T_{00}$ give $n-1$ independent classes, since $p\nmid n$. Above a single place over $q\mid AB$, $q\ne p$, their roots realize every normalized list exactly once. Indeed when $q\mid A$ the ratios reduce to $\omega^i$, and when $q\mid B$ they reduce to $\eta^j$. These are $p$th powers in $\mu_n$ and lift by simple roots, as in [the single-ordering calculation](FullPhaseFibres.md). After normalizing by the roots of these constants, a list is an array over $\mathbb F_p$ modulo a constant. Its row and column sums modulo constants describe the two margin lists. Fixing **both** lists leaves precisely $p^D$ choices, covering every rectangle pattern (the $D$ differences against row and column zero). Thus even conditioned on both margins the presence of all patterns does not force more rational primes.

## A local test independent of irreducibility

Assume the rectangle test is positive. Then
$$
 p\mid A\ \Longrightarrow\ v_p(A)\ge s+1,\qquad
 p\mid B\ \Longrightarrow\ v_p(B)\ge r+1 .                             \tag{1}
$$
For example if $p\mid A$, at a place over $p$ all entries are units and $v_p(R_{ih;jl}-1)=v_p(A)/s$, since the numerator of the difference is a signed product of $XY$ with two root-of-unity differences. The ramification index divides $s$ as the roots of unity and the radical of $B$ are unramified there. A $p$th root reduces to one and the linear binomial term dominates since $1/s>1/(p-1)$. This gives (1), and the other case interchanges the roles.

Now suppose $p\nmid AB$, **allowing $p\mid C$**. Put
$$
 w=A^r/B^s\bmod p,\quad p=hn+t,\quad 0<t<n,\qquad
 I=\{1\le a<n:\gcd(a(a-t),n)=1\}.
$$
A necessary condition is
$$
 \boxed{\sum_{\substack{j\ge0\\ a+jn<p}}\frac{w^j}{a+jn}=0
              \quad\text{for every }a\in I} .                          \tag{2}
$$
Here the sum runs over integers $j\ge0$ with $a+jn<p$. In particular
$$
 \#\{a\in I:a<t\}\le h,\qquad \#\{a\in I:a>t\}\le h-1,\qquad
 (r-2)(s-2)\le2h-1.                                                     \tag{3}
$$

### Frobenius calculation

Fix a completion of $K$ over $p$, unramified since $p\nmid nAB$. For an element $u$ of valuation divisible by $p$, remove that valuation by multiplying by a power of $p^p$ to obtain a unit $u_0$. Write
$$
 L(u)=\frac{\phi(u_0)/u_0^p-1}{p}\bmod p
$$
with $\phi$ arithmetic Frobenius. This is additive on products and kills $p$th powers. For $Z=\eta^j\omega^{-i}z$ put $g_{ij}=1-Z$. At most one $g_{ij}$ is a nonunit, since the reductions of the $Z$ are distinct. Its valuation would be a multiple of $p$ by the total product. The rectangle relations, unchanged by dividing each row by $\omega^iY$, give $L(g_{ij})=u_i+v_j$ in the residue field.

We have $\phi(Z)=(1+p\lambda)Z^p$ with $\lambda$ integral independent of $i,j$. For units, expanding $\phi(g_{ij})-g_{ij}^p$ modulo $p^2$ gives
$$
 \sum_{a=1}^{p-1} Z^a/a-\lambda Z^p
       =(1-Z^p)(u_i+v_j)\pmod p .
$$
At the possible nonunit both original terms are zero modulo $p^2$ and $1-Z^p$ vanishes modulo $p$, so the identity still holds. This adapts the [one-variable finite logarithm](PowerRadicals.md#an-integral-polynomial-test).

As a function on the $n$ roots of $Z^n=w$, a row function uses only powers divisible by $s$ and a column function only powers divisible by $r$, by interpolation in $Z^s$ and $Z^r$. Multiplying by $1-Z^p$ adds the same frequencies shifted by $t$. The term $\lambda Z^p$ is also on that support. Reducing the left sum modulo $Z^n-w$ now proves (2) by uniqueness of the interpolating polynomial.

### Counting the excluded indices

If $h=0$ and $(r,s)\ne(3,5)$, there is an index $1\le a<p$ in $I$. In fact at most $2\lfloor(p-1)/r\rfloor+2\lfloor(p-1)/s\rfloor<p-1$ indices are lost by requiring $a,p-a$ to be prime to $rs$. The corresponding sum is $1/a$, impossible. For $(r,s)=(3,5)$ use $a=4,2$ at $p=11,13$ respectively. At $p=7$ the missing frequencies alone do not suffice. Write $H_j$ for the coefficients of $u_i+v_j$ as a polynomial of degree below 15 in $Z$ (using the subscript for the degree). Both $H_1$ and $H_2$ vanish. The coefficient at degree 9 in $(1-Z^7)H$ gives $H_9-H_2=0$, while the coefficient at degree 1 gives $1=H_1-w H_9$, a contradiction.

Thus $h\ge1$. For $a<t$ the sum in (2) is the value at $a$ of $\sum_{j=0}^h w^j/(T+jn)$, and for $a>t$ the upper index is $h-1$. After clearing denominators the numerator has degree at most the upper index and is nonzero at zero, as all nonzero $jn$ in that range are prime to $p$. No test point is a pole. Counting roots and using $|I|=(r-2)(s-2)$ proves (3).

## Finite consequence

For **every** triple of odd primes $r<s<p\le3000$ the test is negative when $p\nmid AB$. After (3), the [exact replay](../scripts/verify_binomial_grid.py) takes the polynomial gcd of the sums in (2) for the 3,654 remaining signatures and checks for nonzero roots in $\mathbb F_p$. None survives. Thus in that range a positive test requires $p^{s+1}\mid A$ or $p^{r+1}\mid B$.

The obstruction rules out a relation. The original equality remains open. With both ordinary ratio roots missing and both radicals irrational it gives the complete independence above. In the opposite direction, [the cross-ratio bound and prime count](BinomialGridHeight.md) use a positive test even when the ordinary roots are missing.
