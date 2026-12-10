# A necessary degree-11 number field

Suppose $A^3+B^5=C^{11}$ is a positive primitive solution in the branch with $330\mid C$. Put $s=B^5/C^{11}$ and $\phi(T)=(3T^2+T+1)^5(1-5T)$. Then $E=\mathbb Q[T]/(\phi(T)-s)$ is a field of signature $(1,5)$. Its discriminant and normal closure have the following restrictions.

| Condition | $\operatorname{disc} E$ | Possible Galois group of the normal closure |
| --- | --- | --- |
| $B^{10}\equiv89\bmod121$ | $-15^{10}11^9$ | $S_{11}$ |
| $B^{10}\not\equiv89\bmod121$ | $-15^{10}11^{11}$ | $S_{11}$ or $\mathbb F_{11}\rtimes\mathbb F_{11}^{\times}$ |

In the affine case $E$ is isomorphic to one of $\mathbb Q(\sqrt[11]{3^i5})$, $1\le i\le10$. Putz gives the Belyi map and ramification bounds for general coefficients. His nine nonexistence results have specific non-unit coefficients. We specialize his map here using $3,5,11\mid C$. The verifier checks the derivative, local coefficient valuations and residue tests used below. [Putz, §§1.2 and 5.2–5.3](https://research.vu.nl/files/367784086/Thesis_CasperPutz.pdf) · [Finite arithmetic verifier](../scripts/verify_putz.py)

## The completions

Write $a=-1215$ for the leading coefficient of $\phi$. Its derivative is $-165T^2(3T^2+T+1)^4$. The map is strictly decreasing on $\mathbb R$, giving a single real root. For $p\mid C$ write $k=v_p(C)\ge1$. Every root satisfies $v_p(\phi(T))=-11k$. If $v_p(T)\ge-1$, this valuation is at least $-6$ at 3 and at least $-10$ at 5. Thus $v_p(T)<-1$ at both primes, and the leading term dominates. Hence $v_3(T)=-k-5/11$ and $v_5(T)=-k-1/11$. The denominator forces total ramification of degree 11 at each prime and irreducibility over $\mathbb Q$. Both extensions are tame with discriminant exponent 10.

At every $p\nmid165$ the Belyi polynomial gives good tame reduction. The critical points above 0 are the two distinct roots of $3T^2+T+1$, of ramification index 5, and the only critical point above 1 is $T=0$, of index 3. Infinity has index 11. For example, $\phi(T)-1=T^3H(T)$ has $H(0)=-55$, and $3(1/5)^2+1/5+1=33/25$. Primes dividing $B,A,C$ meet the respective branch values to orders $5v_p(B),3v_p(A),11v_p(C)$. Each contact order is divisible by the corresponding branch index. Over the maximal unramified extension the local unit factor of a tame parameter has an $e$th root by Hensel’s lemma, so all these specializations are unramified. [Putz, Theorem 1.2](https://research.vu.nl/files/367784086/Thesis_CasperPutz.pdf)

At 11 use $X=CT$ and
$$
F(X)=(3X^2+CX+C^2)^5(C-5X)-B^5.
$$
Each root is a unit. Modulo 121 this polynomial is $aX^{11}-B^5$. Indeed $\phi'$ has all coefficients divisible by 11, so every nonleading, nonconstant coefficient of $\phi$ is divisible by 11, and its contribution to $F$ has another factor $C$. At every unit $x$, $F'(x)=-165x^2(3x^2+Cx+C^2)^4$ has valuation 1. The unique residue root lifts to a root modulo 121 exactly when $(B^5/a)^{10}\equiv1\bmod121$. Because $a^{10}\equiv78\bmod121$, this means $B^{10}\equiv89\bmod121$.

If the lift fails, translating by the residue root makes $F/a$ Eisenstein. The translated root is a uniformizer, so its derivative gives the different, with field-discriminant exponent 11. If the lift succeeds, $F(x+11h)\equiv F(x)+11hF'(x)\bmod11^3$ since every coefficient of $(X-x)^j$ for $1\le j\le10$ vanishes modulo 11. Choose $h$ to lift to modulus $11^3$ and apply Hensel's lemma. At this rational root $r$, the polynomial $F(r+X)/(aX)$ is Eisenstein of degree 10. The completion is a product of $\mathbb Q_{11}$ and a tame totally ramified field of degree 10, giving discriminant exponent 9. The negative sign of the global discriminant follows from the five complex pairs.

At each $p\in\{2,7,13,19,29,31,41,59,61\}$ dividing $C$ the reduction $aX^{11}-B^5$ is separable. Since $11\nmid p-1$ it has a nonzero root in $\mathbb F_p$, and rescaling yields $X^{11}-1$. The residue degrees are $(1,10)$ at $2,7,13,19,29,41,61$ and $(1,5,5)$ at $31,59$.

## The affine possibility

Frobenius at 2 acts as a 10-cycle. The list of transitive degree-11 groups leaves exactly the affine group of order 110 and $S_{11}$. Indeed the even groups lack a 10-cycle and the remaining dihedral group of order 22 has no element of order 10. [Butler–McKay, Table 11A](https://doi.org/10.1080/00927878308822884) · [Jones’s degree-11 table](https://hobbes.la.asu.edu/Groups/group-data/degree11.html)

Suppose the normal closure $M$ has affine group. Let $K$ be the fixed field of its subgroup of translations. The cyclic group $\mathrm{Gal}(K/\mathbb Q)$ has order 10. The tame inertia groups at 3 and 5 have order 11 in $M$, so $K$ is unramified away from 11 and at most tamely ramified there. Kronecker–Weber and the conductor bound give $K=\mathbb Q(\zeta_{11})$. The action on translations is $\chi_{11}^j$ with $j$ coprime to 10. Arithmetic Frobenius at 3 acts on the tame inertia at 3 by cubing. Since $3\bmod11$ has order 5, this forces $j=1\bmod10$. [Milne, *Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Kummer theory pairs the translations with the radical line in $K^\times/K^{\times11}$, with values in $\mu_{11}$. As both translations and $\mu_{11}$ have character $\chi_{11}$, the radical line is fixed pointwise. For any generator $[u]$, $[N_{K/\mathbb Q}u]=[u]^{10}$, also a generator. Thus $M=K(\sqrt[11]{m})$ for some rational $m$. All complements of the translations are conjugate, giving $E\simeq\mathbb Q(\sqrt[11]{m})$.

Outside $3,5,11$, every $v_p(m)$ is a multiple of 11 by unramifiedness. If $v_{11}(m)$ were nonzero modulo 11, taking a power and multiplying by an eleventh power would give a local Eisenstein polynomial $X^{11}-11u$ for a unit $u$, with different exponent 21. The computed discriminants exclude this. At 3 and 5, $v_p(m)$ must be nonzero modulo 11 because every local unit has an eleventh root. A further power and rational eleventh-power scaling set the exponent of 5 to one and the exponent of 3 to some $1\le i\le10$. Since $3^{10}=1\bmod121$ and $5^{10}=78\bmod121$, each of these ten radicands is a unit failing the eleventh-power test at 11. Therefore the affine group requires the wild row.

At $23\mid C$, the residue field contains all eleventh roots of unity. The binomial fibre splits completely precisely when $B^5/a\equiv\pm1\bmod23$, or $B\equiv\pm10\bmod23$. Otherwise it is irreducible of degree 11. For the ten pure fields, $3^i5\equiv\pm1\bmod23$ exactly when $i=2$. Consequently, in the affine case $B\equiv\pm10\bmod23$ is equivalent to $E\simeq\mathbb Q(\sqrt[11]{45})$.

For example, $\mathbb Q(\sqrt[11]{15})$ actually has the wild discriminant, signature, and all the stated residue degrees. These field invariants alone leave candidates. A solution would additionally require an element $T\in E$ satisfying the stated Belyi specialization with all three power conditions.
