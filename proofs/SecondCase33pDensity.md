# Density-one exclusion of the second case of $a^3+b^3=c^p$

Can the prime exponent $p\ge17$ divide one of the two cube bases? [Freitas, Theorem 3](https://arxiv.org/abs/1601.06361) already rules out every solution for $p\equiv2\bmod3$. For $p\equiv1\bmod3$, the condition $p\mid ab$ gives a test on a single fixed curve. Writing $a_p$ for its Frobenius trace, one must have $p=(a_p/2)^2+3y^2$ for some integer $y$. The density argument below shows how rarely this can happen, while the scan through $10{,}000$ measures what the test detects in a finite range.

The [companion argument](SecondCaseCDensity.md) treats $p\mid c$. For comparison, [Jaswal’s preprint](https://manvirjaswal.github.io/papers/x3-y3-zn/jaswal-x3y3zn.pdf) addresses the equation without the divisibility condition. The trace calculation here is independent of that broader claim.

Let $p\ge17$ be prime and let $(a,b,c)\in\mathbb Z^3$ be any nontrivial primitive integer solution ($abc\ne0$, $\gcd(a,b,c)=1$) to $a^3+b^3=c^p$. (Every primitive positive Beal equality with two cubes $A^3,B^3$ and a third prime power $C^p$ reduces to this form in every placement by absorbing signs into the cube bases and $c$.) [Second-case densities for $(2,3,p)$](SecondCase23pDensity.md) · [Research record](../research/results/signatures.md#second-case-density-one-for-two-cubes)

**Theorem.** Across primes $p\ge17$ (at every height and every prime support away from $p$):
1. **Good-reduction trace equation on `24a4`:** Whenever $p\equiv1\pmod3$ and $p\mid ab$ ($p\nmid c$), both the $-3$-twisted Kraus Frey curve $E=E_{a,b}^{(-3)}$ and the comparison curve $W=\texttt{24a4}:Y^2=X^3-X^2+X$ have good reduction at $p$ and satisfy exact Frobenius trace equality $a_p(E)=a_p(\texttt{24a4})$. Moreover $a_p(\texttt{24a4})$ is even and satisfies
   $$
   p=\left(\frac{a_p(\texttt{24a4})}{2}\right)^2+3y^2
   $$
   for some $y\in\mathbb Z\setminus\{0\}$ (equivalently $4p-a_p(\texttt{24a4})^2=3(2y)^2$).
2. **Natural density $1$ exclusion:** Combining with Freitas's exclusion of all primes $p\equiv2\pmod3$ ($p\ge17$) and the Serre–Chebotarev lemma on the non-CM curve $\texttt{24a4}$ ($j=2048/3$), the second case $p\mid ab$ of $a^3+b^3=c^p$ has **no nontrivial primitive solutions on a set of primes of natural density $1$**.
3. **Application to Beal's two-cube total-failure branch:** In the remaining two-cube subcase $U=A^3$, $E=B^3$, $S=C_0^{2q}$ of [WieferichTotalFailure](WieferichTotalFailure.md#structural-collapse-below-134times1016-and-bounded-label-range) ($q>6.7\times10^{15}$, where total failure forces $q\mid A$), any surviving exponent $q$ must satisfy both $2^{q-1}\equiv1\pmod{q^2}$ and $q=(a_q(\texttt{24a4})/2)^2+3y^2$ ($q\equiv1\pmod3$).
4. **Finite verification ($17\le p\le10\,000$):** Among all $1223$ primes in $[17,10\,000]$, Freitas excludes all $614$ primes $p\equiv2\pmod3$, and $a_p(\texttt{24a4})$ fails $p=(a_p/2)^2+3y^2$ on $588/609$ primes $p\equiv1\pmod3$ ($96.55\%$), excluding $1202/1223$ ($98.28\%$) directly without invoking Chen–Siksek Theorem 2. [Exact Python scan](../scripts/verify_second_case_33p_density.py)

## Good-reduction trace equation on `24a4`

By Freitas (2016, Theorem 3), $a^3+b^3=c^p$ has no nontrivial primitive solutions for any prime $p\ge17$ with $p\equiv2\pmod3$. Assume therefore $p\equiv1\pmod3$ and $p\mid ab$. Primitivity ensures $p\nmid c$.

For $p\ge17$, Kraus (1998) and Freitas (2016, Section 2) attach to $(a,b,c)$ the Frey curve
$$
E_{a,b}:Y^2=X^3+3abX+b^3-a^3,\qquad \Delta(E_{a,b})=-2^4\cdot3^3\cdot(a^3+b^3)^2=-2^4\cdot3^3\cdot c^{2p},
$$
whose quadratic twist by $-3$,
$$
E=E_{a,b}^{(-3)}:Y^2=X^3+27abX-27(b^3-a^3),\qquad \Delta(E)=-2^4\cdot3^9\cdot c^{2p},
$$
satisfies $E[p]\cong W[p]$ as $G_{\mathbb Q}$-modules, where $W=\texttt{24a4}:Y^2=X^3-X^2+X$ has invariants $c_4(W)=-32$, $\Delta(W)=-48=-2^4\cdot3$, and $j_W=2048/3\notin\mathbb Z$. [Discriminant and `24a4` invariants](../lean/SecondCase33pDensity.lean) · [Freitas 2016, §2 and Theorem 3](https://arxiv.org/pdf/1601.06361#page=2)

Because $p\ge17$ and $p\nmid c$, both $E$ and $W$ have **good reduction at $p$**. By Serre (1972, Propositions 11–12) and Hasse's bound ($|a_p|\le2\sqrt p$, giving $4\sqrt p<p$ for $p\ge17$), $E[p]\cong W[p]$ over $G_{\mathbb Q_p}$ forces exact integer equality $a_p(E)=a_p(W)$. [Trace equality proof](WitnessThrough3510.md) · [Serre 1972](https://doi.org/10.1007/BF01405086)

Since $p\mid ab$, reducing $E$ modulo $p$ eliminates the linear term $27abX\equiv0\pmod p$ and sets $-27(b^3-a^3)\equiv u^3\pmod p$, where $u=-3b\in\mathbb F_p^\times$ when $p\mid a$ and $u=3a\in\mathbb F_p^\times$ when $p\mid b$. [Modulo-$p$ cube reduction](../lean/SecondCase33pDensity.lean) Thus $E\bmod p:Y^2=X^3+u^3$ has $j\equiv0\pmod p$. Since $p\equiv1\pmod3$:
1. $E\bmod p$ is ordinary with $\operatorname{End}_{\mathbb F_p}(E\bmod p)\cong\mathbb Z[\omega]$, so $4p-a_p(E)^2=3y_0^2$ for some $y_0\in\mathbb Z\setminus\{0\}$ (as proved in [SecondCase23pDensity](SecondCase23pDensity.md#cm-trace-fields-and-ordinary-versus-supersingular-separation)).
2. Because $X^2-X+1$ has discriminant $-3$, which is a nonzero square modulo $p\equiv1\pmod3$, $W=\texttt{24a4}:Y^2=X(X^2-X+1)$ has full $\mathbb F_p$-rational $2$-torsion (equivalently $Y^2=X^3+u^3$ splits modulo $p$ into three roots). Hence $4\mid\#W(\mathbb F_p)=p+1-a_p(W)$, forcing $a_p(W)$ to be **even** and hence $4p-a_p(W)^2=3y_0^2$ to reduce to $p=(a_p(W)/2)^2+3y^2$ with $y=y_0/2\in\mathbb Z\setminus\{0\}$. [Even-trace norm reduction](../lean/SecondCase33pDensity.lean)

## Natural density one via Serre–Chebotarev

Since $j_W=2048/3\notin\mathbb Z$, $W=\texttt{24a4}$ has **no complex multiplication**. Applying the Serre–Chebotarev lemma of [SecondCase23pDensity](SecondCase23pDensity.md#zero-density-for-fixed-frobenius-fields-and-supersingularity) directly to $E'=W$ and $d_0=3$ (where $G=\mathrm{GL}_2(\mathbb F_\ell)$ has trace-norm fraction $\le5/8$ for every prime $\ell\ge5$ and Serre's Open Image Theorem gives surjectivity onto finite products) proves that
$$
\mathcal S(\texttt{24a4},3)=\{p\ge17\text{ prime}:4p-a_p(\texttt{24a4})^2=3y_0^2\text{ for some }y_0\in\mathbb Z\}
$$
has **natural density $0$** in the primes. Because every prime $p\ge17$ with $p\equiv2\pmod3$ is excluded by Freitas (2016) and every prime $p\ge17$ with $p\equiv1\pmod3$ outside $\mathcal S(\texttt{24a4},3)$ is excluded by Section 1, the second case $p\mid ab$ of $a^3+b^3=c^p$ fails on a set of primes of **natural density $1$**.

**Two-cube total-failure corollary.** In the surviving two-cube subcase $U=A^3$, $E=B^3$, $S=C_0^{2q}$ ($q>6.7\times10^{15}$, $q\in W_2$) of [WieferichTotalFailure](WieferichTotalFailure.md#structural-collapse-below-134times1016-and-bounded-label-range), $U$ is not a $q$th power (as $q$ is unshared on $S$), so total witness failure at $q$ forces $q\mid U$, i.e. $q\mid A$. Passing to $A^3+(\pm B)^3=(C_0^2)^q$ places the equality in the second case $q\mid A\cdot(\pm B)$, forcing $q\equiv1\pmod3$ and $q=(a_q(\texttt{24a4})/2)^2+3y^2$ in addition to $2^{q-1}\equiv1\pmod{q^2}$.

## Explicit scan up to $10\,000$ and remaining gaps

Running `python3 -I -B verify_second_case_33p_density.py` verifies the invariants of `24a4`, confirms $4\mid(p+1-a_p(\texttt{24a4}))$ on every prime $17\le p\le10\,000$ with $p\equiv1\pmod3$ ($609/609$), checks the $p\equiv2\pmod3$ count ($614$), and finds exact exclusions for $588/609$ ($96.55\%$) primes $p\equiv1\pmod3$, totaling $1202/1223$ ($98.28\%$) direct exclusions without invoking Chen–Siksek Theorem 2. The only $21$ collision primes below $10\,000$ are
$$
73,\ 109,\ 193,\ 229,\ 277,\ 769,\ 1153,\ 1321,\ 1777,\ 2689,\ 3121,\ 4093,\ 5737,\ 6481,\ 7537,\ 7573,\ 7621,\ 7717,\ 8089,\ 9649,\ 9697,
$$
all already excluded unconditionally by Chen–Siksek Theorem 2 ($p\le10^9$). Run `lake env lean SecondCase33pDensity.lean` for the Lean 4 certificates (`curve_24a4_invariants`, `frey_33p_discriminant`, `even_trace_reduces_four_p_to_p`, `two_torsion_discriminant_24a4`, and `two_cube_second_case_even_rhs`, passing with standard axioms only).

The first case $p\nmid ab$ ($p\mid c$) of $a^3+b^3=c^p$ (covering roughly $0.156$ density of primes where $p\equiv1\pmod3$ lies outside Chen–Siksek's residue lists) and the density-$0$ collision primes above $10^9$ remain open.
