# A degree-72 norm for the exponent-19 pairing

For the branch $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$, an explicit element of a degree-72 field can now be used to compute the remaining Cassels–Tate sign under $q=0$. The equation $N_{D/F}(z)=k_0$ has a solution in $D^\times$ unconditionally. The target $k_0$ has absolute norm $-171$, the smallest absolute value of a norm attained by an integral representative of its squareclass in $F$. An integral solution of this exact equation must generate one of twelve explicit ideals. A quadratic in the quartic generator always gives the required norm squareclass for some two coefficients in $F$. Each of the twelve ideals also supplies an integral squareclass witness after adding two factors over one auxiliary prime. Constructing either witness remains open. [Quadratic representatives](QuadraticNorm19.md) · [Auxiliary prime theorem](QuarticIdeals19.md) · [Rank obstruction](CuspLog19.md) · [Conic sign formula](NormConic19.md) · [Field and target certificate](../data/QuarticField19.json)

## From a quartic element to the sign

Let $F$ be the degree-18 spread field, $E/F$ the cubic bitangent field, $\phi=(1+\sqrt5)/2$ and $\kappa=-3(1+5\phi)$. The stored ordinary unit $\epsilon$ represents the connecting class $\beta$. The 54 elements $y^i\epsilon^j$ for $0\le i<18$, $0\le j<3$ form a rational basis of $E$, where $y$ is the certified generator of $F$. Expressing $\epsilon^3$ in this basis gives its minimal polynomial $Z^3-s_1Z^2+s_2Z-1$ over $F$. In particular $N_{E/F}\epsilon=1$ exactly. [Cubic field](CubicTower19.md) · [Unit](NormUnits19.md)

Write $D=F[X]/(Q)$, where

$$Q(X)=X^4-2s_1 X^2-8X+s_1^2-4s_2.$$

Choose square roots $r_i$ of the three conjugates of $\epsilon$ with $r_1r_2r_3=1$. The roots of $Q$ are the four signed sums $\pm r_1\pm r_2\pm r_3$ with an even number of minus signs. Their three partitions into pairs correspond to the three $r_i^2$. Choosing a member of a partition also chooses the sign of $r_i$. Thus the partition field is $E$ and the pair field is $M=E(\sqrt\epsilon)$. The quartic is irreducible and its partition cubic has discriminant class $-19$. Transitivity and the surjection onto $S_3$ force the quartic Galois group to have order divisible by 12. The only subgroup of order 12 in $S_4$ is $A_4$, whose image on the partitions has order three. Hence the group is $S_4$. [Exact field reconstruction](../scripts/verify_quartic_norm19.py)

Write $z=H(X)\bmod Q$. For $r^2=\epsilon$, put $g=X^2-2rX+2\epsilon-s_1-2/r$ and $u+vr=\operatorname{Res}(g,H)$. The identity $Q=g\bar g$ gives

$$u^2-\epsilon v^2=N_{D/F}z.$$

If the right side is $\kappa t^2$ for any $t\in F^\times$, then $v\ne0$ since $\kappa$ is nonsquare in $E$. Writing $\sqrt\kappa=\phi(2\theta-1)$ as in the conic evaluator, the norm of $(u-\phi t)+(2\phi t)\theta$ is $\epsilon v^2$. This gives the required point on the $\beta$-conic. Tignol's norm identity for these resolvents gives $F^\times\cap N_{M/E}M^\times=F^{\times2}N_{D/F}D^\times$. The previously verified splitting of $(\kappa,\epsilon)_E$ already proves existence up to a square. [Tignol, Proposition 3.1](https://arxiv.org/pdf/1704.04072) · [Lean factorization and coordinate identities](../lean/NormConic19.lean)

## The exact target and the twelve ideals

The certificate specifies $g_0\in\mathcal O_F$ by the integral numerator of $g_0 f'(y)$ for the defining polynomial $f$ of $F$. Set $k_0=\kappa/g_0^2$. Its principal ideal is $\mathfrak p_3\mathfrak p_{19}$ with norms 9 and 19. These are the two primes where every representative of $[\kappa]$ has odd valuation. Every integral representative has absolute norm of magnitude at least $9\cdot19$, and $N_{F/\mathbf Q}k_0=-171$ attains that bound. Every squareclass witness generates $D$ over $\mathbf Q$. The compact equation has precisely one subfield in each of the degrees $1,2,18,72$, counting the two endpoints. Its proper subfields therefore lie in $F$, and their elements and products have fourth-power relative norm. [Subfield enumeration](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#nfsubfields)

The following local checks prove that $k_0$ is an exact norm.

