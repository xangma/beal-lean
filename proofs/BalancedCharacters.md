# Three base characters and a uniform reduction for balanced powers

Write $H=C^u$ for pairwise coprime bases $A,B,C>1$. Call a candidate balanced when both $A^r/H$ and $B^s/H$ are in $[1/3,2/3]$. This definition uses the two sizes and makes sense before checking equality. The main application has squarefree bases and distinct odd prime exponents.

## An exclusion using all three bases

Fix an odd prime $\ell$. At each base $X$ use any homomorphisms from the unit group modulo a divisor of $X^2$ to the additive group of $\mathbb F_\ell$. This precision is available for every exponent at least two. A homomorphism kills $-1$. An actual equality $A^r+B^s=C^u$ therefore gives rows of a homogeneous system on the **same** vector $(r,s,u)$:

$$
b_A s=c_Au,\qquad a_Br=c_Bu,\qquad a_Cr=b_Cs.
$$

Here $b_A,c_A$ are the first character's values on $B,C$, and likewise at the other bases. In particular

$$
b_Ac_Ba_C-c_Aa_Bb_C\ne0\pmod\ell
$$

excludes every equality with exponents at least two. The three equations force $\ell\mid r,s,u$, impossible for distinct primes and, for arbitrary exponents, by Fermat's Last Theorem applied to the three $\ell$-th powers. More generally the space of all available rows must have rank at most two. The test permits every placement of the even base and of a fourth power. [Lean determinant and divisibility](../lean/ThreePowers.lean) · [Wiles](https://doi.org/10.2307/2118559) · [Taylor–Wiles](https://doi.org/10.2307/2118560)

The auxiliary prime can come from the equality itself. If $\ell\mid A$, the homomorphism on units modulo $\ell^2$ given by $(t^{\ell-1}-1)/\ell\bmod\ell$ sends $1+\ell$ to $-1$. Multiplying two representatives proves additivity. A prime $p\equiv1+\ell\bmod\ell^2$ in either other base gives a character nonzero on an element of order $\ell$, since the multiplicative group modulo $p$ is cyclic and $\ell$ divides its order exactly once. [Prime-power unit groups](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf)

**An infinite family in the middle third.** Prescribe a modulus $M$, a depth $k\ge1$ and distinct odd primes $R,S,T$ with $2k\max(R,S)<T$. Choose any odd prime $\ell\nmid 2MRST(R-S)$ and distinct primes $b,c\equiv1+\ell\bmod\ell^2$ outside this finite data. Require $\ell\mid A$, $b\mid B$, $c\mid C$. At $\ell^2$ take $B=C=1+\ell$ in the residue ring. At $b$ take $A=C=\zeta_b$ of order $\ell$. At $c^T$ take $-A=\zeta_c^S,\ B=\zeta_c^R$ with $\zeta_c$ of order $\ell$ also modulo $c$. Reduction modulo $c$ already gives the third row for every possible right exponent. An equality would require

$$
s=u,\qquad r=u,\qquad Sr=Rs\pmod\ell.
$$

Together they force the zero vector. Each pair admits a vector with three nonzero entries, and each such vector lifts to three distinct odd primes by Dirichlet. For these specified residues, the two corresponding power congruences modulo the indicated local moduli do hold for the lifted primes. The full right-base condition at $c$ is respected by the reference powers $R,S$.

To realize the conditions simultaneously, put $C=2cq$ and choose arbitrarily large primes $q$ by the Chinese remainder theorem and Dirichlet's theorem. The conditions on $C$ at $\ell^2$ and $b$ specify unit classes for $q$. At the odd part of $M$ choose $v>0$ with $RSv\equiv-1\bmod T$, prescribe $A=2^{Sv}, B=2^{Rv}, C=2^{(RSv+1)/T}$ there, and hence a unit class for $q$. At $2^j$ with $j=\max(T+1,v_2(M))$, fix $q$ odd in a unit class, $B=1$, and take $A$ to be an $R$-th root of $C^T-1$. Odd powering by $R$ is invertible in this unit group. At $q^k$ put $A=-1,B=1$. All displayed finite-ring values denote congruences.

Take $A=\ell A_1,B=bB_1$, with $A_1,B_1$ units at every prescribed prime. Where their own prefactor is noninvertible choose the cofactor to be $1$ modulo that prime's prescribed power. CRT gives two unit progressions for the cofactors modulo $Fq^k$ for fixed $F$. Choose $A,B$ just below $(H/2)^{1/R},(H/2)^{1/S}$ for $H=C^T$, each within relative distance $1/\log H$. The earlier squarefree sieve applies to the cofactor intervals. Their progression counts exceed the square roots of their endpoints by a factor tending to infinity since $2k\max(R,S)<T$. Odd primes outside the modulus discard a proportion at most $3\sum_{p\ {\rm odd\ prime}}p^{-2}+o(1)<1$ through a square divisor or common factor. Thus the bases can all be squarefree and pairwise coprime. The two reference shares tend to $1/2$ from below, $A^R+B^S\equiv C^T\bmod M$, and $(2c)^T q^k\mid A^R+B^S$. The three rows exclude **any** Beal equality on these bases. All three designated odd primes, the exponents and the prescribed depth can vary. [Details of the squarefree estimate](ThreePowers.md) · [Dirichlet in arithmetic progressions](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf)

