# Local exclusions for $A^3+B^5=C^{11}$

The [variable-exponent argument](ThreeFivePSecondCase.md) sets aside the prime 11. What can we recover at this exponent when $3\mid BC$ and $5\mid AC$? Starting from [Pacetti and Villagra Torcomian’s Frey family](https://arxiv.org/html/2512.17845v1#S7), the calculation treats both primes above 11 in $\mathbb Q(\sqrt5)$. It forces stable lines in the two residual representations and specific prime divisors of $C$.

The [genus-two argument](CuspExclusion.md) uses those lines and the divisors $19,31,59$ to exclude this branch. The two divisibility conditions remain part of that conclusion. [Research record](../research/results/curves.md#three-five-eleven-divisibility-branch)

Suppose positive integers satisfy $A^3+B^5=C^{11}$, $\gcd(A,B)=1$, $3\mid BC$, and $5\mid AC$. Local tests force **$1{,}740{,}853{,}256{,}652{,}510\mid C$**. Both residual Frey representations above 11 have the same semisimplification $\eta_3\eta_5\otimes(1\oplus\bar\chi_{11})$. Here $\bar\chi_{11}$ is the mod-11 cyclotomic character and $\eta_q$ is the quadratic character of $\mathbb Q(\sqrt5,\zeta_q)/\mathbb Q(\sqrt5)$. [Argument at 11](IsogenyCover.md#why-11-divides-c) · [Genus-two exclusion](CuspExclusion.md)

The result includes these earlier exclusions.

1. $C$ is odd and $15\mid C$.
2. $10\mid A$ and $3\mid C$.
3. $6\mid B$ and $5\mid C$.
4. $10\mid A$ and $3\mid B$.

Lean certifies the local arithmetic, matrix arguments, finite-field point counts and trace comparisons. The global argument uses the Frey representation and level lowering of Pacetti and Villagra Torcomian (PVT), the twisting theorem of Shemanske and Walling, the LMFDB Hecke catalogue and the finite-flat character theory of Tate and Oort. [PVT, §7](https://arxiv.org/html/2512.17845v1#S7) · [Twists of Hilbert modular forms, Proposition 5.1](https://people.maths.bris.ac.uk/~malhw/twists.pdf) · [LMFDB completeness](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/Completeness) · [Tate–Oort, §3](https://homepages.uni-regensburg.de/~nan25776/tate_oort_group_schemes_of_prime_order.pdf)

## The two representations above 11

Assume $3\mid BC$ and $5\mid AC$ throughout. A prime dividing $C$ divides neither $A$ nor $B$, by the equation and primitivity. In examples 2–4 the even left base forces $C$ odd. In example 4, $B$ is odd and $3\nmid A$.

In PVT's notation take $(a,b,c)=(B,-C,A)$, $K=\mathbb Q(\sqrt5)$ and $t=-B^5/A^3$. The weight-two normalization of the plus motive gives a compatible system over $K$ with coefficient field contained in $K$, cyclotomic determinant and trivial nebentypus. At each of the two coefficient primes above 11 the residue field is $\mathbb F_{11}$. Denote the corresponding residual representations by $\bar\rho_1,\bar\rho_2$. [PVT, §§2.3 and 7.1](https://arxiv.org/html/2512.17845v1#S2.SS3)

First suppose $C$ is odd, so exactly one of $A,B$ is even. The prime 2 is inert in $K$, and the representation has good reduction there. The parameter reduces to zero or infinity, and its unit part reduces to 1. Over $\mathbb Q(\zeta_{15})$ the residue field is $\mathbb F_{16}$. Evaluating PVT's two Jacobi-sum formulas gives the respective weight-two traces $-8,-7$. If $r$ is the residual trace over $\mathbb F_4$, the determinant there is 4. Squaring Frobenius gives $r^2-8\in\{-8,-7\}$, so $r^2=0$ or $1$. The discriminant of $X^2-rX+4$ is therefore 6 or 7 modulo 11, both nonsquares. This proves irreducibility over $\mathbb F_{11}$ for each representation. It also implies absolute irreducibility. Complex conjugation is an involution of determinant $-1$, so its two eigenlines are defined over $\mathbb F_{11}$. Any common invariant line over the algebraic closure would be defined over $\mathbb F_{11}$, contradicting irreducibility there. [PVT, equations (38) and (39)](https://arxiv.org/html/2512.17845v1#S7.E38)

PVT Theorem 7.8 applies to each irreducible residual representation separately. Here $3\mid ab$ and $5\mid bc$, so both conductor exponents are 2. Each such representation is congruent to a parallel weight-two newform of trivial character and exact level $N=(3)^2(\sqrt5)^2=(45)$, of norm 2025. For odd $C$ the preceding argument supplies irreducibility for both. [PVT, Theorem 7.8](https://arxiv.org/html/2512.17845v1#S7.Thmprop8)

## Form e and the signed trace at 2

Suppose $A$ is even. Write the Frey curve as $y^2=5x^6-12x^5+10tx^3+t^2$, with $t=-B^5/A^3$. The substitution $x=-B^2/(Au)$, $v=u^3y/t$ gives

$$
v^2=u^6+10Bu^3+12Au+5B^2.
$$

Putting $v=2Y+u^3+B$ gives the integral equation $Y^2+(u^3+B)Y=2Bu^3+3Au+B^2$. Both changes are defined over $\mathbb Q$. [PVT, §7.1, equation (32) and Proposition 7.1](https://arxiv.org/html/2512.17845v1#S7.E32)

At the prime $(2)$ of $K$, the residue field is $\mathbb F_4$. Since $B$ is odd, the fibre is $Y^2+(u^3+1)Y=1$. It is smooth. If the partial derivative $u^3+1$ vanishes, then $u\ne0$ and $Y^2=1$, so the other derivative $u^2Y$ is nonzero. On the reciprocal chart put $s=1/u$, $w=Y/u^3$. Its equation is $w^2+(1+s^3)w=s^6$. At $s=0$ the derivative in $w$ is 1. The two monic quadratic charts give a finite flat double cover of the projective line, hence a proper model.

There are **seven points** over $\mathbb F_4$. At $u=0$, the two elements of $\mathbb F_4\setminus\mathbb F_2$ solve $Y^2+Y=1$. At each of the three nonzero $u$, we have $u^3=1$ and the unique solution is $Y=1$. Two more points lie above infinity, with $w=0,1$. The trace of Frobenius on the Jacobian is therefore $4+1-7=-2$.

The two rank-two coefficient factors of the Jacobian each have trace with square 1 modulo 11 by the calculation over $\mathbb F_{16}$ above. Their traces sum to $-2$, so each is $-1\bmod 11$. The independent point count over $\mathbb F_{16}$ gives 31 points, consistent with the full Frobenius polynomial $(T^2+T+4)^2$ over $\mathbb F_4$. Among the 14 exact-level orbits, the earlier square test left only **e**, whose signed coefficient at $(2)$ is $+1$. Thus **every even-$A$ case with lowered level $(45)$ is excluded**, including case 4. This argument uses the exact coefficients in the catalogue. [LMFDB level of norm 2025 over $\mathbb Q(\sqrt5)$](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/?field_label=2.2.5.1&level_norm=2025)

### The same trace for every prime exponent greater than 13

Suppose $A,B,C>0$, $\gcd(A,B)=1$, $2\mid A$, $3\mid BC$ and $5\mid AC$. Then **$A^3+B^5=C^p$ has no solution for any prime $p>13$**. In particular this applies whenever $10\mid A$ and $3\mid B$.

Indeed, $B$ and $C$ are odd. Jaswal's Proposition 6.4 gives absolute irreducibility at every coefficient prime since $30\nmid C$. It also supplies the irreducibility input for $p=13$. Jaswal identifies a trace error in the derivation of PVT Corollary 7.7. In PVT's notation $(a,b,c)=(B,-C,A)$ we have $3\mid ab$ and $5\mid bc$, so Theorem 7.8 gives a congruence to a weight-two newform of exact level $(45)$. [Jaswal, Proposition 6.4 and §2.5](https://doi.org/10.5281/zenodo.23149238) · [PVT, Theorem 7.8](https://arxiv.org/html/2512.17845v1#S7.Thmprop8)

The good fibre at $(2)$ computed above depends only on $A$ being even and $B$ odd. Its point counts $7,31$ give the characteristic-zero Frobenius polynomial $(T^2+T+4)^2$. Both rank-two factors have determinant 4. Comparing the coefficients of $(T^2-rT+4)(T^2-sT+4)$ gives $r+s=-2$ and $rs=1$, so $r=s=-1$. The fourteen exact-level newform orbits have rational coefficients at $(2)$ in the set $\{-4,-3,-2,0,1,2,3,4\}$. A congruence at a prime above $p$ would imply $p\mid a_{(2)}+1$ in $\mathbb Z$, yet $1\le |a_{(2)}+1|\le5$ in every orbit. The full variable-exponent argument treats both parities of $A$ and forces $330\mid C$. [Lean point counts and Hecke table](../lean/Signature3511.lean) · [Uniform parity argument](UniformParity.md)

## Five quadratic self-twists

At any $q\in\{3,5\}$ dividing $C$, primitivity gives $q\nmid A B$ and $v_q(t-1)=11v_q(C)\ge11$. PVT Proposition 7.4 and the local-type argument in the proof of their Theorem B give special local type at the place of $K$ above $q$. On inertia a special representation is a character times a unipotent matrix. Every inertia trace is twice a unit and remains nonzero modulo 11, including when the unipotent part reduces to the identity. [PVT, Proposition 7.4](https://arxiv.org/html/2512.17845v1#S7.Thmprop4) · [PVT, proof of Theorem B](https://arxiv.org/html/2512.17845v1#S7.SS4)

Let $\eta_3$ and $\eta_5$ be the quadratic characters of $K(\zeta_3)/K$ and $K(\zeta_5)/K$. They have finite conductors $(3)$ and $(\sqrt5)$, respectively. Each extension is tamely ramified at the indicated prime and unramified at the other finite primes. A self-twist by $\eta_q$ gives equal traces for the form's Galois representation and its twist at every good Frobenius. By Chebotarev density and continuity the traces agree on every element, including after reduction. On an inertia element with $\eta_q=-1$, the trace must vanish. For $q\mid C$ this contradicts the preceding nonzero trace for either $\bar\rho_i$. [Galois representations of Hilbert CM forms, §1](https://mathweb.tifr.res.in/~eghate/hilbertCM.pdf)

It remains to identify the self-twists. Proposition 5.1 of Shemanske and Walling places each twist at level dividing $N$, since the central character is trivial and the square of the twisting conductor divides $N$. At a prime where the character is $+1$, the exact Hecke eigenvalue is preserved. The complete catalogue contains 22 newform orbits at levels dividing $N$, of which 14 have exact level $N$. The LMFDB records eigenvalues computed by rigorous algorithms and covers this field through level norm 4999. The following comparisons use those eigenvalues directly. [Twisting theorem](https://people.maths.bris.ac.uk/~malhw/twists.pdf) · [LMFDB reliability](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/Reliability) · [Coverage for field 2.2.5.1](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/browse/2/)

| Twist | Prime fixing the eigenvalue | Unique matches among all 22 orbits |
| --- | --- | --- |
| $\eta_3$ | $(2)$, of norm $4\equiv1\bmod3$ | The values $4,-4,1$ identify suffixes **c, d, e**, respectively. All three have rational coefficient field. |
| $\eta_5$ | $(11,1-3w)$, $w=(1+\sqrt5)/2$, of norm $11\equiv1\bmod5$ | Minimal polynomials $X^2+9X+19$ and $X^2-9X+19$ identify **h, l**, respectively. In each orbit this eigenvalue generates the coefficient field. |

Each twist consequently belongs to the original orbit. In the quadratic rows it fixes the actual eigenvalue, so it also fixes the field embedding and the individual normalized eigenform. All five self-twists follow in characteristic zero. The use of a prime above 11 in this identification takes place before reduction modulo 11.

### An independent exclusion of form e at 3 in case 4

Write $B=3b$. At the prime above 3, let $M=K_{(3)}(\pi)$ with $\pi^5=3$. Since $K_{(3)}/\mathbb Q_3$ is unramified, $T^5-3$ is Eisenstein and $\pi$ is a uniformizer of $M$. In the monic sextic above put $u=\pi X$, $v=\pi^3V$. The equation becomes

$$
V^2=X^6+10\pi^2bX^3+4AX+5\pi^4b^2.
$$

Its reduction is $V^2=X^6+\bar A X$. The right side has constant derivative $\bar A\ne0$. On the reciprocal chart the two points at infinity satisfy $w^2=1$ with $2w\ne0$. This smooth proper model gives good reduction, so inertia over $M$ acts trivially on both 11-adic factors and their reductions. [Serre–Tate, good reduction criterion, Theorem 1](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)

The self-twist $\eta_3$ of form **e** remains ramified over $M$. Indeed $M(\sqrt{-3})=M(\sqrt{-\pi})$ since $-3=-\pi^5$, and $T^2+\pi$ is Eisenstein. Choose an inertia element on which $\eta_3=-1$. The self-twist forces trace 0 for **e** there, while the Frey factor has trace 2. These differ modulo 11.

### The cubic extension at 5 when $5\mid A$

Write $A=5a$, so $5\nmid B$. At the prime above 5 of $K$, put $d=\sqrt5$ and take $M=K_{(d)}(\pi)$ with $\pi^3=d$. Since $d$ is a uniformizer, this extension is totally ramified of degree three. On the monic sextic put $u=\pi X$, $v=\pi^3V$. The integral model is

$$
V^2=X^6+2\pi^3BX^3+12\pi aX+B^2.
$$

Its special fibre $V^2=X^6+\bar B^2$ is smooth. The polynomial and its derivative $X^5$ have no common root. At the two points at infinity, $w^2=1$ and $2w\ne0$. The model gives good reduction over $M$, so its inertia acts trivially on both Frey factors.

Choose the sign of $d$ so that $s=\zeta_5+\zeta_5^{-1}=(d-1)/2$. The discriminant $D=s^2-4$ of $T^2-sT+1$ satisfies $4D=-2d(d+1)$. Its valuation over $M$ is 3 and stays odd over every unramified extension. Thus $M(\zeta_5)/M$ is ramified. On an inertia element where $\eta_5=-1$, the Frey trace is 2 and the self-twist forces trace 0 for **h** and **l**. This excludes both forms modulo 11. [Cyclotomic field data](https://www.lmfdb.org/NumberField/4.0.125.1)

## Exclusion for odd $C$

The signed trace excludes every case above with even $A$. In cases 1 and 2 one can also discard **e** by its self-twist at $3\mid C$, and in case 4 by the good reduction argument over $M$.

If $B$ is even, $t$ reduces to zero at 2, so the Hecke eigenvalue at $(2)$ must be 0 modulo 11. Only **a, f, h, l** pass. Since $5\mid AC$, either $5\mid C$ and the special inertia argument applies, or $5\mid A$ and the cubic extension argument applies. Both exclude **h, l**. The eigenvalue at either prime above 41 is 8 for each of **a, f**.

Fix one prime of $K$ above 41. The two form choices can differ, but both traces must reduce to 8. At an ordinary parameter they come from a single algebraic integer in $K$ reduced at the two coefficient primes above 11. A rational integer repeats. For a quadratic integer the sum and product of the residues equal its trace and norm modulo 11. The required pair is $(8+8,8^2)=(5,9)$ in $\mathbb F_{11}^2$. None of the 39 ordinary parameters gives this pair. At zero and infinity the residue degree doubles over $\mathbb Q(\zeta_{15})$. The two traces would both become $8^2-2\cdot41=4\bmod11$, and none of the boundary polynomials supplies that repeated residue. Finally, if $41\mid C$, the trace must be $\pm42\bmod11$, which excludes 8. This exhausts the possibilities. [PVT, §7.4 and equations (37)–(40)](https://arxiv.org/html/2512.17845v1#S7.SS4) · [Authors' trace tables](https://github.com/lucasvillagra/GFE-5p3/blob/e88f914c577ab6cf9a45e5cdd82c1993477fb423/Outputs/Data.txt)

## An exclusion when 15 divides the cubic base

**For every prime $p\ge11$, there is no positive primitive solution to $A^3+B^5=C^p$ with $15\mid A$ and $B\equiv\pm4\pmod9$.** Here $3\nmid BC$, so this extends the previous divisibility range.

Write $A_0=A/3^{v_3(A)}$. Its cube is $\pm1\bmod9$. With $(a,b,c)=(B,-C,A)$, PVT's condition $B^5\equiv\pm2A_0^3\bmod9$ is equivalent to $B\equiv\pm4\bmod9$. The conductor exponents at 3 and 5 are then both two, the latter because $5\mid A$. For the other four unit residues of $B\bmod9$ the theorem gives exponent three at 3, so the level-$(45)$ calculation covers precisely these two residues when $15\mid A$. [PVT, Theorem 7.8](https://arxiv.org/html/2512.17845v1#S7.Thmprop8) · [Lean residue check](../lean/Signature3511.lean)

Both residual factors are absolutely irreducible whenever $5\mid A$ and $p>5$. Over the maximal unramified extension at $\sqrt5$, a generator $\sigma$ of the cubic inertia quotient acts on the smooth model above by $(X,V)\mapsto(\zeta_3X,V)$, up to replacing $\sigma$ by its inverse. The quotient has equation $V^2=U^2+\bar B^2$ with $U=X^3$ and has genus zero. Consequently $1+\sigma+\sigma^2=0$ on its covering Jacobian, by pushforward and pullback of divisors. Good reduction transfers this identity to the residual representation. On either factor inertia has determinant one, so its two eigenvalues are the distinct primitive cube roots. The residue field has order five. Frobenius conjugates $\sigma$ to $\sigma^5$ and interchanges its two eigenlines. This excludes a global stable line and supplies the irreducibility hypothesis for level lowering. [Cubic model at 5](#the-cubic-extension-at-5-when-5mid-a) · [Jaswal, Lemma 2.20 and Proposition 6.4](https://doi.org/10.5281/zenodo.23149238)

At level $(45)$, even $C$ requires trace $\pm5$ at 2, and even $A$ requires $-1$. The catalogue has neither residue for $p\ge11$. For even $B$, trace zero at 2 and the cubic inertia test at 5 leave just forms **a** and **f**. At $p=11$ their common trace at 41 is excluded by the joint trace calculation above. For $p\ge13$ their common trace $-2$ at a fixed prime over 11 is excluded for every smooth residue pair and differs from both multiplicative possibilities modulo $p$. These cases exhaust the parities. At the higher conductor the remaining residues force $30\mid A$, $p\nmid C$ and the CM boundary congruence. For inert exponents only $B\equiv\pm1\bmod9$ remains. [Level 135](Level135.md) · [Comparison at 41](#exclusion-for-odd-c) · [Comparison at 11](UniformParity.md#odd-right-hand-base)

## Even $C$ and residual irreducibility

When $2\mid C$, the plus motive has multiplicative reduction at $(2)$ and its reductions above 11 are unramified there. If either residual representation is irreducible, the level-lowering congruence requires the newform coefficient at $(2)$ to be $\pm(4+1)\bmod 11$. None of the 14 orbits at level $(45)$ has either residue. Hence any such solution must have **both** residual representations reducible. [PVT, Theorem 2.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop1) · [PVT, equation (40)](https://arxiv.org/html/2512.17845v1#S7.E40)

The smooth local models above give independent tests for irreducibility. For a smooth genus-two curve over $\mathbb F_q$, let $N_1,N_2$ be its point counts over $\mathbb F_q,\mathbb F_{q^2}$. The trace formula, Newton identities and the Weil pairing give the monic Frobenius polynomial $T^4-sT^3+cT^2-qsT+q^2$, with $s=q+1-N_1$ and $c=(s^2-(q^2+1-N_2))/2$. Enumerating both fields for every nonzero base residue gives the following values, including both points at infinity.

| Condition | Residue curve over the prime field | $N_1$ | $N_2$ | Frobenius polynomial |
| --- | --- | ---: | ---: | --- |
| $3\mid B$ | $V^2=X^6+\bar A X$ over $\mathbb F_3$ | 4 | 10 | $T^4+9$ |
| $5\mid A$ | $V^2=X^6+\bar B^2$ over $\mathbb F_5$ | 6 | 46 | $(T^2+5)^2$ |

For $3\mid B$, the model already exists over $\mathbb Q_3(\sqrt[5]{3})$ with residue field $\mathbb F_3$. Adjoining $K_{(3)}$ gives an unramified quadratic extension. If $F_3$ denotes Frobenius of the first field on the full Tate module, Cayley–Hamilton gives $F_3^4=-9I$. Over the second field Frobenius acts by $F_9=F_3^2$, since the Jacobian has good reduction. An eigenvalue of $F_9$ in $\mathbb F_{11}$ would satisfy $x^2=-9\equiv2\bmod11$, which is impossible.

For $5\mid A$, the cubic extension of $K_{(d)}$ has residue field $\mathbb F_5$. Its Frobenius polynomial has no root modulo 11, since $-5\equiv6\bmod11$ is a nonsquare. In each case the two rank-two factors account for the full Tate module over $K$. A global invariant $\mathbb F_{11}$-line in either factor would give an eigenvalue for the indicated local Frobenius. Thus both factors are irreducible, and oddness gives absolute irreducibility as above.

It follows that an even-$C$ solution in the stated range requires $3\nmid B$ and $5\nmid A$. The hypotheses $3\mid BC$ and $5\mid AC$ then force $30\mid C$.

## The reducible characters force a factor of 29

Fix either representation. Write $\lambda$ for the character of an invariant $\mathbb F_{11}$-line, and $\omega=\bar\chi_{11}$. The determinant of the representation is $\omega$, so the quotient character is $\omega/\lambda$. At 3 and 5, both dividing $C$, special local type gives equal inertia eigenvalues, as above. Their product is 1 since $\omega$ is unramified there. Thus $\lambda^2$ is unramified at 3 and 5. PVT Theorem 2.1 gives unramifiedness at every other finite prime away from 11 and finite flatness at both primes above 11, including when $11\mid C$. [PVT, Theorem 2.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop1) · [Golfieri Madriaga–Pacetti, Theorem 4.3](https://sweet.ua.pt/apacetti/papers/Fermat.pdf)

At each prime $\mathfrak p_i\mid11$ the local field is $\mathbb Q_{11}$. The flat closure of the line in a finite flat model is a finite flat group of order 11. The Tate–Oort classification gives $\lambda|_{I_i}=\omega^{e_i}|_{I_i}$ with $e_i\in\{0,1\}$ since the absolute ramification index is 1. Apply global reciprocity to $\lambda^2$ and the totally positive unit $u=((1+\sqrt5)/2)^2$. Its residues at the two primes are 5 and 9. The local unit formula gives $5^{2e_1}9^{2e_2}=1\bmod11$. As $5^2=3$ and $9^2=4\bmod11$, this forces $e_1=e_2=e$. The character $\lambda^2\omega^{-2e}$ is unramified at every finite prime and trivial at real places since it is a square. The ordinary class number of $K$ is 1, so this character is trivial. Therefore $\lambda=\theta\omega^e$ with $\theta^2=1$, and the semisimplification is $\theta\otimes(1\oplus\omega)$. [Tate–Oort, §3, Lemmas 6–7 and Theorem 3](https://homepages.uni-regensburg.de/~nan25776/tate_oort_group_schemes_of_prime_order.pdf) · [Class number of $\mathbb Q(\sqrt5)$](https://www.lmfdb.org/NumberField/2.2.5.1)

Fix a prime of $K$ above 29. Its norm is 29, so each residual trace must be $\pm30$, giving 8 or 3 modulo 11. The two coefficient factors can have independent signs. If $29\nmid C$, there are three cases for the parameter. At an ordinary parameter the required sum and product of the two residues are $(5,9)$, $(6,9)$, or $(0,2)$ modulo 11. None of the 27 ordinary parameters has any of these pairs. At zero or infinity, Frobenius over $\mathbb Q(\zeta_{15})$ is squared. The required trace there is $30^2-2\cdot29=6\bmod11$, whereas the boundary trace is $-58=8\bmod11$. Lean checks all these comparisons. The Python check also counts points directly on the integral sextic for every one of the 812 residue pairs with $A^3+B^5\ne0\bmod29$, using 29 scaling orbits. Thus $29\mid C$, giving $870\mid C$. [PVT, §7.4](https://arxiv.org/html/2512.17845v1#S7.SS4) · [Point-count verification](../scripts/verify_signature3511.py)

## Identifying the quadratic character

Write $\theta$ for either of the two characters obtained above. At the primes above 11 the local formula for $\lambda$ shows that $\theta=\lambda\omega^{-e}$ is unramified. It is also unramified outside 3, 5 and 11. At each of 3 and 5, the residue characteristic is odd, so there is only one possible nontrivial quadratic character on inertia. The characters $\eta_3,\eta_5$ realize these two inertia characters separately. Multiplying $\theta$ by suitable powers of them therefore gives a quadratic character unramified at every finite prime. The narrow class number of $K$ is 1. Indeed, the ordinary class number is 1 and the units $-1,(1+\sqrt5)/2$ realize all four sign patterns at the real places. Global reciprocity now gives $\theta=\eta_3^i\eta_5^j$ for $i,j\in\{0,1\}$. [Field and unit data](https://www.lmfdb.org/NumberField/2.2.5.1)

The signs of $\theta$ at 2 and 29 determine the exponents. At each prime the special fibre of the curve has genus-zero normalization and two rational ordinary double points. Its dual graph has one vertex and two loops. Frobenius acts by $+1$ on a loop when its two branches are rational and by $-1$ when they are exchanged. Resolving a node of greater thickness only subdivides the loop. The semistable Tate-module filtration has graph homology and its cyclotomic-twisted dual as the two nonzero graded pieces. If both loops have sign $s$, the Frobenius polynomial on the full Tate module is $(T-s)^2(T-sq)^2$ for residue field size $q$. [Dokchitser, Dokchitser and Morgan, equation (1.2) and Theorem 1.5](https://discovery.ucl.ac.uk/id/eprint/10094210/1/skew.pdf)

- **At 2**, $A,B$ are odd, so the integral fibre above is $Y^2+(u^3+1)Y=u+1$ over $\mathbb F_4$. Put $D=u^2+u+1$ and $Y=u+DZ$. Cancelling $D^2$ gives $Z^2+(u+1)Z+1=0$, hence $u=Z+Z^{-1}+1$. This parametrizes the rational normalization. The two roots of $D$ are the nodes, both with $Y=u$. The branches have distinct slopes because $D$ has simple roots and the quadratic in $Z$ has derivative $u+1\ne0$ there. For $Z\in\mathbb F_4^\times$, the value $Z+Z^{-1}+1$ is 0 or 1, so neither branch at either node is rational. The two points above infinity are smooth by the reciprocal chart. Thus both loops have sign $-1$.
- **At 29**, $29\mid C$ gives $t=1$ in the residue field. The original sextic factors as $(x^2-x-1)^2(5x^2-2x+1)$. Its normalization is the smooth conic $z^2=5x^2-2x+1$. The two nodes have $x=6,24$. Above them, $z^2$ equals $24=13^2$ and $20=7^2$ respectively in $\mathbb F_{29}$. Both nodes have two distinct rational branches, so both loops have sign $+1$.

At $q=4$ and $q=29$, the eigenvalue sets $\{1,q\}$ and $\{-1,-q\}$ are disjoint modulo 11. The signs therefore apply to each of the two rank-two representations. Cyclotomic Frobenius acts on $\zeta_m$ by raising it to $q$. At 2 the signs of $(\eta_3,\eta_5)$ are $(+,-)$, and at 29 they are $(-,-)$. Thus $(-1)^j=-1$ and $(-1)^{i+j}=+1$, giving $i=j=1$ for both representations.

## Further forced prime divisors

For any rational prime $p>11$ split in $K$, a prime of $K$ above $p$ has norm $p$. If $p\nmid C$, both rank-two Frobenius traces must therefore be $r=\eta_3(p)\eta_5(p)(p+1)\bmod11$. This fixes their signs even when $p\mid A$ or $p\mid B$.

Use the monic sextic $v^2=u^6+10Bu^3+12Au+5B^2$ for all residue pairs $(A,B)$ with $A^3+B^5\ne0\bmod p$. A common root of the sextic and its derivative would force $A^3+B^5=0$, as certified in Lean. The two points at infinity are smooth. For each such pair the Python verification counts points over $\mathbb F_p$ and $\mathbb F_{p^2}$. The required sum and product of factor traces are $2r$ and $r^2$ modulo 11. Scaling $(u,v)$ by $(h,h^3)$ identifies the curves for $(A,B)$ and $(h^5 A,h^3 B)$, where $h\ne0$. The program checks that its orbits cover exactly the admissible pairs. [Exact point-count verification](../scripts/verify_signature3511.py)

The Lean computation independently uses quadratic character sums. The trace of a monic sextic over either field is $-1-\sum_x\chi(f(x))$, with $\chi(0)=0$. In $\mathbb F_{p^2}=\mathbb F_p(\sqrt d)$, the character of $u+v\sqrt d$ equals the prime-field character of $u^2-dv^2$. The required traces of Frobenius and its square are $2r$ and $2r^2-4p$. For unit pairs, $s=B^5/A^3$ gives the representative $(s^3,s^2)$, with $s=-1$ excluded. On the axes the computation uses one representative per power coset. [Lean point-count certificates](../lean/SplitPrimeSieve.lean) · [Scaling identities](../lean/Signature3511.lean)

| Split prime $p$ | Required $r\bmod11$ | Good residue pairs | Scaling orbits | Orbits matching both tests |
| ---: | ---: | ---: | ---: | ---: |
| 19 | 2 | 342 | 21 | 0 |
| 29 | 8 | 812 | 29 | 0 |
| 31 | 10 | 930 | 37 | 0 |
| 41 | 2 | 1640 | 45 | 0 |
| 59 | 5 | 3422 | 59 | 0 |
| 61 | 7 | 3660 | 67 | 0 |

These are all the split primes in $11<p\le61$. At 29 the earlier test already excluded either sign independently. Each prime in the table must divide $C$. Including $2,3,5$ gives $75{,}613{,}658{,}370\mid C$.

At the coefficient prime 11, the two characters give two independent lines of unramified character $\theta$ on a $K$-isogenous surface. Torsion reduction and point counts force $11\mid C$, giving $831{,}750{,}242{,}070\mid C$. [Coefficient-prime argument](IsogenyCover.md#why-11-divides-c)

At the inert primes $p=7,13,23$ the residue field of $K$ has size $q=p^2$. Here $q\equiv1\bmod3$ and $q\equiv4\bmod5$, so $\eta_3\eta_5=-1$ on Frobenius. If $p\nmid C$, the total trace on the smooth sextic is $-2(q+1)\bmod11$. Direct enumeration gives the following exclusions. The Lean certificate uses the scaling orbits of the rational residues of $(A,B)$, and the independent Python count visits every good pair.

| Inert prime $p$ | Required total trace mod 11 | Good pairs | Scaling orbits | Matching pairs |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 10 | 42 | 9 | 0 |
| 13 | 1 | 156 | 15 | 0 |
| 23 | 7 | 506 | 23 | 0 |

Consequently $D=2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot19\cdot23\cdot29\cdot31\cdot41\cdot59\cdot61=1{,}740{,}853{,}256{,}652{,}510$ divides $C$. In lowest terms $t=-m/n$ has $m=B^5$, $n=A^3$ and $D^{11}\mid m+n$. Thus $\max(m,n)\ge D^{11}/2>10^{167}$. The genus-two argument works at all heights. [Lean trace counts](../lean/SplitPrimeSieve.lean) · [Lean divisibility and height](../lean/Signature3511.lean) · [Genus-two argument](CuspExclusion.md)

## Reproduction

The two Lean commands check the local proofs and the split-prime sieve. The Python command independently counts the points and compares the Hecke data with the public SQL mirror using the PostgreSQL client `psql`. A clone with the pinned dependencies can run both Lean checks with `lake build`. [LMFDB access information](https://www.lmfdb.org/api/options)

```sh
ssh -T len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -DwarningAsError=true -j1 --stdin' < Signature3511.lean
ssh -T len '/opt/lean/bin/lean -DwarningAsError=true -j1 --stdin' < SplitPrimeSieve.lean
python3 -B verify_signature3511.py --lmfdb
```
