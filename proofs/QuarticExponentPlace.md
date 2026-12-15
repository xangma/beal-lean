# Testing the unit vector at the exponent prime

[Research record](../research/results/quartic.md#unit-vectors-at-the-quartic-exponent-prime) · [Replay](../scripts/verify_quartic_exponent_place.py) · [Split prime bounds](QuarticProjectionBounds.md)

For the [nine remaining fields](QuarticTracePower.md#scope), fix an allowed pair $(u,C)$ and a prime $p\ge5$ dividing $a$ with $p\nmid mW$. Assume $g$ is squarefree modulo $p$, all the indicated coefficients are integral at $p$ and $u,C$ are units there. Splitting is unnecessary. The global vector $n$ of the [two power conditions](QuarticTracePower.md#two-power-conditions-in-one-field) must satisfy the following additional linear equations for at least one of $p+1$ directions.

## Reduction modulo the square of the exponent

Let $R=\mathcal O_F/p\mathcal O_F$, a product of finite fields of degrees $f_i$ by the discriminant assumption. Set $P=p^{\operatorname{lcm}_i f_i}$. For an element integral at $p$ and a unit at $p$, respectively, define in $R$
$$
 \Delta(x)=(x^P-x)/p\bmod p,\qquad
 \ell(e)=(e^{P-1}-1)/p\bmod p .
$$
Reduction modulo $p$ makes the $P$th power map the identity. Expanding modulo $p^2$ gives $\Delta(x+pJ)=\Delta(x)-J$ and $\ell(ef)=\ell(e)+\ell(f)$.

With $K=MA-WLB$ from the [two families of forms](QuarticProjectionBounds.md#two-families-of-simple-zeros), the power equation is
$$
 K^2=WCz^p\prod_l e_l^{n_l}.
$$
In each component where $K$ is a unit, use $\Delta(K)=K\ell(K)$ and $\ell(z^p)=0$. In a zero component the unramified valuation satisfies $2v(K)=p v(z)$, hence $v(K)\ge p$. Both sides of the following equation vanish in that component. Thus even if $p\mid U$,
$$
 2\Delta(K)=K\left(\ell(WC)+\sum_l n_l\ell(e_l)\right)\quad\text{in }R. \tag{1}
$$

The coefficients $A,B$ are $p$-integral and not both zero modulo $p$. Indeed $b/\beta^k=A+sB$ is integral at every place over $p$ and so is its conjugate. Taking sum and difference uses only the units 2 and $s$. Simultaneous vanishing would imply $p\mid Z,V$ by the norm and trace of $f$, contradicting primitivity.

Put $D=\langle M,L\rangle_{\mathbb F_p}\subset R$. This plane has dimension two by distinctness of the geometric zeros of the $K_i$. Choose representatives $K_0=M+xL$ for $x\in\{0,\ldots,p-1\}$ and $K_0=L$. For one such representative $K=r K_0+pJ$ with $r$ a rational $p$-adic unit and $J$ reducing into $D$. Now
$\Delta(rK_0)=r\Delta(K_0)+r\ell(r)K_0$. Projecting (1) into the vector space $R/D$ eliminates $J$, $\ell(r)$ and $\ell(W)$, leaving
$$
 \boxed{\quad 2\Delta(K_0)-K_0\ell(C)
       \equiv \sum_l n_l K_0\ell(e_l)\pmod D.\quad} \tag{2}
$$

If $1,\ell(e_1),\ldots,\ell(e_{m-1})$ span $R$, each direction gives an affine line in $\mathbb F_p^{m-1}$. Indeed multiplication by $K_0$ followed by projection onto $R/D$ is surjective. This is immediate for a unit. Otherwise at most one geometric coordinate vanishes, so the missing factor is rational by Frobenius stability. The plane surjects onto that factor since the corresponding form is nonzero. The scalar column maps to zero, leaving rank $m-2$ on the unit columns. Consequently each class admits at most $p(p+1)$ vectors. Equation (2) remains necessary without the rank assumption.

For the same direction also test the square class. Use $(A:B)=(1:-x/W)$ or $(0:1)$ respectively. In each factor take the quadratic character of the nonzero residues of $(LA+MB)/u$. The characters must all be positive in even degrees and must agree across odd degrees. Indeed a common scalar in $\mathbb F_p^\times$ has character equal to its base-field character raised to the residue degree. Zero residues impose no condition in this test.

## A direction that survives the power condition

In the fields $(m,W)=(5,31),(7,127)$ the replay verifies the exact identity
$$
                    (L-M)^2=2^{m-1}C
$$
for the single allowed class with the chosen generator at two. The direction $(W:1)$ gives $K=W(M-L)$ and $H/C=W2^{m-1}$. Hence the **zero vector** passes the projective power condition at every good split prime, for every admissible exponent. All components of $H/C$ are the same nonzero scalar. It also passes (2) at every good exponent prime, because $K^2/C$ is a rational unit there. This shows why discarding the square condition can defeat both tests. The direction is a witness for a relaxation only.

For $m=5,W=31$, at $p=251$ the direction passes the split square test at $4519,57731$ and fails at $173191$. At $p=379$ the corresponding primes are $19709,212999$ and $356261$. The script also checks that the third local set lacks the zero vector in each case.

## Finite replay

Run `uv run scripts/verify_quartic_exponent_place.py`. For all 49 primes from 211 through 499 in each of the nine fields the spanning check succeeds. For each class, intersect the allowed vectors of one split prime with (2) over all directions at $p$. Check the extra square condition only for passing directions. If any class survives, try the next split prime on its own against the same test at $p$. The following counts refer to the first successful choice in that order.

| Conditions at $p$ | First split prime | Second | Third | Vectors left after the first, counted by class |
|---|---:|---:|---:|---:|
| Equation (2) | 418 | 20 | 3 | 25 |
| Equation (2) and square | 428 | 12 | 1 | 13 |

There were 2,592,688 initial vectors counted by class. PARI performs exponentiation in the polynomial ring modulo $g,p^2$. Division by $p$ is checked coefficient by coefficient. A basis of the annihilator of $D$ gives the quotient coordinates. The array calculations use signed 64-bit integers with entries reduced modulo $p\le499$ and inner dimensions at most seven, so even an unreduced inner product is below $7\cdot500^2$ for reduced inputs. The two-prime [separate replay](QuarticTracePower.md#extension-through-499) establishes the same exclusions independently of (2).

Neither full rank at every larger $p$ nor the existence of a conflicting small split prime follows from this calculation.