For an exact example take $(A,B,C)=(256925680365741,19657070923,367978)$. With $(R,S,T)=(5,7,13)$ both shares are in the middle third, $0<100(H-A^5-B^7)<H$, and the reference congruence holds modulo $97\,970\,462\,720$. The three rows use $9,7,13$. Modulo $9$, $B=C=4$ has order three. Modulo $7$, $A=C=2$ has order three. Modulo $13$, $(A,B)=(10,9)$, so squaring the signed relation gives $9^r=3^s$ and $2r=s\bmod3$. The reference exponents pass the rows from $9$ and $13$. Every two tests admit nonzero exponent residues, while all three force $3\mid r,s,u$. [Integer, prime-factor and residue checks](../scripts/verify_balanced_characters.py)

The earlier family with $A=-1+q^k,\ B=1\bmod q^{k+1}$ admits a further conclusion in its established range $2(k+1)\max(R,S)<T$. For fixed reference primes and unbounded $q$, any equality with exponents at least three would have $u>k$ because $A^3>C^k$ eventually. An even $r$ is impossible modulo $q$. For odd $r$, expansion gives $A^r+B^s\equiv r q^k\bmod q^{k+1}$, forcing $q\mid r$. Hu–Le bound $r<6500(\log\max(A,B,C))^3=O((\log q)^3)<q$ for large $q$. Thus the original unmodified examples also exclude alternative exponents. [Original family](ThreePowers.md) · [Lean next-digit exclusion](../lean/ThreePowers.lean) · [Hu–Le, Theorem 2.1](https://arxiv.org/pdf/1702.03424#page=2)

## At most four candidates with unrestricted prime factors

Put $N=\max(A,B,C)$, $L=\log N$ and let $e$ denote the exponent on $N$. Impose the two published necessary bounds $H\ge2^{80}$ and $\max(r,s,u)<6500L^3$. For fixed bases, **at most four balanced exponent triples** with exponents at least three and coprime exponents on the other two bases satisfy

$$
A^r+B^s\equiv C^u\pmod {N^{\lceil e/2\rceil}}.
$$

Every equality gives this congruence. The same conclusion holds for the weaker, constant precision within each band specified below. No restriction on squarefreeness, prime factors or Wieferich behavior enters the proof. A fourth power in any position is covered when the other-base exponent pair is coprime. Repetition involving $N$ is allowed under that condition. [Published height range and its application](FullConjecture.md) · [Hu–Le, Theorem 2.1](https://arxiv.org/pdf/1702.03424#page=2)

**Size of the group.** Write $Y,Z$ for the other bases and $i,j$ for their exponents. Fix $v\le e$. When $N$ is on the left take the units modulo $N^v$, with $Z=C$. When $N=C$ take these units modulo the subgroup $\{1,-1\}$. In either group the congruence gives $y^i=z^j$ for the images of $Y,Z$. The group $G=\langle y,z\rangle$ is cyclic, since the primitive relation $(i,-j)$ extends to a basis of $\mathbb Z^2$. If another pair $I,J$ passes at the same precision then $|G|\mid iJ-Ij$. Indeed the orders of both generators divide the determinant and their least common multiple equals $|G|$. [Lean order comparison](../lean/ThreePowers.lean)

For $N=C$, all $Y^aZ^b<N^v/2$ with $a,b\ge0$ give distinct elements of $G$. Unique factorization distinguishes the positive integers and their sums and absolute differences stay below $N^v$, so no two coincide up to sign. For $N$ on the left one can use all $Y^aZ^b<N^v$, since only ordinary equality of residues is at issue. Rounding both coordinates down in the corresponding open triangle shows that the number of lattice points is at least its area. Consequently $2|G|\log Y\log Z$ is at least $(vL-\log2)^2$ on the right and $(vL)^2$ on the left. [Lean injectivity of the signed residues](../lean/ThreePowers.lean)

**Size of the determinant.** Suppose $e\le E$ for both candidates. For $N=C$ set $l=\log(3/2)$ and $b=\log3$. Write $i\log Y=eL-\alpha$ and $j\log Z=eL-\beta$, where $\alpha,\beta\in[l,b]$, and do the same with primes for the second candidate. Expanding the two products bounds

$$
|iJ-Ij|\log Y\log Z
\le (2EL+b+l)(b-l)=(2EL+\log(9/2))\log2 .
$$

For $N$ on the left, put $\beta=\log H-i\log Y\in[l,b]$. Then $(iJ-Ij)\log Y\log Z=\beta'\log H-\beta\log H'$. Both terms on the right are nonnegative and at most $b(EL+b)$, since $N^e\ge H/3$. This bounds the absolute difference.

**Four bands suffice.** Start with $m=\max(3,\lceil(80\log2-\log3)/L\rceil)$. An eligible exponent on $N$ is at least $m$. In each band take

$$
v=\lceil m/2\rceil,\qquad E=\lfloor m^2L/13\rfloor,\qquad m\le e\le E,
$$

then start the next band at $E+1$. With $x=mL>50$ the two elementary inequalities

$$
(x/2-0.7)^2>2(0.7)(2x^2/13+1.6),\qquad
(x/2)^2>2(1.1)(x^2/13+1.1)
$$

show the area lower bound exceeds the respective determinant bound, using $\log2<0.7$, $\log(9/2)<1.6$ and $\log3<1.1$. Thus $iJ=Ij$. Both pairs are coprime, so they coincide. The remaining power of $N$ lies in an interval with endpoint ratio two by balance. As $N>2$, at most one exponent is possible.

The next $x$ exceeds $x^2/13$. After four bands the next starting height exceeds $13(x_0/13)^{16}$, where $x_0>50$ and $x_0\ge3L$. This exceeds $6500L^4$ since $13\cdot3^{12}(3L/13)^4>6500L^4$. It covers the entire exponent range. The at-most-four bound concerns candidates passing partial divisibility before the exact sum is tested. The argument does not exclude the last candidate in each band as the bases vary. [Lean numerical inequalities](../lean/ThreePowers.lean)

## Where the character test can fail

The middle-third condition does not guarantee a common odd character order. There are unbounded balanced near-equalities with $A,B$ prime and $C=2q$ for which **no** odd $\ell$ gives rank three, even using arbitrary prime-power precision. For any fixed $M,k,R,S$ as above, choose an arbitrarily large prime $q\equiv-1\bmod S M_o$, where $M_o$ is the odd part of $M$. Choose primes $T$ tending to infinity with $T\equiv1\bmod\varphi(M_o)$. Require $A\equiv2$ modulo $q^k$ and modulo the odd part of $q-1$. Choose $B^S\equiv-2^R\bmod q^k$, possible since $\gcd(S,q(q-1))=1$. At $M_o$ put $A=B=-1$, whence $A^R+B^S\equiv -2\equiv C^T$. At $2^{\max(1,k,v_2(M))}$ put $A=-1,B=1$. These are compatible unit progressions. Holding $q$ fixed, the prime number theorem in fixed progressions supplies $A,B$ just below $(C^T/2)^{1/R},(C^T/2)^{1/S}$ with relative errors tending to zero along a subsequence. Choose successively narrower fixed relative intervals before increasing $T$. Then let $q$ vary. These triples satisfy the prescribed congruence modulo $M$ and $q^k$. [Prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf)

The odd parts of $A(A-1)$ and $q(q-1)$ are coprime. Thus at least one of the rows from $A$ and $C$ vanishes for each odd $\ell$. Each base contributes at most one independent row, since odd prime-power unit groups are cyclic and the dyadic unit group has no odd-order quotient. The four-band reduction still applies. Whether one of its surviving triples is exact for some bases remains open. [Unit groups](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf)

There is also a strict order condition at the actual full right base. For any equality with $\gcd(r,s)=1$ and $s$ odd, the group generated by $A,-B\bmod H$ has order **greater than $rs$**, without the middle-third hypothesis. Bézout gives a generator $g$ with $g^s=A,\ g^r=-B$. If its order is $0<t<rs$, write $t=si+rj$ with $0\le i<r$ and $-s<j<s$. For $j\ge0$ the positive $A^iB^j$ is greater than one and at most $\max(A^r,B^s)^{t/(rs)}<H-1$, contradicting its residue $\pm1$. For $j<0$, $A^i$ and $B^{-j}$ are distinct coprime positive powers with sum below $H$, so they cannot coincide up to sign modulo $H$. Finally $t=rs$ would give $A^r\equiv1\bmod H$. For odd squarefree $C$, if both companions satisfy $A^{p-1}=B^{p-1}=1\bmod p^u$ at every $p\mid C$, it follows that $\operatorname{lcm}_{p\mid C}(p-1)>rs$. This forces order without guaranteeing that the same odd prime occurs at three different bases. [Bézout parameter](../lean/ThreePowers.lean)

The written proof combines the group count, the published height bounds and the constructions. Lean checks the character equations, determinant divisibility, injectivity of the small monomials, the unequal-digit test and the four-band numerical inequalities. Running the integer verifier checks the displayed squarefree example without external data.
