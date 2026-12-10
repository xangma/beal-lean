# The level-(45) branch for variable prime exponent

Let $p\ge13$ be prime and suppose that $A,B,C$ are positive integers with

$$ A^3+B^5=C^p,\qquad \gcd(A,B)=1,\qquad 3\mid BC,\qquad 5\mid AC. $$

Then **$330\mid C$**. In particular both $A$ and $B$ must be odd. At every coefficient prime of $K=\mathbb Q(\sqrt5)$ above $p$, the semisimplification of the Frey representation is $\theta\oplus\theta\bar\chi_p$, where $\theta$ cuts out $\mathbb Q(\zeta_{15})^+/K$. A second argument forces a prime divisor $\ell$ of $C$ satisfying $\ell\equiv\pm1\bmod p$ and $\ell\ge2p-1$. These are necessary conditions on the remaining even-$C$ case. [Prime-divisor argument](EvenRightBase.md)

## Inputs and scope

Write $(X,Y,Z)=(B,A,C)$ in Jaswal's notation and $(a,b,c)=(B,-C,A)$ in Pacetti–Villagra Torcomian (PVT). Primitivity makes the three bases pairwise coprime. An irreducible residual factor of the Frey Jacobian at $t=-B^5/A^3$ comes from a Hilbert newform of parallel weight two, trivial character and exact level $(45)$. Indeed $3\mid ab$ and $5\mid bc$ give conductor exponents $2,2$. These are the first divisibility cases in both parts of Theorem 7.8. [PVT, Theorem 7.8](https://arxiv.org/html/2512.17845v1#S7.Thmprop8)

