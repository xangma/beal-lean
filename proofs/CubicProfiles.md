# Unbounded orders with a formal third base

[Research record](../research/results/cubic-residues.md#unbounded-orders-with-a-formal-third-base) · [Exact checks](../scripts/verify_cubic_profiles.py)

## Scope and conclusion

**Park the order-size comparison.** For every ordered triple $r,s,u$ independently chosen from 4 and the odd primes, and every bound $K$, there are coprime nonunit $A,B$ giving
$$
 X=A^r,\qquad Y=B^s,\qquad H=X+Y>K,\qquad G=X^2+XY+Y^2
$$
and a unit $C$ modulo $G$ with the following properties. Use the single $\mu=\langle-1,t\rangle$, $t=X/Y$, and the actual subgroup $S=\langle[A],[B],[C]\rangle$ modulo $\mu$.

* For **odd** $u$, including 3, $C^u\equiv H\pmod G$. For $u=4$ we obtain $C^4\equiv-H\pmod G$. Both give $[C]^u=[H]$. The latter case tests the quotient bounds only. The sign obstruction is described below.
* Both the Jacobi and oriented cubic characters descend, are nontrivial and kill the three generators. The actual order $M=|S|$ and exponent $E$ pass the combined divisibility tests even using actual prime-power projections.
* With the formal real size $H^{1/u}$ for the third base, the closed signed tests have exactly the six expected nonzero relations. All four lower bounds in $D_0$ hold, with $M=TD$, $D\mid E$ and $D>K$.
* A prime divides $H$ exactly once. **No integer power of exponent greater than one equals $H$.** The construction makes both summands $L$th powers, which can add hidden powers beyond the selected labels. It does not model a least-height solution, maximal exponents, or the ordinary size of a positive modular representative of $C$.

Thus any sequence of ordered odd prime triples with minimum tending to infinity works, with repetitions allowed and no comparison of the three growth rates. The height and order thresholds can be prescribed separately at each triple. The claim does not prescribe an upper bound on the height in terms of the labels.

## Two primes on the denominator and one on the sum

Put $R=rsu$, $L=\operatorname{lcm}(r,s,u)$ and $T=R/L$. By [Dirichlet's theorem on primes in progressions](https://arxiv.org/abs/0808.1408) choose distinct primes $q,p\equiv1\pmod{36R}$ and a third prime $\ell\equiv1\pmod{2L}$. Set
$$
 c=v_q(3^{q-1}-1),\qquad n>c,\qquad U_n=q^{n-c}>\max(4L,K).
$$
Take $w=3^m$ with $m$ the least positive integer prime to $q$ making $w>J_n=18q^{n+1}p^2\ell^2$. Choose $w<z<2w$, $z\equiv10\pmod{18}$, prescribing $z/w$ as follows.

| modulus | order after reduction to the prime | power condition on $z/w$ |
|---|---|---|
| $q^{n+1}$ | $3L$ | the $3L$th power is 1 modulo $q^n$ but not $q^{n+1}$ |
| $p^2$ | $3L$ | the $3L$th power is 1 modulo $p$ but not $p^2$ |
| $\ell^2$ | $2L$ | the $2L$th power is 1 modulo $\ell$ but not $\ell^2$ |

For each row start with an element of the stated order in the cyclic prime field units. Lift the simple root of the power equation to the required depth and take any of the other lifts at the next digit. CRT gives $z$ in the stated interval since its length exceeds the product of moduli. Set
$$
 A=z^{L/r},\quad B=w^{L/s},\quad X=z^L,\quad Y=w^L .
$$
Coprimality follows from $w$ being a power of 3. The first two rows give $q^n\parallel G$, $p\parallel G$ by $X^3-Y^3=(X-Y)G$ with $X-Y$ a unit there. The third gives $\ell\parallel H$ by $X^2-Y^2=(X-Y)H$ since $X/Y=-1$ modulo $\ell$. Heights grow without bound, and $w\le9J_n$ gives $\log H\le\log 2+L\log(18J_n)$.

## A root and two characters

In the units modulo $G$ take $\eta$ of order $u$ at $p$, equal to one on the complementary factor $G/p$. Define
$$
 C=-z^{2L/u}w^{-L/u}\eta .
$$
Since $X^2/Y\equiv-H$, this proves both signed power statements. For $u=4$ a root of $+H$ would require and suffice for $-1$ to be a fourth power, equivalently every prime on $G$ is 1 modulo 8 by cyclicity at odd prime powers. We impose no such condition. In particular we do not claim the earlier across-equality fourth-power prime test ($24\mid q'-1$ at every $q'\mid G$) in this signed case. For odd $u$ the actual modular relations hold, including for repeated labels. When a prime label $k\ge5$ repeats, the relevant base ratio already has order $k$ modulo the local orientation at $q$: there $z/w$ has order $3L$, and the ratios up to inversion and sign are powers with exponent $L/k$ or $2L/k$. Two cubes give the usual order-nine divisibility at all denominator primes since $t$ is then a cube of order three.

Here $G\equiv1\pmod{72}$ by the even summand and $z\equiv1\pmod9$, $27\mid Y$. The [Jacobi support proof](../proofs/CubicJacobi.md#global-sign) gives positive signs on $z,w,-1$. The [oriented cubic formula](../proofs/CubicReciprocity.md#reciprocity-calculation) gives trivial values on $w$ because the term on 3 is divisible by 27, and on $z$ because $z\equiv1\pmod9$. Indeed the same proof applies to divisors of a term, here the bases of the $L$th powers. The unit $\eta$ is both a square and a cube locally at $p$ since $6u\mid p-1$, and is one elsewhere. Hence both characters kill $C$ as well as $A,B$. Both descend since $G\equiv1\pmod{72}$ and are nontrivial by $p\parallel G$. If desired take a prime representative of $C$ larger than $H$ and congruent to 1 modulo 9 by CRT and Dirichlet, so the cube-base residue test also holds. Its actual size is never used as the formal size.

## Exact relations in the plane

Scale the integer relation lattice of $S$ by $(1/r,1/s,1/u)$, and write $v=(i/r,j/s,k/u)$ for a scaled relation. The scaled lattice determinant is $M/R$ by the index formula. The standard unit differences are relations since $[X]=[Y]=[H]$. We claim that **at coordinate sum zero these generate every relation**.

Indeed with $a=L(i/r+2k/u)$, a sum-zero relation gives
$$
 (-1)^k(z/w)^a\eta^k=(-1)^b t^d\pmod G
$$
for fixed integers $b,d$ across all factors. At $q$ this says $(z/w)^{a-Ld}=(-1)^{b-k}$. This same equality holds at $p$ because the order is exactly $3L$ at both primes. An exponent yielding 1 is zero modulo the order, and one yielding $-1$ must be half the even order modulo that order. Thus $\eta^k=1$ at $p$, giving $u\mid k$.

Subtract the known unit differences to clear the third coordinate and reduce to $(f,-f,0)$ with $0\le f<1$. If $f>0$ the integers $X^f,Y^f$ are distinct coprime units below $H$ with ratio in $\mu$. They cannot be the exceptional pair since their product is smaller than $XY$. This contradicts the [short-ratio classification](../proofs/CubicCollisions.md#the-only-short-pair). This step includes a repeated 4 even when a single local sign quotient would lose a factor two.

The sum image is therefore $(D/L)\mathbb Z$ for a positive integer $D$. A lift of $D/L$ together with two standard unit differences has determinant $D/L$ and forms a basis. Hence $M=TD$. The scaled ambient grid has sum image $L^{-1}\mathbb Z$, so $S$ surjects onto a cyclic group of order $D$ and $D\mid E$.

## The forced size and the numerical tests

Raising any relation to $L$ gives $[Y]^{L\sum v_i}=1$. In particular $[Y]^D=1$, so $q^n\mid Y^{6D}-1$. Since $Y=3^{mL}$, by lifting the exponent at $q$,
$$
 n\le v_q(3^{(q-1)6mLD}-1)=c+v_q(D).
$$
Here $q\nmid6mL$. Thus $U_n\mid D$. Even the projection modulo $q^n$ and its local orientation has order divisible by $U_n$, by the same argument with the local order of $[Y]$.

Put $x=\log_H X$, $y=\log_H Y$. Both exceed $1/2$ since $H<2^{L+1}w^L<w^{2L}$. For a relation in the closed signed body with weights $(x,y,1)$ on scaled coordinates, each of the unweighted positive and negative sums is below two. Its coordinate sum must be zero since $D/L>4$. All coordinates are now integral by the plane calculation, leaving just zero and the six ordered unit differences. The closed label body is contained in this body and also contains those differences. Thus the formal short products have exactly the prescribed collision.

For clarity, the [four terms of the previous cutoff](../proofs/CubicSigned.md#comparison-and-localization) are all at most $4L$.

* The number of formal short products is at most $(2r)(2s)u=4R$, since $i<2r,j<2s,k<u$. Hence $\lceil(|\mathcal B|-1)/T\rceil\le4L$.
* $\lfloor L\beta\rfloor+1\le L$ since $\beta=\max_e\lceil e/2\rceil/e<1$.
* $\lfloor L/(x+y)\rfloor+1\le L$ and $\lceil5L/(12\min(x,y))\rceil\le L$ by the strict half bounds.

Finally use the [actual CRT projections](../proofs/CubicCollisions.md#what-a-prime-can-see) $m_j$ as well as, separately, full capacities. Put $F=\prod|\mu_j|/6$, $O=F\prod m_j$, $W=\gcd(6,F)\operatorname{lcm}_j m_j$. Divide $O,W$ respectively by $2^{\epsilon_2}3^{\epsilon_3},2^{\delta_2}3^{\delta_3}$ using the [Jacobi](../proofs/CubicJacobi.md#applying-the-capacities) and [cubic](../proofs/CubicReciprocity.md#order-and-exponent) formulas for the chosen projections. Call the results $O',W'$. The actual subgroup lies in the intersection of these kernels, so
$$
 TD\mid O',\qquad D\mid E\mid W',\qquad
 D_0\le4L<U_n\le D\mid\gcd(O'/T,W').
$$
This uses group containment, with no assumption that ambient capacities are attained. The reductions cannot remove the forced $q$-part. The full order capacity loses both indices, giving $O'=O/6$. For actual projections either character may already be trivial on the product of local preimages. Only the applicable losses are used.

[Replay](../scripts/verify_cubic_profiles.py) checks two depths on ten ordered label triples, the forced valuations, modular identities, Jacobi signs, local twist and every sum-zero residue class modulo the unit differences. It does not factor the remaining large cofactor or measure the full group orders.

The relaxed inputs satisfy the size comparisons with unbounded slack. An unrestricted contradiction would require additional arithmetic using the integer identity $C^u=H$, for example forcing a short extra relation or restricting the growth of actual projection orders enough to violate a lower bound. The construction makes no such identity available.
