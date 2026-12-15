# Unconditional $4\mid ab$ and level-400 elimination for $a^5+b^5=c^n$

Let $n\ge2$ be any integer and let $(a,b,c)\in\mathbb Z^3$ be any nontrivial primitive solution ($abc\ne0$, $\gcd(a,b,c)=1$) to the Beal signature-$(5,5,n)$ equation
$$
a^5+b^5=c^n.
$$
(Because fifth powers preserve sign, every placement of a primitive positive Beal equality with two fifth powers—$A^5+B^5=C^n$, $A^5+C^n=B^5$, or $C^n+B^5=A^5$—reduces to this equation.) Prior work of Billerey (2007), Dahmen–Siksek (2014), and Billerey–Chen–Dieulefait–Freitas (2019, Theorem 1.3–1.4) ruled out $5\mid c$, $2\mid c$ (hence $2\mid ab$), and $p\mid c$ for every prime $p\mid n$, while leaving the $2\parallel ab$ branch (conductor $400$, curve `400d`) open for general primes $p\ge100$ (eliminated by Dahmen–Siksek only for $p<100$). Here we close the $2\parallel ab$ branch unconditionally for **every** integer $n\ge2$ (both first case and second case, at every height and every prime support) by taking the quadratic twist by $-1$ of Billerey's rational Frey curve. [Lean 4 certificate](../lean/FiveFivePTwist.lean) · [Verification script](../scripts/verify_five_five_p_twist.py) · [Research record](../research/results/signatures.md#four-divides-ab-for-five-five-p)

**Theorem.** Let $n\ge2$ be an integer and let $(a,b,c)\in\mathbb Z^3$ be a nontrivial primitive solution to $a^5+b^5=c^n$.
1. **Unconditional $4\mid ab$:** We have $v_2(ab)\ne1$; combined with $2\nmid c$ and $5\nmid c$, every nontrivial primitive solution satisfies **$4\mid ab$**, $2\nmid c$, and $5\nmid c$ (plus $p\nmid c$ for every prime $p\mid n$).
2. **All-prime elimination of levels $400$ and $50$:** For every prime $p\ge7$ dividing $n$, the mod-$p$ Galois representation $\bar\rho_{W_{a,b},p}$ of Billerey's rational Frey curve has exact Artin conductor $200$ and never arises from any newform of level $400$ (including `400d`) or level $50$, upgrading Dahmen–Siksek (2014, Lemma 5.2, previously verified for $p<100$) to **every** prime $p\ge7$.

## Reduction to prime exponents $p\ge7$ with $5\nmid a+b$ and $2\parallel ab$

If $2\mid n$, $3\mid n$, or $5\mid n$, then $a^5+b^5=c^n$ has no nontrivial primitive solutions by Bennett–Skinner (2004, Theorem 1.1), Bennett–Vatsal–Yazdani (2004, Theorem 1.5), and Fermat's Last Theorem. Hence $n$ is divisible by some prime $p\ge7$; replacing $c$ by $c^{n/p}$ yields a nontrivial primitive solution $(a,b,c)$ to $a^5+b^5=c^p$.

By Billerey–Chen–Dieulefait–Freitas (2019, Theorem 1.4(i)–(ii); also Billerey 2007, Théorème 1.1; Dahmen–Siksek 2014, Proposition 3.3), $5\nmid c$ (equivalently $5\nmid a+b$) and $2\nmid c$ (equivalently $2\mid ab$). Suppose for contradiction that $v_2(ab)=1$. By symmetry in $(a,b)$, write $a=2k+1$ and $b=4m+2$ ($k,m\in\mathbb Z$).

## Conductor drop of $W_{a,b}^{(-1)}$ to level $100$

Let $\phi_5(a,b)=a^4-a^3b+a^2b^2-ab^3+b^4=(a^5+b^5)/(a+b)$. Billerey's rational Frey curve (due to Darmon) is
$$
W_{a,b}:y^2=x^3-5(a^2+b^2)x^2+5\phi_5(a,b)x.
$$
Consider its quadratic twist by $-1$:
$$
E:=W_{a,b}^{(-1)}:y^2=x^3+5(a^2+b^2)x^2+5\phi_5(a,b)x.
$$
Its invariants are [exact invariant identity](../lean/FiveFivePTwist.lean)
$$
c_4(E)=80\bigl(2a^4+3a^3b+7a^2b^2+3ab^3+2b^4\bigr),\qquad \Delta(E)=2^4\cdot5^3\cdot(a+b)^2(a^5+b^5)^2=2^4\cdot5^3\cdot(a+b)^2c^{2p}.
$$

