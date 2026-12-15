# Counting units with the exact inverse trace

[Research record](../research/results/traces.md#inverse-trace-on-the-relative-unit-group) · [Fixed-field controls](TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) · [Height question](../research/results/abc.md#uniform-height-for-binomial-difference-units)

## A count in every relative unit group

Let $J/K$ be any number field extension of degree $m\ge2$. Fix a finite set $S_K$ of places including infinity and take all places $S_J$ above them. Write $s_E=|S_E|$. For $c\in K^\times$ and $n\in K^\times$, the number of $S_J$-units $z$ satisfying
$$
 N_{J/K}z=n,\qquad \operatorname{Tr}_{J/K}(z^{-1})=c
$$
is at most
$$
 B(m,r)=\exp\big((6m)^{3m}(r+1)\big),\qquad r=s_J-s_K.
$$
If all finite valuations are fixed we can instead use the difference of the numbers of infinite places. More generally, inside any one coset of a multiplicative subgroup of rank $r'$ in $J^\times$, the trace alone gives $B(m,r')$.

**Proof.** Write $\sigma_1,\ldots,\sigma_m$ for the embeddings over $K$ into a normal closure. No nonempty subsum of $\sum_i \sigma_i(z^{-1})=c$ can vanish. Averaging the subsum indexed by $I$ over the Galois group gives $|I|c/m$ by transitivity.

In a coset write $z=z_0 v$. The tuples $(\sigma_i(v^{-1}))_i$ form a group of the same rank as the group of $v$ by injectivity. Apply [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) with coefficients $\sigma_i(z_0^{-1})/c$. Every solution is nondegenerate by the averaging argument. This proves the coset assertion.

If a solution exists use it as $z_0$. The quotient of any other solution by it is in the norm kernel. The norm image contains the $m$th powers of the $S_K$-units, so the [unit rank formula](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=9) gives rank $(s_J-1)-(s_K-1)$ for the kernel. With fixed finite valuations the quotient is an ordinary unit and the same argument uses just infinity.

## Application to the trace unit

On the [missing-root branch](TraceUnitHeight.md#the-degree-m-field), $x^m=A$, $[K(x):K]=m$, $J=K(x)$, $C=1/(1-A)$ and $u^{-1}=C(1-x)^m$. Its conjugates replace $x$ by $\xi^i x$. The sum kills the intermediate powers and equals $m C(1-A)=m$ since $m$ is odd. The norm is one. Take $S_K$ above infinity and $kU$. The theorem bounds the entire set of possible units with these two identities in this field. Even as the fields vary, $r\le (m-1)s_K$ and $s_K\le k^2(2+\omega(U))$ for reduced $k$.

In the control $17^3+2^7=71^2$, the fixed finite valuations leave rank $21-3=18$. Thus all directions together supply at most $B(7,18)$ different units with the correct trace and norm. The square is outside the Beal hypotheses. The [one-dimensional bound](InverseTraceLine.md) is much smaller on each individual line.

This argument counts units per field. It gives no numerical height for the last unit. The [comparison between distinct triples](BinomialHeightGap.md) uses the factor ratio itself and an existing height ceiling to obtain a count across fields.
