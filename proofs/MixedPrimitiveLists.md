# Primitive solution lists for the 54 mixed equations

Exactly **three of the 54 signed equations** admit a rescaling to one of Jaswal’s four models that preserves integral primitive coordinates. They have $E=2x^3,\ M=3y^3,\ O=z^4$, with any of $E,M,O$ as the height. Part (e) excludes all three at every height. Of the other 51 rows, 21 admit a rational rescaling but force a common prime in the image, and 30 admit no rational rescaling. [Original 54 rows](MixedPowerAssignments.md#the-remaining-coefficient-equations) · [Jaswal, Theorem 1.1(d)–(g)](https://manvirjaswal.github.io/papers/seven-equations/jaswal-seven-generalized-fermat-equations.pdf#page=2)

Assume a positive primitive equality in three nonunit powers fails the same-term test. In any of its mixed presentations put $E=2^i x^a,\ M=3^j y^b,\ O=z^g$, with positive pairwise coprime roots. Only $E$ is divisible by 2 and only $M$ by 3. The genuine powers give
$$
 v_2(E)=Pk=i+a v_2(x),\qquad v_3(M)=ph=j+b v_3(y),\qquad
 z=w_0^{\operatorname{lcm}(g,r)/g}>1.
$$
Here $P,p$ are distinct primes at least five, $k,h\ge1$, and $r$ is the selected label of $O$. The proof uses these full depths even if a base itself is a power. The restrictions on labels in the original table continue to apply.

## Primitive rescaling at a prime of one term

Fix an ordering of the coordinates preserving their degrees $d_i$. A rational diagonal transfer multiplies the equation by one common scalar and each coordinate by a rational number. At a prime $\ell$, let $h$ be the valuation of the scalar, $s_i,t_i$ the source and target coefficient valuations, and $D_i$ the valuations of the **full source terms**. The rescaling and the target coordinate valuations must satisfy
$$
 h+s_i-t_i\equiv0\pmod{d_i},\qquad
 v_\ell(\text{target coordinate }i)=(h+D_i-t_i)/d_i.                  \tag{1}
$$

**Lemma.** Suppose the coefficients and source coordinates are integral at $\ell$. Just one source term $o$ is divisible by $\ell$, with $0<s_o<d_o$ and $D_o>\max_i t_i$. Suppose at most one target coefficient is divisible by $\ell$, all $t_i\ge0$ and $\max_i t_i<\min_i d_i$. An integral image with ordinary gcd prime to $\ell$ requires $h=0$ and $t_i=s_i$ for every $i$. Matching valuations permit zero valuations for all rescalings at this prime.

Indeed, integrality of the two other coordinates gives $h\ge\max_{i\ne o}t_i\ge0$. The image at $o$ has positive valuation. A unit among the two other coordinates therefore gives $h=t_j$ for one of them. For the other, $h-t_i$ is nonnegative, smaller than $d_i$ and a multiple of $d_i$, hence zero. Both target coefficients there have valuation $h$. At least one is zero, so $h=0$. The congruence at $o$ gives $s_o=t_o$. This allows the scalar to depend on the point, including its full depths. It also accounts for every possible further normalization within the target equation.

## Rational and primitive matches

In Jaswal’s coordinate order the signed coefficient vectors in (d), (e), (f), (g) are $(2,-1,1)$ at degrees $(4,4,3)$ and $(1,3,2),(1,4,1),(1,3,1)$ at degrees $(4,3,3)$. At both 2 and 3 the largest target valuation is at most two, while the unique full source depth is at least five. Thus the lemma requires the two coefficients to occur on the same respective coordinates with exactly the same residues as in the source. Only (e) has both primes. Its primitive match is precisely $(a,b,g)=(3,3,4)$, $(i,j)=(1,1)$.

For a rational match alone, the two entries of repeated degree $d$ must have the same $t_i-s_i\bmod d$ at each prime. This suffices for the valuations by the Chinese remainder theorem since 3 and 4 are coprime. Combining the two prime valuations gives rational coordinate factors supported on 2 and 3. One common sign orients the quartic in (e)–(g), and each signed cube has its own sign. The two quartics of (d) would have to occur with opposite signs.

| Source degrees on $E,M,O$ | Primitive, excluded | Rational only | No rational match |
|---|---|---|---|
| $(3,3,4)$ | $(1,1)$ to (e), 3 rows | $(2,2)$ to (e) with the cubes exchanged, 3 rows | $(1,2),(2,1)$, 6 rows |
| $(4,3,3)$ | 0 | All 18 rows to (g) | 0 |
| $(4,4,3)$ | 0 | 0 | All 24 rows |

For the first row type the two cube coefficients differ modulo cubes at **both** primes. Only (e) does so, and the same permutation has to work at both. For $(2,2)$ the least integral scalar has valuation 4 at each prime. Every target coordinate is then divisible by 6. In the second type the cube coefficients agree at 2 and differ at 3. This permits only (g), with its coefficient 3 on $M$ for $j=1$ and on $O$ for $j=2$. At 2 its scalar has valuation $0\bmod3$ and $-i\bmod4$, hence at least $3i$ for integrality. Every target coordinate is even. In the third type only (d) has the required degrees. Its fourth-power coefficients agree at 3, whereas the source valuations are $0$ and $j\in\{1,2,3\}$ modulo four. This rules it out for every sign. In particular the nonunit point reported in (g) cannot be invoked for any row.

All three height placements remain for the other three pairs in the first type, for $(i,j)\in\{1,2,3\}\times\{1,2\}$ in the second and for $(i,j)\in\{1,2,3\}^2\setminus\{(2,2)\}$ in the third. In the last two types $i=2$ makes $E$ a square and forces $p=5$. In the last type $j=2$ makes $M$ a square and forces $P=5$. The prior restrictions also exclude $r=p$ when $E$ is a square and $r=P$ when $M$ is a square. These label-dependent exclusions leave the corresponding coefficient rows in the count. [Square cases and original label restrictions](MixedPowerAssignments.md#the-remaining-coefficient-equations)

## The three exclusions

Write (e) as $w^4+3v^3+2u^3=0$. In the direct match take $w=z$. The pairs $(v,u)$ for heights $E,M,O$ are respectively $(y,-x),(-y,x),(-y,-x)$. They give ordinary gcd-one coordinates with $2\mid u$, $3\mid v$ and $|w|>1$. The only listed points are $(w,v,u)=(\pm1,-1,1)$. Their absolute terms give $1+2=3$ with height $M$, incompatible with the required nonunits and depths. The exclusion holds for every allowed $P,p,r$ and every multiplicity. [Jaswal, §§7–8](https://manvirjaswal.github.io/papers/seven-equations/jaswal-seven-generalized-fermat-equations.pdf#page=21)

The part of the preprint’s proof needed here can be narrowed further. In $K=\mathbb Q(\phi)$, $\phi^3=12$, put $\psi=\phi^2/2$, $\pi=2+\phi+\psi$ and $\eta=1+3\phi-3\psi$. For a primitive point equation (7.2) gives
$$
 2u+v\phi=-\eta^\nu\pi^2\gamma^4,\qquad \gamma\in\mathcal O_K,\quad \nu\bmod4.
$$
The norm is $-4w^4$. At the unique prime above 2 the factor has valuation two and $\gamma$ is a unit there. The factor is prime to 3 and away from six is coprime to its cofactor by $\gcd(u,v)=1$. The field has class number one and $\eta$ generates the norm-one units modulo fourth powers. The integral basis is $1,\phi,\psi$. These are the field calculations of §7.1 and Appendix A.

Since $-\eta\pi^2=2-\phi$,
$$
 \eta^{\nu-1}\gamma^4=\frac{2u+v\phi}{2-\phi}
 =-(2u+3v)-(u+v)(\phi+\psi).
$$
Modulo 2 the integral basis gives $\mathcal O_K/(2)=\mathbb F_2[t]/(t^3)$, with $t=\psi$ and $\phi=t^2$. Every unit has fourth power one and $\bar\eta=1+t+t^2$ has order four. For $v$ odd the displayed quotient is $\bar\eta$ when $u$ is even and $1$ when $u$ is odd. Thus the even root forces **$\nu=2\bmod4$**. Only the curve $C_3$ of Proposition 8.1 is needed for a Beal point in these rows.

For $C_3$ the relevant elliptic curve is $K$-isomorphic to $y^2=x^3-36x$. The two isogeny Selmer dimensions are 3 and 1, giving rank at most two, attained by the displayed generators. The sieve at 19, 13 and 79 leaves four classes modulo 10. At 19, which splits completely in $K$, the determinants of the four Chabauty matrices are $11,13,11,13\bmod19$. By Lemma 2.3 each class has only its known point with rational parameter. On the full parameter line $\mathbb P^1(\mathbb Q)$ the two possible values are $1/2,1/3$. The homogeneous formulas in §7.2 then give $(u,v)=(-2,0)\lambda^2$ or $(0,-12)\lambda^2$ for $\lambda\in\mathbb Q^\times$. Both contradict the required nonzero coordinates. This is an unconditional application of the September 2026 preprint’s computed result, with its needed descent and rational-point calculations replayed below. It uses neither GRH nor the completeness of (d), (f) or (g). [Proposition 8.1 and Table 4](https://manvirjaswal.github.io/papers/seven-equations/jaswal-seven-generalized-fermat-equations.pdf#page=24) · [Versioned programs and data](https://doi.org/10.5281/zenodo.23055562)

## Verification and remaining scope

Run `python3 -B verify_mixed_list_transfers.py`. It uses the original 54-row inventory, checks every degree-preserving permutation and the allowable signs at both primes in one full period of (1), and reproduces the counts $3,21,30$, the unit group modulo 2 and the two rational substitutions. The depth argument in the lemma covers all integer lifts. [Exact checker](../scripts/verify_mixed_list_transfers.py)

The PDF checked has SHA-256 `f7e0f374dcbbafd0e1e7af6127854ea4f5d5d6938e9eac5c057f41f442e18a14`. Unpack the versioned data ZIP with SHA-256 `f007ccd8a63490da657700139fa5280a9cebe5521aae78720340d4c47cf82f8d`. From its `cubic-fourth/second-B` run `python3 -B v1_arith.py` and `uv run --with sympy python -B v2_conics.py`. From `cubic-fourth/second-C` run the following. The two descent programs establish the rank upper bounds separately from the Python sieve, which takes those bounds as inputs.

~~~sh
for f in v_fields.gp v_models.gp v_isog_run.gp v_full2_run.gp; do
    gp -fq -D parisizemax=500000000 -D nbthreads=1 "$f" < /dev/null
done
gp -fq -D nbthreads=1 v_export.gp < /dev/null | cmp - v_export.out
uv run --python 3.12 --with python-flint==0.8.0 python -B vc_run.py case3 case4
~~~

The replay used PARI/GP 2.19.1 and python-flint 0.8.0. It also recovered the other branch $C_2$ (rank one, parameter 1) of the source’s proof of (e). The transfer lemma and the sign and unit arguments here have written proofs.

A failure of the same-term test must now have one of the **51** other signed patterns with the original powers and depths on the *same* integer triple. This restriction applies to every auxiliary presentation, including any alternative degree for $M$. The counts are of equations. A rational-only image would need information about solutions with its forced common factor. The other 30 need a different comparison. The finite-height result still allows an isolated point, and proving the same-term assertion would itself leave Beal open.
