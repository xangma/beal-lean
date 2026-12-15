# A paired Cassels test for a first septic trace

[Record](../research/results/descent.md#paired-cassels-test-for-septic-traces) · [Lean](../lean/QuarticJointLift.lean) · [Forced class](QuarticKummer.md)

A solution of $V^4+WY^2=Z^7$ in the [unit branch](QuarticKummer.md#statement) would give points on the [direct and reverse elliptic curves](QuarticSeptic.md#trace-classes-and-elliptic-maps). Their images modulo doubling are the same class $\mathcal C$. A **companion** means a second class $\eta$ in the intersection of the two 2-Selmer groups. On global point classes the [Cassels pairing](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3) is trivial, written $+1$ here. Thus a single companion with
$$
 \langle\mathcal C,\eta\rangle_e\langle\mathcal C,\eta\rangle_f=-1
$$
would exclude a trace in this branch. The subscripts refer to the two curves.

Assume $W>0$ squarefree, $W\equiv7\bmod8$, $7\nmid W h(\mathbb Q(\sqrt{-W}))$ and [all four conditions on the unit $u$](QuarticKummer.md#statement). Here $h$ is the class number, $F$ the degree-seven trace field and $K=F(\zeta+\zeta^{-1})$ for a primitive seventh root $\zeta$. Write $\mathcal C=[z]$ with $z=u_0u_1u_{-1}$ in the indexing of the forced-class proof.

**Result.** We combine the two evaluations on one conic, using a single element of norm **$+7W$** in the quadratic algebra over $K$ defined below. The [local rule](#local-rule-and-proof) allows separate local points at good primes. Lean checks the [formula identities](#verification). Proving that the product is negative for some companion is a separate question, illustrated by the [case at 95](QuarticCompanions.md#why-the-forced-input-escapes).

## A common conic

Index the three conjugates over $F$ of $(d,z)$, $d=\zeta^2+\zeta^{-2}$, by $i=1,2,3$ in cyclic order. Write
$$
 e_i=-7u/(2-d_i),\quad f_i=Wu/(2+d_i),\quad
 a_i=(1-d_i-d_i^2)(d_i^2+2d_i-1).
$$
The cubic for $d_i$ gives $4e_i+7u=-u a_i^2$ and $a_i^2 f_i=-W e_i$. In projective coordinates $v\in K$ over $F$ the direct conic requires
$$
 z_i v_i^2=X-e_iD .
$$
Indeed requiring the element $zv^2$ to lie in the span of $1,e$ is one quadratic equation, with $X,D$ determined quadratic functions. The reverse conic is the same via
$$
 z_i(v_i/a_i)^2=X'-f_iD',\qquad X'=-X/7,\qquad D'=-(4X+7uD)/(7Wu).
$$
The two 2-coverings add $D=s^2$ and $D'=t^2$ respectively. A trace supplies **both**. In the [trace notation](QuarticKummer.md#the-common-square-factors) take $T=b+c,\ Z=bc,\ J^2=W(4Z-T^2)$, with
$$
 X=-7uZ,\qquad s=T,\qquad t=J/W,\qquad
 v_i=(d_i^2+2d_i-1)S_i/2,
$$
where $S_i$ is the corresponding conjugate of the product of the two square roots paired there.

There is a scaling issue for extra power tests. For any odd $p=2n+1$ and nonzero $WD',C$, taking $\lambda=C(WD'C)^n$ makes $W\lambda^2D'=C(WD'C)^p$. Thus testing the class of $WD'$ after arbitrary scaling of $v$ loses the restriction. Where the [additional power condition](QuarticTracePower.md#two-power-conditions-in-one-field) gives $4Z-T^2=C y^p$ with $C$ including the chosen unit factors and $Z\in\mathbb Q^\times$, an invariant necessary condition is
$$
 -7uWD'/X=4+7uD/X=(4Z-T^2)/Z\in C\,\mathbb Q^\times F^{\times p}.
$$
The paired test itself uses no such extra condition.

## Combining the tangent forms

Fix an omitted index $i$ and let $j,k$ follow cyclically. Over $K$ put
$$
 \delta=z_jz_k,\quad \mathcal A=K[\theta]/(\theta^2-\delta),\quad
 c=z_j(e_k-e_j),\qquad c'=z_j(f_k-f_j).
$$
Use conjugate choices at the other indices. Subtracting the root equations gives
$$
 n=z_jv_j+\theta v_k,\quad n'=z_jv_j/a_j+\theta v_k/a_k,\qquad
 N(n)=cs^2,\quad N(n')=c't^2.
$$
For separate points use their respective conic coordinates. Each norm conic has a global point over $K$ by local solubility of the corresponding covering and Hasse–Minkowski, as in [Shukla–Stoll §3.2](https://arxiv.org/pdf/2302.01640#page=6). A point with nonzero homogenizing coordinate can be chosen by parametrizing the smooth conic. Thus there exist $m,m'\in\mathcal A^\times$ with norms $c,c'$.

By the two identities for $a_i$,
$$
 (a_j a_k)^2 c'=7W c.
$$
Consequently $m_0=a_j a_k m m'/c$ has norm $7W$. Conversely, given **any** $m_0$ of this norm, choose $m$ of norm $c$ and set $m'=c m_0/(a_j a_k m)$. These choices prove the formula. Only $m_0$ is needed to evaluate it.

Write $n/m=A+B\theta$ and $n'/m'=A'+B'\theta$. On the norm conics $A^2-\delta B^2=s^2$ and $A'^2-\delta B'^2=t^2$, use the tangent forms $L=2(A+s)$ and $L'=2(A'+t)$ at $(-1,0,1)$. For a common point define
$$
 J_i=2\left(\operatorname{Re}\frac{a_j a_k n n'}{c m_0}+st\right),
$$
where $\operatorname{Re}$ denotes the scalar coefficient. This uses only $v$ and $w=st$, satisfying $w^2=DD'$. The identity
$$
 LL' J_i=4\big((A+s)(A'+t)+\delta BB'\big)^2
$$
identifies $LL'$ and $J_i$ modulo squares away from zeros.

## Local rule and proof

Take any companion $[\eta]$ in both 2-Selmer groups under the root identification. By the [Cassels tangent formula, equations (3.9)–(3.10)](https://arxiv.org/pdf/2302.01640#page=6), multiply the following factors over places $\nu$ of $F$ and **one index per local root orbit**. The Hilbert symbol for index $i$ is in $F_\nu(e_i)=F_\nu(f_i)$.

* At infinity, above two and above primes dividing $W$, use $(J_i,\eta_i)$. The [local trace directions](QuarticKummer.md#local-membership-without-a-global-point) give common points. At split places over seven use the same rule. There $u,z_i$ are squares by the hypothesis at seven and the paired products of local square roots. Take $s=1,t=0,X=-7u/4$, since $X-e_i=u(a_i/2)^2$.
* At all other nonsplit odd places the factor is one. The square-norm kernel is trivial by the [odd local calculation](QuarticSeptic.md#global-columns-and-local-conditions).
* At a remaining split place, with odd residue characteristic away from $7W$, the factor is one if $\delta$ is nonsquare. If $\delta$ is square, take $((m_0)_1,\eta_i)$ using either component of the split quadratic algebra.

In the first rule choose a single local point for all indices, perturbing away from zeros when needed. Over an algebraic closure the common curve has five squared coordinates proportional to distinct linear factors $X-e_iD$ for three $i$, $D$ and $4X+7uD$ on the projective line. Ratios to the last factor are independent modulo squares by their simple zeros. The resulting degree-16 cover is connected and smooth, since locally at each branch exactly one coordinate vanishes and gives a square-root parameter. The forms $L,L',J_i$ cannot vanish identically by changing the sign of $s$ or $t$. Their finitely many zeros can therefore be avoided in any local neighbourhood of a smooth point.

For the last rule choose points on the **separate** coverings. All $z_i,a_i,c,c',\delta$ are units, since the roots have unit differences away from $2,7,W$ and the cubic constants satisfy the identities in [the common square factors](QuarticKummer.md#the-common-square-factors). On each covering choose integral coordinates with $s$ or respectively $t$ a unit. Indeed the four linear factors on either covering remain distinct in the residue field. The same square-root description gives smooth genus one by Riemann–Hurwitz (degree eight, four branch values of index two). The residue size $q$ satisfies $q\equiv\pm1\bmod7$ by splitting of the real seventh cyclotomic field, so $q\ge13$. The [Hasse–Weil bound, Theorem 2.1](https://george-mitchell.github.io/documents/Weil_Conjectures_For_Curves.pdf#page=2) gives $q+1-2\sqrt q>4$ points, with at most four at the excluded branch. Lift by smoothness and avoid tangent zeros.

Now $n,n'$ are integral units by their norms. The [good local images](QuarticSeptic.md#global-columns-and-local-conditions) give even valuations for $\eta_i$. If $\delta$ is nonsquare, the quadratic extension is unramified, so $m,m'$ are units and $L=N(n/m+s)/s$ has even valuation, as does $L'$. For square $\delta$ use
$$
 L(n/m)_1=((n/m)_1+s)^2
$$
and its primed analogue. Thus $LL'$ has the valuation parity of $(m m')_1$, equal to that of $(m_0)_1$ and independent of the component since $7W$ is a unit. The odd Hilbert symbol against an element of even valuation depends only on that parity. This proves the last rule and gives finite support.

The product is exactly $\langle[z],[\eta]\rangle_e\langle[z],[\eta]\rangle_f$. A class lifts to the 4-Selmer group precisely when its Cassels pairing against every 2-Selmer class is trivial, by [Fisher–Schaefer–Stoll §3](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3). A global point gives a lift, so a negative product excludes simultaneous realization. An all-positive result on the intersection could still hide two negative signs or an obstruction on a complementary subspace. Pairing only against $[z]$ always gives positive signs by alternation. The open task is to produce a detecting companion or a further restriction on the global direction.

## Verification

`lake build QuarticJointLift` checks the conic change, trace substitution, sign and norm identities, tangent product, split component formula, exceptional point identity, odd scaling and invariant ratio. The field constructions, local existence arguments, application of the pairing theorem and interpretation of Hilbert symbols are written arguments. This calculation evaluates no individual twist and asserts no general nontriviality of the product.
