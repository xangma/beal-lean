# Several retained primes in a positive power sum

For every prime $p\ge5$ and every $m\ge2$ there are infinitely many sets of $m$ odd primes $q_1,\ldots,q_m$ for which a primitive positive equality

$$
 \left(a^p\prod_{i=1}^m q_i^{e_i}\right)^r+B^p=2^n,\qquad
 r\ge3,\quad e_i,n\ge1,\quad p\nmid r e_i\ \text{for every }i                         \tag{1}
$$

**forces $2^{p-1}\equiv1\bmod p^2$ and $p^2\mid n$.** This holds for all the indicated multiplicities, all $a,B$ and all $n$. In particular it rules out the right base $C=2^p$ with any right exponent $u$ prime to $p$, including three independently varying prime exponents $r,p,u$. There $n=pu$ already passes the reduction at each $q_i$. For each non-Wieferich $p$ every height is excluded. The primes may divide $a$ as well.

The following test applies to **given primes**. Assume the $q_i$ are distinct, $q_i\equiv1\bmod p^2$, and 2 is a non-$p$-th power at each of them. Let $L_i$ be the additive $p$-th power residue character on $\mathbf F_{q_i}^\times$ normalized by $L_i(2)=1$. It is obtained by taking the discrete log of $x^{(q_i-1)/p}$ to base $2^{(q_i-1)/p}$. Set

$$
     H_i=\{L_i(1-\xi):\xi\in\mu_p(\mathbf F_{q_i}),\ \xi\ne1\}.
$$

Require $L_i(p)=0$ for all $i$ and $\bigcap_i H_i=\varnothing$. For **two** primes the remaining condition is simply $L_1(q_2)L_2(q_1)\ne0$. For general $m$ it suffices that, in some cyclic ordering, $L_i(q_j)\ne0$ precisely for $j=i+1\bmod m$ among $j\ne i$. All these tests are independent of the exponents $e_i$. The total Fermat quotient of the retained coefficient is zero for every multiplicity. Zero belongs to the allowed digit set in (3).

For $p=5$ the pair $601,3701$ has mutual characters $3,3$ and sets $H_i=\{1,4\},\{2,3\}$. Thus for **every** $5\nmid rij$ the equation $(601^i3701^j a^5)^r+B^5=2^n$ is impossible. Both individual primes pass the single-prime residue and factor comparisons below for each of the four possible multiplicities. At $p=7$ the pair $15877,84967$ works, and at $p=5$ the triple $601,22901,2851$ works in the indicated order. [Exact character certificates](../scripts/verify_retained_prime_allocations.py)

## What the equality supplies for an arbitrary support

Write $A=a^p\prod_{q\in Q}q^{e_q}$ and $h_q=re_q$. Thus the retained primes of $A^r$ are precisely $Q$, and $r v_q(A)\equiv h_q\bmod p$. The following argument first needs $p\mid n$. Any actual prime divisor $t\mid A$ with $t\equiv1\bmod p$ and $2^{(t-1)/p}\ne1\bmod t$ forces it by $B^p\equiv2^n\bmod t$. This includes a divisor occurring to multiplicity divisible by $p$. Alternatively, if $p\mid A$ and $F(2)\ne0$, reduction modulo $p^2$ forces $p\mid n$. Here $F(v)=(v^{p-1}-1)/p\bmod p$ for a unit at $p$. In other cases the criterion can be applied when $p\mid n$ is known separately.

Put $k=n/p,\ z=2^k,\ D=z-B>0,\ \Phi=(z^p-B^p)/D$. Let $\delta=1$ if $p\mid A$ and $0$ otherwise. Then $\gcd(z,B)=1$, $\Phi\equiv pz^{p-1}\bmod D$, and $p\mid D$ exactly when $\delta=1$. In this case $v_p(\Phi)=1$ by lifting the exponent. Let $S$ be the retained primes other than $p$ dividing $\Phi$. Each $q\in S$ is $1\bmod p$ because $z/B\bmod q$ has order $p$. Each remaining $q\ne p$ divides $D$. Prime valuations give positive integers $X,Y$ with

