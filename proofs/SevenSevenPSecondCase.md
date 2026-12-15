# Local dichotomy and second-case exclusions for $a^7+b^7=c^p$

Let $n\ge2$ be an integer (or $p$ be a prime) and let $(a,b,c)\in\mathbb Z^3$ be any nontrivial primitive solution ($abc\ne0$, $\gcd(a,b,c)=1$) to the Beal signature-$(7,7,n)$ equation
$$
a^7+b^7=c^n.
$$
(Because seventh powers preserve sign, every placement of a primitive positive Beal equality with two seventh powers reduces to this equation.) Write $a^7+b^7=(a+b)H_7(a,b)$, where $H_7(a,b)=(a^7+b^7)/(a+b)$. Using Kraus's rational Frey curve $E_{a,b}$, Dahmen–Siksek's level-lowering and $7$-adic inertia theorem (`196a1` vs `392c1`), explicit $\mathbb Q(\zeta_7)^+$ $2$-torsion splitting, and Serre–Goursat–Chebotarev independence on the determinant fiber product of `196a1` and `392c1`, we establish three unconditional theorems at every height and every prime support away from $p$. [Lean 4 certificate](../lean/SevenSevenPSecondCase.lean) · [Verification script](../scripts/verify_seven_seven_p.py) · [Research record](../research/results/signatures.md#local-dichotomy-and-second-case-for-seven-seven-p)

**Theorem.** For nontrivial primitive integer solutions $(a,b,c)$ to $a^7+b^7=c^n$ (respectively $a^7+b^7=c^p$):
1. **All-exponent $2$-adic/$7$-adic dichotomy ($n\ge2$, first and second cases):** Every nontrivial primitive solution to $a^7+b^7=c^n$ satisfies
   $$
   7\nmid c \iff 4\mid ab
   $$
   (equivalently, $7\mid c \iff 2\mid c\text{ or }2\parallel ab$).
2. **All-prime exclusion of $p\mid H_7(a,b)$:** For **every** prime $p$, $a^7+b^7=c^p$ has **no** nontrivial primitive solution with $p\mid H_7(a,b)$. In particular, whenever $p\mid c$, we must have $p\mid a+b$.
3. **Density-one cross-branch second-case exclusions ($p\ge17$):** On a set of primes $p\ge17$ of **natural density $1$** (verified directly on $1195/1223=97.71\%$ of primes $17\le p\le10\,000$):
   - $a^7+b^7=c^p$ has **no** nontrivial primitive solution with $7\nmid c$ and $p\mid c$;
   - $a^7+b^7=c^p$ has **no** nontrivial primitive solution with $7\mid c$ and $p\mid ab$.

## All-exponent dichotomy $7\nmid c\iff 4\mid ab$

If $2\mid n$, $3\mid n$, $5\mid n$, or $7\mid n$, then $a^7+b^7=c^n$ has no nontrivial primitive solutions at all by Darmon–Merel (1997, Main Theorem), Dahmen–Siksek (2014, Theorem 1.2), and Fermat's Last Theorem. Hence $n$ is divisible by some prime $p\ge11$; replacing $c$ by $c^{n/p}$ gives $a^7+b^7=c^p$.

To $(a,b,c)$ Kraus (1999, pp. 329–330) and Dahmen–Siksek (2014, §4.2) attach the rational Frey elliptic curve
$$
E_{a,b}:Y^2=X^3-(a-b)^2 X^2 + (-2a^4+a^3b-5a^2b^2+ab^3-2b^4)X + (a^6-6a^5b+8a^4b^2-13a^3b^3+8a^2b^4-6ab^5+b^6),
$$
with minimal discriminant $\Delta(E_{a,b})=2^4\cdot7^2\cdot H_7(a,b)^2$ and $v_2(j(E_{a,b}))=8>0$ (**potentially good reduction at $2$**). By Dahmen–Siksek (2014, Lemma 4.4 and Lemma 4.8):
- $v_2(N(E_{a,b}))=2$ if $4\mid ab$, and $v_2(N(E_{a,b}))=3$ if $2\mid c$ or $2\parallel ab$ (i.e. $4\nmid ab$);
- for every prime $p\ge11$, $\bar\rho_{E_{a,b},p}\cong\bar\rho_{\texttt{196a1},p}$ if $7\nmid c$, and $\bar\rho_{E_{a,b},p}\cong\bar\rho_{\texttt{392c1},p}$ if $7\mid c$, where $\texttt{196a1}=E_{1,0}$ ($v_2(N)=2$) and $\texttt{392c1}=E_{1,-1}$ ($v_2(N)=3$) both have potentially good reduction at $2$.

Because $p\ge11$ does not divide $24$, reduction modulo $p$ preserves the $I_2$-inertia representation and hence the exact $2$-adic Artin conductor of any elliptic curve with potentially good reduction at $2$. Therefore
$$
v_2(N(E_{a,b}))=v_2(N(\bar\rho_{E_{a,b},p}))=\begin{cases} 2 & \text{if }7\nmid c,\\ 3 & \text{if }7\mid c,\end{cases}
$$
proving $7\nmid c\iff 4\mid ab$ for every integer $n\ge2$.

## All-prime exclusion of $p\mid H_7(a,b)$ via $\mathbb Q(\zeta_7)^+$ $2$-torsion

Assume $p\ge11$ is prime and $(a,b,c)$ solves $a^7+b^7=c^p$ with $p\mid H_7(a,b)$. Because $H_7(a,b)=\Phi_7(a,-b)$ and $p\ne7$, we must have $p\equiv1\pmod7$. By Dahmen–Siksek (2014, Lemma 4.4), $E_{a,b}$ has **multiplicative reduction at $p$**, while its matched curve $E'\in\{\texttt{196a1},\texttt{392c1}\}$ (level $196$ or $392$) has **good reduction at $p$**. By the multiplicative-$p$ Lemma of [SecondCaseCDensity](SecondCaseCDensity.md#multiplicative-reduction-at-p-and-trace-pm1) (Tate uniformization + Serre Propositions 11–12 + Hasse's bound $2\sqrt p<p-1$ for $p\ge7$), we must have
$$
a_p(E')=\pm1.
$$

However, because $p\equiv1\pmod7$, $\mathbb F_p^\times$ contains a primitive $7$th root of unity $\zeta\in\mathbb F_p^\times$ satisfying $\zeta^6+\zeta^5+\zeta^4+\zeta^3+\zeta^2+\zeta+1=0$. Setting $r=-(\zeta+\zeta^{-1})\in\mathbb F_p$ gives $r^3-r^2-2r+1=0$ (a root of the $2$-torsion cubic of $\texttt{196a1}:y^2=x^3-x^2-2x+1$), and moreover splits the $2$-torsion cubic of $\texttt{392c1}:y^2=x^3-x^2-16x+29$ completely over $\mathbb F_p$:
$$
y^3-y^2-16y+29=(y-(3r^2-2r-4))(y-(-r^2+3r+1))(y-(-2r^2-r+4)).
$$
[Algebraic splitting certificates](../lean/SevenSevenPSecondCase.lean) Since $p\nmid\Delta(\texttt{196a1})=784$ and $p\nmid\Delta(\texttt{392c1})=38416$, both `196a1` and `392c1` have full $\mathbb F_p$-rational $2$-torsion ($4\mid\#E'(\mathbb F_p)=p+1-a_p(E')$) at **every** prime $p\equiv1\pmod7$. Hence $a_p(E')$ is **even** and cannot equal $\pm1$, contradiction! Combined with the known exclusions for $p\in\{2,3,5,7\}$, $p\nmid H_7(a,b)$ holds for **every** prime $p$.

## Density-one exclusion of $(7\nmid c\land p\mid c)$ and $(7\mid c\land p\mid ab)$

Assume $p\ge17$ is prime, so Hasse's bound gives $4\sqrt p<p$.

1. **Cross-curve trace equality $a_p(\texttt{196a1})=a_p(\texttt{392c1})$:**
   - If $7\nmid c$ and $p\mid c$, Part 2 forces $p\mid a+b$ (hence $p\nmid H_7(a,b)=7a^6\pmod p$ and $p\nmid a$). Thus $E_{a,b}$ has **good reduction at $p$**, and rescaling $(X,Y)=(a^2(x+1),a^3 y)$ over $\mathbb F_p$ gives an $\mathbb F_p$-isomorphism $E_{a,b}\bmod p\cong E_{1,-1}\bmod p=\texttt{392c1}\bmod p$, while Dahmen–Siksek Lemma 4.8 gives $E_{a,b}[p]\cong\texttt{196a1}[p]$.
   - If $7\mid c$ and $p\mid ab$ (say $p\mid b$, $p\nmid a$), then $p\nmid c$, so $E_{a,b}$ has **good reduction at $p$**, and rescaling $(X,Y)=(a^2x,a^3y)$ over $\mathbb F_p$ gives $E_{a,b}\bmod p\cong E_{1,0}\bmod p=\texttt{196a1}\bmod p$, while Dahmen–Siksek Lemma 4.8 gives $E_{a,b}[p]\cong\texttt{392c1}[p]$. [Specialization identities](../lean/SevenSevenPSecondCase.lean)

   In both cases, Serre (1972, Propositions 11–12) and Hasse ($4\sqrt p<p$) force exact integer Frobenius trace equality
   $$
   a_p(\texttt{196a1})=a_p(\texttt{392c1}).
   $$

2. **Natural density zero via Serre–Goursat–Chebotarev:**
   Direct calculation gives $j(\texttt{196a1})=1792$ and $j(\texttt{392c1})=12544$, so both curves are **non-CM**. [Invariant certificate](../lean/SevenSevenPSecondCase.lean) By Serre's Open Image Theorem (1972, Theorem 2), each individual mod-$\ell$ representation $\bar\rho_{E_j,\ell}:G_{\mathbb Q}\to\mathrm{GL}_2(\mathbb F_\ell)$ is surjective for all sufficiently large primes $\ell$. At $q=5$, direct point counting yields $a_5(\texttt{196a1})=-3$ and $a_5(\texttt{392c1})=-1$, so
   $$
   a_5(\texttt{196a1})^2-a_5(\texttt{392c1})^2=9-1=8,
   $$
   which is indivisible by every prime $\ell\ge5$. [Entanglement barrier](../lean/SevenSevenPSecondCase.lean) Because every automorphism of $\mathrm{PSL}_2(\mathbb F_\ell)$ ($\ell\ge5$) is conjugation in $\mathrm{PGL}_2(\mathbb F_\ell)$—which preserves $\operatorname{tr}(g)^2/\det(g)\in\mathbb F_\ell$—no Goursat isomorphism can link the two $\mathrm{PSL}_2(\mathbb F_\ell)$ quotients for any $\ell\ge5$. Since $\mathrm{PSL}_2(\mathbb F_\ell)$ ($\ell\ge5$) are pairwise non-isomorphic non-abelian finite simple groups and $\mathrm{SL}_2(\mathbb F_\ell)$ is the universal perfect central extension of $\mathrm{PSL}_2(\mathbb F_\ell)$, Goursat's Lemma and Ribet's Lemma imply that for any finite set of sufficiently large primes $\ell_1,\dots,\ell_k$, the joint Galois image is the full determinant fiber product
   $$
   \prod_{i=1}^k G_{\ell_i},\qquad G_\ell:=\{(g_1,g_2)\in\mathrm{GL}_2(\mathbb F_\ell)^2:\det g_1=\det g_2\}.
   $$

   For each $(d,t)\in\mathbb F_\ell^\times\times\mathbb F_\ell$, the fiber $n(d,t)=\#\{g\in\mathrm{GL}_2(\mathbb F_\ell):\det g=d,\ \operatorname{tr} g=t\}$ counts solutions to $bc=-(a^2-ta+d)$, which equals $\ell^2-\ell$, $\ell^2$, or $\ell^2+\ell$ depending on the quadratic character of $t^2-4d$; in every case $n(d,t)\le\ell^2+\ell$. Since $\sum_t n(d,t)=|\mathrm{SL}_2(\mathbb F_\ell)|=\ell(\ell^2-1)$, the trace-equality subset $E_\ell=\{(g_1,g_2)\in G_\ell:\operatorname{tr} g_1=\operatorname{tr} g_2\}$ satisfies
   $$
   \frac{|E_\ell|}{|G_\ell|}=\frac{\sum_{d,t}n(d,t)^2}{(\ell-1)\ell^2(\ell^2-1)^2}\le\frac{(\ell^2+\ell)(\ell-1)\ell(\ell^2-1)}{(\ell-1)\ell^2(\ell^2-1)^2}=\frac{\ell^2+\ell}{\ell(\ell^2-1)}=\frac{1}{\ell-1}.
   $$
   [Fiber-product bound](../lean/SevenSevenPSecondCase.lean) By Chebotarev's Density Theorem, $\bar\delta(\{p:a_p(\texttt{196a1})=a_p(\texttt{392c1})\})\le\prod_{i=1}^k\frac{1}{\ell_i-1}\to0$ as $k\to\infty$. Thus both $(7\nmid c\land p\mid c)$ and $(7\mid c\land p\mid ab)$ fail on a set of primes of **natural density $1$**.

## Verification and remaining gap

- `python3 -I -B verify_seven_seven_p.py` confirms the invariants of `196a1` ($j=1792$) and `392c1` ($j=12544$), $a_5=-3$ vs $-1$, exhaustive determinant-fiber-product counts at $\ell\in\{3,5,7\}$, $4\mid\#E'(\mathbb F_p)$ (even trace, never $\pm1$) on all $203/203$ primes $p\equiv1\pmod7$ in $[11,10\,000]$, and direct exclusion of $a_p(\texttt{196a1})=a_p(\texttt{392c1})$ on **$1195/1223$ ($97.71\%$)** of primes in $[17,10\,000]$ (the only $28$ collisions are $19, 43, 71, 127, 211, 463, 631, 827, 1063, 1667, 2203, 2339, 2423, 2591, 2927, 3067, 3739, 4019, 4057, 4651, 5003, 5507, 6091, 6679, 6719, 7283, 7841, 8513$).
- `lake env lean SevenSevenPSecondCase.lean` certifies `curves_196a1_392c1_invariants`, `zeta7_gives_root_196a1`, `root_196a1_splits_392c1`, `kraus_77_specializations`, `no_projective_entanglement_at_5`, and `fiber_product_trace_bound` with standard axioms only.

**Remaining gap for $(7,7,p)$:** The two branches matching the trivial solutions remain open for general primes $p\ge11$: $(7\nmid c\land 4\mid ab)$ with $p\nmid c$ (including $p\mid ab$, which matches the trivial solution $(1,0,1)\mapsto\texttt{196a1}$), $(7\mid c\land 4\nmid ab)$ with $p\nmid ab$ (including $p\mid a+b$, which matches the trivial solution $(1,-1,0)\mapsto\texttt{392c1}$), and the density-$0$ trace-collision primes. [Dahmen–Siksek 2014](https://arxiv.org/pdf/1309.4030) · [Serre 1972](https://doi.org/10.1007/BF01405086)
