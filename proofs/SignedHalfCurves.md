# The two Frey curves on the coprime halves

**Theorem.** In a primitive three-power equality $X+Y=H$, let $D=\operatorname{sf}(XYH)$ and let $G$ be the gcd of its multiplicities at primes above three. On the square branch $G=2$, take a prime label $e\ge7$ on the even term. Write
$$
 a^2+E=c^2,\qquad E=(Db^2)^e,\quad a=A^r,\quad c=C^s,\quad
 4OK=E,\quad O+K=c,\quad |O-K|=a ,
$$
with $O$ odd and $K$ even, the two positive coprime halves of $c\pm a$. For $\sigma=\pm1$ put $T_\sigma=O+\sigma K$, $h_+=s,\ h_-=r$, and $F_\sigma:y^2=x(x-O)(x+\sigma K)$. The four representations, in the order $F_+[e],F_-[e],F_+[s],F_-[r]$, have joint image
$$
 \big(\mathrm{GL}_2(\mathbb F_e)\times_{\det}\mathrm{GL}_2(\mathbb F_e)\big)
       \times\mathrm{GL}_2(\mathbb F_s)\times\mathrm{GL}_2(\mathbb F_r).       \tag{1}
$$
The same holds for their common semistable twist. At every odd prime of either signed root the opposite curve has the reduction of a specified rational CM curve. Neither curve can use that curve as its global mod-$e$ target. If $3\mid E$, **both** weight-two comparisons at $e$ require a trace degree at 3 of at least $\log e/\log(4+2\sqrt3)$.

The square-branch and reciprocal-witness theorems supply the hypotheses used here. The labels $e,r,s$ are distinct odd primes with $r,s\ge5$. Put $n=v_2(E)$, so $e\mid n$, $n\ge7$. The odd parts of $b,D$ factor as $uv,d_1d_2$ respectively, with
$$
 O=(d_1v^2)^e,\qquad K=2^{n-2}(d_2u^2)^e,\qquad d_1\in\{1,3\}.