1. **Local behavior at $2$ (Kodaira type $\mathrm{IV}$, $v_2(N(E))=2$):** Since $a$ is odd and $2\parallel b$, both $a+b$ and $a^5+b^5$ are odd, giving $v_2(\Delta(E))=4<12$ (minimal at $2$). Moreover $64\mid c_4(E)$, so $v_2(j(E))=3v_2(c_4)-v_2(\Delta)\ge14>0$ (**potentially good reduction at $2$**). Applying the unimodular integral shift $(x,y)=(X+1,Y+1)$ transforms $E$ to $Y^2+2Y=X^3+a_2'X^2+a_4'X+a_6'$ with
   $$
   a_1'=0,\quad a_2'=5(a^2+b^2)+3\equiv0\pmod4,\quad a_3'=2,\quad a_4'=5\phi_5(a,b)+10(a^2+b^2)+3\equiv0\pmod4,\quad a_6'=5\phi_5(a,b)+5(a^2+b^2)\equiv0\pmod4,
   $$
   yielding $16\mid b_2'$, $16\mid b_8'$, and $b_6'=4+4a_6'\equiv4\pmod{16}$ ($v_2(b_6')=2$). [Tate Step 5 certificate](../lean/FiveFivePTwist.lean) By Tate's algorithm (Silverman IV.9.4, Step 5), $E/\mathbb Q_2$ has **Kodaira type $\mathrm{IV}$** ($m_2=3$ components), so by the Ogg–Saito formula
   $$
   v_2(N(E))=v_2(\Delta(E))+1-3=4+1-3=2.
   $$
   Furthermore, $v_2(\Delta_{\min}(E))=4\not\equiv0\pmod3$ forces $3\mid\#\rho_{E,p}(I_2)$ (in fact $e_2(E)=3$ by Kraus 1990, p. 358). (Contrast this with the untwisted level-$400$ curves `400d1` and `400f1`, which have $v_2(c_4)=5$ and drop under $-1$-twist only to Kodaira type $\mathrm{III}$ and conductor $2^3$.)

2. **Local behavior at $5$ (Kodaira type $\mathrm{III}$, $v_5(N(E))=2$, $e_5=4$):** Because $5\nmid a+b$, we have $5\nmid a^5+b^5$ and $2a^4+3a^3b+7a^2b^2+3ab^3+2b^4\equiv2(a+b)^4\not\equiv0\pmod5$. [5-adic Type III certificate](../lean/FiveFivePTwist.lean) Hence $v_5(\Delta(E))=3<12$ (minimal at $5$), $v_5(c_4(E))=1$, and $v_5(j(E))=0$, so $E/\mathbb Q_5$ has **potentially good reduction** of Kodaira type $\mathrm{III}$, conductor exponent $v_5(N(E))=2$, and semistability defect (inertia image order)
   $$
   e_5=\#\rho_{E,p}(I_5)=\frac{12}{\gcd(12,3)}=4.
   $$

3. **Local behavior at $\ell\nmid10$:** Since $-1\in\mathbb Z_\ell^\times$, $E$ and $W_{a,b}$ are isomorphic over $\mathbb Q_\ell^{\mathrm{un}}$. By Billerey (2007, §2) / BCDF (2019, Lemma 3.1), $E$ has good reduction away from $2,5,c$ and minimal multiplicative reduction at every odd prime $\ell\ne5$ dividing $c$, with $v_\ell(\Delta_{\min}(E))=\delta p v_\ell(c)$ ($\delta\in\{2,4\}$).

## Level lowering and unconditional elimination at level $100$

The elliptic curve $E/\mathbb Q$ is modular (Wiles / Taylor–Wiles / Breuil–Conrad–Diamond–Taylor). Its mod-$p$ Galois representation $\bar\rho_{E,p}\cong\bar\rho_{W_{a,b},p}\otimes\chi_{-1}$ is **irreducible** for every prime $p\ge7$ by Billerey (2007, Proposition 3.1; cited in BCDF 2019, §6.1 and §7). Since $p\ge7$ divides $v_\ell(\Delta_{\min}(E))$ at every prime $\ell\nmid10$ of multiplicative reduction, Ribet's level-lowering theorem yields a weight-$2$ cuspidal newform $f$ of trivial character and level $N(\bar\rho_{E,p})\mid 2^2\cdot5^2=100$ with $\bar\rho_{E,p}\cong\bar\rho_{f,\mathfrak p}$.

In fact, because $E$ has potentially good reduction at both $2$ and $5$ and $p\ge7$ does not divide $24$, reduction modulo $p$ preserves the inertia representations at $2$ and $5$ isomorphically, forcing exact Artin conductor $N(\bar\rho_{E,p})=100$ together with $\#\bar\rho_{E,p}(I_5)=4$ and $3\mid\#\bar\rho_{E,p}(I_2)$.

By the standard genus formula for $X_0(N)$, the genera across all divisors of $100$ are
$$
g(X_0(N))=0\text{ for }N\in\{1,2,4,5,10,25\},\qquad g(X_0(20))=1,\qquad g(X_0(50))=2,\qquad g(X_0(100))=7.
$$
Oldforms from levels $20$ ($\sigma_0(5)=2$ copies) and $50$ ($\sigma_0(2)=2$ copies) account for $2\cdot1+2\cdot2=6$ dimensions of $S_2(\Gamma_0(100))$, leaving $\dim S_2^{\mathrm{new}}(\Gamma_0(100))=7-6=1$, spanned by the **unique** newform corresponding to Cremona isogeny class `100a` (`100a1`: $y^2=x^3-x^2-33x+62$). [Dimension and `100a1` certificate](../lean/FiveFivePTwist.lean)

- **Level $100$ (`100a1`):** Direct computation gives $c_4(\texttt{100a1})=1600=2^6\cdot5^2$, $\Delta(\texttt{100a1})=1\,250\,000=2^4\cdot5^7$, and $j(\texttt{100a1})=16384/5$, so $v_5(j(\texttt{100a1}))=-1<0$ (**potentially multiplicative reduction at $5$**). By Tate's theory, $\#\bar\rho_{\texttt{100a1},p}(I_5)$ divides $2p$ (it is $2p$ since $p\nmid1$). Because $p\ge7$, $4\notin\{1,2,p,2p\}$, contradicting $\#\bar\rho_{E,p}(I_5)=4$.
- **(Redundant check on proper divisors of $100$):** Even without invoking exact Artin-conductor preservation, `20a1` has $v_5(j)=-2<0$ ($\#\bar\rho(I_5)\in\{1,p\}\not\ni4$), and `50a1`, `50b1` have $v_2(j)=-1,-5<0$ ($\#\bar\rho(I_2)\in\{1,p\}$, contradicting $3\mid\#\bar\rho_{E,p}(I_2)$ for $p\ge7$).

This contradiction proves $v_2(ab)\ne1$, hence **$4\mid ab$** for every integer $n\ge2$.

**Corollary (level $400$ elimination).** With $4\mid ab$ and $5\nmid a+b$, Lemma 3.1 of BCDF gives $v_2(N(W_{a,b}))=3$ (potentially good at $2$) and $v_5(N(W_{a,b}))=2$ (potentially good at $5$). Since $p\ge7\nmid24$, the exact Artin conductor of $\bar\rho_{W_{a,b},p}$ is $200$, eliminating all newforms of levels $400$ (in particular `400d`) and $50$ unconditionally for every prime $p\ge7$.

## Verification and remaining gap

- `python3 -I -B verify_five_five_p_twist.py` exhaustively verifies Tate Step 5 (Type $\mathrm{IV}$, $f_2=2$) on all $64$ pairs $(a,b)\bmod16$ with $v_2(ab)=1$, 5-adic Type $\mathrm{III}$ on all $500$ pairs $(a,b)\bmod25$ with $5\nmid a+b$, all divisor genera of $100$ ($\dim S_2^{\mathrm{new}}(\Gamma_0(100))=1$), the invariants of `100a1`, `20a1`, `50a1`, `50b1`, and concrete Cremona identifications $W_{2,-1}^{(-1)}\cong\texttt{3100g1}$ ($N=2^2\cdot5^2\cdot31$) and $W_{1,2}^{(-1)}\cong\texttt{3300r1}$ ($N=2^2\cdot5^2\cdot3\cdot11$).
- `lake env lean FiveFivePTwist.lean` certifies `twisted_frey_invariants`, `tate_type_IV_at_two`, `five_adic_type_III`, `curve_100a1_and_inertia_exclusion`, and `level_100_newform_dimension` with standard axioms only.

**Remaining gap for $(5,5,p)$:** The branch $4\mid ab$ (with $2,5,p\nmid c$) remains open for primes $p\ge11$ outside Dahmen–Siksek's solved exponents ($p=7,19$ unconditionally; $p=11,13$ under GRH), because the trivial solutions $\pm(1,0,1),\pm(0,1,1)$ satisfy $4\mid ab$, $p\mid ab$, and $2,5,p\nmid c$, realizing $W_{1,0}=\texttt{200b1}$ at level $200$. [BCDF 2019](https://arxiv.org/pdf/1703.06530) · [Dahmen–Siksek 2014](https://arxiv.org/pdf/1309.4030)
