# Joint reciprocity at the two outside bases

Let $a^d+c^e=B^p$ be a primitive equality of nonzero signed integers. Take distinct primes $d,e\ge7$, a prime $p>\max(d,e)$, and $p\mid B$. Write $k=\mathbb Q(\zeta_p)$ and $S_u=\{r:p\nmid v_r(|u|)\}$ for $u=a,c$. These are sets of rational prime divisors. Primitivity gives pairwise coprimality.

**Exclusion.** For every such exponent triple there are infinitely many positive primes $a$, each with infinitely many positive primes $c$, for which $a^d+c^e$ cannot be a $p$-th power. The pairs pass the Kummer cup test. Moreover, given any even $B_0$ with squarefree odd part and $dep\mid B_0$, and any prescribed finite precisions at *all* its prime divisors, the pairs can be chosen with $a^d+c^e\equiv B_0^p$ to those precisions. Both outside Kummer classes vary. The exclusion follows from a reciprocity condition on the divisors of the actual outside bases, given in (2). It applies to composite bases as well and uses no concentration hypothesis on $B$.

## The lift picked out by the equality

Fix $\zeta=\zeta_p$ and write $A,C$ for the additive Kummer characters of $a,c$ on $G_k$, with $g(\sqrt[p]a)/\sqrt[p]a=\zeta^{A(g)}$. Put
$$
\alpha^p=a^d/B^p,\qquad \beta^p=c^e/B^p=1-\alpha^p,\qquad
M=k(\alpha,\beta)=k(\sqrt[p]a,\sqrt[p]c).
$$
The norm identity $\prod_i(1-\zeta^i\alpha)=\beta^p$ gives the vanishing cup product. It also supplies a specific Heisenberg lift. Set
$$
\epsilon(\alpha)=\prod_{i=1}^{p-1}(1-\zeta^i\alpha)^i,\qquad
D=M(\sqrt[p]{\epsilon(\alpha)}).
$$
This is the specialization of the dilogarithmic Heisenberg covering at $a^d/B^p$. For clarity, put $P_j=\prod_{t=0}^{j-1}(1-\zeta^t\alpha)/\beta^j$. Indices can be taken modulo $p$ since $P_p=1$. Shifting the product gives $\epsilon(\zeta^j\alpha)/\epsilon(\alpha)=P_j^p$. Hence the field is independent of the radical choices. If $i_g=dA(g)$, $j_g=eC(g)$ and $\gamma^p=\epsilon(\alpha)$, define $F(g)$ by $g\gamma=\zeta^{F(g)}\gamma P_{i_g}$. Applying $g$ to $P_{i_h}$ introduces the factor $\zeta^{-j_g i_h}P_{i_g+i_h}/P_{i_g}$. Thus $g_0=-F/(de)$ satisfies
$$
g_0(st)=g_0(s)+g_0(t)+C(s)A(t).
$$
These are the upper triangular Heisenberg coordinates $(C,A,g_0)$, with group law $(u,v,w)(u',v',w')=(u+u',v+v',w+w'+uv')$. [Hirano–Morishita, §2.1](https://arxiv.org/pdf/1906.00627#page=13)

**Every prime above $pacB$ splits in $D/M$, and $D/M$ is everywhere unramified.** At $r\mid a$, all the factors of $\epsilon$ are principal units at a prime of residue characteristic different from $p$, hence are $p$-th powers. At $r\mid c$, shift $\alpha$ so that it is $1$ in the residue field. Each quotient $(1-\zeta^i\alpha)/(1-\zeta^i)$ is a principal unit for $1\le i<p$. The product $\epsilon(1)$ is itself a $p$-th power in $k$. Pair $i$ with $p-i$. Each pair contributes $(1-\zeta^i)^p$ times $(-\zeta^{-i})^{p-i}$. The signs are $p$-th powers and the total exponent of $\zeta$ is zero modulo $p$, since $\sum_{i=1}^{(p-1)/2}i^2=0\bmod p$ for $p>3$.

At $r\mid B$ put $t=1/\alpha$. After removing the $p$-th power $(-\alpha)^{p(p-1)/2}$ and the factor $\zeta^{\sum i^2}=1$, the radical is $U=\prod_{i=1}^{p-1}(1-\zeta^{-i}t)^i$. It is a principal unit and a $p$-th power if $r\ne p$. At $p$, normalize $v(p)=1$. The first coefficient uses $\sum i\zeta^{-i}=-p/(1-\zeta^{-1})$, and every term of degree at least two is integral. Hence
$$
v(U-1)\ \ge\ \min\{v(t)+1-1/(p-1),\,2v(t)\}>1+1/(p-1).
$$
Here $v(t)=v_p(B)\ge1$. The $p$-adic logarithm and exponential give a $p$-th root even when $p\parallel B$. Away from $pacB$, each factor is a unit by the norm identity, hence its $p$-th root gives an unramified extension. Over $k$ the lift is therefore unramified away from $p,S_a,S_c$, including at new outside divisors whose valuations are multiples of $p$.

If neither outside base is a rational $p$-th power, their Kummer classes are independent by their disjoint valuations and $[k:\mathbb Q]=p-1$. The projection of the Heisenberg image onto $\mathbb F_p^2$ is surjective. The commutator of lifts of a basis generates the centre, so $[D:M]=p$. Thus
$$
\operatorname{Cl}(\mathcal O_M[1/|pacB|])\ \twoheadrightarrow\ \operatorname{Gal}(D/M)\simeq\mathbb F_p. \tag{1}
$$
This quotient is required for arbitrary outside support. The extension over $k$ is nonabelian. If one outside class vanishes, (1) need not follow.

## A reciprocity sum that survives changing the lift

Use a fixed cyclotomic unit class depending only on $p$. For $u\in\mathbb F_p^\times$ take $w_u$ representing $(p-1)^{-1}u^{-2}\bmod p$. Put
$$
\eta=\prod_u (2+\zeta^u+\zeta^{-u})^{w_u},\qquad L=\kappa_\eta.
$$
The factors are units since $\Phi_p(-1)=1$. Its class has cyclotomic weight two by reindexing. With $\pi=\zeta-1$, each factor is $4+u^2\pi^2\bmod\pi^3$. The constant $4^{\sum w_u}$ is a $p$-th power, and after removing it the leading term is $1+\pi^2/4\bmod\pi^3$. This is nontrivial in $k_p^\times/k_p^{\times p}$, since the $p$-th power of a principal unit is $1\bmod\pi^p$. Here and below $k_p$ is the completion at the unique place over $p$.

Assume for (2) that $L$ is locally zero at the places over $S_a\cup S_c$. This is a test on the actual support. For $r\equiv1\bmod p$, reduce $\eta$ at a place over $r$ and test if it is a $p$-th power. All its conjugates give the same vanishing test. Every $r\not\equiv1\bmod p$, $r\ne p$, qualifies automatically. Indeed the action on $\operatorname{Gal}(k(\sqrt[p]\eta)/k)$ is inverse cyclotomic. For Frobenius over such an $r$, its residue-degree power commutes with it and must lie in the fixed part of this line, which is zero.

Construct one auxiliary Heisenberg lift $(A,L,f)$ from $a,p$, unramified away from $p,S_a$, with centre of trivial character over $\mathbb Q$. Here is the existence and ramification argument. Over $\mathbb Q$, $A$ has coefficients $\mathbb F_p(1)$, and $L$ descends with coefficients $\mathbb F_p(-1)$ by prime-to-$p$ inflation–restriction. Their cup has constant coefficients. At $p$ it vanishes by local Tate duality since $\mu_p(\mathbb Q_p)=1$. At $S_a$ it vanishes by the local condition on $L$. At the other finite places it is unramified and hence zero. Restrict to $k$ and use the local–global injection for the Brauer group, then use restriction–corestriction to conclude the cup is zero over $\mathbb Q$. A trivializing cochain gives the lift to the Heisenberg group with cyclotomic action $(u,v,w)\mapsto(tu,t^{-1}v,w)$. At any extra ramified $q\ne p$ inertia is central of order $p$, so the tame Frobenius relation forces $q\equiv1\bmod p$. A central twist from the degree-$p$ subfield of $\mathbb Q(\mu_q)$ cancels that inertia. Repeat for the finitely many extra primes. On $G_k$ the resulting cochain satisfies $f(st)=f(s)+f(t)+A(s)L(t)$. The construction uses only the first outside base. [Local Tate duality, Milne, I §2](https://www.jmilne.org/math/Books/ADTbook.pdf) · [Local invariants and global reciprocity, Milne](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Where $L=0$ locally on $G_k$, $f$ is an ordinary local character. Write $[u,f]_v$ for the local invariant of $\kappa_u\cup f$ after identifying $1\in\mathbb F_p$ with $\zeta\in\mu_p$. Values lie in $\tfrac1p\mathbb Z/\mathbb Z$. A primitive equality forces
$$
\boxed{\quad e\sum_{v\mid S_c}[c,f]_v
             =d\sum_{v\mid S_a}[a,f]_v.\quad} \tag{2}
$$
If $a$ is a $p$-th power in $\mathbb Q_p$, the right side is zero. There is no requirement on the local class of $a$ at $p$ in (2) itself.

To prove this, work on $G_k$ with trivial coefficients using the chosen $\zeta$. The functions
$$
O=C\cup f+g_0\cup L,\qquad O'=A\cup f+(A(\cdot)^2/2)\cup L
$$
are 2-cocycles. For instance $O(s,t)=C(s)f(t)+g_0(s)L(t)$, and the two cross terms in its differential cancel. The square cochain has product cross term $A(s)A(t)$. These cocycles specify Brauer classes for these choices of cochains.

At $p$, $C=sA$ locally for $s=d/e\bmod p$, since $-c^e/a^d=1-B^p/a^d$ is a local $p$-th power. By the central splitting just proved, $g_0-s A(\cdot)^2/2$ is a character that vanishes on the kernel of $A$ there. It therefore equals $uA$ for a scalar $u$, also when $A=0$. Consequently $O-sO'$ is locally the coboundary $uA\cup L$, by the product law for $f$. This removes the wild place from the reciprocity sum while retaining its constraint on the main lift.

At a prime $r\mid a$, $c$ is locally a $p$-th power since $c^e/B^p\equiv1\bmod r$ and $(e,p)=1$. The corresponding statement holds for $a$ at $r\mid c$. Thus over $S_a$ only $-s A\cup f$ remains, and over $S_c$ only $C\cup f$. All other terms are unramified and $k$ has no real places. Global reciprocity gives (2). If $A=0$ at $p$, $O'$ itself vanishes at $p$ and is unramified outside $S_a,p$, so the $S_a$ sum is zero.

Changing the auxiliary lift with fixed horizontal characters adds a character $\psi$ over $k$. For twists unramified off $p,S_a,S_c$ and the primes of $B$, the change in the difference in (2) is zero by reciprocity for $(eC-dA)\cup\psi$. At each $r\mid B$ the first character is zero, by $-c^e/a^d=1-B^p/a^d$ and the local power test. At $S_a,S_c$ keep the full local pairings, including those of ramified twists. A twist ramifying elsewhere would also require that place's local term. The zero right side when $A=0$ at $p$, and the unramified Frobenius formula below, use the auxiliary lift already proved to exist with ramification confined to $p,S_a$.

For the main lift, the product defining $D$ supplies the simultaneous relative splitting without any choice of twist. A twist preserving that splitting at $p$ restricts there to a multiple of $A$, whose cup with $L$ is locally exact. At the other primes of $B$, relative splitting forces the twist to be unramified since $M/k$ is unramified there. At $S_a,S_c$ any change paired with $L$ gives zero. At the remaining primes, including outside divisors of valuation divisible by $p$, the specialized lift is already unramified. Arbitrary lifts allowing further ramification or a different central character at $p$ need not give the same local symbols.

**A test at the actual divisors of $c$.** Suppose $a$ is a $p$-th power in $\mathbb Q_p$. Write $F$ for the auxiliary field containing $k$ and $F_0=k(\sqrt[p]a,\sqrt[p]\eta)$. For each $r\in S_c$ let $h_r=\operatorname{ord}_p(r)$. The equality forces $A=0$ over $r$, and the hypothesis on $L$ gives $L=0$ there too. The relative Frobenius at a place of $k$ over $r$ therefore has both horizontal coordinates zero in $F/k$. Its central coordinate $z_r$ is independent of the place since the centre has trivial action even over $\mathbb Q$. The local invariant is $\pm v_r(|c|)z_r/p$, with a common sign, by the unramified-character formula. Consequently
$$
\sum_{r\in S_c}\frac{p-1}{h_r}\,v_r(|c|) z_r=0\quad\text{in }\mathbb F_p. \tag{3}
$$
In particular, if $S_c=\{r\}$, every prime of $k$ over this actual divisor must split completely in $F/k$. This holds for $c=\pm r^j v^p$ with $p\nmid j$ as well as for prime $c$. With several divisors (3) requires cancellation of their measured values. Every prime in this sum divides $c$.

## Excluded outside bases for every exponent triple

Fix any $B_0$ as in the opening statement and a modulus $J$ supported on its prime factors. Enlarge its exponents to include $p^2$ and any desired depth beyond $pv_q(B_0)$ at each $q\mid B_0$. At each such $q$, $B_0^p-1$ has a $d$-th root near $-1$ in $\mathbb Q_q$, by Hensel's lemma at $-1$ since $pv_q(B_0)>2v_q(d)$. The root at $p$ is $-1\bmod p^2$. By the Chinese remainder theorem and Dirichlet choose a positive prime $a$ congruent to these roots to the prescribed precision. There are infinitely many choices. Then $a$ is a local $p$-th power at $p$ and $a\equiv-1\bmod p$, so $L$ vanishes above $a$.

The two horizontal classes of $F/k$ are independent by valuation at $a$ and nontriviality of the unit class. Thus $\operatorname{Gal}(F/k)$ is the full Heisenberg group and $F_0$ is its maximal abelian subfield over $k$. Put $T=F_0\mathbb Q(\mu_{aJ})$. One may include any further finite abelian extension of $k$ and all its conjugates in $T$. The resulting $T$ is Galois over $\mathbb Q$ and abelian over $k$, so $F\cap T=F_0$. The group $\operatorname{Gal}(FT/T)$ has order $p$ and is central even over $\mathbb Q$ by the trivial central character.

Choose as the second outside base a positive prime $c$ splitting completely in $T$ with nonzero central Frobenius $z$ in $FT/T$. Chebotarev gives relative density $(p-1)/p$ for these primes among those splitting in $T$. At all $p-1$ places of $k$ over $c$, $f$ is unramified with the same value $z$ on arithmetic Frobenius. The local invariant $[c,f]_v$ equals $\pm z/p$ in a common sign convention since $v(c)=1$. The sum is nonzero whereas the right side of (2) is zero. This excludes every right base divisible by $p$.

Here $c\equiv1\bmod aJ$. In particular $a^d+c^e\equiv B_0^p\bmod J$, so any $p$-th power on the right would be divisible by $p$. The cup of the two outside classes is zero globally. At $a$ and $c$ the opposite class splits, at $p$ both split, and elsewhere the cup is unramified. Thus requiring the actual sum to be a $p$-th power eliminates these pairs even at arbitrarily prescribed finite precision on a dispersed support. The Frobenius exclusion concerns the actual divisor $c$ of an outside term. The argument does not infer that an unknown $B$ has a prime in a chosen Chebotarev set.

## A numerical check at the forced prime

Take $p=13$, $m=3361$, $n=4831$. Both are primes, neither is $1\bmod13$, and $m+n=2^{13}$. This gives a reference lift for $C=\kappa_n$, $A=\kappa_m$ by using $\alpha^{13}=m/2^{13}$ and $\beta^{13}=n/2^{13}$. The two fractions are $23,147\bmod169$, both thirteenth powers in $\mathbb Q_{13}$. Choose $\alpha$ there, so $\alpha\equiv10\bmod13$. In $\mathbb F_{13}[X]/(X^{12})$ with $X=\zeta_{13}-1$ the reference radical is
$$
\prod_{i=1}^{12}(1-10(1+X)^i)^i=1+10X^{11}.
$$
Thirteenth powers in this ring are constant. The reference central character at $13$ is thus nonzero. Its Kummer radicand has weight $\omega^{-1}$ by reindexing, as the chosen $\alpha$ is rational locally. It pairs nontrivially with $\eta$ under the local Hilbert pairing. Indeed weight two in $k_p^\times/k_p^{\times p}$ has dimension one. In the principal-unit filtration grades $1$ through $p$ have weights $\omega^i$, and all higher units are $p$-th powers by the logarithm. Only grade two contributes, and $\eta$ has nonzero leading term there. The Hilbert pairing is perfect and takes values of weight one.

For this reference $A=C=0$ locally at $13$, so $O$ there is the nonzero cup of its central character with $L$. Away from $13$, the reference is unramified outside $m,n$, with the same outside cup conditions as above. Reciprocity for $O$ therefore gives a **nonzero** sum above $n$ in (2), whereas the sum above $m$ is zero by $O'$. This excludes positive or signed representatives $a=m^i u^{13}$, $c=n^j v^{13}$ with $13\nmid ij$ and the original primitivity conditions when $13\mid B$. Indeed the two horizontal characters scale by $i,j$, an auxiliary lift can scale $f$ by $i$, and the nonzero sum scales by $ij$. Extra factors with valuations divisible by $13$ cannot alter it. The varying-prime theorem above is independent of this diagnostic.

The splitting proof and (2) allow all multiplicities of $B$ when $p\mid B$. They need only $p\ge5$ and $p\nmid de$ for the two outside exponents. The positive-prime construction used odd $d$. If $p\nmid B$, the cancellation at $p$ has not been established. Formula (1) applies without the local condition on $\eta$. Formula (2) can pass, for example the zero central value in the prime comparison. No right-base support is eliminated for every possible pair of outside bases by this result.

Lean checks the weighted geometric sum, the cocycle differential and the proportional correction at $p$. The finite checker reproduces the local radical and its weight-two pairing input. The local splitting, global reciprocity and varying-prime exclusion are written proofs. [Lean lemmas](ThreePowers.lean) · [Arithmetic check](verify_heisenberg.py)
