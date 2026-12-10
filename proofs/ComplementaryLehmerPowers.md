# The two power conditions in the principal quadratic descent

Take a primitive positive equality \(A^r+B^s=C^p\) in nonunit bases, with **\(C\) odd**, \(p\ge5\) prime and \(r,s\) independently 4 or odd primes. Write \(A^r=Fx^2,\ B^s=Gy^2\) with \(F,G\) positive squarefree and \(x,y>0\). Put \(D=FG,\ K=\mathbb Q(\sqrt{-D})\). The two summands can be exchanged, and \(F=1\) or \(G=1\) is allowed.

**Least-height consequence.** If \(p\nmid AB\) and \(C\) itself is a nonunit integer power of exponent at least three, a least-height counterexample must have \(p\mid h(K)\). Thus \(p\le h(K)\) on this branch. The descent giving this bound uses both original summand powers. Without the extra power on \(C\), it gives a primitive sum of height \(C\) whose two summands retain their labels. The general cutoff in terms of \(F,G\) alone remains open.

## A common integral generator

Let \(z=Fx+y\sqrt{-D}\) and let \(\mathfrak a\) be the product of the ramified primes over \(F\), so \(\mathfrak a^2=(F)\). The norm is \(FC^p\). Every \(q\mid C\) is odd and prime to \(DFx\). The unit trace \(2Fx\bmod q\) and the vanishing norm give two distinct roots modulo \(q\). Thus \(q\) splits and precisely one prime above it divides \(z\). With \(J\) the product of these primes to depths \(v_q(C)\), the norm at the primes over \(F\) gives \((z)=\mathfrak a J^p\). Hence the class of \(\mathfrak a J\) is killed by \(p\). The rest of the proof assumes this class is trivial, which holds whenever \(p\nmid h(K)\), in particular for \(p>\max(30,h(K))\). [Earlier class alternative](QuadraticPowerDescent.md#odd-right-base-with-other-squarefree-parts) · [Patel, Lemma 3.1 and §§4–5](https://doi.org/10.1007/s11139-021-00408-9)

A generator \(\delta\) can be chosen with \(\delta^p=F^{(p-1)/2}z\). Units in an imaginary quadratic field have order dividing 4 or 6, so raising units to \(p\) is bijective here. In fact \(\delta\in\mathbb Z[\sqrt{-D}]\). The only possible denominator is 2 when \(D\equiv3\bmod4\). Then \(F,G\) are odd, \(x,y\) have opposite parity and \(\sqrt{-D}\equiv1\bmod 2\mathcal O_K\). Hence \(\delta^p\equiv1\bmod 2\mathcal O_K\). The discriminant is odd, so the unit group modulo 2 has order 1 or 3 according as 2 splits or is inert. Thus \(\delta\in1+2\mathcal O_K\subset\mathbb Z[\sqrt{-D}]\). This argument uses oddness of the actual \(C\) and includes \(D\equiv7\bmod8\). At every \(\ell\mid F\), the ramified prime divides both \(\delta\) and \(\sqrt{-D}\). Consequently the integral rational part of \(\delta\) is divisible by \(F\).

Write \(\delta=Ff+g\sqrt{-D}\) with signed integers \(f,g\), and put
\[
 L=Ff^2,\quad M=Gg^2,\quad C=L+M,\qquad
 \alpha=f\sqrt F+g\sqrt{-G},\quad \beta=\bar\alpha.
\]
The norm of \(\delta\) is \(FC\). With consistent square roots, \(\alpha=\delta/\sqrt F\), \(\alpha\beta=C\), and \(\alpha^p=x\sqrt F+y\sqrt{-G}\). For \(k=(p-1)/2\) the two integral factors are
\[
 V=\frac{\alpha^p+\beta^p}{\alpha+\beta}
   =\sum_{j=0}^k {p\choose 2j}L^{k-j}(-M)^j,\qquad
 U=\frac{\alpha^p-\beta^p}{\alpha-\beta}
   =\sum_{j=0}^k {p\choose 2j+1}L^{k-j}(-M)^j .
\]
The expansions give \(x=fV,\ y=gU\), so all four factors are nonzero and \(\gcd(LV,MU)=1\). In particular \(L,M\) are coprime and of opposite parity. The identity on the original positive terms is \(LV^2+MU^2=C^p\).

## The exact power test

Put \(d_r=r/\gcd(r,2)\), \(d_s=s/\gcd(s,2)\), and \(\epsilon=\mathbf1_{p\mid L},\ \eta=\mathbf1_{p\mid M}\). At most one correction is nonzero. **Both prescribed powers hold exactly when there are positive integers \(a,b,v,u\) such that**
\[
 p^{2\epsilon}L=a^r,\qquad |V|=p^\epsilon v^{d_r},\qquad
 p^{2\eta}M=b^s,\qquad |U|=p^\eta u^{d_s}.                 \tag{1}
\]
Here \(\gcd(uv,2pDfgC)=\gcd(u,v)=1\). The original bases are \(A=a v^{2/\gcd(r,2)}\), \(B=b u^{2/\gcd(s,2)}\). For label 4 the corresponding squarefree part is 1 and the adjusted Lehmer factor must be a square. For an odd label the full label divides every valuation of the adjusted factor. Signs of the binomial factors are immaterial.

Indeed both \(V,U\) are odd by the end coefficients of the two expansions. At a prime dividing \(L\) their residues are \(p(-M)^k,(-M)^k\), respectively. At a prime dividing \(M\) they are \(L^k,pL^k\). Modulo \(p\) itself, \(V\equiv L^k,\ U\equiv(-M)^k\). If \(p\mid L\), the last term of \(V\) has valuation one and all other terms have valuation at least two, since \(k\ge2\). If \(p\mid M\), the first term of \(U\) gives the same result. Thus the only overlap with either prefactor is exactly the indicated single \(p\), including when \(p\) ramifies. If \(p\mid C\), neither correction occurs. All primes of \(2Dfg\) and all primes dividing \(C\) are accounted for. In particular \(\epsilon=\mathbf1_{p\mid A}\) and \(\eta=\mathbf1_{p\mid B}\).

Removing those copies of \(p\) gives coprime factors \(p^{2\epsilon}L\) and \((|V|/p^\epsilon)^2\) of \(A^r\), and likewise on \(B^s\). This proves (1) in both directions. Each prefactor prime \(\ell\) on the first side must satisfy \(r\mid v_\ell(F)+2v_\ell(f)+2\epsilon\mathbf1_{\ell=p}\), and similarly on the second. Conversely, one can start with \(f,g\ne0\), \(\gcd(L,M)=1\), and odd \(C=L+M\). The resulting norm sum is primitive, since at each \(q\mid C\) substituting \(-M\equiv L\bmod q\) gives \(U\equiv V\equiv2^{p-1}L^k\ne0\bmod q\). Thus the four simultaneous tests apply to the actual integer norm, with nonunit conditions retained.

## Prime support and a smaller equality

At any prime \(\ell\ne p\) of \(UV\), put \(t=\alpha/\beta=\delta/\bar\delta\). This prime is outside \(2DfgC\). In the norm-one group modulo \(\ell\), \(t\) has order \(2p\) on \(V\) and order \(p\) on \(U\). Indeed \(t\ne\pm1\bmod\ell\) and \(t^p=-1\) or \(1\), respectively. The norm-one group has order \(N_\ell=\ell-(\frac{-D}{\ell})\). Its order is even, so \(2p\mid N_\ell\) in both cases. At either place over a split prime, or the unique place at an inert prime, normalize \(v_{\mathfrak l}(\ell)=1\). Since \(\beta^{p-1}\), \(t-1\) and \(t+1\) are units and \(N_\ell/(2p)\) is prime to \(\ell\),
\[
    v_\ell(UV)=v_{\mathfrak l}(t^{2p}-1)=v_{\mathfrak l}(t^{N_\ell}-1).
\]
Every such divisor is primitive for the corresponding \(p\)-th Lehmer number of \((\alpha,-\beta)\) or \((\alpha,\beta)\), since the quotient of that pair has order \(p\) and \((\alpha^2-\beta^2)^2=-16LM\) is a unit there. Both are Lehmer pairs. Their squared sums are \(-4M,4L\), coprime to their signed products \(-C,C\), and \(t^p=z/\bar z\) has nonzero valuation above every \(q\mid C\). Bilu–Hanrot–Voutier therefore gives \(u,v>1\) in (1) for \(p>30\). Its existence theorem places no upper bound on these first valuations. [Bilu–Hanrot–Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*](https://oskar-bordeaux.fr/handle/20.500.12278/166397)

For a support test depending only on \(D,p\), take \(\mathcal S=\{\ell\nmid 2pD:2p\mid N_\ell\}\) and let \(T_{\rm out}\) be the product with full multiplicities outside \(\mathcal S\) in \(T\). Since all primes of \(V/p^\epsilon,\ U/p^\eta\) lie in \(\mathcal S\),
\[
 \frac{(A^r)_{\rm out}}{p^{2\epsilon}}+
 \frac{(B^s)_{\rm out}}{p^{2\eta}}\ \le\ L+M=C.            \tag{2}
\]
If either outside part is at least \((C^p)^\tau\) for some \(\tau>0\), then \(p<3/\tau\) in the principal case. Each part is \(<C\) on an uncorrected side and \(<p^2 C<C^3\) on a corrected side since then \(p\le\max(L,M)<C\). Including the nonprincipal alternative gives the effective all-height bound \(p\le\max\{h(K),3/\tau\}\) on this subfamily. The support inequality already applies to primitive norm sums of two squares with their coefficients. Both true labels enter through the separate perfect powers in (1).

When \(p\nmid AB\), (1) gives \(a^r+b^s=C\) with coprime terms. If \(C=c^t\), \(c>1,\ t\ge3\), both summands must be nonunits. Two units give \(C=2\), and one unit would give consecutive nonunit powers with the larger one of exponent at least three, excluded by Mihăilescu. This gives a primitive Beal equality of strictly smaller height \(C<C^p\). A least counterexample on this branch must therefore have nonprincipal class of exact order \(p\), as claimed. With a correction, only \(a^r/p^{2\epsilon}+b^s/p^{2\eta}=C\) has been obtained. Without an additional power in \(C\), even the uncorrected sum need not give a third power. [Mihăilescu, *Primary cyclotomic units and a proof of Catalan’s conjecture*](https://doi.org/10.1515/crll.2004.048)

## What first valuations leave open

With \(F=G=1\), \((2+i)^{31}=-15949374758+66349305331i\) gives a primitive positive norm sum of height \(5^{31}\). Here \(V=-7974687379\) is prime in absolute value, and \(U=151279\cdot438589\) is a product of two distinct primes. They have the required reduction orders and each has valuation one. Thus the target is a genuine 31st power and each summand has maximal power exponent two. The prefactors \(4,1\) also fail to supply two nonunit higher powers. [Exact factorization and order replay](../scripts/verify_complementary_lehmer.py)

Even *with* powered prefactors, one selected first divisor on each side can have any prescribed positive depth simultaneously. For \(F=G=1\), take any \(p>30\) prime and any two reduced labels with \(\gcd(d_r,d_s)=1\). Choose distinct primes \(\ell\equiv1\bmod 4p\) by Dirichlet. At each such prime fix \(i_\ell^2=-1\) and a unit root of unity \(\xi\in\mathbb Z_\ell\) of order \(2p\) for \(V\) or \(p\) for \(U\). These lifts exist by Hensel. For desired depth \(b_\ell\ge1\) put \(t_\ell=\xi(1+\ell^{b_\ell})\). Then \(v_\ell(t_\ell^p-\xi^p)=b_\ell\). Prescribe \(f/g\equiv i_\ell(t_\ell+1)/(t_\ell-1)\bmod\ell^{b_\ell+1}\), a unit with both \(f/g\pm i_\ell\) units. This gives exactly the desired valuation in the specified factor.

To realize all these ratios with \(f=f_0^{d_r},g=g_0^{d_s}\), choose \(j,k\in\mathbb Z\) with \(j d_r-k d_s=1\). For a prescribed unit ratio \(h_\ell\) take local residues \(f_0=h_\ell^j,\ g_0=h_\ell^k\). By CRT choose \(f_0>1\) even and prime to \(p\), then \(g_0>1\) odd and prime to \(p f_0\) with the prescribed residues. Now \(L=f^2,M=g^2\) are genuine nonunit \(r\)-th and \(s\)-th powers and \(C^p\) is a primitive global norm as above. One can impose depth \(d_r\) on \(V\) and \(d_s\) on \(U\), while two additional first primes of depth one, one per factor, certify that neither final summand is a Beal power. The construction controls only the specified prime valuations.

For a cutoff at arbitrary fixed \(F,G\) the missing assertion is that, for all sufficiently large \(p\) effectively in \(F,G\), the powered prefactors in (1) force at least one *whole* adjusted Lehmer factor to have a valuation indivisible by its required \(d_r\) or \(d_s\). The norm identity, (2), and the primitive-divisor theorem leave this possible pair of global powers undetermined as \(f,g\) vary. The even-right-base ideal factorization has an extra dyadic ideal, and the class number and prime set here vary with \(FG\). [Even right bases](QuadraticPowerDescent.md#even-right-base)

Testing both factors on the full modulus \(C\) gives a restriction involving the class of 2. Primitive global norms at \(C=3133\) pass both residue tests for unbounded \(p\). [Exact signed tests and control](LehmerBaseResidues.md)
