# Local exclusions for \(A^3+B^5=C^{11}\)

**Claim.** For positive integers \(A,B,C\) with \(\gcd(A,B)=1\) and \(A^3+B^5=C^{11}\), each of the following is impossible.

1. \(C\) is odd and \(15\mid C\).
2. \(10\mid A\) and \(3\mid C\).
3. \(6\mid B\) and \(5\mid C\).
4. \(10\mid A\) and \(3\mid B\).

This computer-assisted argument uses the Frey representation and level-lowering theorem of Pacetti and Villagra Torcomian (PVT), the twisting theorem of Shemanske and Walling, and the exact Hecke eigenvalue catalogue of the LMFDB. The local arithmetic, matrix arguments and finite comparisons have Lean certificates. The modular theorems and catalogue completeness enter by citation. [PVT, §7](https://arxiv.org/html/2512.17845v1#S7) · [Twists of Hilbert modular forms, Proposition 5.1](https://people.maths.bris.ac.uk/~malhw/twists.pdf) · [LMFDB completeness](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/Completeness)

## The two representations above 11

Suppose a solution satisfies one of these conditions. A prime dividing \(C\) divides neither \(A\) nor \(B\), by the equation and primitivity. Thus in cases 2–4 the even left base forces \(C\) odd. All four cases give \(3\mid BC\) and \(5\mid AC\). In case 4, \(B\) is odd and \(3\nmid A\).

In PVT's notation take \((a,b,c)=(B,-C,A)\), \(K=\mathbb Q(\sqrt5)\) and \(t=-B^5/A^3\). The weight-two normalization of the plus motive gives a compatible system over \(K\) with coefficient field contained in \(K\), cyclotomic determinant and trivial nebentypus. At each of the two coefficient primes above 11 the residue field is \(\mathbb F_{11}\). Denote the corresponding residual representations by \(\bar\rho_1,\bar\rho_2\). [PVT, §§2.3 and 7.1](https://arxiv.org/html/2512.17845v1#S2.SS3)

The prime 2 is inert in \(K\), and exactly one of \(A,B\) is even. The representation has good reduction there. The parameter reduces to zero or infinity, and its unit part reduces to 1. Over \(\mathbb Q(\zeta_{15})\) the residue field is \(\mathbb F_{16}\). Evaluating PVT's two Jacobi-sum formulas gives the respective weight-two traces \(-8,-7\). If \(r\) is the residual trace over \(\mathbb F_4\), the determinant there is 4. Squaring Frobenius gives \(r^2-8\in\{-8,-7\}\), so \(r^2=0\) or \(1\). The discriminant of \(X^2-rX+4\) is therefore 6 or 7 modulo 11, both nonsquares. This proves irreducibility over \(\mathbb F_{11}\) for each representation. It also implies absolute irreducibility. Complex conjugation is an involution of determinant \(-1\), so its two eigenlines are defined over \(\mathbb F_{11}\). A common invariant line over an algebraic closure would be one of these lines, whereas Frobenius at 2 preserves neither. [PVT, equations (38) and (39)](https://arxiv.org/html/2512.17845v1#S7.E38)

Apply PVT Theorem 7.8 to each coefficient prime separately. Its hypothesis is residual irreducibility. Here \(3\mid ab\) and \(5\mid bc\), so both conductor exponents are 2. Each representation is congruent to a parallel weight-two newform of trivial character and exact level \(N=(3)^2(\sqrt5)^2=(45)\). Its norm is 2025. [PVT, Theorem 7.8](https://arxiv.org/html/2512.17845v1#S7.Thmprop8)

## Form e and the signed trace at 2

Suppose \(A\) is even. Write the Frey curve as \(y^2=5x^6-12x^5+10tx^3+t^2\), with \(t=-B^5/A^3\). The substitution \(x=-B^2/(Au)\), \(v=u^3y/t\) gives
\[
v^2=u^6+10Bu^3+12Au+5B^2.
\]
Putting \(v=2Y+u^3+B\) gives the integral equation \(Y^2+(u^3+B)Y=2Bu^3+3Au+B^2\). Both changes are defined over \(\mathbb Q\). [PVT, §7.1, equation (32) and Proposition 7.1](https://arxiv.org/html/2512.17845v1#S7.E32)

At the prime \((2)\) of \(K\), the residue field is \(\mathbb F_4\). Since \(B\) is odd, the fibre is \(Y^2+(u^3+1)Y=1\). It is smooth. If the partial derivative \(u^3+1\) vanishes, then \(u\ne0\) and \(Y^2=1\), so the other derivative \(u^2Y\) is nonzero. On the reciprocal chart put \(s=1/u\), \(w=Y/u^3\). Its equation is \(w^2+(1+s^3)w=s^6\). At \(s=0\) the derivative in \(w\) is 1. The two monic quadratic charts give a finite flat double cover of the projective line, hence a proper model.

There are **seven points** over \(\mathbb F_4\). At \(u=0\), the two elements of \(\mathbb F_4\setminus\mathbb F_2\) solve \(Y^2+Y=1\). At each of the three nonzero \(u\), we have \(u^3=1\) and the unique solution is \(Y=1\). Two more points lie above infinity, with \(w=0,1\). The trace of Frobenius on the Jacobian is therefore \(4+1-7=-2\).

The two rank-two coefficient factors of the Jacobian each have trace with square 1 modulo 11 by the calculation over \(\mathbb F_{16}\) above. Their traces sum to \(-2\), so each is \(-1\bmod 11\). The independent point count over \(\mathbb F_{16}\) gives 31 points, consistent with the full Frobenius polynomial \((T^2+T+4)^2\) over \(\mathbb F_4\). Among the 14 exact-level orbits, the earlier square test left only **e**, whose signed coefficient at \((2)\) is \(+1\). Thus **every even-\(A\) case with lowered level \((45)\) is excluded**, including case 4. This argument uses the exact coefficients in the catalogue. [LMFDB level of norm 2025 over \(\mathbb Q(\sqrt5)\)](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/?field_label=2.2.5.1&level_norm=2025)

## Five quadratic self-twists

At any \(q\in\{3,5\}\) dividing \(C\), primitivity gives \(q\nmid A B\) and \(v_q(t-1)=11v_q(C)\ge11\). PVT Proposition 7.4 and the local-type argument in the proof of their Theorem B give special local type at the place of \(K\) above \(q\). On inertia a special representation is a character times a unipotent matrix. Every inertia trace is twice a unit and remains nonzero modulo 11, including when the unipotent part reduces to the identity. [PVT, Proposition 7.4](https://arxiv.org/html/2512.17845v1#S7.Thmprop4) · [PVT, proof of Theorem B](https://arxiv.org/html/2512.17845v1#S7.SS4)

Let \(\eta_3\) and \(\eta_5\) be the quadratic characters of \(K(\zeta_3)/K\) and \(K(\zeta_5)/K\). They have finite conductors \((3)\) and \((\sqrt5)\), respectively. Each extension is tamely ramified at the indicated prime and unramified at the other finite primes. A self-twist by \(\eta_q\) gives equal traces for the form's Galois representation and its twist at every good Frobenius. By Chebotarev density and continuity the traces agree on every element, including after reduction. On an inertia element with \(\eta_q=-1\), the trace must vanish. For \(q\mid C\) this contradicts the preceding nonzero trace for either \(\bar\rho_i\). [Galois representations of Hilbert CM forms, §1](https://mathweb.tifr.res.in/~eghate/hilbertCM.pdf)

It remains to identify the self-twists. Proposition 5.1 of Shemanske and Walling places each twist at level dividing \(N\), since the central character is trivial and the square of the twisting conductor divides \(N\). At a prime where the character is \(+1\), the exact Hecke eigenvalue is preserved. The complete catalogue contains 22 newform orbits at levels dividing \(N\), of which 14 have exact level \(N\). The LMFDB records eigenvalues computed by rigorous algorithms and covers this field through level norm 4999. The following comparisons use those eigenvalues directly. [Twisting theorem](https://people.maths.bris.ac.uk/~malhw/twists.pdf) · [LMFDB reliability](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/Reliability) · [Coverage for field 2.2.5.1](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/browse/2/)

| Twist | Prime fixing the eigenvalue | Unique matches among all 22 orbits |
| --- | --- | --- |
| \(\eta_3\) | \((2)\), of norm \(4\equiv1\bmod3\) | The values \(4,-4,1\) identify suffixes **c, d, e**, respectively. All three have rational coefficient field. |
| \(\eta_5\) | \((11,1-3w)\), \(w=(1+\sqrt5)/2\), of norm \(11\equiv1\bmod5\) | Minimal polynomials \(X^2+9X+19\) and \(X^2-9X+19\) identify **h, l**, respectively. In each orbit this eigenvalue generates the coefficient field. |

Each twist consequently belongs to the original orbit. In the quadratic rows it fixes the actual eigenvalue, so it also fixes the field embedding and the individual normalized eigenform. All five self-twists follow in characteristic zero. The use of a prime above 11 in this identification takes place before reduction modulo 11.

### An independent exclusion of form e at 3 in case 4

Write \(B=3b\). At the prime above 3, let \(M=K_{(3)}(\pi)\) with \(\pi^5=3\). Since \(K_{(3)}/\mathbb Q_3\) is unramified, \(T^5-3\) is Eisenstein and \(\pi\) is a uniformizer of \(M\). In the monic sextic above put \(u=\pi X\), \(v=\pi^3V\). The equation becomes
\[
V^2=X^6+10\pi^2bX^3+4AX+5\pi^4b^2.
\]
Its reduction is \(V^2=X^6+\bar A X\). The right side has constant derivative \(\bar A\ne0\). On the reciprocal chart the two points at infinity satisfy \(w^2=1\) with \(2w\ne0\). This smooth proper model gives good reduction, so inertia over \(M\) acts trivially on both 11-adic factors and their reductions. [Serre–Tate, good reduction criterion, Theorem 1](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)

The self-twist \(\eta_3\) of form **e** remains ramified over \(M\). Indeed \(M(\sqrt{-3})=M(\sqrt{-\pi})\) since \(-3=-\pi^5\), and \(T^2+\pi\) is Eisenstein. Choose an inertia element on which \(\eta_3=-1\). The self-twist forces trace 0 for **e** there, while the Frey factor has trace 2. These differ modulo 11.

## The two parity cases

The signed trace excludes every case above with even \(A\). In cases 1 and 2 one can also discard **e** by its self-twist at \(3\mid C\), and in case 4 by the good reduction argument over \(M\).

If \(B\) is even, \(t\) reduces to zero at 2, so the Hecke eigenvalue at \((2)\) must be 0 modulo 11. Only **a, f, h, l** pass. Since \(5\mid C\), self-twisting by \(\eta_5\) excludes **h, l**. The eigenvalue at either prime above 41 is 8 for each of **a, f**.

Fix one prime of \(K\) above 41. The two form choices can differ, but both traces must reduce to 8. At an ordinary parameter they come from a single algebraic integer in \(K\) reduced at the two coefficient primes above 11. A rational integer repeats. For a quadratic integer the sum and product of the residues equal its trace and norm modulo 11. The required pair is \((8+8,8^2)=(5,9)\) in \(\mathbb F_{11}^2\). None of the 39 ordinary parameters gives this pair. At zero and infinity the residue degree doubles over \(\mathbb Q(\zeta_{15})\). The two traces would both become \(8^2-2\cdot41=4\bmod11\), and none of the boundary polynomials supplies that repeated residue. Finally, if \(41\mid C\), the trace must be \(\pm42\bmod11\), which excludes 8. This exhausts the possibilities. [PVT, §7.4 and equations (37)–(40)](https://arxiv.org/html/2512.17845v1#S7.SS4) · [Authors' trace tables](https://github.com/lucasvillagra/GFE-5p3/blob/e88f914c577ab6cf9a45e5cdd82c1993477fb423/Outputs/Data.txt)

## Reproduction

The first command checks the Lean proofs. The second recomputes the local trace tables and compares every catalogue and sieve input with the public SQL mirror. The mirror check uses the PostgreSQL client \(\texttt{psql}\). [LMFDB access information](https://www.lmfdb.org/api/options)

```sh
ssh -T len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -DwarningAsError=true -j1 --stdin' < Signature3511.lean
python3 -B verify_signature3511.py --lmfdb
```