$$
       p^\delta D=\left(\prod_{q\in Q\setminus S}q^{h_q}\right)X^{rp},
 \qquad \Phi/p^\delta=\left(\prod_{q\in S}q^{h_q}\right)Y^{rp}.                \tag{2}
$$

If $p$ is retained its full coefficient belongs on the left-factor side of (2). At $p$ the factors $D,\Phi$ themselves share one prime when $\delta=1$.

For $\delta=0$ put $x=B/z\bmod p\ne1$. For $\delta=1$, $v_p(D)=r v_p(A)-1\ge2$. Expanding the cofactor at $B=z-D$ gives $\Phi/p\equiv z^{p-1}\bmod p^2$. Indeed its linear correction is $-(p-1)z^{p-2}D/2$ and all higher terms, including $D^{p-1}/p$, vanish modulo $p^2$. Taking Fermat quotients in the equality or the second factor respectively gives

$$
 \begin{array}{ll}
 \delta=0:&F(1-x^p)=\displaystyle\sum_{q\in Q}h_qF(q),\\
 \delta=1:&kF(2)+\displaystyle\sum_{q\in S}h_qF(q)=0 .
 \end{array}                                                                  \tag{3}
$$

In the first line any integer representative of $x\bmod p$ gives the same result. That line never includes $p$ in $Q$.

To keep the same roots across all comparisons, choose for each eligible $q\in Q$, $q\equiv1\bmod p$, a generator $\omega_q$ of $\mu_p(\mathbf F_q)$. Write $c_q(b)=\log_{\omega_q}(b^{(q-1)/p})$. For $q\in S$ let $\omega_q^{t_q}=z/B\bmod q$, $y_q=h_q/t_q\in\mathbf F_p^\times$. Set $y_q=0$ at other eligible primes. Reducing (2) gives two rows at the eligible primes.

$$
\begin{array}{ll}
 q\notin S:& \displaystyle\sum_{l\in S} h_l c_q(l)=(1-\delta)c_q(p)-k c_q(2),\\[2mm]
 q\in S:&\displaystyle\sum_{l\in Q\setminus S}h_l c_q(l)
             =\delta c_q(p)+k c_q(2)+c_q(1-\omega_q^{-t_q}).
\end{array}                                                                   \tag{4}
$$

Each $h_q$ in (3)–(4) is the actual multiplicity modulo $p$. The negative exponent in (4) comes from $D=z(1-B/z)$.

## Reciprocity between the actual primes

Define $g=(1-x)^{-1}$ if $\delta=0$ and $g=1/2$ if $\delta=1$, in $\mathbf F_p$. In both cases $g\ne0$. For every rational prime $\ell\ne p$ dividing the indicated integer, the equality forces

$$
 \sum_{q\in S} y_q c_q(\ell)=
 \begin{cases}
 gF(\ell) & \ell\mid z,\\
 (g-\tfrac12)F(\ell) & \ell\mid D\ \text{or}\ \ell\mid z+B,\\
 (g-1)F(\ell)&\ell\mid B .
 \end{cases}                                                                  \tag{5}
$$

In particular (4) at a linear-factor prime uses the residue characters **there** of the cofactor primes. Equation (5) uses the residue characters **at the cofactor primes** of that same linear-factor prime. Both rows hold with the same $S,t_q,k$.

**Proof.** In $K=\mathbf Q(\zeta_p)$ put

$$
 \Gamma=(z-\zeta_p B)/(z-\zeta_p^{-1}B),\qquad t=2-2g.
$$

