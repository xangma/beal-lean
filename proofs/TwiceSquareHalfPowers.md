# The two odd powers on the twice-square branch

Let $D=\operatorname{sf}(XYH)=2$ in a primitive positive equality of three nonunit powers. At **every height** the square-branch results give
$$
 a^2+(2b^2)^e=c^2,\qquad a=A^r,\quad c=C^s,\qquad c>a>1 .
$$
Here $r,s\ge5$ and $e\ge3$ are distinct odd primes. Indeed, a square odd term with label three would be a sixth power. Fourth powers and repeated labels are also excluded. The even term is the summand in this display whichever original summand is larger. The gap invariant is unrestricted. [All-height label theorem](SquareBranchCubeRadical.md)

Write the odd and even members of $(c+a)/2,(c-a)/2$ as $O,K$. Their gcd is one and $4OK=(2b^2)^e$. Thus for positive $u,v$,
$$
 O=v^{2e},\quad K=2^{e-2}u^{2e},\quad b=uv,\quad \gcd(2u,v)=1 .
$$
Set $P=v^e,\ Q=2^{(e-3)/2}u^e,\ \epsilon=\operatorname{sign}(O-K)$. Write $u=2^h u_0$ with $u_0$ odd, $k=v_2(K)=e(2h+1)-2$ and $j=(k+1)/2$. The same point gives the four signed expressions
$$
 K=C^s-O=O-\epsilon A^r=2Q^2,\qquad
 O=C^s-K=\epsilon A^r+K=P^2.                                      \tag{1}
$$

**Both $v$ and $u_0$ have an odd prime divisor at every height.** More precisely, put $\nu(n)=\gcd_{\ell\mid n}v_\ell(n)$ for $n>1$ and $\nu(1)=0$. Then
$$
 \gcd(\nu(v),rs)=1,\qquad
 t\nmid\nu(u_0)\quad\text{for every }t\in\{r,s\}
 \text{ with }(t\ge7,\ k\ge2)\text{ or }t\mid k.                     \tag{2}
