# Excluding $p\mid c$ and the full second case for two cubes and $(2,3,p)$

What changes when the prime exponent $p\ge17$ divides the right-hand base $c$? The Frey curve now has multiplicative reduction at $p$. Tate uniformization and [Serre’s local description of $p$-torsion](https://doi.org/10.1007/BF01405086) force the good-reduction comparison curve to have Frobenius trace $1$ or $-1$. See also Kraus–Oesterlé, Proposition 3(iii), and [Billerey, Chen, Dieulefait and Freitas, Proposition 7.1](https://arxiv.org/pdf/1703.06530#page=19). For two cubes, the remaining curve in [Freitas’s argument](https://arxiv.org/abs/1601.06361) has rational 2-torsion, so its trace is even. This rules out $p\mid c$ for every such prime.

For a square and a cube, several curves from [Freitas, Naskręcki and Stoll](https://arxiv.org/abs/1703.05058) must be tested. The conclusion for $p\mid c$ here has density one. To treat $p\mid abc$, combine these results with the good-reduction tests for [two cubes](SecondCase33pDensity.md) or [a square and a cube](SecondCase23pDensity.md). [Research record](../research/results/signatures.md#full-second-case-density-for-two-cubes-and-2-3-p)

**Theorem.** Let $p\ge17$ be prime (at any height and any prime support away from $p$):
1. **Two cubes ($a^3+b^3=c^p$, $abc\ne0$, $\gcd(a,b,c)=1$):**
   - **No $p\mid c$ at any prime:** For **every** prime $p\ge17$, $a^3+b^3=c^p$ has no nontrivial primitive solution with $p\mid c$.
   - **Full second case ($p\mid abc$) density $1$:** Combining with [the $p\mid ab$ theorem](SecondCase33pDensity.md), the entire second case $p\mid abc$ of $a^3+b^3=c^p$ has **no nontrivial primitive solutions on a set of primes of natural density $1$**.
2. **Signature $(2,3,p)$ ($a^2+b^3=c^p$, $|a|,|b|,|c|>1$, $\gcd(a,b,c)=1$) and Beal $(3,4,p)$:**
   - **Density $1$ for $p\mid c$:** The condition $p\mid c$ is excluded on a set of primes of **natural density $1$** (verified directly on $1197/1223=97.87\%$ of primes $17\le p\le10\,000$, including both $p=1093$ and $p=3511$).
   - **Full second-case ($p\mid abc$) densities:** Combining with [SecondCase23pDensity](SecondCase23pDensity.md):
     - $p\mid ac$ (Beal even-cube $(3,4,p)$ with $p\mid AC$) is excluded on relative density $1$ of $p\equiv1\pmod4$ (**natural density $1/2$**);
     - $p\mid bc$ is excluded on relative density $1$ of $p\equiv1\pmod3$ (**natural density $1/2$**);
     - $4\mid a$ and $p\mid bc$ (Beal even-fourth-power $(4,3,p)$ with $p\mid BC$) is excluded on relative density $1$ of $p\equiv1,5,7\pmod{12}$ (**natural density $3/4$**);
     - the **entire second case $p\mid abc$** is excluded on relative density $1$ of $p\equiv1\pmod{12}$ (**natural density $1/4$**).

## Multiplicative reduction at $p$ and trace $\pm1$

**Lemma.** Let $p\ge7$ be prime. Suppose elliptic curves $E/\mathbb Q$ and $E'/\mathbb Q$ satisfy $E[p]\cong E'[p]$ as $G_{\mathbb Q_p}$-modules, where $E$ has multiplicative reduction at $p$ (whether or not $p\mid v_p(\Delta(E))$) and $E'$ has good reduction at $p$. Then $E'$ is ordinary at $p$ and
$$
a_p(E')=\pm1.
$$

*Proof.* By Tate uniformization over $\mathbb Q_p$ (after at most an unramified quadratic twist), $E[p]^{\mathrm{ss}}|_{G_{\mathbb Q_p}}\cong\mathbb F_p(\chi_p\eta)\oplus\mathbb F_p(\eta)$, where $\eta:G_{\mathbb Q_p}\to\{\pm1\}$ is an unramified quadratic character and $\chi_p$ is the mod-$p$ cyclotomic character. Since $p>2$, $\chi_p|_{I_p}\ne1$, so $\mathbb F_p(\eta)$ is the unique $1$-dimensional $I_p$-trivial Jordan–Hölder factor, and $\operatorname{Frob}_p$ acts on it by $\pm1\pmod p$. By Serre (1972, Proposition 12), if $E'$ were supersingular at $p$ then $E'[p]$ would be irreducible over $I_p$; hence $E'$ is ordinary, and Serre's Proposition 11 gives an $I_p$-trivial $1$-dimensional quotient $\mathbb F_p(\psi^{-1})$ on which $\operatorname{Frob}_p$ acts by $a_p(E')\pmod p$. Matching semisimplifications forces $a_p(E')\equiv\pm1\pmod p$. Finally Hasse's bound gives $|a_p(E')|\le2\sqrt p<p-1$ for every $p\ge7$, forcing $a_p(E')=\pm1$. [Hasse trace bound](../lean/SecondCaseCDensity.lean) · [Serre 1972, Propositions 11–12](https://doi.org/10.1007/BF01405086) · [BCDF Proposition 7.1](https://arxiv.org/pdf/1703.06530#page=19)

## All-prime exclusion of $p\mid c$ for $a^3+b^3=c^p$

Let $p\ge17$ be prime and $(a,b,c)$ be a nontrivial primitive solution to $a^3+b^3=c^p$ with $p\mid c$. By Freitas (2016, Theorem 3), $p\equiv2\pmod3$ has no solutions at all, so assume $p\equiv1\pmod3$. As in [SecondCase33pDensity](SecondCase33pDensity.md), $E=E_{a,b}^{(-3)}:Y^2=X^3+27abX-27(b^3-a^3)$ satisfies $E[p]\cong\texttt{24a4}[p]$. Its invariants are $c_4(E)=-1296ab$ and $\Delta(E)=-2^4\cdot3^9 c^{2p}$. Since $p\ge17$, $p\mid c$, and $\gcd(a,b,c)=1$, we have $p\nmid c_4(E)$ and $p\mid\Delta(E)$, so $E$ has multiplicative reduction at $p$, while $W=\texttt{24a4}$ has $\Delta=-48$ (good reduction at $p$).

By the Lemma, $a_p(\texttt{24a4})=\pm1$. However, $(0,0)\in\texttt{24a4}(\mathbb Q)[2]$ forces $2\mid\#\texttt{24a4}(\mathbb F_p)=p+1-a_p(\texttt{24a4})$, making $a_p(\texttt{24a4})$ **even** for every odd prime $p\ge5$, contradiction. [Rational torsion and parity](../lean/SecondCaseCDensity.lean) · [Verification script](../scripts/verify_second_case_c_density.py)

Thus **no** prime $p\ge17$ admits a nontrivial primitive solution to $a^3+b^3=c^p$ with $p\mid c$. Combined with [the natural-density-$1$ exclusion for $p\mid ab$](SecondCase33pDensity.md), the full second case $p\mid abc$ fails on natural density $1$.

## Density-one exclusion of $p\mid c$ and full second-case densities for $a^2+b^3=c^p$

Let $(a,b,c)$ be a nontrivial primitive solution to $a^2+b^3=c^p$ ($p\ge17$ prime) with $p\mid c$. For the twisted Frey curve $E_{(a,b,c)}^{(d)}$ ($d\in\{\pm1,\pm2,\pm3,\pm6\}$), $c_4=-12^2 d^2 b$ and $\Delta=-12^3 d^6 c^p$. Since $\gcd(a,b,c)=1$ and $p\ge17$, $p\nmid c_4$ and $p\mid\Delta$, so $E_{(a,b,c)}^{(d)}$ has multiplicative reduction at $p$. Its matched FNS curve $E'\in\{\texttt{27a1},\texttt{54a1},\texttt{96a1},\texttt{288a1},\texttt{864a1},\texttt{864b1},\texttt{864c1}\}$ has $\Delta(E')$ supported solely on $\{2,3\}$, hence good reduction at $p$. By the Lemma, $a_p(E')=\pm1$.

Four of the seven curves are restricted or eliminated at **every** $p\ge17$:
- **`27a1`:** Eliminated by Bilu–Parent–Rebolledo (FNS Lemma 6.1) when $p\equiv1\pmod3$, and supersingular ($a_p=0\ne\pm1$) when $p\equiv2\pmod3$.
- **`288a1` ($y^2=x^3+3x$):** $(0,0)\in\texttt{288a1}(\mathbb Q)[2]$ forces $a_p(\texttt{288a1})$ to be **even**, eliminating `288a1` (and $2$-isogenous `288a2`) at every $p\ge17$—bypassing the non-split Cartan obstruction completely when $p\mid c$.
- **`96a1` ($y^2=x^3+x^2-2x$):** $(0,0)\in\texttt{96a1}(\mathbb Q)[2]$ forces $a_p(\texttt{96a1})$ to be **even**, eliminating `96a1` (and $2$-isogenous `96a2`) at every $p\ge17$.
- **`54a1` ($y^2+xy=x^3-x^2+12x+8$):** $(1,4)\in\texttt{54a1}(\mathbb Q)[3]$ (with $2(1,4)=(1,-5)=-(1,4)$) forces $3\mid\#\texttt{54a1}(\mathbb F_p)=p+1-a_p(\texttt{54a1})$. Hence $a_p(\texttt{54a1})\equiv0\pmod3\ne\pm1\pmod3$ whenever $p\equiv2\pmod3$, eliminating `54a1` (and $3$-isogenous `54a2`) completely for $p\equiv2\pmod3$ and forbidding $a_p=+1$ for $p\equiv1\pmod3$. [Rational 3-torsion check](../lean/SecondCaseCDensity.lean)

What remains is $a_p(E')=\pm1$ on the four non-CM curves `54a1`, `864a1`, `864b1`, `864c1`. For any prime $\ell\ge5$ and $t\in\mathbb F_\ell^\times$, singular matrices $\binom{a\ b}{c\ t-a}$ ($bc=a(t-a)$) number $2(2\ell-1)+(\ell-2)(\ell-1)=\ell^2+\ell$, leaving $\ell^3-(\ell^2+\ell)=\ell(\ell^2-\ell-1)$ invertible matrices of trace $t$. Hence $T_\ell=\{g\in\mathrm{GL}_2(\mathbb F_\ell):\operatorname{tr}g\in\{1,-1\}\}$ is conjugacy-invariant of exact size $2\ell(\ell^2-\ell-1)$ and fraction
$$
\frac{|T_\ell|}{|\mathrm{GL}_2(\mathbb F_\ell)|}=\frac{2(\ell^2-\ell-1)}{(\ell-1)^2(\ell+1)}\le\frac{19}{48}\qquad(\ell\ge5).
$$
By Serre's Open Image Theorem (surjectivity onto $\prod_{i=1}^k\mathrm{GL}_2(\mathbb F_{\ell_i})$ for distinct large $\ell_i$) and Chebotarev's Density Theorem, $\overline\delta(\{p:a_p(E')=\pm1\})\le(19/48)^k\to0$ as $k\to\infty$. Thus each of the four non-CM curves satisfies $a_p(E')=\pm1$ on a set of **natural density $0$**, proving that $p\mid c$ fails on **natural density $1$** of all primes. [GL₂ trace ±1 bound](../lean/SecondCaseCDensity.lean)

Intersecting the density-$1$ exclusion of $p\mid c$ with [SecondCase23pDensity](SecondCase23pDensity.md) immediately extends all four density theorems for $p\mid a$, $p\mid b$, $4\mid a\land p\mid b$, and $p\mid ab$ to $p\mid ac$, $p\mid bc$, $4\mid a\land p\mid bc$, and the full second case $p\mid abc$.

## Explicit scan up to $10\,000$ and remaining gaps

Running `python3 -I -B verify_second_case_c_density.py` verifies $(0,0)\in E(\mathbb Q)[2]$ on `24a4`, `288a1`, `96a1`, $(1,4)\in\texttt{54a1}(\mathbb Q)[3]$, the exact $\mathrm{GL}_2(\mathbb F_\ell)$ trace-$\pm1$ counts for $\ell\in\{3,5,7\}$, $3\mid(p+1-a_p(\texttt{54a1}))$ across all $1223$ primes $17\le p\le10\,000$, and direct exclusion of $p\mid c$ in $a^2+b^3=c^p$ for **$1197/1223$ ($97.87\%$)** of primes up to $10\,000$ (including both $1093$ and $3511$), with collisions solely at the $26$ primes
$$
61,97,211,313,349,457,631,673,727,1321,1447,1663,1861,2833,3169,3967,5209,5261,5281,6277,6397,6991,7039,8233,8821,9643.
$$
Run `lake env lean SecondCaseCDensity.lean` for the Lean 4 certificates (`hasse_forces_pm_one`, `even_trace_ne_pm_one`, `three_torsion_54a1_check`, `three_torsion_trace_excludes_2mod3`, and `gl2_trace_pm_one_count_and_bound`, passing with standard axioms only).

The **true first case** $p\nmid abc$ remains open for both $a^3+b^3=c^p$ (outside Freitas's $p\equiv2\pmod3$ and Chen–Siksek's residue lists) and $a^2+b^3=c^p$, as do the density-$0$ collision primes and the non-split Cartan CM cases for $p\mid ab$ on $a^2+b^3=c^p$.
