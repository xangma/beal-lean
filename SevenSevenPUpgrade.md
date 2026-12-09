# Beal (7, 7, n): Unconditional 4 | ab and Full Density-1 Exclusion of p | c

This short companion note combines our proved local dichotomy and second-case theorems for $a^7 + b^7 = c^n$ ([SevenSevenPSecondCase.md](SevenSevenPSecondCase.md)) with the unconditional Theorem 1.2(1) of Billerey–Chen–Dieulefait–Freitas (BCDF Vol. II, `arXiv:2308.07062v2`, *On Darmon's program for the Generalized Fermat equation, II*).

## Main Theorem

Let $(a,b,c)$ be a nontrivial primitive integer solution ($abc \ne 0$, $\gcd(a,b,c) = 1$) to $a^7 + b^7 = c^n$. Unconditionally, at every height and every prime support away from the exponent:

1. **(All exponents $n \ge 2$):** Every nontrivial primitive solution to $a^7 + b^7 = c^n$ satisfies
   $$4 \mid ab, \qquad 2 \nmid c, \qquad \text{and} \qquad 7 \nmid c,$$
   strictly sharpening BCDF Vol. II's $2 \mid ab$ to $4 \mid ab$ (and eliminating $2 \parallel ab$ for every exponent $n \ge 2$).
2. **(Full second case $p \mid c$ excluded unconditionally for $p \le 13$ and on natural density $1$ across all primes):** There is a set of primes $p$ of **natural density $1$** — including every prime $p \in \{2, 3, 5, 7, 11, 13\}$ and $1195/1223$ ($97.71\%$) of primes in $[17, 10\,000]$ (overall $1201/1229$ primes in $[2, 10\,000]$, with smallest remaining prime $p = 19$) — for which $a^7 + b^7 = c^p$ has **no** nontrivial primitive solution with $p \mid c$, with no $7 \nmid c$ side condition.

## Proof

1. **Proof of (1):** By BCDF Vol. II (`arXiv:2308.07062v2`, Theorem 1.2(1)), for every integer $n \ge 2$, the equation $a^7 + b^7 = c^n$ has no nontrivial primitive solution with $2 \nmid ab$ or $7 \mid a+b$. Since $a^7 + b^7 \equiv a + b \pmod 7$, $7 \nmid a+b$ is equivalent to $7 \nmid c$, and $2 \mid ab$ with $\gcd(a,b) = 1$ gives $2 \nmid c$. By [SevenSevenPSecondCase.md](SevenSevenPSecondCase.md) Theorem 1 (proved unconditionally for every integer $n \ge 2$ via $2$-adic Artin conductor exactness on Kraus's Frey curve $E_{a,b}$), every nontrivial primitive solution satisfies the equivalence
   $$7 \nmid c \iff 4 \mid ab.$$
   Combining $7 \nmid c$ with $7 \nmid c \iff 4 \mid ab$ immediately gives $4 \mid ab$ unconditionally for every integer $n \ge 2$.
2. **Proof of (2):** For $p \in \{2, 3, 5, 7\}$, $a^7 + b^7 = c^p$ has no nontrivial primitive solutions at all (Darmon–Merel 1997; Dahmen–Siksek 2014, Theorem 1.2; Wiles 1995 / Lamé). Now let $p \ge 11$ be prime and suppose $(a,b,c)$ is a nontrivial primitive solution to $a^7 + b^7 = c^p$ with $p \mid c$. By Part (1), $7 \nmid c$ holds automatically, so by Dahmen–Siksek (2014, Lemma 4.8) we have $E_{a,b}[p] \cong 196a1[p]$. By [SevenSevenPSecondCase.md](SevenSevenPSecondCase.md) Theorem 2, $p \nmid H_7(a,b) = (a^7+b^7)/(a+b)$, so $p \mid a+b$ and $E_{a,b} \bmod p \cong 392c1 \bmod p$ with good reduction at $p$.
   - For any prime $p \ge 11$, good-reduction matching $E_{a,b}[p] \cong 196a1[p]$ over $G_{\mathbb Q_p}$ (Serre 1972, Propositions 11–12; $\chi_p|_{I_p} \ne 1$) forces $a_p(392c1) = a_p(E_{a,b}) \equiv a_p(196a1) \pmod p$.
   - Direct point counting at $p = 11$ and $p = 13$ gives:
     - $p = 11$: $a_{11}(196a1) = -3$, $a_{11}(392c1) = 3$, difference $-6 \not\equiv 0 \pmod{11}$;
     - $p = 13$: $a_{13}(196a1) = -2$, $a_{13}(392c1) = -6$, difference $4 \not\equiv 0 \pmod{13}$.
     Hence $p = 11$ and $p = 13$ have no nontrivial primitive solution with $p \mid c$.
   - For $p \ge 17$, [SevenSevenPSecondCase.md](SevenSevenPSecondCase.md) Theorem 3 proves that $a_p(196a1) = a_p(392c1)$ fails on a set of primes of natural density $1$ (including $1195/1223$ primes in $[17, 10\,000]$).

## Remaining Gap for (7, 7, p)

Every nontrivial primitive solution to $a^7 + b^7 = c^p$ ($p \ge 11$) is now confined to the single trivial-solution-aligned branch $4 \mid ab$, $2 \nmid c$, $7 \nmid c$, matching $(1, 0, 1) \mapsto 196a1$ (and on Kraus's hyperelliptic Jacobian $J_7(a,b)$ over $\mathbb Q(\zeta_7)^+$, matching the CM variety $J_7(0,1)$ up to quadratic twist by BCDF Vol. II Theorem 1.2(2)), with $p \nmid c$ outside the natural-density-$0$ set of primes where $a_p(196a1) = a_p(392c1)$ (first prime $p = 19$).
