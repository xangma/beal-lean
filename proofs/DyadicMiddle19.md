# The dyadic bitangent map

Put $k=K_2$, $R=\mathcal O_k$, $P=\mathbf F_2[S]$ for the 27 singular vectors, and $G$ for the finite image of local Galois on $W$. The map $H^1(k,W)\to H^1(k,P)$ is injective. It retains all 16 local cohomology dimensions and all eight Kummer dimensions.

## The decomposition group

The degree and ramification data come from the certified local factors of the compact bitangent field. The finite group computation can be reproduced with `python3 -B verify_dyadic19_kernel.py`. [Ramification table](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Group verifier](../scripts/verify_dyadic19_kernel.py)

The three fixed points form the unique fixed spread block. The verifier computes its pointwise stabilizer of order 24 and its unique Sylow 2-subgroup $Q_8$. Any subgroup with an orbit of size eight is one of these two groups. The three degree-eight point fields are totally ramified over $k$, have residue field $\mathbf F_4$, and have relative discriminant exponent 12 by the certified absolute exponent 24 and unramified quadratic base. Thus inertia also has an eight-point orbit. If inertia had order eight, pass to the maximal unramified subfield of the local splitting field. The base change of a degree-eight point field would give the entire splitting field and would be totally ramified Galois with group $Q_8$. Its different exponent is at least $2(8-1)=14$, since its lower ramification groups $G_0$ and $G_1$ both have order eight. Unramified base change preserves the exponent 12. Hence inertia and decomposition both equal the full order-24 stabilizer. [Serre, *Local Fields*, Chapter IV, §1, Proposition 4](https://link.springer.com/book/10.1007/978-1-4757-5673-9)

In the exact sequence $0\to W\to P\to P/W\to0$, the dimension of the cohomology kernel is $\dim(P/W)^G-\dim P^G+\dim W^G$. Binary elimination gives $4-6+2=0$. For the excluded quaternion subgroup it gives $6-6+2=2$. The unramified subgroup identifies with $W^G$, since Frobenius acts trivially on the inertia invariants, and its rank is two. Each of its three nonzero elements gives the unramified quadratic character on precisely two of the octic factors and splits on the other four factors.

## The six unit directions and the boundary

Let $A=W^G$, the fixed plane. The finite flat middle kernel $\mathcal W=\mathcal U^\perp/\mathcal U$ has special-fibre 2-rank two. Indeed $\mathcal J[2]$ has 2-rank three, its quotient by $\mathcal U^\perp$ is the constant group of order two, and $\mathcal U=\mu_2$ is connected. The maximal étale quotient of $\mathcal W$ has rank four by the connected–étale sequence over the complete DVR. By self-duality the generic fibre of its Cartier dual is an inertia-fixed plane in $W$ because $\mu_2(k)=\{1,-1\}$. This is $A$. The whole local Galois group fixes $A$. Its Cartier dual has trivial Galois action, since $\mu_2$ is constant on the generic fibre. A finite étale scheme over $R$ is determined by the unramified Galois action on its generic geometric points, so the dual quotient is the constant $\mathcal A^D=(\mathbf Z/2)^2$ and $\mathcal A=\mu_2^2$.

The verifier gives $(W/A)^G=0$. Consequently $H^1(k,A)$ injects in $H^1(k,W)$, and the subgroup $H^1(R,\mathcal A)$ gives six explicit Kummer dimensions. These classes are integral torsors. For good abelian schemes the middle Kummer image is $H^1(R,\mathcal W)$ by the isogeny sequence and Lang's theorem. With the three rational factors first, the six directions in squareclass coordinates are

$$\bigl(1,1,1,\ u|_{L_1},v|_{L_2},(uv)|_{L_3}\bigr),\qquad u,v\in R^\times/R^{\times2},$$

up to a permutation of the octic fields $L_i$. Their three linear characters on $A$ are the three different nonzero ones, as the verifier checks on the orbits.

One basis for $R^\times/R^{\times2}$ is $-1,\phi,1+4\phi$. The ring $R/8R$ has 48 units and six unit squares. The verifier checks all seven nonempty products of these generators against the six squares. A square root of a unit modulo 8 lifts by Hensel's lemma. This gives six generators of the displayed subgroup, by putting each basis element in the $u$ or the $v$ coordinate.

The map $\mathcal W\to\mathcal A^D$ gives precisely the two independent evaluations at rational bitangents. Factor the middle isogeny through the quotient by its finite flat subgroup $\mathcal A^\perp$. The final isogeny has constant étale kernel $\mathcal A^D$, and its local Kummer group is $H^1(R,\mathcal A^D)\simeq\mathbf F_2^2$. The full middle Kummer group surjects onto it. The six unit directions are its kernel by dimension. The known boundary $\beta$ has nontrivial unramified value on two rational factors, yielding an explicit seventh direction. [Boundary calculation](Connecting19.md#the-boundary-at-every-exceptional-prime-of-the-bitangent-field) · [Isogeny Kummer images over the integers](https://arxiv.org/abs/1301.4724)

## A basis at 2

Let $\tau$ rotate every spread triple simultaneously. The eighth generator is $\gamma=\tau_*\beta_k$. The six unit classes, $\beta_k$, and $\gamma$ form a basis of the local middle Kummer group. The opposite rotation gives $\beta_k+\gamma$, since $1+\tau+\tau^2=0$ on $W$.

The local Galois image $D$ is the order-24 pointwise stabilizer of the fixed singular plane $A$. Lean checks the rotation identity and commutation with two matrices. The group verifier identifies these matrices as generators of $D$ and checks that $\tau$ commutes with $D$, permutes the three nonzero vectors of $A$ cyclically, and preserves the symplectic orthogonal $A^\perp$. Thus it is a $k$-automorphism of $W$ preserving $A^\perp$. [Lean certificate](../lean/MiddleIncidence19.lean) · [Stabilizer computation](../scripts/verify_dyadic19_kernel.py)

Let $\mathcal C=\mathcal W^0$ be the connected component. Its generic fibre is $A^\perp$, since the maximal étale quotient is the Cartier dual of $\mathcal A=\mu_2^2$, given by pairing with $A$. The generic-fibre functor on **connected** finite flat commutative 2-groups over $W(\mathbf F_4)$ is fully faithful. Thus $\tau|_{A^\perp}$ extends to an automorphism $t$ of $\mathcal C$. [Conrad, *Finite Group Schemes over Bases with Low Ramification*, Corollary 1.6](https://math.stanford.edu/~conrad/papers/gpscheme.pdf)

The quotient $Q=\mathcal W/\mathcal C=(\mathbf Z/2)^2$ is constant. For each $q\in Q(R)$ its fibre $X_q$ is a $\mathcal C$-torsor. Let $q'$ be the image of $q$ under the induced permutation of $Q$. The sheaf of $t$-equivariant isomorphisms $X_q\to X_{q'}$ is a finite flat $\mathcal C$-torsor, as is seen after an fppf trivialization of both fibres. The generic $\tau$ gives a $k$-point of this torsor. Properness extends it uniquely to an $R$-point. Combining the four fibrewise isomorphisms extends $\tau$ to $\mathcal W$. The group law holds on the generic fibre and hence on the flat product $\mathcal W\times_R\mathcal W$. Consequently $\tau_*$ preserves the integral Kummer group $H^1_{\rm fppf}(R,\mathcal W)=M_2$.

The image of $\beta_k$ on the three rational factors consists of one split character and two nonzero unramified characters. The rotation moves the split coordinate, so $\gamma$ gives an independent rational evaluation. The six unit directions form the kernel of rational evaluation. This proves the basis assertion.

## Squareclass in field coordinates

The compact certificate gives the relative cubic $m(X)=X^3-zX^2+cX-n$ of $\theta$ over $F$ and $h\in F$ with $\operatorname{disc}(m)=-19h^2$. Put $K'=K(\sqrt{-19})$. The field character cutting out $K'$ equals the conjugation action on the normal rotation subgroup $\langle\tau\rangle$. On $G_F$ both characters give the sign of the permutation on the three roots of $m$, since the rotation acts on that block by a three-cycle. Restriction of quadratic characters from $K$ to $F$ is injective by the odd degree nine. This proves the equality. Both rotations therefore act on $EK'$ over $FK'$. The extension has degree three, and these are its two nonidentity automorphisms. The choice of sign is shared across all nine blocks.

In $k$, choose $v^2=-19$. Such a $v$ exists since $-19/5\equiv1\pmod8$ in $\mathbf Z_2$ and $\sqrt5\in k$. The two conjugates of $\theta$ are

$$\theta_\pm=\frac12\left(z-\theta\ \pm\frac{v h}{m'(\theta)}\right).$$

Their difference is a square root of the cubic discriminant divided by $m'(\theta)$. If $s=d(\theta+\mathrm{center})/\mu$ is the stored slope change and $B(s)$ the connecting-class polynomial, an explicit representative of the eighth generator is $B(d(\theta_++\mathrm{center})/\mu)$. The script checks the other two roots by their symmetric functions and evaluates this expression in $E[v]/(v^2+19)$ as $\gamma_0+v\gamma_1$, with both coefficients in the compact power basis.

PARI checks the squareclasses at all six dyadic factors. Each of the three conjugate representatives splits on a different rational factor and gives the unramified quadratic character on the other two. All three are ramified on each octic factor, and their product is a square at every factor. To evaluate the chosen square root, the verifier multiplies $\sqrt5$ by a dyadic approximation to $\sqrt{-19/5}$. At each prime it checks that the approximation error has valuation greater than the valuation of the representative plus twice the ramification index. Hensel’s lemma then preserves its squareclass. [Finite group calculation](../scripts/verify_dyadic19_kernel.py) · [Field coordinates](../scripts/verify_compact19.py) · [Local squareclass checks](../scripts/verify_bitangent19_arithmetic.gp)

```sh
python3 -B verify_dyadic19_kernel.py
uv run --python 3.12 verify_connecting19.py --output /tmp/beal19-boundary.json
uv run --python 3.12 verify_compact19.py --boundary /tmp/beal19-boundary.json --rotation --pari-input /tmp/beal19-rotation.gp
gp -q -f /tmp/beal19-rotation.gp verify_bitangent19_arithmetic.gp
```