- At the places over $3,5,19$ and at infinity, $\epsilon$ has a square root in $E\otimes_F F_v$. Changing its sign if needed makes its cubic norm one. Its trace is an $F_v$-root of $Q$, so the local algebra of $D$ has a linear factor and its norm is surjective.
- At both places over 2 the cubic algebra splits as $F_v^3$. The local Galois group lies in the Klein four kernel on the partitions. Its action on the four roots is free, so the factors of $D\otimes_F F_v$ are copies of one elementary abelian extension. Its quadratic characters are given by the three squareclasses of the local images of $\epsilon$, whose product is one. All six Hilbert symbols of $k_0$ with those images equal $+1$. Local reciprocity puts $k_0$ in the norm group.
- At every other finite place the cubic splitting field is unramified and adjoining square roots of units in odd residue characteristic preserves unramifiedness. The target is a unit there, and norms on units of unramified local extensions are surjective.

The Hasse norm principle for $S_4$-quartic fields now gives $k_0\in N_{D/F}D^\times$. The absolute signature of $D$ is $(12,30)$. Counting fixed points on the vertices, pairs and partitions gives the permutation-character identity $1+\chi_{\rm pairs}=\chi_{\rm vertices}+\chi_{\rm partitions}$. The conductor–discriminant formula gives $|d_D|=|d_M d_F/d_E|=2^{120}3^{32}5^{36}19^{58}$, using $N_{E/\mathbf Q}\mathfrak d_{M/E}=2^{24}$. This determines the maximal order used for the ideal calculation. [Monnet, Theorem 2.1](https://arxiv.org/pdf/2210.06992) · [Local reciprocity](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Base discriminants](CubicTower19.md) · [Quadratic conductors at 2](DyadicConductors19.md)

| Prime of $F$ | Relative $(e,f)$ in $D$ | Choices in an ideal of relative norm $(k_0)$ |
|---|---|---:|
| $\mathfrak p_3$ | $(1,1)$ four times | 4 |
| $\mathfrak p_{19}$ | $(1,1)$ twice and $(2,1)$ once | 3 |

All twelve products contain one prime from each row. To find an integral solution it suffices to principalize one product and correct its generator by a unit with the required relative norm. The sign calculation accepts a square multiple of $k_0$, so a generator of any **odd power** of a product also suffices if its unit discrepancy can be removed modulo squares. Existence of the field norm allows denominators. Multiplying a fractional witness by an integer clears them and changes its quartic norm by a fourth power.

At the two marked primes, **eight valuation-parity profiles cover every squareclass witness**, including fractional ones. The certificate gives a generator of $\mathfrak p_{19}$ of norm 19. Dividing $k_0$ by it generates $\mathfrak p_3$ with norm $-9$. Above each prime the valuation parities of any witness have odd sum, since every relative residue degree is one. Multiplying by the base generator at 3 toggles all four parities, so one can retain a single odd prime in four ways. The generator at 19 toggles the two unramified primes and preserves parity at the ramified one. This leaves two choices, one unramified prime or the ramified prime. Both scalars change the relative norm by a fourth power and affect no other prime. Other primes can occur in a fractional solution or a solution up to squares.

There are exactly **ten independent squareclass bits** in the possible base-unit discrepancy. For an ordinary $F$-unit the only local norm obstructions occur at 2. In the degree-two dyadic completion, all three pair characters are unramified and vanish on units. At the degree-16 completion their product is trivial, leaving at most two independent tests. The certificate exhibits two ordinary units with independent Hilbert-symbol vectors there. Thus the local tests have rank two on the 12-dimensional space $U_F/U_F^2$. The Hasse norm principle identifies the ten-dimensional kernel with $(U_F\cap N_{D/F}D^\times)/U_F^2$. If $h(E)$ is odd, ordinary $D$-units realize all ten bits. Their unconditional image remains open. [Conditional unit correction](QuarticIdeals19.md#when-the-auxiliary-prime-can-be-removed) [Unit witnesses](../data/QuarticField19.json) · [Local and ideal arithmetic](../scripts/verify_quartic_norm19.gp)

## Reproduction

```sh
uv run --python 3.12 verify_quartic_norm19.py --gp gp
lake build NormConic19
```

To work with the twelve ideal lattices in PARI, run the commands below from the repository root. `quartic_nf` contains the compact maximal order, `quartic_ideals` lists all twelve ideal matrices, `quartic_parity_ideals` gives the eight representatives, and `k0` is the target in `F0`. `q_relative_element` converts a compact field element into its representative $H$ over $F$.

```sh
uv run --python 3.12 verify_quartic_norm19.py --gp-input /tmp/beal-quartic.gp
gp -fq -s 260000000 /tmp/beal-quartic.gp verify_bitangent19_arithmetic.gp verify_middle19_reciprocity.gp quadratic_norm19.gp verify_quartic_norm19.gp
```

Pass `--element element.json` to the first verification command to evaluate a witness. Supply one array of up to 72 rational coefficients in ascending powers of the compact generator, using strings for fractions. The driver checks the relative norm squareclass, converts the element to conic coordinates and passes the point to the existing sign evaluator. [Conic formula and sign convention](NormConic19.md)
