# Three applications of Siegel bound the largest exponent

[Record](../research/results/abc.md#coupled-siegel-exponent-bounds) · [Lean](../lean/CoupledSiegel.lean) · [Binomial units](MordellUnits.md)

Let $X+Y=H$ be a primitive sum of powers of integer bases greater than one. Sort the three reduced labels (4 or odd primes) as $r\le s\le u$, independently of the order in the sum. Write $h=\log H$, $C=3^{2^{420}}$, $E=2^{55}$. Then, using the Siegel part of [project 06, EffectiveMordellSharp.AllDegrees](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB),
$$
                  r\le5C,\qquad s\le20C^3,\qquad u\le400C^6.
$$
This argument is independent of rational abc. There is no input on prime support, radical concentration or a missing root. The assumption on the labels limits the number of potentially wild rational primes. Repeated labels are allowed.

For a number field $L$ of degree $n$ write $d(L)=\log|\Delta_L|/n$. For $a,1-a$ units away from places above a positive integer $D$, [the cubic argument](MordellUnits.md#a-genus-zero-application) gives the absolute logarithmic height bound
$$
                 h(a)\le C\big(\log\operatorname{rad}D+d(L)+(1+\log n)^E\big).
$$
We use the same curve three times. Since the bases are at least two, $u\le2h$. A base with label $p$ costs at most $h/p$ in logarithmic radical.

## Which primes remain at each step?

1. In $\mathbb Q$ take $a=X/H$. Primitivity gives $h(a)=h$. Both units use only primes of the three bases. Thus
   $$h\le C(3h/r+1).$$

2. Write the equation in the form $V^r-\varepsilon N=\delta Z^u$, with $N$ the term of label $s$ and signs $\varepsilon,\delta\in\{1,-1\}$. Set $\alpha^r=\varepsilon N$, take $\zeta$ primitive of order $r$, and put
   $$
              a=\frac{V-\zeta\alpha}{V-\alpha},\qquad L=\mathbb Q(\zeta,\alpha).
   $$
   The product of the $r$ binomials is $\delta Z^u$. Thus outside $rNZ$ the factors, $\alpha$ and $1-\zeta$ are units, as are $a,1-a$. The field has degree at most $r^2$ and is unramified off $rN$, with wild ramification possible only at the unique prime dividing $r$. By the [local different bound](BinomialUnitHeight.md#the-field-used-for-the-estimate), $d(L)\le h/s+3\log r$. Since $V/\alpha=(a-\zeta)/(a-1)$, the projective triangle inequality and coprimality give
   $$
    h\le\log 2+\log\max(V^r,N)=\log 2+r h(V/\alpha)
       \le 2r+r h(a).
   $$
   In particular
   $$h\le2r+rC(3h/s+4\log r+(1+2\log r)^E).$$

3. Now write $V^r-\varepsilon N=\delta Z^s$ with $N$ the term of label $u$. Use the same binomial ratio as in step 2 for these new terms, take an $s$th root $x$ of it, and let $\xi$ be primitive of order $s$. Set
   $$
     a=(x-\xi)/(1-\xi x),\qquad L=\mathbb Q(\zeta,\alpha,x,\xi).
   $$
   By the [two-unit and ramification calculation for $B$](MordellUnits.md#a-genus-zero-application), we may take $D=rsN$. In particular $Z$ drops out because its order in the product of the binomials is a multiple of $s$. We have $n\le(rs)^2$ and $d(L)\le h/u+5\log(rs)$, allowing two wild primes. Inverting the two transforms gives
   $$
     h\le\log 2+r(\log 2+s(\log 2+h(a))).
   $$
   Hence
   $$h\le3rs+rsC(2h/u+6\log(rs)+(1+2\log(rs))^E).$$

## Eliminating the common height

For $1\le q\le C^5$ we have $\log q\le2^{424}$ and
$$
 6\log q+(1+2\log q)^E\le 2^{426E+1}\le C.
$$
Multiply the first inequality by $r$ and use $r\le2h$ to get $r\le5C$. For either later inequality it now suffices to use
$$
   h\le3q+qC(3h/p+C),\qquad p\le2h
       \quad\Longrightarrow\quad p\le4qC^2.
$$
Indeed $hp\le hq(6+3C+2C^2)$. First take $(q,p)=(r,s)$, giving $s\le20C^3$. This ensures $rs\le100C^4\le C^5$, so the second use at $(rs,u)$ gives $u\le400C^6$.

## What remains for height

The cancellation removes $h$ from the conclusion. It gives no upper bound on the bases at a fixed signature. A separate way to supply one for a hyperbolic signature is to use the [marked cover of degree $d$](LiftedPointHeight.md) over $K$ with function $t=X/H$. Choose a primitive generator $y$ for $K(\mathcal X)/K(t)$ and multiply it by a nonzero polynomial in $t$ to make it integral over $K[t]$. Its monic minimal polynomial $G(t,Y)$ then has coefficients in $K[t]$, and $y$ has no pole over any finite $t$. The model is geometrically irreducible by geometric connectedness of the smooth cover and has the same function field after extension to the algebraic numbers. The genus is at least two. Thus the model meets `HasLargeHeight` in the [project 06 statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/logs/EffectiveMordellSharp.lean).

Let $\delta$ be the total degree and $B_G$ the maximum absolute logarithmic height of any coefficient of this bivariate polynomial. For the lifted point the field $K(P)$ has degree at most $d^3$ and is unramified outside $2d$. The Mordell part therefore gives
$$
 h\le\delta^{2^{420}}\big(B_G+\log\operatorname{rad}(2d)
       +3\omega(2d)\log d+(1+3\log d)^E\big)
$$
where $\omega$ counts distinct primes. The model and the right side can be fixed before choosing the bases. Even the factor $\delta^{2^{420}}$ for $\delta\ge2$ exceeds the [direct rational upper bound on $\log H$](AbcVanishing.md). No plane models have been enumerated here.

Run `lake build CoupledSiegel`. The local theorem `exponentBounds` proves the bounds from the three displayed estimates, including the field overhead. The number-field arguments, the external Siegel and Mordell inputs and the model observation are written deductions.
