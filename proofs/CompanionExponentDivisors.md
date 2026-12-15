# Large exponents dividing companion terms

Let \(T_1+T_2=T_3=H\) be a primitive positive equality of three nonunit powers. Put \(D=\operatorname{sf}(T_1T_2T_3)\) and \(L=L(D)=\max(30,2D,\max_{d\mid D}h(\mathbb Q(\sqrt{-d})))\). Write \(T_i=b_i^{m_i}\), where \(m_i\) is the gcd of **all** its prime valuations. Its actual reduced labels are the odd prime divisors of \(m_i\), together with 4 if \(4\mid m_i\). Assume that every actual label \(p>L\) divides another term. The term it divides will be called its carrier. No restriction on prime support, parity or height is imposed. [Question record](../research/results/support.md#two-exponents-when-every-large-label-divides-a-companion)

## Which term carries each prime

Each \(p\) has one carrier by primitivity. If \(p\) labels two terms, it divides the third. It cannot label its carrier or all three terms on this branch. At a carrier \(T_j\), the depth \(\nu=v_p(T_j)\) is divisible by \(\operatorname{lcm}(2,m_j)\), because \(p\nmid 2D\). In particular \(\nu\ge4\). The signs of the addition give \(T_i\equiv\pm T_k\bmod p^\nu\) with exact depth. For the two unit bases define
\[
 d_i=v_p(b_i^{p-1}-1)+v_p(m_i),\qquad
 d_k=v_p(b_k^{p-1}-1)+v_p(m_k).
\]
By lifting the exponent, these are the depths of \(T_i^{p-1}-1,T_k^{p-1}-1\). Their difference has depth exactly \(\nu\), since \(p-1\) is even and prime to \(p\). Thus unequal \(d_i,d_k\) have minimum \(\nu\), and equal ones are at most \(\nu\). In particular, if \(p\) labels only \(T_i\), the actual root \(b_k\) satisfies \(b_k^{p-1}\equiv1\bmod p^2\). If \(p^a\) divides both \(m_i,m_k\), their positive \(p^a\)-th roots have signed sum or difference of exact depth \(\nu-a\). Raising to \(p^a\) fixes both residues modulo \(p\), so the odd-exponent lifting formula applies. This includes carriers on either side of the equality.

Two terms admitting small labels already give the desired pair with bound \(L\). If just one term admits any small label, the other two have only large labels. For a selected prime on each of those two, a shared label must divide the small-labelled term. Distinct labels can both divide that term, make a chain ending there, or divide each other's terms. If the small-labelled term has **only** small labels, it contributes no outgoing condition. A term with both small and large labels still contributes all its large ones. With three distinct selected large labels and no small term the assignments form either a three-cycle or a two-cycle with the third pointing into it. These descriptions apply to each selection on the same integers. A bound on a reduced label alone does not bound the base or the other available labels.

## The dyadic condition at the even term's own exponents

Let \(E\) be the even term, \(n\) the odd part of its maximal exponent, and \(p>L\) any prime of \(n\) dividing an odd term \(O\). Set \(a=v_p(n)\), \(d=v_p(O)/2\). Then \(d\ge2\), and every whole label \(e\) on \(O\) satisfies \(e/\gcd(e,2)\mid d\).

Write the odd terms as \(Fx^2,Gy^2\) with \(F,G\) positive squarefree. If \(E\) is the height, put \(\Delta=-FG\). If \(E\) is a summand, put \(Fx^2=H\) and \(\Delta=FG\). In both cases \(\Delta\equiv1\bmod8\) since the odd squares are \(1\bmod8\) and \(8\mid E\). The following test uses only the two odd square classes, the placement, and the specified index and carrier depths.

* For **even height**, take \(K=\mathbb Q(\sqrt\Delta)\), \(h=h(K)\), a prime \(\mathfrak P_0\mid2\), a generator \(\pi\) of \(\mathfrak P_0^h\), and \(\theta=\pi/\bar\pi\). Put \(N_p=p-(\frac{\Delta}{p})\) and \(w_p(\theta)=v_{\mathfrak p}(\theta^{N_p}-1)\) for either place over \(p\), with \(v_{\mathfrak p}(p)=1\).
* For the **difference of two odd squares**, \(F=G=1\). Use \(\theta=2,\ N_p=p-1,\ w_p(2)=v_p(2^{p-1}-1)\) over the rationals.

In both cases the exact truncated equality is
\[
             \boxed{\ \min(w_p(\theta),a+1)=\min(d,a+1).\ }       \tag{1}
\]
In particular, **every such exponent is Wieferich for this fixed element**, meaning \(\theta^{N_p}\equiv1\bmod p^2\). If \(a\ge w_p(\theta)\), the carrier has exactly \(v_p(O)=2w_p(\theta)\). In the split case the other odd term is also a square, so neither odd term can be a fourth power. A fourth power and a second square would permit only label 3 on \(E\). Thus \(d\) has an odd prime divisor and \(d\ge3\). If \(p^2\mid n\) then \(2^{p-1}\equiv1\bmod p^3\) is necessary. Thus an exponent prime of base-two depth exactly two cannot both divide an odd companion and have multiplicity at least two in the even term’s exponent. These implications hold at **every height**, with the other base primes free. [Proved coefficient tests](../research/results/remainders.md#coefficient-tests-at-large-exponents-dividing-companions) · [Fourth power and second square](FourthPowerAndSquare.md)

For a **nonsquare difference**, \(K=\mathbb Q(\sqrt{FG})\) is real. Take \(\pi,\theta\) as above, and a generator \(\epsilon\) of the free part of its norm-one units. There is a single sign and a single integer \(j\) such that (1) holds at every such \(p\) with \(w_p(\theta)\) replaced by \(w_p(\theta^{\pm2}\epsilon^j)\). The factor 2 in the exponent of \(\theta\) comes from primitive division by two. The full local test for that common \(j\) is given below.

**Proof.** First suppose \(\Delta\ne1\). Put \(z=(Fx+y\sqrt\Delta)/2,\ t=z/\bar z,\ E=W^n\). The trace of \(z\) is odd, and its norm is \(FE/4\). The two primes over 2 are distinct. Exactly one, \(\mathfrak P\), occurs in \(z\), to depth \(n v_2(W)-2\). Every odd prime of \(W\) is away from \(2FGxy\); the vanishing norm and unit trace give a split prime with just one place in \(z\). At each prime of \(F\) the norm has valuation one and the prime ramifies in \(K\). The primes of \(G\) do not divide the norm. With \(I\) taking each selected place over \(W\) to its depth in \(W\), including the dyadic place, this gives
\[
 (z)=\mathfrak a I^n\mathfrak P^{-2},\qquad \mathfrak a^2=(F).
\]
The ambiguous factor \(\mathfrak a\) cancels from \((t)\). Take \(I^h=(\gamma)\); hence
\[
             t^h=(\gamma/\bar\gamma)^n\,\theta^{\pm2}\epsilon^j\zeta ,
             \qquad \zeta=\pm1.                                      \tag{2}
\]
In the imaginary case omit \(\epsilon^j\), since \(\Delta\equiv1\bmod8\) excludes the two fields with extra roots of unity. The sign is fixed by \(\mathfrak P\). Changing \(\pi\) alters its ratio by a norm-one unit and is absorbed in (2). The class number is prime to \(p\) by the definition of \(L\) in the imaginary case. In the real case Minkowski represents every class by an integral ideal of norm at most \(\sqrt\Delta/2\). At norm \(s\) there are at most \(\tau(s)\) ideals, so counting pairs of positive integers with product at most \(\sqrt\Delta/2\) gives \(h\le\Delta/4<2D\). These fields, class numbers and unit generators are computable from the coefficients. [Earlier imaginary dyadic ideal calculation](QuadraticPowerDescent.md#even-right-base) · [Milne, *Algebraic Number Theory*, Theorem 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72)

At \(p\mid O\), both \(z,\bar z\) are units. If \(p\mid x\), \(t+1=Fx/\bar z\) has depth \(d\). If \(p\mid y\), \(t-1=y\sqrt\Delta/\bar z\) has that depth. This holds at every place over \(p\). The norm-one residue group has order \(N_p\), even and prime to \(p\). Thus \(v_{\mathfrak p}(t^{hN_p}-1)=d\). The ratio \(\gamma/\bar\gamma\) is a unit at \(p\), and its \(nN_p\)-th power is \(1\bmod p^{a+1}\). Equation (2) proves the truncated identity. Norm-one elements have equal depths at conjugate places. Squaring a principal unit preserves its depth at odd \(p\).

In the split case let \(c>b\) be the odd roots of \(H\) and the other odd term. The coprime halves of \(c+b,c-b\) are \(v^n\) and \(2^{n-2}u^n\) in some order, by their product \(W^n/4\) and opposite parity. Thus \(t=(c+b)/(c-b)\) or its inverse is \(4(v/(2u))^n\). At \(p\mid b\) or \(p\mid c\), \(t-1\) or \(t+1\) has depth \(d\) respectively, also after inversion. This proves (1) with \(\theta=2\), covering both orders of the halves and arbitrary signs in the corresponding difference. [Primitive halves](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

**What the real unit can absorb.** For the part of the test independent of the unit residues of the odd roots, put \(k=\min(a,d-1)\). Reduction of (2) requires \((\theta^{\pm2}\epsilon^j)^{N_p}=1\bmod p^{k+1}\). At this precision some \(j\) works exactly when
\[
             w_p(\theta)\ \ge\ \min(k+1,w_p(\epsilon)).
\]
Indeed the norm-one principal units modulo \(p^{k+1}\) form a cyclic group of order \(p^k\). The trace-zero residue space bounds each layer by \(p\), and \((1+p\sqrt\Delta)/(1-p\sqrt\Delta)\) has order \(p^k\) by lifting the exponent. The congruences on \(j\) at these prime-power precisions combine by CRT. In particular a fundamental unit of depth one absorbs any dyadic residue at this precision.

There is an exact finite test if the actual roots are known. The full norm-one group modulo \(p^{a+1}\) is cyclic of order \(N_p p^a\), since the residue group and principal kernel have coprime orders and the residue roots of unity lift. Choose a generator and let \(\mathrm{ind}_p\) denote its discrete logarithm. Equation (2) is locally soluble in a norm-one \(n\)-th root with a common unit exponent exactly when the congruences
\[
  j\,\mathrm{ind}_p(\epsilon)\equiv
     \mathrm{ind}_p(t^h\theta^{\mp2})\pmod{\gcd(n,N_p p^a)}
\]
have a common solution. Signs from \(\zeta\) are \(n\)-th powers. The principal units beyond this precision have \(p^a\)-th roots in the principal group. Divide each linear congruence by its coefficient gcd when it divides the right side, then apply the generalized CRT to the resulting moduli. Shared tame factors of different \(N_p\) can couple \(j\). The criterion only tests local roots. Equation (2) also requires one global generator for the specified ideal. The earlier even-height residue-field test omits the exponent prime itself. The separate test at a ramified exponent assumes \(p\mid FG\). Every prime \(p>2D\) here is unramified. [Earlier ramified-prime test](GeneratorPrimeDivisors.md#an-explicit-family-with-unbounded-supplied-prime)

## Two incoming labels at an odd height

Suppose the height is \(C^u\) with \(C\) odd, \(u\ge5\) prime and the oriented class of its imaginary quadratic descent principal (automatic for \(u>L\)). A summand label \(p>L\) dividing \(C\) has \(v_p(C)\ge2\), since \(u\) is odd and \(p\nmid D\). On the branch in question \(p\ne u\). Write \(Q_p(v)=(v^{p-1}-1)/p\bmod p\) for rational \(p\)-units. On the summand carrying the label \(p\), let \(c=u\) if \(u\) divides that summand, and \(c=1\) otherwise. The signed factor tests modulo \(C\) give
\[
              (u-1)Q_p(2)=u Q_p(c)\pmod p .
\]
Indeed \(2^{u-1}c^{-u}\) is a \(p\)-th power modulo \(p^2\); both signs are \(p\)-th powers. At most one of the two summands is corrected. If each has a label \(p_i\ge u,\ p_i>L\) dividing \(C\), **at least one** \(p_i\) is base-two Wieferich. This includes a height with a bounded principal label \(u\) and two larger exponents on its companions. If both summands share the same \(p>L\) dividing \(C\), the uncorrected side gives \(p\mid u-1\) or \(Q_p(2)=0\). When \(u\) divides a summand, taking the difference also gives \(Q_p(u)=0\). This joint conclusion uses the same two powered prefactors and one height label. [Whole-base signed criterion](LehmerBaseResidues.md#signed-criterion)

## What remains at fixed squarefree product

The tests exclude particular carrier assignments at every height. For example, at \(D=7\) with odd square classes \(1,7\) and even height, \(\theta=(-3+\sqrt{-7})/4\) and \(\theta^{32}\equiv 1+217\sqrt{-7}\bmod31^2\), so \(w_{31}(\theta)=1\). A height label 31 must avoid both companions. In the split case \(w_{1093}(2)=2\), so an actual \(1093^2\)-power even term cannot put 1093 on either odd term. No assertion about the distribution of Wieferich primes is needed. [Exact arithmetic](../scripts/verify_companion_exponent_divisors.py)

For an even height or a split difference on the stated branch, suppose no prime divisor of the even term’s maximal exponent above \(L\) is Wieferich for the fixed element. Every label on the even term is then at most \(L\). If either odd term admits a small label, this supplies the required two labels. The coefficient tests place no effective ceiling on the primes passing them. A small label on the even term may leave the two large odd-term labels pointing to that term or to one another. Even when its own height label is large, a single such prime only tests depth two unless higher index multiplicity is supplied. In the real case a unit exponent can absorb the residue. At odd height the two-incoming rule needs its indicated placements. The exact-sum controls exhibit simultaneous carrier depths on one primitive triple with a missing global power condition. [Construction and scope](CompanionCarrierControls.md)

Obtaining \(M(D)\) still requires forcing a second bounded **global** label, or ruling out the surviving assignments using every whole power. The radical range already supplies two bounded labels for \(H\le R^K\), \(K<4\) in general and \(K<6\) in an all-odd presentation. A general two-label theorem would give finitely many heights per fixed \(D\) by the signed hyperbolic equations. On the other side of the original dichotomy an avoiding large exponent on an odd height gives the uncorrected smaller norm; its base need not have a third higher power. [Radical range](ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) · [Fixed equations](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) · [Smaller norm](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)