$$
Thus $\operatorname{sf}(O)=d_1$, $\operatorname{sf}(K)=D/d_1$. Each of $|T_+|,|T_-|$ has a prime at least five of depth indivisible by $e$. This follows for the square roots since $e$ is odd. For each $t=r,s$, an odd prime at least five on $E$ has depth indivisible by $t$. Units among the half factors $u,v,O$ are allowed. The only use of least height is to omit $D=1$ from $D\in\{1,2,3,6\}$. [Square-branch labels](SquareBranchCubeRadical.md) · [Half factorizations and witnesses](ReciprocalWitnesses.md#all-heights-on-the-square-branch) · [Split descent](SquareProductDescent.md#the-split-descent)

## Models and the smooth curve at the other root

Use the common twist $G_\sigma=F_\sigma^{(\eta)}$, where $\eta=-1$ for $d_1=1$ and $+1$ for $d_1=3$. Set $a_0=\eta O,\ b_0=\eta\sigma K$. Then $a_0\equiv-1\bmod4$. The model $y^2=x(x-a_0)(x+b_0)$ has
$$
 c_4=16(a_0^2+a_0b_0+b_0^2),\qquad
 \Delta=16\big(a_0 b_0(a_0+b_0)\big)^2 .
$$
At every odd divisor $\ell$ of $OKT_\sigma$, $c_4$ is a unit. The reduction is multiplicative with minimal depth $2v_\ell(OKT_\sigma)$. At other odd primes it is good. The split signs at primes of $O,K,T_\sigma$, respectively, are the quadratic characters of $b_0,-a_0,a_0$ modulo $\ell$, read off at the double root. The raw signs use $\eta=1$. These cases are disjoint by coprimality, including at 3.

In particular, fix an odd $\ell\mid T_\sigma$ on the actual equality. It avoids $2D$, and $(-\sigma D/\ell)=1$ since $K\equiv-\sigma O\bmod\ell$. Put $T=a_0+b_0=\eta T_\sigma$. On $G_{-\sigma}$ the defining cubic is exactly
$$
 x^3-a_0^2 x-Tx(x-a_0).
$$
Modulo $\ell^{v_\ell(T)}$ this is the cubic of $J_{d_1}:y^2=x^3-d_1^2 x$ after a unit scaling, since $O/d_1$ is an integer square. In fact $c_6(G_{-\sigma})=32T(3a_0-2T)(3a_0-T)$ on this odd-minimal model. Hence
$$
 v_\ell(j(G_{-\sigma})-1728)=
 \begin{cases}2v_\ell(T),&\ell\ge5,\\2v_3(T)+4,&\ell=3.\end{cases}
$$
At 3, $v_3(T)\ge h_\sigma\ge5$, so the last two factors each have depth one. The formulas hold for either sign of $O-K$. For every characteristic different from $\ell$ the smooth special fibre already gives the entire unramified Tate module. In particular its integer trace is
$$
 a_\ell(G_{-\sigma})=\left(\frac{\eta d_1}{\ell}\right)a_\ell(J_1)
                    =\left(\frac{d_1}{\ell}\right)a_\ell(J_1).
$$
The first symbol is also the split sign of $G_\sigma$. The two expressions agree since $a_\ell(J_1)=0$ when $\ell\equiv3\bmod4$, by pairing $x$ and $-x$ in the character sum. Thus even the full depth of the $h_\sigma$-th power gives the same good trace as its reduction modulo $\ell$. [Formal polynomial identities](../lean/SignedHalfCurves.lean)

At 2 the change $x=4x',\,y=8y'+4x'$ gives the integral equation
$$
 y'^2+x'y'=x'^3+\frac{b_0-a_0-1}{4}x'^2-\frac{a_0b_0}{16}x'.
$$
Its $c_4$ is odd and $\Delta_{\min}=(OKT_\sigma)^2/2^8$ has depth $2n-12>0$. Both curves have multiplicative reduction. The tangent polynomial at the origin modulo 2 splits exactly when $a_0\equiv-1\bmod8$, namely $d_1=1$. The raw $F_\sigma$ for $d_1=3$ have this same minimal model. For $d_1=1$ they are twists of the split multiplicative curves by the ramified character of $\mathbb Q_2(i)$. Their raw discriminant depth $4+2v_2(K)$ is minimal. Lowering it by 12 would give unit $c_4$ and multiplicative reduction, incompatible with the ramified splitting character. Their conductor exponent at 2 is four, also on residual torsion of odd prime order $t\ge5$. Wild inertia acts by the scalar quadratic character of conductor exponent two, giving Swan conductor two and no inertia invariants. The Tate unipotent is tame at 2. [Semistable model](FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

## Exact comparison levels

For $m\ne0$ define $R_t(m)=\prod_{\ell\mid m,\ \ell\ {\rm odd},\ t\nmid v_\ell(|m|)}\ell$. This product **includes** $\ell=t$ when it qualifies. For $t=e$ or $t=h_\sigma$ the minimal weight-two, trivial-character level for $G_\sigma[t]$ is
$$
 M_{\sigma,t}=2^{[t\nmid 2n-12]}\,R_t(OK) R_t(T_\sigma).
$$
At a multiplicative prime away from $t$, the Tate parameter gives tame conductor exponent one exactly at depths indivisible by $t$. At $t$ itself good reduction is finite flat. In the multiplicative case finite flatness is equivalent to $t\mid v_t(\Delta_{\min})$. After unramified splitting, the Tate extension class must be a unit modulo $t$-th powers, and this condition suffices by flat Kummer theory. Necessity follows by taking the integral $\mu_t$-torsor above 1 in the extension, using uniqueness of the finite flat models of its two characters for ramification index $1<t-1$.

Full rational two-torsion gives absolute irreducibility for all $t\ge5$. A rational $t$-line would yield a cyclic $4t$-isogeny on a two-isogenous curve by composing the dual two-isogeny with a different two-isogeny and adjoining the transported $t$-kernel. The rational cyclic-degree list excludes $4t$. Complex conjugation has distinct rational eigenlines. Modularity and Wiles's Theorem 2.14 apply with $t>3$, cyclotomic determinant and the ordinary or finite flat local type. The theorem gives the prime-to-$t$ Artin conductor times $t$ in precisely the nonflat case, with character of order prime to $t$, hence trivial by the determinant. There is no good-prime trace test at the residual characteristic. For the raw twist with $d_1=1$ replace the dyadic factor in $M_{\sigma,t}$ by $2^4$. [Cyclic-degree classification, Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8) · [Finite flat criterion](SquareTargetLevels.md#the-residual-conductor-and-the-weight) · [Wiles, Theorem 2.14](https://mat.puc-rio.br/~nicolau/olimp/Wiles.pdf#page=61)

In particular
$$
 M_{+,e}=2R_e(C),\qquad M_{-,e}=2R_e(A),\qquad
 M_{\sigma,h_\sigma}=2^{[h_\sigma\nmid 2n-12]}R_{h_\sigma}(E).           \tag{2}
$$
At $e$, the odd half depths are multiples of $e$, and $2n-12\equiv-12\bmod e$. The powers $C^s,A^r$ retain exactly the primes of $C,A$ whose base depths $e$ does not divide. These two levels have gcd two. Each has a prime above three, necessarily outside $D$, and at least one such prime differs from $e$. On switching the same curve to its root label, every signed-root prime disappears, including the characteristic if it lies there. The odd depths now tested on $E$ are $e(v_\ell(D)+2v_\ell(b))$. The reverse witnesses ensure a prime above three in each of these levels too. In particular none of the four levels is supported on $2D$.

The full Tate extensions at the common half primes can also be compared. Remove the splitting character and write brackets for $\mathbb Q_\ell^\times/\mathbb Q_\ell^{\times t}$. At an odd prime on $O,K,T_\sigma$, respectively, the Tate parameter has the class of
$$
 \left(\frac O{16K}\right)^2,\qquad
 \left(\frac K{16O}\right)^2,\qquad
 \left(\frac{T_\sigma}{16O}\right)^2.
$$
Indeed $1/j=(a_0b_0(a_0+b_0))^2/[256(a_0^2+a_0b_0+b_0^2)^3]$. Its quotient by the indicated leading term is $1\bmod\ell^v$, with $v$ the depth of the vanishing factor. The inverse Tate series changes $1/j$ by a factor in $1+\ell^{2v}\mathbb Z_\ell$. These units are $t$-th powers for $\ell\ne t$, and also for $\ell=t$ since every such $v\ge2$ and $(1+t\mathbb Z_t)^t=1+t^2\mathbb Z_t$. At $t=e$, both curves have the **same** classes $[2^{-4}]$ on $O$ and $[2^{-12}]$ on $K$, since $O$ and $4K$ are global $e$-th powers. At 2 the common Tate class is $[2^{2n-12}]$, as all dyadic units are $t$-th powers. On $T_\sigma$ the odd-prime class becomes $[(T_\sigma/16)^2]$ at $e$, and $[(16O)^{-2}]$ at $h_\sigma$ by the true signed $h_\sigma$-th power. Thus the matching at the common half primes includes the extension classes after twisting. [Inverse Tate series and splitting twists](TwoFreyTargetPrimes.md#the-two-tate-parameters)

## Joint image and the limit of the trace comparison

For $t=e$, each projection contains a transvection at 2. For $t=h_\sigma$, use any prime detecting $h_\sigma$ on $E$. This also works when the prime is $t$. Over the unramified splitting field with $\mu_t$ adjoined, the Tate parameter still has valuation indivisible by $t$, since the ramification index divides $t-1$. Its $t$-th root gives a ramified degree-$t$ Kummer extension and a transvection. These arguments apply to the raw curves as well, restricting at 2 to the quadratic twisting field when necessary. In each case irreducibility provides a conjugate transvection with another fixed line. Powers of the two transvections give both elementary unipotent subgroups over the prime field. They generate $\mathrm{SL}_2$, and the cyclotomic determinant gives $\mathrm{GL}_2$.

At an actual detecting $\ell\ne e$ of one of $T_+,T_-$, inertia on the two $e$-modules contains $(u,1)$ up to interchange, with $u$ a transvection. Its conjugates give $\mathrm{SL}_2(\mathbb F_e)\times1$. Surjectivity on the other curve and equality of determinants give the full equal-determinant group. In particular the two division fields intersect precisely in $\mathbb Q(\mu_e)$, and even their projective representations differ on this inertia group. The pole of one $j$ there and integrality of the other also rule out a geometric isogeny.

To include the two comparisons on the **same curves** at their own labels, restrict to $\mathbb Q(\mu_{ers})$. The projections contain the commutators of the three image groups already obtained, hence surject onto the three blocks $\mathrm{SL}_2(\mathbb F_e)^2,\mathrm{SL}_2(\mathbb F_s),\mathrm{SL}_2(\mathbb F_r)$. Indeed $\mathrm{SL}_2(\mathbb F_t)$ is perfect for $t\ge5$, since conjugation by $\operatorname{diag}(z,z^{-1})$ with $z^2\ne1$ gives all elementary unipotents as commutators. There is no further relation between these blocks. At the largest characteristic $t$ the block is generated by elements of order $t$, and $t$ divides none of the orders $h(h^2-1)$ at the smaller odd primes $h$. Any common quotient with the projection to those smaller blocks is trivial. By Goursat's lemma the subdirect product is a direct product, and the same argument removes the next block. The three cyclotomic determinants vary independently by CRT, proving (1).

At an odd $\ell\mid T_\sigma,\ \ell\ne e$, write $\epsilon_\ell=(\eta d_1/\ell)$. On $G_\sigma[e]$ the semisimplified local trace of a Frobenius lift is $\epsilon_\ell(\ell+1)$. At a retained prime inertia is nontrivial and the unramified Tate quotient records $\epsilon_\ell$. The comparison on $G_{-\sigma}[e]$ has good trace congruent to $\epsilon_\ell a_\ell(J_1)$ modulo its own coefficient prime. Equating these traces would require the additional condition $e\mid\#J_1(\mathbb F_\ell)$. The minimal levels differ, and (1) excludes a common residual module even up to a scalar twist. A nonminimal form tested at different coefficient primes would require two separate congruences. The fixed $J_{d_1}$ itself cannot represent either one globally. Its automorphism $(x,y)\mapsto(-x,iy)$ over $\mathbb Q(i)$ has characteristic polynomial $X^2+1$ on $e$-torsion. Its two distinct eigenlines are preserved as a pair by Galois. This puts the image in a Cartan normalizer of order prime to $e$, whereas both half curves have inertia of order divisible by $e$ at 2.

There is one fixed-prime estimate. Whenever $3\mid E$, both $e$-comparisons remove 3. If $f_\sigma$ is either minimal form, its $a_3$ is congruent to $4$ or $-4$ modulo the corresponding coefficient prime. Every conjugate has absolute value at most $2\sqrt3$. The nonzero norm in the trace field gives
$$
 e\ \le\ (4+2\sqrt3)^{[\mathbb Q(a_3(f_\sigma)):\mathbb Q]} .                \tag{3}
$$
In particular even one rational trace bounds $e\le7$ here. This covers all $D=3,6$ and also $D=2$ when $3\mid b$, with the degree in (3) retained. For the remaining least-height case $D=2,\ 3\nmid E$, the halves are a square and twice a square, respectively $1,2\bmod3$. Thus $3\mid c$. At $e$, the minus curve has good trace zero and the plus curve removes 3 precisely if $e\mid v_3(C)$. In that event (3) applies on the plus side. Otherwise 3 stays in its level. At $s$ the plus curve always removes 3, which bounds $s$ by the analogue of (3) at its own level in (2). [Weil bound for the form and its conjugates](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=31)

## A fixed square class with unbounded trace degrees

One can see the degree loss on the same pair of half curves if the two higher powers on the odd roots are relaxed. For every prime $e\ge7$ choose $j=1$ or $5$ so $je\equiv2\bmod3$. Take $B=2^j3^3 5^6,\ O=1,\ K=B^e/4$. Then $(K-1)^2+B^e=(K+1)^2$ is primitive and has $D=6$. The even term has maximal exponent $e$ since $\gcd(j,3,6)=1$. The integer $K>9$ is a cube, so neither neighbour is a proper power by Mihăilescu's theorem. Both odd terms have maximal exponent exactly two. Their roots are prime to six and each has multiplicity gcd one. Consequently $G=2$, each root detects $e$ above three, and $5$ on the even term has depth $6e$, indivisible by every other prime at least five. [Mihăilescu's theorem](https://doi.org/10.1515/crll.2004.048)

On both normalized curves 3 divides $K$ and the split sign is $(-\eta O/3)=+1$. For **every** minimal comparison at $e$, $a_3\equiv4$ at its coefficient prime. By (3) the smaller of the two trace degrees tends to infinity with $e$, despite fixed $D$, exact addition, the common half-prime Tate classes and the CM reductions on the opposite roots. The control loses precisely the higher-power condition on each odd root among the three designated whole powers. It does not test their own-label level reductions in (2). [Symbolic depth check](../lean/SignedHalfCurves.lean) · [Local model replay](../scripts/verify_signed_half_curves.gp)

An upper bound for one applicable trace degree in (3), or an independent restriction on the powered integers forcing incompatible target data at an actual prime, is still missing. Equations (1)–(2) use both genuine odd roots and the common even power. They allow each retained prime to depend on the depths in $A,C,b$. They exclude the common residual target and global CM identification at every height in this range. The bound $e\le B(D)$ for general comparison forms remains open, as do the second label, exclusion of finite candidates and the $G=1$ branch. [Open question](../research/results/witness.md#even-exponent-from-the-two-signed-half-curves) · [Proved comparison](../research/results/cubes.md#joint-image-of-the-two-signed-half-curves)