We use Jaswal's Proposition 6.4 for reducibility. For every $p\ge7$ and every coefficient prime above it, reducibility forces $30\mid C$ and gives the two characters in the statement. Equivalently, $30\nmid C$ gives absolute irreducibility. The proposition uses the preprint inputs (T2.1), (P7.4)(a) at 3 and (Ex0) of its §2.5. They specify residual ramification and finiteness at $p$, potentially multiplicative reduction at 3 near $t=1$, and the conductor exponent at 3. This avoids the erroneous trace used in the derivation of the bound in PVT Corollary 7.7. We also use PVT level lowering. These arithmetic inputs are external to Lean. Jaswal's Theorem 6.23 treats the wider condition $3\mid C$ or $5\mid C$ with exceptional exponents. The level and trace calculations below apply to every prime $p\ge13$ under our two divisibility hypotheses. [Jaswal, §§2.5 and 6.2, Theorem 6.23, version 1.0](https://doi.org/10.5281/zenodo.23149238)

## Odd right-hand base

If $C$ is odd, exactly one of $A,B$ is even and every residual factor is absolutely irreducible. The smooth fibres of the integral Frey model at the prime $(2)$ of norm 4 give the following counts. [Integral model](../lean/Signature3511.lean) · [Independent point counts](../scripts/verify_signature3511.py)

| Even base | Affine fibre | Points over $\mathbb F_4$ | Points over $\mathbb F_{16}$ | Rank-two trace |
| --- | --- | ---: | ---: | ---: |
| $A$ | $y^2+(x^3+1)y=1$ | 7 | 31 | $-1$ |
| $B$ | $y^2+x^3y=x$ | 5 | 33 | $0$ |

For even $B$ the fibre is smooth away from $x=0$ because its $y$ derivative is $x^3$. At $(0,0)$ the $x$ derivative is 1. The chart at infinity has two points satisfying $w^2+w=0$ and $w$ derivative 1. In both rows the counts determine the genus-two Frobenius polynomial. It is $(T^2+T+4)^2$ in the first row and $(T^2+4)^2$ in the second. Each rank-two factor has determinant 4, which determines the individual traces displayed above. [Even-$A$ fibre](Signature3511.md#form-e-and-the-signed-trace-at-2) · [Lean certificates](../lean/Signature3511.lean)

The fourteen exact-level orbits have integer coefficients at $(2)$ in $\{-4,-3,-2,0,1,2,3,4\}$. None is congruent to $-1\bmod p$. At trace zero only **a, f, h, l** survive. The last two have a self-twist by $\eta_5$, the character of $K(\zeta_5)/K$. If $5\mid C$, the Frey representation is special at 5, with inertia trace twice a unit. If $5\mid A$, it has good reduction over a totally ramified cubic extension at 5, over which $\eta_5$ is still ramified. In either case there is an inertia element with nonzero Frey trace and $\eta_5=-1$, whereas a self-twist forces its trace to vanish. This works in every characteristic considered here. The two remaining forms **a, f** both have coefficient $-2$ at the same prime $\mathfrak q=(11,1-3\varphi)$, $\varphi=(1+\sqrt5)/2$. [Self-twist identification and local models](Signature3511.md#five-quadratic-self-twists) · [Hecke data for form a](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/2.2.5.1/holomorphic/2.2.5.1-2025.1-a) · [Form f](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/2.2.5.1/holomorphic/2.2.5.1-2025.1-f)

If $11\mid C$, the multiplicative trace at $\mathfrak q$ is $\pm12\bmod p$. Its differences from $-2$ have absolute values $10,14$, neither divisible by a prime $p\ge13$. If $11\nmid C$, the good-reduction calculation below excludes $-2$. This completes the odd-$C$ exclusion, including the exponent $p=13$. [PVT, equation (40)](https://arxiv.org/html/2512.17845v1#S7.E40)

## Even right-hand base

If $2\mid C$, an irreducible factor would give a level-$(45)$ form with $a_{(2)}\equiv\pm5\bmod p$ at the multiplicative prime $(2)$. Every catalogue value differs from each of these integers by an absolute value between 1 and 9. Thus **every** coefficient prime above $p$ gives a reducible factor. Proposition 6.4 gives $30\mid C$ and $\theta\oplus\theta\bar\chi_p$ at each factor. [PVT, equation (40)](https://arxiv.org/html/2512.17845v1#S7.E40) · [Jaswal, Proposition 6.4](https://doi.org/10.5281/zenodo.23149238)

At $\mathfrak q\mid11$, $\theta=\eta_3\eta_5$ has value $-1$, since $11\equiv-1\bmod3$ and $11\equiv1\bmod5$. Good reduction would therefore require the trace $-(11+1)=-12$ at every coefficient prime. The calculation below excludes it, so $11\mid C$. Together with $30\mid C$ this proves $330\mid C$.

## The calculation at 11

When $11\nmid C$ the Frey curve has the smooth monic model

$$v^2=u^6+10Bu^3+12Au+5B^2.$$

Let $\alpha\in\mathcal O_K$ be the compatible rank-two Frobenius trace at the fixed spatial prime $\mathfrak q$. A rational candidate $r$ at **every** coefficient prime over $p$ implies $\alpha-r\in p\mathcal O_K$, since $p$ is unramified. This also covers an inert $p$, where there is just one coefficient prime. Consequently $p$ divides both $S-2r$ and $P-r^2$, where $S=\operatorname{Tr}_{K/\mathbb Q}\alpha$ and $P=\operatorname{N}_{K/\mathbb Q}\alpha$. For the two point counts $N_1,N_2$ over $\mathbb F_{11},\mathbb F_{121}$ we have

$$ S=12-N_1,\qquad P=\frac{S^2-(122-N_2)}2-22. $$

Every one of the 110 residue pairs with $A^3+B^5\ne0\bmod11$ is included, also when $11\mid A$ or $11\mid B$. The table gives each value of $\gcd(S-2r,P-r^2)$ and its multiplicity. No entry has a prime factor greater than 7.

| Required $r$ | Gcd values | Corresponding multiplicities |
| ---: | --- | --- |
| $-2$ | $1,3,4,5,8$ | $48,20,12,20,10$ |
| $-12$ | $1,4,5,7,24,28$ | $58,2,20,10,10,10$ |

Lean computes the integer traces by quadratic characters over $\mathbb F_{11}(\sqrt2)$. An independent Python calculation counts square roots in a polynomial basis. The online check compares every coefficient in the Hecke table with the public LMFDB mirror. [Lean enumeration](../lean/SplitPrimeSieve.lean) · [Python enumeration and Hecke comparison](../scripts/verify_signature3511.py)