At $\pi=\zeta_p-1$, if $p\nmid D$ then $\Gamma\equiv1-2(B/D)\pi\bmod\pi^2$ and $t=-2B/D\bmod p$. If $p\mid D$ then $\Gamma/(-\zeta_p)\equiv1\bmod\pi^{p-2}$ and $t=1$. Thus $\eta=\epsilon\zeta_p^{-t}\Gamma$ has depth at least two there, taking $\epsilon=1,-1$ respectively. Every rational $\ell\ne p$ belongs modulo local $p$-th powers to the units of depth $p-1$ after division by the Teichmüller lift of its residue in $\mathbf F_p^\times$. The $p$-th Hilbert symbol $(\eta,\ell)_\pi$ is one, since $2+(p-1)>p$ in this cyclotomic local field. [Hiranouchi–Hirayama, Lemma 3.1(ii)](https://www.impan.pl/shop/en/publication/transaction/download/product/82037#page=11)

Use the tame convention with residue $\eta^{v(\ell)}/\ell^{v(\eta)}$, raised to $(N\mathfrak l-1)/p$. At $q\in S$ the places with $\zeta_p\mapsto z/B$ and its inverse have opposite valuations of $\eta$, respectively $h_q,-h_q\bmod p$. Indeed the conjugate factors of $z^p-B^p$ are pairwise coprime away from $p$. Both places contribute exponent $-y_q c_q(\ell)$ because inversion also reverses the residue of $\zeta_p$. All other places away from $p\ell$ have valuation zero modulo $p$. At $\ell$ itself $\Gamma$ reduces to $\zeta_p^2$, $\pm\zeta_p$, or $1$, respectively in the three rows. Rational signs are $p$-th powers. With $f=\operatorname{ord}_p\ell$ there are $(p-1)/f$ places above $\ell$ of norm $\ell^f$. Their total exponent is $(j-t)F(\ell)$, with $j=2,1,0$, since multiplying $(\ell^f-1)/p$ by $(p-1)/f$ gives $F(\ell)\bmod p$. Complex places contribute one. The global product formula gives (5), including its signs. For $S=\varnothing$ the dyadic row recovers the base-2 condition of Gras–Quême. [Hilbert reciprocity and the tame symbol](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=3) · [Gras–Quême, Corollaries 2.15–2.16](https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10)

**An allocation-free test.** Form the row $c(\ell)=(c_q(\ell))_{q\in Q,\ q\equiv1\bmod p}$. Every actual $\ell\mid A$ with $\ell\ne p,\ \ell\not\equiv1\bmod p$ divides $D$. Primes of this kind with $F(\ell)=0$ give rows annihilating $y$ by (5). If their span contains $c(2)$, (5) forces $F(2)=0$. This applies with any number of retained primes. For example, suppose $q$ is the only eligible retained prime, 2 is a non-$p$-th power there, and some other actual $\ell\mid A$ satisfies $\ell\equiv-1\bmod p^2,\ \ell\equiv2\bmod q$. Then the two rows coincide and the equality is excluded for non-Wieferich $p$. For each given $q$ these conditions on $\ell$ are a rational arithmetic progression. If $p\nmid D$ and $q$ is the sole cofactor prime, eliminating $y_q$ between the two rows gives the finer test $2F(2)c_q(\ell)=(1+x)F(\ell)c_q(2)$ for every $\ell\mid D$, $\ell\ne p$. Also, if $p\nmid B$, equation (5) precludes any prime $\ell\mid B$ with $F(\ell)\ne0$ and $c_q(\ell)=0$ at every eligible $q$. Here $g-1\ne0$ in both cases. This obstruction includes Wieferich $p$. [Lean span and elimination lemmas](../lean/ThreePowers.lean)

## Exhausting the allocations

Under the given-support hypotheses $c_q=L_q$, $F(q)=0$ at every retained prime, and $p\mid n$ is forced. For $q_j\notin S$, (5) now gives $\sum_{q_i\in S} y_i L_i(q_j)=0$. If $q_i\in S$ and its successor $q_j$ were outside, that row would have exactly one nonzero term. Hence $S$ is empty or the whole cycle. With $S=Q$, (4) requires $-k\in H_i$ for every $i$, since $L_i(p)=0$. The empty intersection rules this out in both $p$-adic cases. With $S=\varnothing$, (5) at 2 gives $F(2)=0$, and (4) gives $k=0\bmod p$. This proves the theorem. The Lean proof verifies the propagation step and the exact residue certificate for $601,3701$. [Cycle and numerical lemmas](../lean/ThreePowers.lean)

More generally, the cycle hypothesis can be replaced by the finite test that for each nonempty proper $S$ the matrix $(L_i(q_j))_{j\notin S,i\in S}$ has no kernel vector with all entries nonzero.

The individual comparisons can even agree on the **same height residue and first digit**. At $p=5$ take $Q=\{101,601\}$ and $(h_{101},h_{601})=(2,1)\bmod5$. Both singleton tests admit $(\delta,x,k)=(0,0,1)\bmod5$. The total Fermat quotient is zero so the joint first-digit test passes as well. For $S=\varnothing,\{101\},\{601\},Q$ respectively, (3)–(4) leave $1,2,2,4$ tuples $(\delta,x,k,(t_q))$, including the common digits. Adding (5) at 2 and the actual retained divisors of $D$ leaves zero. Thus $(101\cdot601^3a^5)^7+B^5=2^n$ is one explicit exclusion. The same calculation for $Q=\{11,101\}$, weights $(1,4)$, gives factor-only counts $2,2,2,4$ and zero joint survivors, with $11\not\equiv1\bmod25$.

The checker tests all four kinds of comparison prime in (5) on four exact integer differences $z^p-B^p$ with known prime factors and roots. For instance $p=5,\ z=256,\ B=31$ gives $D=3^2\,5^2$ and $\Phi=5\cdot11\cdot88847111$. The two cofactor-prime contributions at $3\mid D$ are 3 and 2, summing to zero modulo 5. At 2 they are 1 and 3, summing to $F(2)/2$. These controls impose no third-power assumption. [Allocation checker](../scripts/verify_retained_prime_allocations.py)

## Existence for every exponent and every cycle length

Here the primes are constructed to show the scope of the theorem. Testing a supplied support uses only modular exponentiation and finite-field arithmetic.

Let $G=\operatorname{Gal}(K/\mathbf Q)$, $u_j=[1-\zeta_p^j]$ in $K^\times/K^{\times p}$ and $W=\langle[\zeta_p],u_1,\ldots,u_{p-1}\rangle$. In $W/\langle[\zeta_p]\rangle$ the class of $u_2-u_1=[1+\zeta_p]$ is nonzero. Indeed the real unit $w=\zeta_p^{-1/2}(1+\zeta_p)$ would otherwise be in the line $[\zeta_p]$ and fixed by conjugation, hence a $p$-th power. A root can be chosen real. Each conjugate of that integral unit root $\alpha$ has $0<|\sigma\alpha|\le2^{1/p}<\sqrt2$, so the integer norm of $\alpha^2-1$ forces $\alpha=\pm1$, impossible for $p\ge5$. [Real unit argument](SingleFreyPrime.md)

The quotient is generated by the orbit of $u_1$. The cyclic group $G$ has order $p-1$, so its action over $\mathbf F_p$ splits into characters. The nonzero difference exhibits a nontrivial constituent $\chi$. Project onto it and scale the image of $u_1$ to 1. This gives a functional on $W$ with values $0$ on $[\zeta_p]$ and $\chi(j)$ on $u_j$. Its value on $[p]=\sum_j u_j$ is zero. Use this functional for the first prime and the zero functional on $W$ for the second and later primes. Give $[2]$ value 1 each time, possible by its valuation at 2. Kummer duality then prescribes $H_1=\chi(G)$ and $H_i=\{0\}$ for $i>1$ at the corresponding degree-one primes. Vanishing on $[\zeta_p]$ gives $q_i\equiv1\bmod p^2$.

Both directions of each mutual character can be prescribed. Suppose primes $s$ have already been chosen and adjoin their rational classes to $W+\langle[2]\rangle$. Their valuations above each $s$ give independent classes, so freely specifying their functional values prescribes $L_{\rm new}(s)$. Let $M$ be the Kummer extension of $K$ for this enlarged subspace. For the reverse values $L_s(q_{\rm new})$, use the degree-$p$ subfield $D_s$ of $\mathbf Q(\mu_s)$. Its Frobenius at the new prime gives precisely the order-$p$ quotient of residues at $s$.

To check compatibility, $M$ and $K\prod_sD_s$ are linearly disjoint over $K$. A nontrivial intersection would contain a cyclic degree-$p$ subextension whose Kummer line transforms by the cyclotomic character of $G$, since $K\prod_sD_s$ is abelian over $\mathbf Q$. This follows by conjugating the Kummer pairing. The Galois group of the line extension has trivial $G$-action, and $\mu_p$ has cyclotomic action. In the enlarged subspace the valuation vector at the primes of $K$ over any one $s$ is constant, since only the rational generator $s$ has a valuation there. A vector both constant and transforming by the nontrivial cyclotomic character is zero modulo $p$. The corresponding extension is therefore unramified at every $s$, since adjoining a $p$-th root of a unit is unramified away from $p$. But the inertia groups at the distinct $s$ generate $\operatorname{Gal}(K\prod D_s/K)$, since each $D_s$ is totally ramified at $s$ and all the other factors are unramified there. This proves disjointness.

The enlarged subspace is Galois-stable. Chebotarev in the compositum over $\mathbf Q$ realizes the chosen Frobenius above infinitely many rational primes splitting in $K$. A choice of prime above the rational prime realizes the specified representative. Normalizing characters by the value at 2 fixes the values on rational arguments, and permuting $\zeta_p$ leaves the sets $H_i$ invariant. Assign value 1 for each directed edge of the desired cycle and zero for each other off-diagonal entry. Induction gives the stated infinitely many supports. [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf) · [Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

Each singleton in this construction admits a solution to (3)–(5) at the retained prime and 2 for every $h\ne0$. When $F(2)\ne0$, take $\delta=0,\ x=0,\ S=\{q\},\ \omega=2^{(q-1)/p}$ and $t_q=h/F(2)$. Equation (4) then fixes $k=-L_q(1-\omega^{-t_q})$. For $F(2)=0$ use $S=\varnothing,\ \delta=1,\ k=0$. These are solutions to the comparisons.

## Remaining scope

For a base-2 Wieferich $p$, **every prescribed retained support** and every allowed multiplicity admits the all-linear allocation with $\delta=1$ in (3)–(5), including supports outside the theorem. The factor equations (2) can also be met to arbitrary prescribed finite precision at the retained primes and $p$. To see this, take $a=p$ and temporarily $z=1$. The equation $X^p=1-A^r$ has a root reducing to 1 at every $q_i\ne p$ by Hensel, and a root congruent to $1\bmod p^2$ at $p$ since $v_p(A^r)\ge rp$. Approximate these roots by a single odd prime $B$ via CRT and Dirichlet, to at least the requested precision, $p^2$ at $p$ and $q_i^{r e_i+1}$ at $q_i\ne p$. Take $z=2^{pt}$ with $t$ an arbitrarily large multiple of the orders of 2 at the chosen moduli. Then $F(B)=0$, every $q_i\ne p$ divides $D$ alone, and $2^n=z^p$ can be made larger than $A^r+B^p$. For the local perfect-power assertion in (2), at each $q_i\ne p$ choose $z\equiv1$ and $B$ as close to the local root as needed. Then $\Phi/p\equiv1\bmod q_i^{v_{q_i}(r)+1}$ since $v_{q_i}(D)=r e_i$. At $p$, $\Phi/p\equiv1\bmod p^2$ and $p\nmid r$. These units have local $rp$-th roots. The other factor follows locally from the product at the prescribed precision. The global identity $\Phi=pY^{rp}$ for an actual solution is still an additional requirement.

For supports passing the cycle and root conditions one can allow $2^nR^p$ on the right with odd $R$ prime to $p\prod q_i$ if all $L_i(R)$ have one common value $\rho$. Put $z=2^{n/p}R$. Reduction still gives $p\mid n$, and (4) replaces $k$ by $k+\rho$ at the eligible primes. The cycle and the empty intersection again force $S=\varnothing$. Equation (5) now requires $F(\ell)=0$ for **every** prime $\ell\mid 2R$, and $n/p\equiv-\rho\bmod p$. Thus even for a Wieferich $p$ every height is excluded if an actual prime of $R$ has nonzero Fermat quotient. For instance $R=L^{pu}$ gives right base $C=2^b L^{p^2}$ and arbitrary right exponent $u\ge3$, independently of the number of prime factors of $L$. Choose any $L$ containing a prime $1+p\bmod p^2$ and prime to $2p\prod q_i$.

The criterion allows $r=3,4$ and any right exponent dividing $n$ in (1). Retention requires $p\nmid r$. A repeated right exponent is handled by the same condition on $n$. The reciprocity law and the existence of the supports are written proofs. The proof uses a prime left exponent $p\ge5$ and a positive sum with even right term. An arbitrary Beal equality need not supply a support satisfying these character tests or even a divisor detecting $p\mid n$.
