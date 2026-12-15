# Prime-density exclusions for the second case of $a^2+b^3=c^p$

For a primitive solution of $a^2+b^3=c^p$, what can we say if the exponent divides a base on the left? [Freitas, Naskręcki and Stoll](https://arxiv.org/abs/1703.05058) give the comparison curves. The calculation here exploits a difference between the two bases. At $p\mid a$ the Frey curve reduces to a curve with $j=1728$, while at $p\mid b$ it reduces to one with $j=0$. These give different restrictions on the Frobenius trace.

Each density below counts prime exponents. In particular, the two density-$1/2$ results apply to different divisibility conditions. The simultaneous exclusion uses their overlap. The [case $p\mid c$](SecondCaseCDensity.md) requires a separate argument.

Let $p\ge17$ be prime and let $(a,b,c)\in\mathbb Z^3$ be any nontrivial primitive integer solution ($|a|,|b|,|c|>1$, $\gcd(a,b,c)=1$) to $a^2+b^3=c^p$. (For Beal's signature $(3,4,p)$ with pairwise coprime nonunits $A^4,B^3,C^p$ in any positive ordering, setting $(a,b,c)=(A^2,\pm B,\pm C)$ produces such a solution.) No witness failure is assumed. [Witness theorem through 3510](WitnessThrough3510.md) · [Research record](../research/results/signatures.md#second-case-density-for-2-3-p-and-3-4-p)

**Theorem.** Across primes $p\ge17$ (at every height and every prime support away from $p$):
1. **Half of all primes for $p\mid a$:** On a subset of primes of relative density $1$ inside $p\equiv1\pmod4$ (natural density $1/2$ of all primes), $a^2+b^3=c^p$ has no nontrivial primitive solution with $p\mid a$. In particular, Beal even-cube $(3,4,p)$ with $p\mid A$ is excluded on density $1/2$ of all primes.
2. **Half of all primes for $p\mid b$:** On a subset of primes of relative density $1$ inside $p\equiv1\pmod3$ (natural density $1/2$ of all primes), $a^2+b^3=c^p$ has no nontrivial primitive solution with $p\mid b$.
3. **Three quarters of all primes when $4\mid a$ and $p\mid b$:** On a subset of primes of relative density $1$ inside $p\equiv1,5,7\pmod{12}$ (natural density $3/4$ of all primes), $a^2+b^3=c^p$ has no nontrivial primitive solution with $4\mid a$ and $p\mid b$. In particular, Beal even-fourth-power $(4,3,p)$ with $p\mid B$ is excluded on density $3/4$ of all primes.
4. **One quarter of all primes for the entire second case $p\mid ab$:** On a subset of primes of relative density $1$ inside $p\equiv1\pmod{12}$ (natural density $1/4$ of all primes), $a^2+b^3=c^p$ has **no** nontrivial primitive solution with $p\mid ab$. Consequently, under total witness failure at any $D$, signature $(3,4,p)$ with even label $3$ or $4$ is excluded for density $1$ of primes $p\equiv1\pmod{12}$, and even-fourth-power $(4,3,p)$ for density $1$ of primes $p\equiv1,5,7\pmod{12}$.
5. **Non-CM elimination at $p\equiv11\pmod{12}$:** On a relative density-$1$ subset of $p\equiv11\pmod{12}$, every non-CM comparison curve is excluded when $p\mid ab$, leaving only the two CM curves `27a1` and `288a1`.
6. **Finite verification ($17\le p\le5000$):** Exact Frobenius trace checks verify exclusion in $279/327$ primes $p\equiv1\pmod4$ ($85.3\%$), $271/328$ primes $p\equiv1\pmod3$ ($82.6\%$), $112/158$ primes $p\equiv1\pmod{12}$ ($70.9\%$), and $488/497$ primes $p\not\equiv11\pmod{12}$ ($98.2\%$) for $4\mid a\land p\mid b$. [Exact Python scan](../scripts/verify_second_case_23p_density.py)

## CM trace fields and ordinary-versus-supersingular separation

Assume $p\mid ab$, so $p\nmid c$ by primitivity. By [the good-reduction trace theorem](WitnessThrough3510.md), Freitas–Naskręcki–Stoll's twisted Frey curve $E_{(a,b,c)}^{(d)}$ ($d\in\{\pm1,\pm2,\pm3,\pm6\}$) matches one of the seven elliptic curves
$$
E'\in\{\texttt{27a1},\;\texttt{54a1},\;\texttt{96a1},\;\texttt{288a1},\;\texttt{864a1},\;\texttt{864b1},\;\texttt{864c1}\}
$$
(up to $2$- or $3$-isogeny preserving $a_p$, i.e. `54a2`, `96a2`, `288a2` in FNS Table 4), both $E_{(a,b,c)}^{(d)}$ and $E'$ have good reduction at $p$, and $a_p(E_{(a,b,c)}^{(d)})=a_p(E')$. Twisting by $d$ preserves $j$-invariant:

- **Case $p\mid a$ ($j\equiv1728\pmod p$):** Over $\mathbb F_p$, $E_{(a,b,c)}^{(d)}$ reduces to $y^2=x^3+3bd^2x$.
  - If $p\equiv3\pmod4$, the curve is supersingular over $\mathbb F_p$, forcing $a_p(E')=0$.
  - If $p\equiv1\pmod4$, write $p=u^2+v^2$ with $u,v\in\mathbb Z\setminus\{0\}$. Because its $\mathbb F_p$-endomorphism ring is $\mathbb Z[i]$, the Frobenius trace is $a_p=\pm2u$ (or $\pm2v$), so $a_p(E')\ne0$ and $4p-a_p(E')^2=(2v)^2$ with $v\in\mathbb Z\setminus\{0\}$. [Square trace norm](../lean/SecondCase23pDensity.lean)
- **Case $p\mid b$ ($j\equiv0\pmod p$):** Over $\mathbb F_p$, $E_{(a,b,c)}^{(d)}$ reduces to $y^2=x^3-2ad^3$.
  - If $p\equiv2\pmod3$, the curve is supersingular over $\mathbb F_p$, forcing $a_p(E')=0$.
  - If $p\equiv1\pmod3$, write $4p=A^2+3B^2$ with $A,B\in\mathbb Z$. Its $\mathbb F_p$-endomorphism ring is $\mathbb Z[\omega]$, so $a_p(E')\in\{\pm A,\pm(A+3B)/2,\pm(A-3B)/2\}$, giving $a_p(E')\ne0$ and $4p-a_p(E')^2=3y^2$ with $y\in\{B,(A-B)/2,(A+B)/2\}\subset\mathbb Z\setminus\{0\}$. [Three-square norm and nonvanishing](../lean/SecondCase23pDensity.lean)

For the two CM curves `27a1` ($j=0$, $\operatorname{End}=\mathbb Z[\omega]$) and `288a1` ($j=1728$, $\operatorname{End}=\mathbb Z[i]$):
- When $p\equiv1\pmod3$, Freitas–Naskręcki–Stoll, Lemma 6.1 (via Bilu–Parent–Rebolledo 2013) excludes `27a1`; when $4\mid a$, FNS Table 1 row $i_2=2$ excludes `27a1` at every $p$. Moreover, when $p\equiv2\pmod3$ and $p\equiv1\pmod4$ (i.e. $p\equiv5\pmod{12}$), `27a1` is supersingular ($a_p=0$) whereas $j\equiv1728\pmod p$ is ordinary ($a_p\ne0$), so `27a1` is also excluded for $p\mid a$ at $p\equiv5\pmod{12}$.
- When $p\equiv1\pmod4$, FNS Lemma 6.1 excludes `288a1` (and `288a2`). Moreover, when $p\equiv3\pmod4$ and $p\equiv1\pmod3$ (i.e. $p\equiv7\pmod{12}$), `288a1` is supersingular ($a_p=0$) whereas $j\equiv0\pmod p$ is ordinary ($a_p\ne0$), so `288a1` is also excluded for $p\mid b$ at $p\equiv7\pmod{12}$. [Freitas–Naskręcki–Stoll, Lemma 6.1 and Tables 1–4](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=25)

## Zero density for fixed Frobenius fields and supersingularity

The remaining five curves `54a1` ($j=9261/8$), `96a1` ($j=21952/9$), `864a1` ($j=-216$), `864b1` ($j=-13824$), and `864c1` ($j=1536$) are all **non-CM**, as their $j$-invariants lie outside the thirteen rational CM $j$-invariants. [Non-CM check](../lean/SecondCase23pDensity.lean)

**Lemma.** Let $E'/\mathbb Q$ be any non-CM elliptic curve and let $d_0\in\{1,3\}$. Then both
$$
\mathcal S(E',d_0)=\{p\ge5\text{ prime}:4p-a_p(E')^2=d_0 y^2\text{ for some }y\in\mathbb Z\},\qquad
\mathcal S_0(E')=\{p\ge5\text{ prime}:a_p(E')=0\}
$$
have **natural density $0$** in the primes.

*Proof.* By Serre's Open Image Theorem, there is a constant $M=M(E')$ such that for any finite set of distinct primes $\ell_1,\dots,\ell_k>\max\{M,3,N(E')\}$ with $d_0\nmid\ell_i$, the joint modulo-$m$ representation ($m=\prod_{i=1}^k\ell_i$)
$$
\bar\rho_{E',m}:G_{\mathbb Q}\longrightarrow\prod_{i=1}^k\mathrm{GL}_2(\mathbb F_{\ell_i})
$$
is **surjective**. For every good prime $p\nmid mN(E')$, $\operatorname{Frob}_p$ has $\operatorname{tr}\bar\rho_{E',\ell_i}(\operatorname{Frob}_p)\equiv a_p(E')\pmod{\ell_i}$ and $\det\bar\rho_{E',\ell_i}(\operatorname{Frob}_p)\equiv p\pmod{\ell_i}$, so:
- $p\in\mathcal S_0(E')$ forces $\bar\rho_{E',\ell_i}(\operatorname{Frob}_p)\in Z_{\ell_i}=\{g\in\mathrm{GL}_2(\mathbb F_{\ell_i}):\operatorname{tr}g=0\}$ for all $i=1,\dots,k$;
- $p\in\mathcal S(E',d_0)$ forces $(\operatorname{tr}g_i)^2-4\det g_i\equiv-d_0 y^2\pmod{\ell_i}$, i.e. $\bar\rho_{E',\ell_i}(\operatorname{Frob}_p)\in C_{\ell_i}=\{g\in\mathrm{GL}_2(\mathbb F_{\ell_i}):(\operatorname{tr}g)^2-4\det g\in\{0\}\cup(-d_0)\mathbb F_{\ell_i}^{\times2}\}$ for all $i=1,\dots,k$.

Fix any prime $\ell\ge5$. Then $|\mathrm{GL}_2(\mathbb F_\ell)|=\ell(\ell-1)^2(\ell+1)$.
1. **Trace-zero fraction:** Matrices $\binom{t\ u}{v\ -t}$ with $t^2+uv=0$ number $\ell(\ell-1)+\ell=\ell^2$, leaving $\ell^3-\ell^2=\ell^2(\ell-1)$ invertible matrices in $Z_\ell$, so
   $$
   \frac{|Z_\ell|}{|\mathrm{GL}_2(\mathbb F_\ell)|}=\frac{\ell}{\ell^2-1}\le\frac{5}{24}.
   $$
2. **Frobenius-field fraction:** In $\mathrm{GL}_2(\mathbb F_\ell)$, partitioning by characteristic polynomial discriminant $\Delta=(\operatorname{tr}g)^2-4\det g$ gives:
   - $\frac{1}{2}\ell(\ell+1)(\ell-1)(\ell-2)$ split semisimple matrices ($\Delta\in\mathbb F_\ell^{\times2}$),
   - $\frac{1}{2}\ell^2(\ell-1)^2$ non-split semisimple matrices ($\Delta\notin\mathbb F_\ell^2$), and
   - $\ell^2(\ell-1)$ zero-discriminant matrices ($\Delta=0$). [Partition identity](../lean/SecondCase23pDensity.lean)
   If $\left(\frac{-d_0}{\ell}\right)=+1$, then $(-d_0)\mathbb F_\ell^{\times2}=\mathbb F_\ell^{\times2}$, so $C_\ell$ is the union of the split semisimple and zero-discriminant sets; if $\left(\frac{-d_0}{\ell}\right)=-1$, then $C_\ell$ is the union of the non-split semisimple and zero-discriminant sets. Summing gives
   $$
   \frac{|C_\ell|}{|\mathrm{GL}_2(\mathbb F_\ell)|}=
   \begin{cases}
   \dfrac{\ell+2}{2(\ell+1)}\le\dfrac{7}{12}<\dfrac{5}{8}&\text{if }\left(\dfrac{-d_0}{\ell}\right)=+1,\\[8pt]
   \dfrac{\ell}{2(\ell-1)}\le\dfrac{5}{8}&\text{if }\left(\dfrac{-d_0}{\ell}\right)=-1.
   \end{cases}
   $$

Both $Z_{\ell_i}$ and $C_{\ell_i}$ are invariant under conjugation, so Chebotarev's Density Theorem on $\mathbb Q(E'[m])/\mathbb Q$ gives $\overline{\delta}(\mathcal S_0(E'))\le(5/24)^k$ and $\overline{\delta}(\mathcal S(E',d_0))\le(5/8)^k$. Letting $k\to\infty$ proves $\delta(\mathcal S_0(E'))=\delta(\mathcal S(E',d_0))=0$. [Serre 1972](https://doi.org/10.1007/BF01405086) · [GL₂ uniform bounds](../lean/SecondCase23pDensity.lean)

## Density exclusions by residue class modulo $12$ and Beal $(3,4,p)$

Taking the union of $\mathcal S(E',1)$, $\mathcal S(E',3)$, and $\mathcal S_0(E')$ over the five non-CM FNS curves gives an exceptional prime set $\mathcal E$ of **natural density $0$**. For every prime $p\ge17$ outside $\mathcal E$ (combining with the CM analysis of Section 1):
- **If $p\equiv1\pmod4$ and $p\mid a$:** `288a1` is excluded by Bilu–Parent–Rebolledo, and all non-CM curves are excluded outside $\mathcal E$. If also $p\equiv5\pmod{12}$ ($p\equiv2\pmod3$), `27a1` is excluded by $a_p(\texttt{27a1})=0\ne a_p(E_{(a,b,c)}^{(d)})$; if $p\equiv1\pmod{12}$ ($p\equiv1\pmod3$), `27a1` is excluded by Bilu–Parent–Rebolledo. Hence $p\mid a$ is impossible on a relative density-$1$ subset of $p\equiv1\pmod4$ (natural density $1/2$).
- **If $p\equiv1\pmod3$ and $p\mid b$:** `27a1` is excluded by Bilu–Parent–Rebolledo, all non-CM curves are excluded outside $\mathcal E$, and `288a1` is excluded by Bilu–Parent–Rebolledo (at $p\equiv1\pmod{12}$) or by $a_p(\texttt{288a1})=0$ (at $p\equiv7\pmod{12}$). Hence $p\mid b$ is impossible on a relative density-$1$ subset of $p\equiv1\pmod3$ (natural density $1/2$).
- **If $4\mid a$ and $p\mid b$:** `27a1` is always excluded by FNS row $i_2=2$. On $p\equiv1,5,7\pmod{12}$ outside $\mathcal E$, all non-CM curves (`864a1, 864b1`) fail and `288a1` is excluded by Bilu–Parent–Rebolledo ($p\equiv1,5\pmod{12}$) or $a_p(\texttt{288a1})=0$ ($p\equiv7\pmod{12}$). This gives natural density $3/4$.
- **Both $p\mid a$ and $p\mid b$ ($p\mid ab$):** Intersecting the $1\pmod4$ and $1\pmod3$ ranges gives $p\equiv1\pmod{12}$ outside $\mathcal E$ (relative density $1$ inside $1\pmod{12}$, natural density $1/4$).
- **If $p\equiv11\pmod{12}$ and $p\mid ab$:** Outside $\mathcal E$, every non-CM curve has $a_p(E')\ne0$, excluding all five non-CM curves.

**Application to Beal $(3,4,p)$:** Under $(A^4,B^3,C^p)$ ($p\ge17$):
- If $A^4$ is the even term, then $4\mid a=A^2$. Whenever $p\mid B$ (for instance on total witness failure with even label $4$ or shared $p$, since Darmon–Merel forbids $p\mid E$), Case 3 excludes **density $3/4$** of all primes ($p\equiv1,5,7\pmod{12}$).
- Under total witness failure on $(3,4,p)$ with even term of label $3$ or $4$ (including every equality with $P(D)\le1.34\times10^{16}$), $p$ divides either $A$ or $B$ by [DiagonalFreyPrime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality), so Case 4 excludes **density $1$ of primes $p\equiv1\pmod{12}$** at arbitrary height and arbitrary $D$.

## Explicit scan up to $5000$ and remaining gaps

Running `python3 -I -B verify_second_case_23p_density.py` verifies every $j$-invariant, the exact $\mathrm{GL}_2(\mathbb F_\ell)$ counts for $\ell\in\{3,5,7\}$, and all Frobenius traces on $17\le p\le5000$:
- $p\equiv1\pmod4$ ($p\mid a$ excluded): $279/327$ ($85.3\%$).
- $p\equiv1\pmod3$ ($p\mid b$ excluded): $271/328$ ($82.6\%$).
- $p\equiv1\pmod{12}$ (both $p\mid a$ and $p\mid b$ excluded): $112/158$ ($70.9\%$).
- $p\not\equiv11\pmod{12}$ ($4\mid a$ and $p\mid b$ excluded): $488/497$ ($98.2\%$), with exceptions solely at $\{61,157,433,577,601,769,1741,3529,3889\}$.
- $p\equiv11\pmod{12}$ (all $5$ non-CM curves excluded): $155/166$ ($93.4\%$).

Run `lake env lean SecondCase23pDensity.lean` for the Lean 4 certificates (`j1728_trace_disc_square`, `j0_trace_disc_three_square`, `j0_traces_nonzero`, `gl2_partition_identity`, `gl2_density_uniform_bounds`, and `non_cm_j_invariants_outside_cm`, passing with standard axioms only).

What remains open is the first case $p\nmid ab$ ($p\mid c$), the density-$0$ set of primes where a non-CM comparison trace hits the CM Frobenius norm or $0$, and the non-split Cartan CM curves (`27a1` at $p\equiv2\pmod3$ and `288a1` at $p\equiv3\pmod4$) when they occur as ordinary/supersingular matches.