$$
For each $t$ covered on $u_0$, (2) gives **two distinct odd primes on the original even term** whose multiplicities are indivisible by $t$, one on each half. Indeed their depths on the even term are $2e$ times their depths in $uv$, and $t\nmid2e$. At least one differs from $t$. At $k\ge3$ the larger of $r,s$ always qualifies. Witnesses on one half for different labels can coincide. [Earlier least-height and sparse-support results](OddSquareNeighbors.md#scope-of-the-descent)

## The two square targets

Fix $t=r$ or $s$. If $t\mid\nu(v)$ then $O=V^t$, allowing $V=1$. Conversely a $t$th power on $O$ requires $t\mid\nu(v)$, since $t\nmid2e$. In (1) the signed input pair for $x^t+y^t=2Q^2$ is $(C,-V)$ for $t=s$, or $(V,-\epsilon A)$ for $t=r$. They are nonzero odd integers, coprime to each other and to $Q$ by the primitive halves. At least one is a nonunit, so coprimality makes their absolute values distinct. Bennett–Skinner's Theorem 1.1 for coefficient two leaves only the odd-index exception $3^5+(-1)^5=2\cdot11^2$, up to exchange. It requires $Q=11$. For $e>3$ the actual $Q$ is even, and for $e=3$ it is $u^3$. This proves the first assertion in (2) and excludes $v=1$. [Bennett–Skinner, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BS.pdf#page=2)

For the other half, $t\mid\nu(u_0)$ gives $K=2^k W^t$ with $W>0$ odd, including $W=1$. Use $O=P^2$ in (1). The signed pair for $x^t+2^k y^t=P^2$ is $(C,-W)$ for $t=s$, or $(\epsilon A,W)$ for $t=r$. The integers $x,2^k y,P$ are pairwise coprime and $|xy|>1$. Bennett–Skinner's Theorem 1.2 excludes this at $t\ge7,\ k\ge2$, with coefficient one on the square. If $t\mid k$, absorb $2^k$ into the signed $t$th power and apply Theorem 1.1 at coefficient one for every $t\ge5$, including five. There is no equal-input case by parity. In both uses at seven, an odd prime of the nonunit $A$ or $C$ gives nonintegral $j$ by Corollary 2.2. This excludes the two CM points on $X_0(14)$ in the correction to the irreducibility argument. [Bennett–Skinner, Theorems 1.1–1.2 and Corollary 2.2](https://personal.math.ubc.ca/~bennett/BS.pdf#page=2) · [Correction and its application](SquareProductDescent.md#which-labels-remain)

If $u_0=1$ and $k\ge2$, take $t=\max(r,s)\ge7$ in (2). If $k=1$, then $e=3,\ h=0$ and $u_0=1$ would give $(v^3)^2+2=C^s$, excluded by Nagell's theorem for $s>3$. This removes the pure dyadic $K$ at every height. Theorem 1.2 requires a deeper coefficient when $k=1$, and its index range starts at seven. Each conclusion in (2) uses the global power on the odd term with that label. Having both at the same point gives the joint restrictions. [Andruszkiewicz–Andruszkiewicz, Theorem 1](https://azjm.org/volumes/1002/pdf/1002-5.pdf#page=1)

## Exact criterion for descent on the halves

Put $m=\nu(u_0)$. The full multiplicities, including the dyadic one, give
$$
 \nu(K)=\gcd(k,2em)=\gcd(k,m),\qquad
 \nu(2K)=\gcd(k+1,2em)=2\gcd(j,m).                                 \tag{3}
$$
Indeed $k$ is odd, $\gcd(k,e)=\gcd(2,e)=1$, and $2j=e(2h+1)-1$ is prime to $e$. Also $\gcd(j,k)=1$. Formula (3) includes $m=0$, though actual equalities have $u_0>1$.

Consequently the known strict descent applies **exactly when $\gcd(m,kj)>1$** among the relations obtained from the four signed quantities in (1). If $\gcd(m,k)>1$, $K$ has an odd exponent at least three and $O+K=c$ is a primitive equality of nonunit powers of height $c<c^2$. If $\gcd(m,j)>1$, $2K$ has an exponent at least four. For $O>K$ use $a+2K=c$, and for $K>O$ use $a+c=2K$. The terms are primitive, and both $c$ and $2K$ are $<c^2$. [Prior doubled-half descent](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

For precision, consider identities on any three of the four linear forms $O,K,c=O+K,F=O-K$ with rational scalar coefficients independent of the point. Any two forms are independent. On each selected triple the unique relation up to scaling is one of
$$
 c=O+K,\qquad F=O-K,\qquad c+F=2O,\qquad c-F=2K .
$$
The primitive integer normalizations are the displayed ones at the actual point, since $\gcd(O,K)=\gcd(a,c)=1$. The third relation has $v_2(2O)=1$. Clearing the two binomials to $4c=4(v^2)^e+(2u^2)^e$ and $4F=4(v^2)^e-(2u^2)^e$ gives content exactly four. Dividing it out returns (1). This accounts for both signs and arbitrary common rational scaling. A relation with new terms or point-dependent coefficients requires a separate argument.

Thus at least height $m$ must be prime to $kj$. On $k=1$ one has $kj=1$ identically, and the remaining conditions there include $C^s=v^6+2u^6,\ \epsilon A^r=v^6-2u^6$ with $u,v>1$ odd coprime. Here $3\mid uv$, since otherwise $C^s\equiv3\bmod9$. At greater dyadic depths (2) also permits $m=1$. Excluding both global powers on the same point with $\gcd(m,kj)=1$, or producing a different smaller primitive equality there, is the outstanding implication.

## The real unit and simultaneous local tests

The original inputs really do give
$$
 P+Q\sqrt{-2}=\gamma^s,\qquad
 P+Q\sqrt{2}=(1+\sqrt2)^i\beta^r,\qquad 0\le i<r .
$$
In both norm-Euclidean rings the displayed factor is a unit over two, and an odd common divisor with its conjugate would divide both $P$ and $Q$. This also treats the primes $3,r,s,e$. Each norm prime occurs on one split factor to its whole multiplicity. The imaginary units are absorbed into the odd root. In the real field the sign is absorbed, but the exponent $i\bmod r$ of its fundamental unit is fixed by the element and its principal ideal root. The exact signed norm gives $N(\beta)=(-1)^i\epsilon A$, while $N(\gamma)=C$. This sign condition leaves $i$ undetermined. Changing the ideal generator changes the unit exponent by a multiple of $r$. At primes dividing $2uv$ both norm factors are units. The known extraction in opposite orders requires additional global unit and exponent-prime conditions. [Norm and unit proofs](OrderedSquareRoots.md#the-common-coordinates-and-their-two-roots) · [Earlier smaller-half test](SquareNormHalves.md#the-strict-descent)

**Control.** Fix any allowed $e,r,s$, any $h\ge0$ and any finite set of rational primes $\Sigma$. In each ordering there are primitive sums $a^2+(2(uv)^2)^e=c^2$ with $D=2$, $\nu(K)=1,\ \nu(2K)=2$ and $\nu(u_0)=\nu(v)=1$. The two displayed quadratic elements admit literal local $s$th and $r$th roots at **every** place over $\Sigma$ and over $2uv e r s$. Yet $a^2$ and $c^2$ each have maximal exponent two. Even unit exponent zero passes those local tests. A prime of the real norm at depth one precludes a global $r$th ideal root in the control.

To construct these sums let $B$ be the product of the odd primes in $\Sigma\cup\{e,r,s\}$. Start with $u_*=2^h B$ and $K_*=2^{e-2}u_*^{2e}$. Choose $d_+\mid K_*+1$ and $d_-\mid K_*-1$ prime. They are distinct, odd and prime to $2eB$. At $v=1$ the polynomials $v^{2e}\pm K_*$ have simple roots modulo $d_\pm$, respectively. Prescribe a unit lift for $v$ modulo each $d_\pm^2$ with valuation exactly one on the corresponding polynomial. Impose also $v\equiv1\bmod8$ and $v\equiv-1\bmod B^3$. CRT and Dirichlet give arbitrarily large primes $v$ in the combined class. Choose $v^{2e}>K_*+1$. [Dirichlet's theorem](https://arxiv.org/abs/0808.1408)

With $u=u_*$ this gives $O>K$. For the other ordering increase $u$ by a factor $\lambda^J$ for one $\lambda\mid B$, taking $J$ an arbitrarily large multiple of $\varphi(d_+^2d_-^2)$. This preserves the two depth-one certificates and all prime supports. Another prime of $B$ still occurs just once in $u_0$. The equality and primitivity follow by taking the sum and difference of $O,K$, since $4OK=(2(uv)^2)^e$. The primes $d_+,d_-$ certify the missing odd powers on $c,a$, respectively.

At each odd $\ell\mid B$, both quadratic elements are $-1\bmod\ell^3$. Both fields are unramified there, so Hensel at $-1$ applies also when $\ell=r$ or $s$. At two each element reduces to $1$ in $\mathbb F_2$ and both exponents are odd. At $v$, both fields split since $v\equiv1\bmod8$. The elements are units and $\gcd(rs,v(v-1))=1$ by $v\equiv-1\bmod rs$. This proves simultaneous local extraction at the full claimed support. It leaves the exact odd powers over the integers essential to any further descent.

## Replay

The PARI control uses $(e,r,s)=(5,7,11)$, $v=688067955907967249$, and $u=1155$ or $1155\cdot3^{126}$. It verifies both signs, the local root tests and the two depth-one primes $43,127$ without factoring either odd norm. Lean verifies the coprimalities, (3) and the two coefficient equations classifying the linear identities. The applications of the published theorems and the all-parameter construction are written proofs. [Lean declarations](../lean/TwiceSquareHalfPowers.lean) · [Exact PARI replay](../scripts/verify_twice_square_half_powers.gp)

~~~sh
lake env lean TwiceSquareHalfPowers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_twice_square_half_powers.gp")'
uv run --with-requirements research/requirements.txt python -B verify_research_records.py
~~~
