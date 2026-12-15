# A height gap for two binomial ratios

[Research record](../research/results/binomial.md#height-gap-for-two-binomial-ratios) · [Signed height bounds](LeastBasePrime.md#the-cost-of-the-other-exponent) · [Height question](../research/results/abc.md#uniform-height-for-binomial-difference-units)

## Count with one prescribed prime support

Let $T$ be a finite nonempty set of rational primes, $s=|T|$, $D=\prod_{\ell\in T}\ell$, $d=\log D$. Take **any integers** $3\le k\le m$. Count positive triples $(N,V,Z)$ of pairwise coprime integers greater than one satisfying
$$
 \operatorname{rad}N\mid D,\qquad V^k-\varepsilon N=\delta Z^m,
 \qquad (\varepsilon,\delta)\in\{(+,-),(+,+),(-,+)\}.
$$
In particular $N$ need not be a power. Write $H=\max(N,V^k,Z^m)$.

**Theorem.** The number across all three placements is at most
$$
 (Dkm)^{64 k^2}.
$$
At fixed $k$, even summing over all integers $m\ge k$ gives at most $D^{100000 k^4}$ triples counted with the label $m$. Different representations of $N$ are counted once for each $(k,m)$. These estimates include both outcomes of the root test in the height problem.

Here is the separation behind the count. Put $h_*=\log\max(N,V^k)/k$. We give an explicit partition below. Within each part, distinct triples with $8\log(128m)\le h_{*,1}\le h_{*,2}$ satisfy
$$
 h_{*,2}\ge (3m/4-1)h_{*,1}.                                      \tag{1}
$$
The factor is at least $5/4$. This part uses no prior height bound.

## Binomial classes

Fix the signs. Write $N=W B^k$ by taking remainders of the prime depths modulo $k$. This gives at most $k^s$ choices of $W$. Fix one such $W$, choose $\alpha_0^k=\varepsilon W$ and a primitive $k$th root $\zeta$. Put
$$
 K=\mathbb Q(\zeta,\alpha_0),\quad b=[K:\mathbb Q]\le k^2,\quad
 \alpha=B\alpha_0,\quad w=V/\alpha,\quad
 F_i=V-\zeta^i\alpha,\qquad A=\frac{F_1}{F_0}=\frac{w-\zeta}{w-1}.
$$
Use absolute logarithmic heights, and absolute values extending those on $\mathbb Q$. The reduced fraction $w^k=V^k/(\varepsilon N)$ gives $h(w)=h_*$ and determines the triple. The fractional linear map is invertible, and $h(A)\le h_*+\log2$ by applying the triangle inequality in projective coordinates.

Outside the primes over $k$ every valuation of $A$ is divisible by $m$. At a prime over $N$ all factors are units. Elsewhere away from $k$ at most one factor vanishes in the residue field, and their product is $\delta Z^m$. This uses the full companion power, even at primes dividing $m$.

There are at most $2b$ primes over $k$. Indeed if $\ell^a\Vert k$ and a place over $\ell$ has ramification index $e$ and residue degree $f$, then $e\ge\varphi(\ell^a)\ge a$ by the Eisenstein polynomial $\Phi_{\ell^a}(1+X)$, and $k/\ell^a$ divides $\ell^f-1$ by reduction of the prime-to-$\ell$ roots. Thus $\log k\le(a+f)\log\ell\le2ef\log\ell$. Sum over the places and use $\sum_{v\mid\ell}e_v f_v=b$.

Consequently the number of classes of $A$ in $K^\times/K^{\times m}$ is at most
$$
 m^{3b}h_K,\qquad h_K\le 8^b(Dk^3)^b,                               \tag{2}
$$
where $h_K$ is the ideal class number. First record the valuations modulo $m$ over $k$. With these fixed the quotient by one representative has ideal $\mathfrak a^m$ for a fractional ideal $\mathfrak a$. Record its class. Equal ideal classes then leave only a unit modulo $m$th powers, with at most $m^b$ choices by Dirichlet's theorem and cyclicity of the roots of unity.

For the second bound, $K$ is Galois, unramified outside $kD$ by separable reduction and tame away from $k$ since the cyclotomic part is unramified there and adjoining $\alpha_0$ has relative degree dividing $k$. The [local different estimate](BinomialUnitHeight.md#the-field-used-for-the-estimate) gives $\log|\Delta_K|\le b\log(kD)+b\log b$. Indeed each ramification index divides $b$ by normality, so the extra terms together cost at most $b\sum_{\ell\mid k}v_\ell(b)\log\ell$. By [Minkowski's bound](https://math.berkeley.edu/~apaulin/NumberTheoryNotes.pdf#page=25) each ideal class has an integral representative of norm at most $2^b\sqrt{|\Delta_K|}$. The number of ideals of norm at most $X$ is at most $X^2\zeta_K(2)\le X^2 2^b$ by the Euler product. This proves (2).

## Local comparisons within a class

In a fixed class choose one representative $A_0$ and, for every candidate, choose $q\in K^\times$ with $q^m=A/A_0$. For two candidates put $y=q_1/q_2$. Distinct triples imply $y\ne1$. In particular
$$
 m h(y)\le h_{*,1}+h_{*,2}+2\log2.                                  \tag{3}
$$
We next group the candidates so that when both $w_i$ are large locally, $y$ is close to **one** at that place.

At each place $v$ over $\ell\in T$, consider those candidates with $|w|_v>1$. Then $|A|_v=1$ and $|A-1|_v\le |w|_v^{-1}$. Choose one of their $q$ values as $q_v$ if any exist. Record the unit $q/q_v$ modulo $\mathfrak p_v^{1+\operatorname{ord}_v(m)}$ with integral valuation. Assign an arbitrary existing label to the other candidates, or a single dummy label if the first set was empty. The product of the numbers of labels over all such places is at most
$$
 \prod_{\ell\in T}\prod_{v\mid\ell}(\ell^{f_v})^{1+e_v v_\ell(m)}
 \le D^b m^b.
$$
For matching labels and $R=\min_i|w_i|_v>1$, we have $|y-1|_v<|m|_v$. In the binomial expansion of $y^m-1$ the linear term then strictly dominates. Thus
$$
 |m|_v |y-1|_v=|A_1/A_2-1|_v\le 1/R.                              \tag{4}
$$

At each infinite place fix one embedding and record the argument of $q$ in one of $2m$ equal half-open sectors. For matching labels $|\arg y|<\pi/m$. If $R=\min_i|w_i|_v\ge16$ then $|A_i-1|_v\le2/(R-1)$ and $|y^m-1|_v\le4/(R-3)\le8/R$. The principal logarithm satisfies $|m\log y|=|\log(y^m)|\le16/R$ by its series and the sector condition. Exponentiating gives $|y-1|_v\le32/R$.

## Recovering the height gap

At each $p$ in $T\cup\{\infty\}$ put $L_p=\log^+|w|_v$ at any $v\mid p$. It is independent of the choice because $w^k$ is rational. These $s+1$ numbers sum to $h_*$ since $w$ is integral elsewhere. As the last label record the vector
$$
 \left(\left\lfloor 8(s+1)L_p/h_*\right\rfloor\right)_p .
$$
Its entries sum to at most $8(s+1)$, so there are at most $\binom{9(s+1)}{s+1}\le2^{9(s+1)}$ vectors by stars and bars. The sum of the rounded-down proportions is at least $7/8$. Thus matching vectors with $h_{*,1}\le h_{*,2}$ give $\sum_p\min_i L_{p,i}\ge7 h_{*,1}/8$.

Compute the height of $1/(y-1)$ using the local bounds. At infinity a loss $\log32$ covers also $R<16$. At finite places with $R\le1$ the minimum contribution requested is zero. The local weights over each rational place sum to one, so (4) costs at most $\log m$ in total. Hence
$$
 \tfrac78 h_{*,1}-\log(32m)\le h(y-1)\le h(y)+\log2.
$$
Combining with (3) yields $h_{*,2}\ge(7m/8-1)h_{*,1}-m\log(64m)-2\log2$, which gives (1) at the stated threshold.

## Summing the parts

The [signed superelliptic estimates (3) and (4)](LeastBasePrime.md#the-cost-of-the-other-exponent) give
$$
 \log m\le680k^2d,\qquad \log\log H\le56m^3 k^4d.
$$
To see why arbitrary $N$ is allowed, use the actual support of $N$ in that proof with $N=WB^k$, argument $V/B$, polynomial $\delta(X^k-\varepsilon W)$ and multiplier $B^{-k}$. The polynomial has $k$ simple roots, the multiplier has $S$-norm one and $Z>1$ is a nonunit outside the support. The estimates there use only these facts, $W\le(\operatorname{rad}N)^{k-1}$ and $H\le(1+W)\max(V,B)^k$. Enlarging $d$ to $\log D$ weakens the bounds.

Below the threshold, $N,V^k<(128m)^{8k}$, giving at most $(128m)^{16k}$ pairs per sign choice. Above it each part has at most $1+300m^3 k^4d$ candidates by (1), $h_*\le\log H$ and $56/\log(5/4)<300$. Thus a bound for the total is
$$
 3\left((128m)^{16k}
 + k^s (8Dk^3 m^3)^{k^2} (2D m^2)^{k^2}
 2^{9(s+1)} (1+300m^3 k^4d)\right).
$$
For $X=Dkm\ge18$, use $128m\le X^3$, $k^s\le X^{2k}$ since $s\le2d$, $8Dk^3m^3\le X^4$, $2Dm^2\le X^2$, $2^{9(s+1)}\le X^{18}$ and $1+300m^3k^4d\le X^7$. These imply the first bound. Finally $\log X\le1361 k^2d$ and there are at most $\exp(680 k^2d)$ possible $m$, proving the second.

The gap uses two distinct candidates in one part. It leaves an isolated large candidate untouched, including the first one in every part. The ceiling used to count successive candidates still depends polynomially on $m$ in the double logarithm. The sharper height question remains open.
