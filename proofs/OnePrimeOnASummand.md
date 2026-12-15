# One prime of unrestricted size on a summand

Let \(X+Y=H\) be positive and primitive, with three nonunit powers. Write
\[
 X=A^r=Fx^2,\qquad Y=Z^s=Gy^2,\qquad H=C^p,\qquad
 J=\operatorname{sf}(H),\quad D=FGJ .
\]
Here \(F,G,J\) are the positive squarefree parts and are pairwise coprime. The summands can be exchanged. Call \(X\) the designated summand and suppose that at most one prime \(q>B\) outside \(2D\) divides it. The prime and its multiplicity are free. Both \(r,s\) independently range over 4 and the odd primes.

## An effective bound at odd height

For each squarefree \(D\ge1\) and integer \(B\ge1\), set
\[
 K_0=\max\bigl(30,B,2D,\ \max_{m\mid D}h(\mathbb Q(\sqrt{-m}))\bigr).
\]
Suppose \(C\) is odd, \(p\ge5\) is prime, and the quadratic ideal class below is principal. Each of the following conditions suffices for a computable bound \(H\le G_{\rm sum}(D,B)\).

1. \(p\le K_0\).
2. \(p\nmid Y\).
3. \(C\) is itself a whole power of exponent at least three.

For \(p>K_0\) principality is automatic. Thus, in particular, an unbounded height exponent prime to the other summand is allowed, with both summand labels and all their prime divisors varying. The theorem includes either parity for the designated summand and also \(p\mid C\). If each summand has at most one exceptional prime, primitivity lets us choose the designation with \(p\) prime to its opposite summand. Reduced positive definite binary quadratic forms compute the class numbers in \(K_0\). The constructive bound below uses maxima over the finitely many allocations \(FGJ=D\). [Research record](../research/results/support.md#height-from-a-sparse-summand-at-odd-prime-power-height)

**Quadratic height estimate.** Fix nonzero rational integers \(d_1,d_2\) and a finite set \(S\) of rational primes containing 2, and include the real place when taking \(S\)-integers. Suppose \(z,v\) are positive and coprime, \(v\) is supported on \(S\), and
\[
 d_1z^2+d_2v^2=\lambda b^s,\qquad
 b\in\mathbb Z_{>0},\quad s\ge3,\quad \lambda\in\mathbb Z[S^{-1}]^\times .
\]
There is an effective upper bound for \(\max(z,v)\) from \(d_1,d_2,S\) alone. Indeed \(t=z/v\) is an \(S\)-integer. The polynomial \(d_1t^2+d_2\) has two simple roots as a polynomial in \(t\), and its value equals \(b^s\) times an \(S\)-unit of \(S\)-norm one. If \(b\) is a nonunit in this ring, Theorem 2.2 of Bérczes et al. bounds \(s\) by \(2c\log c\) with their effective \(c\) depending here only on the polynomial and \(S\). Theorem 2.1(ii), (2.9), then bounds \(h(t)\) by taking the maximum over those exponents. Both reduced root multiplicities equal \(s\). If \(b\) is an \(S\)-unit, use the same height theorem with exponent 3, base 1 and the entire nonzero value as multiplier. In both cases \(h(t)=\log\max(z,v)\). In particular the varying *heights* of the multipliers do not enter. [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Theorems 2.1 and 2.2](https://arxiv.org/pdf/2310.09704#page=4)

**The two factors on the actual point.** In \(K=\mathbb Q(\sqrt{-FG})\) put \(z_0=Fx+y\sqrt{-FG}\). The ramified ideal \(\mathfrak a\) with \(\mathfrak a^2=(F)\) and the ideal \(\mathfrak j\) supported at one place over each prime of \(C\), to its depth in \(C\), satisfy \((z_0)=\mathfrak a\mathfrak j^p\). The class in the theorem is \([\mathfrak a\mathfrak j]\), killed by \(p\). In the principal case take the generator \(\delta=Ff+g\sqrt{-FG}\) with \(\delta^p=F^{(p-1)/2}z_0\). Here \(f,g\) are signed nonzero integers, including at 2 in the half-integral quadratic orders. Unit extraction uses \(p\ge5\) and integrality at 2 uses the odd norm base \(C\). Put
\[
 L=Ff^2,\quad M=Gg^2,\quad C=L+M=Jc^2,\qquad
 \alpha=f\sqrt F+g\sqrt{-G},\quad\beta=\bar\alpha .
\]
The equality \(C=Jc^2\) uses odd \(p\). We have \(\gcd(L,M)=1\), so \((c,f)=(c,g)=(f,g)=1\). The integer cofactors
\[
 V_p=(\alpha^p+\beta^p)/(\alpha+\beta),\qquad
 U_p=(\alpha^p-\beta^p)/(\alpha-\beta)
\]
give \(X=LV_p^2,\ Y=MU_p^2\). With \(d_t=t/\gcd(t,2)\), \(\epsilon=[p\mid L]=[p\mid X]\), \(\eta=[p\mid M]=[p\mid Y]\), the exact whole-power conditions are
\[
 p^{2\epsilon}L=a^r,\quad |V_p|=p^\epsilon v^{d_r},\qquad
 p^{2\eta}M=b^s,\quad |U_p|=p^\eta u^{d_s}.
 \tag{1}
\]
The positive roots here can equal one. The only possible common prime of \(L,V_p\) is \(p\), with \(v_p(V_p)=\epsilon\), and likewise for \(M,U_p\). This is the integral descent with both original labels, including fourth powers, ramified primes and primes dividing the labels. [Ideal calculation and exact factorization](ComplementaryLehmerPowers.md#a-common-integral-generator)

**Separating the prime from the prefactor.** Take \(S\) to be the primes up to \(K_0\). At most one prime of \(X\) lies outside \(S\), since \(K_0\ge B,2D\). If \(X\) is supported on \(S\), its previously established one-term height bound applies. The following argument also forces a prime outside \(S\) whenever \(p>K_0\). [One-term bound](ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes)

If \(p>K_0\), the \(p\)-th Lehmer number of \((\alpha,-\beta)\) is \(V_p\). The squared sum \(-4M\) and product \(-C\) are nonzero coprime integers. The ratio has nonzero valuation at a prime over \(C>1\), since \(\delta^p/\bar\delta^p=z_0/\bar z_0\). Bilu–Hanrot–Voutier gives a primitive prime of \(V_p\) for \(p>30\). Every prime \(\ell\ne p\) of \(V_p\) is outside \(2FGfgC\). The element \(t=\alpha/\beta=\delta/\bar\delta\) satisfies \(t^p=-1,\ t\ne-1\) there, so its order in the norm-one group is \(2p\). This group has order \(\ell-(\frac{-FG}{\ell})\). A primitive prime differs from \(p\), as a factor \(p\mid V_p\) already divides \(L\) and the Lehmer discriminant \(-16LM\). Thus the primitive prime is at least \(2p-1>K_0\), and must equal \(q\). It is prime to \(L\). This gives **\(S\)-smooth \(L\)**. It also gives \(p\nmid X\), since \(p>K_0\) differs from \(q\). Every prime of \(V_p\) must now equal \(q\). Consequently \(|V_p|=q^{d_r h}\) for some \(h\ge1\), with the full depth \(v_q(X)=2d_rh\). [Bilu–Hanrot–Voutier, primitive divisor theorem](https://doi.org/10.1515/crll.2001.080) · [Order and overlap calculation](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

For \(p\le K_0\), if \(V_p\) has a prime \(q\) outside \(S\) we again get \(S\)-smooth \(L\). In the other case \(V_p\) is an \(S\)-unit. For each of these bounded \(p,F,G\) the integral binary form \(V_p(f,g)\) has degree \(p-1\). Its \(p-1\) distinct projective zeros correspond under the Möbius coordinate \(\alpha/\beta\) to the values \(t^p=-1,\ t\ne-1\). Its leading coefficient \(F^{(p-1)/2}\) is nonzero. This gives an effective bound on primitive \(f,g\), including reducible binary forms and values \(\pm1\). Indeed take the splitting field and enlarge its set of places above \(S\) by the archimedean places, the leading coefficient, root denominators and nonzero root differences. All factors \(f-\xi g\) are then units outside this fixed set. For three distinct roots \(\xi,\zeta,\omega\), use
\[
 (\zeta-\omega)(f-\xi g)+(\omega-\xi)(f-\zeta g)=(\zeta-\xi)(f-\omega g).
\]
Division gives two units adding to one, of effectively bounded heights by Győry’s Theorem 1. The first unit recovers \(f/g\) by a fixed invertible Möbius map. Since \(f,g\) are coprime, this bounds their absolute values and hence \(C^p\). All fields, places and regulators here can be computed before \(q\) is known. [Győry, Theorem 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=5)

**Recovering the original height.** In all cases still to treat \(L\) is \(S\)-smooth, so \(|f|\) is too. The smaller norm and the other genuine summand give
\[
 Jc^2-F f^2=p^{-2\eta}b^s. \tag{2}
\]
If \(p\le K_0\) or \(p\nmid Y\), the multiplier is an \(S\)-unit. The quadratic estimate bounds \(c,|f|\), hence \(C\), uniformly in \(p,q,r,s\). If instead \(C\) is itself a whole power of exponent at least three, use \(Gg^2+Ff^2=C\) with the smooth denominator \(|f|\) to bound \(C\) even when \(\eta=1\).

Finally take \(S'\) to contain 2 and all primes up to this bound for \(C\). Write \(C^p=Jc_H^2\). Now \(c_H\) is supported on \(S'\), is coprime to \(x\), and \(Jc_H^2-Fx^2=Z^s\). Applying the quadratic estimate with denominator \(c_H\) bounds \(c_H\) and thus **\(H\)**, even though \(p\) may grow. Taking the finite maxima in these steps gives the asserted algorithm. The first use of the true label \(s\) is the powered prefactor in (2), and the last use is on the original summand. The label \(r\) prescribes the multiplicity on \(q\); the prefactor becomes smooth from its prime support alone.

## The remaining correction

At \(p>K_0\), an escape from this bound with odd height and designated summand \(X\) requires \(p\mid Y\), \(p\nmid XC\), and \(C\) having no power presentation of exponent at least three. In (1) this leaves \(L=a^r\) smooth, \(|V_p|=q^{d_r h}\), \(p^2Gg^2=b^s\) and \(|U_p|=p u^{d_s}\) on the **same** \(f,g\). Here \(p\mid g,\ p\nmid FGf\). Therefore
\[
 v_p\bigl(J(c/f)^2-F\bigr)=2v_p(g)\equiv-2\pmod{s}.
\]
This prevents expressing that value as an \(S\)-unit times a rational \(s\)-th power for the fixed \(S\), even after rescaling the proposed root by a rational number. Inverting \(p\) introduces \(p\) into the largest prime and prime product in the published estimates. On the designated side the pure prime-power value \(|V_p|=q^{d_rh}\) has a binary form of growing degree \(p-1\). A bound on these simultaneous corrected values uniform in \(p,q\) would close this part of the question.

Two primitive global norms distinguish the two steps. For \((2+i)^{31}\) the sole prime outside \(2D\) on the real-coordinate square is \(7\,974\,687\,379\), of order 62 for \(t\), with \(D=5\). For the correction, \((2+i)(4+i)^2=22+31i\) gives \(C=5\cdot17^2,\ p=31,\ B=11,\ K_0=30\). At these parameters \(31^2 M=31^4\) and \(5(17/22)^2-1\) has depth 2 at 31. In the primitive norm of \((22+31i)^{31}\) the required fourth power on \(Y\) fails because \(|U_{31}|/31\equiv3\bmod16\). Its depth at 31 is \(v_{31}(Y)=4\), and \(v_{11}(X)=2\). Both summands in each control have maximal exponent two. The second control tests the correction with a smooth \(f\), without imposing a prime-count condition on \(X\). [Exact arithmetic replay](../scripts/verify_complementary_lehmer.py)

If the *height* is the designated term and \(q\mid C\) is outside \(2D\), the two conjugate primes over \(q\) in \(K\) select \(z_0\) and \(\bar z_0\) separately. Their depths in \(\delta/\bar\delta\) in the principal case are \(v_q(C)\) and \(-v_q(C)\). Both \(L,M\) are units there, and substitution of \(-M\equiv L\bmod q\) gives \(U_p\equiv V_p\equiv2^{p-1}L^{(p-1)/2}\ne0\bmod q\). The forced large Lehmer primes thus land on the two unrestricted summands. There is no smooth prefactor from this use of the sparse height. In a nonsplit conic chart at a designated coordinate the two denominator ideals both have a place over its \(q\). The argument above for a designated summand instead constrains a rational prefactor on the same integer point. [Conjugate denominator ideals](ConicPowerFactors.md#the-exact-reduced-denominators)

An even height, a height with only label 3 or 4, and a bounded height label with nonprincipal class also lie outside this theorem. The earlier theorem for a varying odd divisor of an even base uses fixed outside labels and odd valuation of that divisor in the base. At the present moving prime outside \(2D\) the valuation in a base of odd index is even. [Fixed-label comparison](JointCuspRunge.md) · [Unrestricted question](../research/results/covers.md#height-with-one-unrestricted-prime-on-a-term)

## Several divisors of the height index

Suppose the same odd height has an actual presentation \(H=C^n\), \(C>1\), with \(\gcd(n,6h(K))=1\). For every \(B\ge1\), **each summand has at least**
\[
 \#\{m\mid n:\ m>30,\ 2m-1>B\}
\]
**distinct primes greater than \(B\) outside \(2D\)**. This holds already for primitive \(Fx^2+Gy^2=C^n\). Thus a limit of \(t_0\) such primes on one summand rules out all these height indices with more than \(t_0\) counted divisors. For instance, an actual \(p^2\)-th power height with \(p>K_0\) supplies two indices, \(p,p^2\), regardless of which summand \(p\) divides. A single prime height index has only one divisor greater than 30. [Prime count record](../research/results/support.md#large-primes-on-each-summand-from-divisors-of-an-odd-height-index)

Indeed \((\mathfrak a\mathfrak j)^n=(F^{(n-1)/2}z_0)\) by the same norm calculation. Its class is trivial by coprimality with \(h(K)\). Raising to \(n\) is bijective on units of \(K\) and on the unit group modulo 2 in the possible half-integral case (of order 1 or 3). The integral generator above therefore works with \(n\) throughout. The two Lehmer pairs \((\alpha,\beta)\) and \((\alpha,-\beta)\) are nondegenerate, with coprime squared sum and product, respectively \(4L,C\) and \(-4M,-C\). At every counted index \(m\), which is odd, take a primitive prime for each pair. Primitivity removes all divisors of \(-16LM\). At an odd prime of \(C\) the binomial expansions give \(U_m\equiv V_m\equiv2^{m-1}L^{(m-1)/2}\ne0\), removing also every divisor of \(J\). Both primes therefore lie outside \(2D\).

For the first pair the reduction of \(t\) has order \(m\), since a proper divisor would occur at an earlier odd index. For the second pair \(-t\) has order \(m\), so \(t\) has order \(2m\). In both cases \(2m\mid\ell-(\frac{-FG}{\ell})\) since the norm-one group has even order and \(m\) is odd. Thus \(\ell\ge2m-1>B\). As \(n/m\) is odd, \(t^m=1\) persists as \(t^n=1\), and \(t^m=-1\) as \(t^n=-1\). Hence the primes divide the original \(Y\) and \(X\), respectively. The orders distinguish the primes for different indices on each summand. This argument imposes no upper bound on the first valuations. [Primitive divisor theorem](https://doi.org/10.1515/crll.2001.080)
