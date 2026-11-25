# A conditional generation certificate for the strict ideal quotient

Assume the Riemann hypothesis for the Hecke $L$-functions of nontrivial characters of $Q$, viewed as ordinary ideal class characters of the degree-54 field $E$. The 416 prime ideals of norm at most 3,500 in the existing relation export generate $Q$. The incidence relations alone have rank 110 on these columns. The principal ideals raise the supported rank to 113. The 534-column factor base of norm at most 4,314 therefore also generates $Q$ under this hypothesis. [Principal ideal relations](StrictClasses19.md#principal-ideal-relations)

To prove generation, suppose a nontrivial quadratic character $\chi$ of $Q$ splits at the selected primes. It splits above $2,3,5,19$ and at the real places by definition. Put $T=20000$ and $F(x)=\max(1-|x|/\log T,0)$. For $n=54,r_1=6,D=2^{72}3^{24}5^{27}19^{44}$, Weil’s explicit formula and the Riemann hypothesis for $L(s,\chi)$ give

$$
\sum_{N\mathfrak p^j<T}\frac{\chi(\mathfrak p)^j\log N\mathfrak p}{(N\mathfrak p)^{j/2}}F(j\log N\mathfrak p)
\ \le\ \tfrac12\log D-1.9n-0.785r_1+
  \frac{2.468n+1.832r_1}{\log T}<31.898705.
$$

Indeed $\chi$ has no pole term, and the triangular function has nonnegative Fourier transform on the critical line. The decimal constants bound the two archimedean integrals from above. This argument requires the signed prime sum in equation (3) of Belabas, Diaz y Diaz and Friedman, with the archimedean bound from their proof of Corollary 2.2. [Small generators of the ideal class group](https://www.math.u-bordeaux.fr/~kbelabas/research/OnBach.pdf)

At a place of $K$ outside the four exceptional rational primes, let $g$ denote Frobenius on the 27 singular vectors. The character comes from an unramified $W$-cocycle, with Frobenius value $a$. On a $g$-orbit $C$ its value at the corresponding prime of $E$ is
$$(-1)^{\langle a,\sum_{s\in C}s\rangle}.$$
This follows by evaluating the cocycle on $g^{|C|}$ and using the equivariant pairing embedding of $W$ into the permutation module. The verifier allows every $g$ in the certified order-1,296 spread stabilizer and every linear form on $W$. It combines two such lists independently at split rational primes and doubles the residue degrees at inert ones. It retains every possibility compatible with the factorization of the compact integral equation. At an unramified rational prime, a residue factor of multiplicity two and degree $d$ allows either two primes of degree $d$ or one of degree $2d$. These are all cases encountered.

For each rational prime the verifier takes the smallest possible signed contribution consistent with the selected split primes. Outward rounding gives a global lower bound of $39994610377/1250000000=31.9956883016$, a contradiction. The local minimization allows independent choices at different places and makes no assumption that the full spread stabilizer is the actual Galois image.

Run `uv run --python 3.12 verify_class_relations19.py --output /tmp/relations19.json` and then `uv run --python 3.12 verify_class_generators19.py /tmp/relations19.json`. The generator proof certifies the quotient under the stated hypothesis. An unconditional class-group calculation and the Selmer rank calculation remain open.
