# The prime selected by both quadratic factorizations

In a primitive equality $A^r+B^s=C^u$, write the terms as $X=Fx^2$, $Y=Gy^2$, $H=Ez^2$, with $E,F,G$ positive and squarefree. At an odd prime $\ell$ of odd multiplicity in $Y$, the real factorization takes place in $L=\mathbb Q(\sqrt{EF})$ and the imaginary one in $K=\mathbb Q(\sqrt{-FG})$. In $K$ the prime ramifies. There is no pair of primes above $\ell$ to match. The shared information is the residue of the generator and the square root of its norm.

Indeed the numerator $\gamma=Fx+y\sqrt{-FG}$ reduces to $Fx$ at that prime, and $\mathrm N\gamma=FEz^2$. The prime of $L$ dividing $Ez+x\sqrt{EF}$ is therefore the one with
$$
 \sqrt{EF}\equiv\rho_\ell=-Ez/x\pmod\ell .
$$
Primitivity makes $Exz$ a unit and the two roots distinct. Dividing a generator by 2 in the even-base ideal factorization preserves this rule at odd $\ell$. A class comparison that allows each prime of $L$ to be replaced separately by its conjugate loses part of this information. [Imaginary ideal identity](QuadraticPowerDescent.md) · [Real quartic class comparison](GeneratorPrimeDivisors.md#a-second-factorization-for-either-parity) · [Lean root identity](../lean/ThreePowers.lean)

## Two noncentral primes give an exponent condition

Fix a prime $q\equiv1\bmod24$. Take distinct primes $\ell_1\equiv11\bmod24$ and $\ell_2\equiv7\bmod24$, both quadratic nonresidues modulo $q$, and put $G=\ell_1\ell_2$. There is a computable sign $S(q,\ell_1,\ell_2)$ such that every positive primitive equality
$$
 (3a^2)^r+(Gb^4)^s=(2qc^2)^u,\qquad r,s,u\ge3\ \text{odd},
$$
satisfies
$$
 \boxed{\quad \left(\frac{2q}{a}\right)\left(\frac c3\right)
                  (-1)^{(r-u)/2}=S(q,\ell_1,\ell_2).\quad}                 \tag{1}
$$
Symbols with positive odd composite denominator are Jacobi symbols, including value one at denominator one. Here $a$ is odd by primitivity. The bases may contain arbitrary $a,b,c$ consistent with primitivity. The three exponents can vary independently and can repeat. For $q=73$, $\ell_1=11$, $\ell_2=1327$, the sign is $+1$. In particular $3^r+(14597b^4)^s=(146c^2)^u$ requires $c\equiv1\bmod3$ when $r\equiv u\bmod4$, and $c\equiv2\bmod3$ otherwise.

**Computing the oriented sign.** In $\mathbb Q(\sqrt6)$ choose $\alpha=h+k\sqrt6$ of norm $q$ with $\alpha\equiv1\bmod4$. Put $M=\mathbb Q(\sqrt6,\sqrt q)$, $L=\mathbb Q(\sqrt{6q})$. The extension $M(\sqrt\alpha)/L$ is cyclic quartic and unramified at every finite prime. Fix the generator $\sigma$ which negates $\sqrt6,\sqrt q$ and takes $\sqrt\alpha$ to $\sqrt q/\sqrt\alpha$. Identify its central involution $\sigma^2$ with the sign $-1$. For $E\mid6q$ let $\epsilon_E$ be the sign of the product of the ramified primes above $E$ in this extension. It is the product over $j\mid E$ prime of
$$
 \epsilon_2=(-1)^{(h-1)/4},\qquad \epsilon_3=(h/3),\qquad \epsilon_q=(2h/q).
$$
These choices and the unramified extension are justified in the preceding proof. [Quartic construction and ramified-prime signs](GeneratorPrimeDivisors.md#a-second-factorization-for-either-parity) · [Stevenhagen, §§5–7](https://arxiv.org/pdf/1806.06250)

For either $\ell_i$, both 6 and $q$ are nonsquares modulo $\ell_i$. It splits in $L$ and is inert in $M/L$ at both primes. In $\mathbb F_{\ell^2}$ choose $v^2=6$ and set
$$
 \eta_\ell=v(h+kv)^{(\ell+1)/2},\qquad
 \lambda_\ell=\left(\frac{\eta_\ell}{\ell}\right).
$$
The norm of $h+kv$ is $q$, so $\eta_\ell^2=6q$. The two choices of $v$ give the same value in $\mathbb F_\ell$, since $(h+kv)^{(\ell^2-1)/2}=(q/\ell)=-1$. At the prime where $\sqrt{6q}$ reduces to $m$, $\sqrt q$ reduces to $m/v$. The $\ell$-power Frobenius on $\sqrt\alpha$ sends it to $(h+kv)^{(\ell+1)/2}/\sqrt\alpha$. Thus the prime with $m=\eta_\ell$ has Frobenius $\sigma$, and its conjugate has $\sigma^{-1}$. In particular
$$
 \delta_\ell=\rho_\ell/\eta_\ell\in\{1,-1\}.
$$
Since $\ell\equiv3\bmod4$, the Legendre symbol distinguishes these two values, giving $\delta_\ell=(-Ezx/\ell)\lambda_\ell$.

The two noncentral factors now contribute $-\delta_{\ell_1}\delta_{\ell_2}$. Raising their product to odd $s$ preserves it, and primes in $b^4$ contribute trivial fourth powers. The resulting sign must be $\epsilon_E$ by the real ideal identity, with $E=2q$. Write $A=3a^2$, $C=2qc^2$, $x=a A^{(r-1)/2}$, $z=c C^{(u-1)/2}$. Since $G\equiv5\bmod24$ and $(q/G)=1$, we have $(A/G)=(C/G)=(-E/G)=-1$. Consequently
$$
 (ac/G)(-1)^{(r-u)/2}=\epsilon_{2q}\lambda_{\ell_1}\lambda_{\ell_2}=S .
$$

**How the other factorization fixes this bit.** Every odd prime $p\mid c$ splits in the imaginary field $K=\mathbb Q(\sqrt{-3G})$, because $3a^2$ raised to $r$ and $(Gb^4)^s$ are opposite nonzero residues there. Thus $(G/p)=(-3/p)=(p/3)$. Since $G\equiv1\bmod4$, quadratic reciprocity gives $(c/G)=(c/3)$, including even $c$ because $(2/G)=(2/3)=-1$. At every odd $p\mid a$, the two units $Y,H$ agree, whence $(G/p)=(2q/p)$. Hence $(a/G)=(2q/a)$. This proves (1). The previously ambiguous primes each have order four in the real quotient. Reversing just one choice changes the required sign. The imaginary splitting condition and the shared square coordinates determine its product with the other choice.

For the numerical case take $\alpha=13+4\sqrt6$. The canonical roots are $3\bmod11$ and $133\bmod1327$, both squares, and $\epsilon_2=\epsilon_{73}=-1$. The positive norm identity $3+11\cdot1327=146\cdot10^2$ also checks the sign at exponents one. [Lean residue and primality certificate](../lean/ThreePowers.lean)

## An exclusion for every exponent while both ideal tests pass

Let $t=73$ and let $q\equiv1\bmod24t$ be prime. Take the two primes above, $G=\ell_1\ell_2$, $B=tG$, and $C=2qc^2$ with $c$ a positive integer. Assume primitivity and impose $C\equiv3\bmod t$. Put $\chi(t)=(\frac{h+15k}{t})$, since $15^2\equiv6\bmod t$ and $q$ is a nonzero square modulo $t$.

**If $(c/3)=S(q,\ell_1,\ell_2)\chi(t)$, there is no equality $3^r+B^s=C^u$ for any $r,s,u\ge3$.** To prove this, $B\equiv5\bmod8$ and $C$ is even, so both $r,s$ must be odd. Modulo 3, $B,C\equiv-1$, so $u$ is odd. Modulo $t$ we have $3^r\equiv3^u$, and the order of 3 is 12, forcing $r\equiv u\bmod4$.

At $t$ the real field comparison picks up the central sign $\chi(t)$, with no dependence on orientation. Thus the real calculation requires $(c/G)(-1)^{(r-u)/2}=S\chi(t)$. Every odd prime dividing $c$ must split in $\mathbb Q(\sqrt{-3B})$ by the imaginary norm, so $(c/G)=(c/3)(c/t)$. For a factor of 2 in $c$ the same identity follows from $G\equiv5$ and $t\equiv1\bmod8$. The two square roots of $3/2$ modulo 73 are 29 and 44, both nonsquares. Hence $(c/t)=-1$ and equality requires $(c/3)=-S\chi(t)$. [Lean checks at 73](../lean/ThreePowers.lean)

For example take $(q,\ell_1,\ell_2)=(1753,59,7)$. The choice $\alpha=-43+4\sqrt6$ gives $\eta_{59}=55$, $\eta_7=5$, $S=+1$ and $\chi(73)=(17/73)=-1$. Consequently
$$
 3^r+30149^s=(3506c^2)^u
$$
has no primitive solution for any $r,s,u\ge3$ if $c\equiv2\bmod3$ and $c\equiv\pm29\bmod73$. [Lean sign certificate](../lean/ThreePowers.lean)

**Strictness with varying fields and exponents.** For every fixed modulus $m\ge1$ and depth $k_0\ge1$ there are arbitrarily large $q,\ell_1,\ell_2$ as above and arbitrarily large distinct prime exponents $r,s,u$ for which both choices of $(c/3)$ occur at infinitely many prime $c$. The exponents can be the same for both signs. Each choice passes all these tests:

- In the full narrow class group of $L$, primes over $t,\ell_1,\ell_2$ can be chosen whose product is in the prescribed ramified class above $2q$. Its $s$th power is in that class too.
- In the full ordinary class group of $K=\mathbb Q(\sqrt{-3B})$ there are primes $P\mid2,Q\mid q,I\mid c$ satisfying $[T][PQI^2]^u=[P]^2$, with $T$ the ramified prime above 3. This is the earlier imaginary ideal identity for $C$.
- The powers agree modulo $m(6q)^{k_0}$ and $B^s\mid C^u-3^r$. Even at the remaining prime $c$, $3^r$ and $(-B)^s$ have the same image in the 2-primary component of $(\mathbb Z/c^j)^\times$ for every $j\ge1$.

Thus one of these two sets is excluded for all exponents. The opposite sign passes the joint test. The construction establishes the displayed divisibilities and class identities. The odd-order part of the unit test at the varying prime $c$ is outside this assertion.

**The real primes.** Put $m_0=6^{k_0}m$. Choose a prime $q\equiv1\bmod\operatorname{lcm}(24,t,m_0)$, and a prime $\ell_1\equiv11\bmod24$ away from $m_0qt$ that is a nonsquare modulo both $q$ and $t$. Fix narrow classes $g_t,g_1$ of primes over $t,\ell_1$. Choose $\ell_2\equiv7\bmod24$ so its class can be $a_{2q}(g_tg_1)^{-1}$. Simultaneously require $B\equiv-3\bmod q^{k_0}$, $B\equiv-3$ on the 2-part of $m_0$, $B\equiv2q$ on its 3-part, and $B\equiv2q-3$ on the part prime to $6t$. These are unit conditions on $\ell_2$ compatible with $B\equiv5\bmod24$. The residue at $q$ makes $\ell_2$ a nonsquare there since $(-3t/q)=1$.

For existence, the maximal abelian subfield of the narrow Hilbert class field of $L$ is its genus field $\mathbb Q(\sqrt{-8},\sqrt{-3},\sqrt q)$. Conjugation inverts ideal classes. The three genus signs of $g_t,g_1,a_{2q}$ are $(+,+,+),(+,-,-),(-,-,+)$. The required class above $\ell_2$ thus has signs $(-,+,-)$, exactly its prescribed rational progression. Chebotarev in the compositum with the cyclotomic field of that progression gives infinitely many choices. This imposes the full narrow identity even if the class group has elements of order larger than four. [Genus fields](https://arxiv.org/pdf/1806.06250) · [Chebotarev](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**The imaginary class.** The discriminant is $(-3)t(-\ell_1)(-\ell_2)$. Both 2 and $q$ split. The three independent genus characters on primes $T,P,Q$ are as follows, using $(n/\ell_i)$ and $(n/t)$ on an ideal of norm $n$ prime to those denominators.

| Character | $T$ | $P$ | $Q$ |
|---|---:|---:|---:|
| $\chi_{-\ell_1}$ | $+1$ | $-1$ | $-1$ |
| $\chi_{-\ell_2}$ | $-1$ | $+1$ | $-1$ |
| $\chi_t$ | $+1$ | $+1$ | $+1$ |

Hence $[TP/Q]$ belongs to the principal genus and has a square root $j$. We may impose $\chi_t(j)=-1$ by multiplying, if needed, by the ramified class over $\ell_1$, since $(\ell_1/t)=-1$. Both $j$ and $j[T]$ still square to $[TP/Q]$. Their signs at $\chi_t,\chi_{-\ell_1}$ agree and at $\chi_{-\ell_2}$ they differ. The character for $-3$ is the product of these three. Thus primes $c$ represented by these classes have opposite $(c/3)$. For $u\equiv1$ modulo the exponent of the class group, either choice gives the asserted imaginary identity.

**The candidate powers.** Choose a sufficiently large odd prime $s\equiv1\bmod\varphi(m_0q^{k_0})$, including $s\ge v_t(m_0)$. At each $\ell_i$, $3/(2q)$ is a square since $(6q/\ell_i)=1$. Its two square roots have opposite quadratic characters since $\ell_i\equiv3\bmod4$. For either imaginary class, choose the root with the required $\chi_{-\ell_i}$ sign, and lift it modulo $\ell_i^s$. At $t$ lift either square root modulo $t^s$, since both have the required sign $-1$. These are the prescribed residues for $c$ modulo $B^s$. On the 3-part of $m_0$ prescribe $c\equiv\pm1$ with sign matching $\chi_{-3}$. On its part prime to $6t$ take $c\equiv1$. Also require $c\equiv3\bmod4$.

These residues and either ideal class occur together for infinitely many prime $c$. The cyclotomic field of modulus $\operatorname{lcm}(3B^s,4,m_0)$ contains the entire genus field of $K$ and intersects its ordinary Hilbert class field in exactly that genus field. The automorphisms agree there by the genus characters just checked, so Chebotarev gives degree-one primes in the prescribed class with the chosen residues. Take arbitrarily large distinct primes $r,u\equiv1$ modulo $4\varphi(m_0 B^s q^{k_0})\exp\mathrm{Cl}(K)$. At unit terms the exponents have the same effect as exponent one. At the 2-part and $q^{k_0}$ the right side vanishes. At the 3-part the first summand vanishes. This gives the claimed congruences. At $c$, splitting gives $(-3B/c)=1$ and $v_2(c-1)=1$, proving the last 2-primary assertion. [Class fields and prime distribution](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## Other parities and the remaining signs

The same quartic calculation gives the following placements. All the displayed odd exponents are at least three. In all three rows take both $\ell_i$ in the same class, either $7$ or $11\bmod24$, still nonsquares modulo $q$. Put $\Lambda=\lambda_{\ell_1}\lambda_{\ell_2}$. In the third row also take a prime $t\equiv23\bmod24$ with $(q/t)=1$, distinct from $q,\ell_1,\ell_2$. Its central Frobenius sign is $\chi(t)=(\frac{h+kv}{t})$ with $v^2=6\bmod t$.

| Primitive equality | Necessary sign |
|---|---|
| $(6a^2)^r+(Gb^4)^s=(qc^2)^u$ | $(q/a)(-6/c)=-\epsilon_q\Lambda$ |
| $(6qa^2)^r+(Gb^4)^s=C^4$ | $\Lambda=-1$ |
| $A^4+(tGb^4)^s=(6qc^2)^u$, with both $\ell_i$ in the same class as above | $(-t/c)=-\epsilon_{6q}\chi(t)\Lambda$ |

Use Kronecker symbols for even denominators. In these rows $G\equiv1\bmod24$. In the first row $(6/G)=(q/G)=1$, so the odd exponents drop out of $-\delta_{\ell_1}\delta_{\ell_2}=\epsilon_q$. At the odd primes dividing $a,c$, the equality gives $(G/p)=(q/p),(-6/p)$ respectively, and $q\equiv G\equiv1\bmod8$ handles even $a$. In the second row $z=C^2$ and every $p\mid a$ has $(G/p)=1$ for odd $p$. At 2 use $G\equiv1\bmod8$. In the last row $x=A^2$ and the prime $t$ supplies the extra central factor $\chi(t)$. At odd $p\mid c$ use $(G/p)=(-t/p)$, and at 2 use $-t\equiv G\equiv1\bmod8$. The proof that *both full ideal tests* can pass above concerns the even-$C$, all-odd-exponent family (1).

### Why the right fourth power gives no additional exclusion here

In the second row, the earlier imaginary ideal identity and the elementary congruence modulo $q$ already imply $\Lambda=-1$. This also applies to nonsquarefree bases of the displayed forms. Here is the dependency, using multiplicative Rédei symbols and a quartic Dirichlet character $\psi$ modulo $q$.

The imaginary field is $K=\mathbb Q(\sqrt{-6qG})$. Its ramified ideal above $6q$ has class a fourth power by the odd-$C$ identity $(Fx+y\sqrt{-FG})=\mathfrak a_F J^4$. The splitting of the discriminant as $(-24)(qG)$ is of the second kind. The ramified class thus has trivial Artin symbol in its unramified cyclic quartic extension over $K$. This gives $[-6,qG,6q]=1$. Rédei reciprocity makes this $[-6,6q,qG]$. The factor $[-6,6q,q]=[-6,q,6q]$ is one by Proposition 7.10 for the splitting $(-24)q$. Therefore $[-6,6q,G]=1$. The symbol hypotheses follow from $G,q\equiv1\bmod24$, $(-6/\ell_i)=(6q/\ell_i)=1$ and $(G/q)=1$. In each use no prime divides all three discriminants. [Stevenhagen, §§4–5, Theorem 7.9 and Proposition 7.10](https://arxiv.org/pdf/1806.06250)

To compare with $\Lambda$, put $r_0=\sqrt6,\ v=\sqrt q,\ d=r_0v$ and $U=\mathbb Q(\zeta_{24},v)$. Let $V=U(\sqrt\gamma)$ be the compositum with a minimally ramified Rédei field for $(-6,6q)$, with $\gamma\in\mathbb Q(\sqrt{-6})$ of norm $6q t_0^2$ for some rational $t_0$. Set $W=U(n)$ with $n^2=d\alpha$. For a Frobenius lift $\sigma_i$ at $\ell_i$, the action on $\sqrt\gamma$ is a sign $\tau_i$ since $\ell_i$ splits in $\mathbb Q(\sqrt{-6},d)$. The Artin product gives $\tau_1\tau_2=[-6,6q,G]$. On $n$ the sign $\sigma_i(n)n/(dv)$ is $\lambda_{\ell_i}$. Reduction gives $(d/\ell_i)\eta_{\ell_i}/d=(\eta_{\ell_i}/\ell_i)$, since $d=\pm\eta_{\ell_i}$ in the residue field.

For clarity, the third quadratic field over $U$ inside $VW$ is the compositum with the cyclic quartic field of conductor $q$. To verify this, let $a_0,b_0,c_0$ in $\mathbb F_2$ encode the signs of an automorphism of $U$ on $r_0,v,i$. The square of a lift acts on $n$ by sign bit
$$
 Q_W=a_0+b_0+a_0b_0+c_0(a_0+b_0),
 \qquad Q_V=(a_0+c_0)(a_0+b_0)
$$
on $\sqrt\gamma$ for the second formula. Indeed a lift on $n$ multiplies it by $\pm i^{(a_0+b_0)\bmod2}(v/\alpha)^{a_0}$. A lift sends $\sqrt\gamma$ to $\pm\sqrt\gamma$ or $\pm t_0 d/\sqrt\gamma$ according as $a_0+c_0$ is zero or one. Both extensions are quadratic over $U$. The first contains a root $n$ that cannot be in $U$, since a lift fixing $\zeta_{24}$ and negating $v$ sends $n$ to $\pm i n$. The second contains a nonabelian dihedral subfield. Their square functions differ, and the sum is $b_0$. This third extension is abelian over $\mathbb Q$, since the commutator is the polarization of its linear square function. The cyclic quartic field of conductor $q$ has the same lift-square function over $U$. If these two quadratic extensions of $U$ differed, their third quadratic subfield would have all lift squares trivial and be elementary abelian over $\mathbb Q$, ramified only at $2,3,q$. All such rational multiquadratic extensions already lie in $U$.

The two Frobenius elements agree on $U$ because the $\ell_i$ are in the same class modulo 24 and both are nonsquares modulo $q$. Evaluating their ratio on the third field gives
$$
 \Lambda\,\tau_1\tau_2=\psi(\ell_2)/\psi(\ell_1)=-\psi(G),
$$
since $\psi(\ell_i)=\pm i$. An actual equality needs $\psi(G)=1$ already modulo $q$, where $(Gb^4)^s\equiv C^4$ and $s$ is odd. With $\tau_1\tau_2=1$ this is exactly the orientation condition. This calculation explains why the right-fourth-power row cannot be counted as a further restriction beyond these two tests.

### What survives in general

At any finite set of odd primes dividing $B$, the roots selected by the actual powers are constrained even without a quartic class field. Fix $A,C$, the parities of $r,u$ and their squarefree parts. Compare two pairs of exponents satisfying $A^r\equiv C^u$ at all these primes. The ratio of the root vectors is the residue of $C^{(u'-u)/2}A^{-(r'-r)/2}$ and its square is one. In the product of the residue unit groups take the subgroup generated by $A,C$. If $u$ is odd, its Sylow 2-subgroup is cyclic, generated by the 2-part of $A$, since the 2-part of $C^u$ equals that of $A^r$ and exponentiation by $u$ is invertible there. If $r$ is odd use $C$ instead. Whenever at least one of $r,u$ is odd there are therefore at most **two simultaneous vectors**. The only possible change reverses precisely the primes where the generator has maximal 2-part of its order, when that maximum exceeds one. This bound applies to the odd divisors of an even middle base as well. If the two outside reduced exponents are both 4 they are already fixed. [Lean cyclic-subgroup calculation](../lean/ThreePowers.lean)

This gives a further test even when some $\ell\equiv1\bmod4$. For odd $B,s$ and a cyclic quartic comparison as above, compute one admissible root vector from the rational power congruence. This is a finite computation using $r,u$ modulo twice the exponent of the residue unit group. If the resulting class is noncentral, neither vector can give the required ramified class. Otherwise let $j$ count the odd-multiplicity primes in the possible reversal set whose prime ideals map to elements of order four. Reversing the vector multiplies the class by $(-1)^j$, since inversion in a cyclic quartic group changes an order-four element by its central involution. For even $j$ that single class calculation decides the test for every admissible exponent pair of the given parities. For odd $j$, if both vectors occur, one meets either prescribed central sign.

For $\ell\equiv1\bmod4$, its quadratic character gives the same value on opposite roots. The two power-selected vectors above can also include one satisfying the signed class comparison. Neither comparison supplies a general contradiction for all squarefree parts. When 4 is the middle exponent its entire term has even multiplicities, so the odd-multiplicity comparison there is empty. The explicit quartic families cover an even left or right term with odd middle base. With an even middle base the dyadic ideal factor must also be included before applying a quartic product test.
