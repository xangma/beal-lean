# The gap after extracting an odd height power

Let \(X=A^r>Y=B^s>1\) be coprime, \(X+Y=H=C^p\), \(g=X-Y\), and \(N=\operatorname{sf}(XYHg)\), with positive squarefree part. The three reduced labels are independently 4 or odd primes. Every odd prime divides at most one of \(X,Y,H,g\), since \(H-g=2Y\). In particular \(\operatorname{sf}(X)\operatorname{sf}(Y)\mid\operatorname{rad}(2N)\). A bounded height label already gives finitely many heights for each \(N\), by the fixed-label gap-curve theorem. That finiteness is ineffective. [Fixed-label theorem](SummandGapDoubling.md#finiteness-from-one-bounded-label)

Put \(F=\operatorname{sf}(X), G=\operatorname{sf}(Y)\), and \(K=\mathbb Q(\sqrt{-FG})\). An effective threshold for the classification is
\[
 P_0(N)=\max\!\left(7,\ P(N),\ \max_{d\mid\operatorname{rad}(2N)}h(\mathbb Q(\sqrt{-d}))\right),
\]
where \(P(N)\) is the largest prime factor and \(P(1)=1\). For odd \(C\) and \(p>P_0(N)\), the integral principal descent supplies
\[
 \alpha=f\sqrt F+j\sqrt{-G},\quad \beta=\bar\alpha,\quad
 \alpha^p=\sqrt X+i\sqrt Y,\quad
 L=Ff^2,\quad M=Gj^2,\quad C=L+M,\quad X=LV^2,\quad Y=MU^2 .
\]
Here \(f,j\) are signed integers, \(L,M>0\) are coprime and of opposite parity, and \(U,V\) are odd integers. The calculations before imposing \(p>P_0(N)\) hold for every prime \(p\ge5\) for which this principal descent is available. [Integral generator and power tests](ComplementaryLehmerPowers.md#a-common-integral-generator)

## The signed cofactor

Write \(h=L-M\), \(k=(p-1)/2\), \(z=\alpha^2=h+2fj\sqrt{-FG}\). Then \(h\) is odd and prime to \(LMC\), and \(z\bar z=C^2\). Taking real parts gives \(g=hW\) with integer quotient
\[
 W=\frac{z^p+\bar z^p}{z+\bar z}
   =\sum_{j'=0}^{k}\binom p{2j'}h^{p-1-2j'}(-4LM)^{j'} .
\]
Since \(2\mid LM\), **\(W\equiv1\bmod8\)**. At each prime of \(LM\), \(W\equiv h^{p-1}\). At each prime of \(C\), \(W\equiv(2h)^{p-1}\), since \(z,\bar z\) have sum \(2h\) and product zero in the residue field. These residues are units and cover every prime of \(FG\). Also \(g\) is prime to \(XY\), so \(W\) is prime to \(UV\).

Modulo \(p\) the quotient is \(h^{p-1}\). At each prime of \(h\) it is \(p(-4LM)^k\) modulo that prime. If \(p\mid h\), the last summand has valuation one and every other summand contains \(h^2\). Consequently
\[
 \delta=\mathbf1_{p\mid h}=\mathbf1_{p\mid g},\qquad
 v_p(W)=\delta,\qquad \gcd(|h|,|W|)=p^\delta .
\]
In particular the index correction here occurs on a different support from the prefactor corrections at \(p\mid LM\).

Let \(\ell\ne p\) divide \(W\). It is outside \(2LMChUV\). At either place of \(K\) over \(\ell\), \(t=\alpha/\beta=z/C\) is in the residue norm-one group of order \(n_\ell=\ell-(\frac{-FG}{\ell})\) (in the split case this is \(\mathbb F_\ell^\times\)). We have \(t^{2p}=-1\) and \(t^2\ne-1\), since \(z+\bar z=2h\) is a unit. Thus \(t\) has order exactly \(4p\), and \(\ell\ge4p-1\). With \(v_{\mathfrak l}(\ell)=1\),
\[
 v_\ell(W)=v_\ell(g)=v_{\mathfrak l}(t^{4p}-1)
                      =v_{\mathfrak l}(t^{n_\ell}-1).
\]
Indeed \(W=\bar z^{p-1}(1+t^{2p})/(1+t^2)\), and \(t^{2p}-1\) is a unit. The remaining exponent \(n_\ell/(4p)\) is prime to \(\ell\).

At every principal index in this calculation set \(J=\prod_{\ell\mid\operatorname{sf}(g),\,\ell\nmid ph}\ell\). At an ordinary prime dividing \(W\) the entire depth comes from \(g\); conversely each prime of \(J\) divides \(W\). Every prime of \(J\) divides \(N\) and has the order just proved. In positive square classes,
\[
 \operatorname{sf}(|W|)=p^\delta J,\qquad
 N'=\operatorname{sf}(LMC|h|)=\operatorname{sf}(N p^\delta J).
\]
The second identity uses \(XYH=LMC(UVC^k)^2\) and \(g=hW\). In particular the prime 2 has the same square-class contribution before and after extraction.

## The ordering at fixed invariant

For \(p>P_0(N)\) we have \(p\nmid N\) and \(J=1\). Write \(|W|=p^\delta w^2\), where \(w>0\) is odd and prime to \(p\). Since \(g>0\), the sign of \(W\) is the sign of \(h\). Reducing the signed square modulo eight gives the entire table of necessary alternatives.

| Condition | \(W\) | Smaller summand of \(C\) | \(N'\) |
|---|---:|---|---:|
| \(p\nmid g\) | \(w^2\) | \(M\), from \(Y\) | \(N\) |
| \(p\mid g,\ p\equiv1\bmod8\) | \(p w^2\) | \(M\), from \(Y\) | \(Np\) |
| \(p\mid g,\ p\equiv7\bmod8\) | \(-p w^2\) | \(L\), from \(X\) | \(Np\) |

This excludes \(p\mid g,\ p\equiv3,5\bmod8\). In either indexed row \(v_p(g)=v_p(h)+1\) is even, hence \(v_p(h)\) is odd. In the reversed ordering, the normalized field used by the smaller-summand theorem is \(\mathbb Q(\sqrt{|h|M},\sqrt{CM})\). Its first quadratic subfield ramifies at \(p\). Thus the new prime affects the field itself. Conjugating the original generator does not change \(h=\Re(Ct)\). The power map on the roots of unity of \(K\) is bijective for \(p\ge5\), so there is no second choice of a \(p\)-th root of \(t^p\) in \(K\). Exchanging the original summands exchanges \(L,M\) and negates both signed differences.

There are two further restrictions directly from the square. Put \(p^*=(-1)^k p\). In the unindexed row each prime \(\ell\mid h\) satisfies \((\frac{\ell}{p})=1\), since \(w^2\equiv p^*(2M)^{2k}\pmod\ell\). In the indexed rows \(W=p^*w^2\). The residues of \(W\) at each odd prime of \(LMC\) above are nonzero squares, so now \((\frac{\ell}{p})=1\) for **every** prime of \(LMC\), including 2 by \(p\equiv\pm1\bmod8\). Both assertions use quadratic reciprocity \((\frac{p^*}{\ell})=(\frac{\ell}{p})\) at odd \(\ell\).

There is always an ordinary divisor of \(W\) in this range. The algebraic integers \(\alpha,\beta\) form a Lehmer pair because \((\alpha+\beta)^2=4L\) and \(\alpha\beta=C\) are coprime nonzero integers, and \(t^p\) has opposite nonzero valuations above each prime of the nonunit \(C\) by the principal descent. Bilu–Hanrot–Voutier at index \(4p>30\) gives a primitive prime for this pair. It avoids \((\alpha^2-\beta^2)^2=-16LM\) and \(C\) (at each prime above \(C\) exactly one conjugate vanishes). Its reduction order divides \(4p\). Order one or two contradicts its being prime to \(16LM\), and any other smaller order would put this prime on an earlier Lehmer number. Thus the order is \(4p\), this prime divides \(W\) and it differs from \(p\). Its full valuation in \(g\) is even, so \(\ell^2\mid g\) and \(g\ge |h|p^\delta(4p-1)^2\). For a check on multiplicities, the primitive norm of \((4618+i)^7\) has order 28 at 29 and \(v_{29}(W)=2\). Its height is a seventh power and both summands have maximal exponent two. [Bilu–Hanrot–Voutier, Theorem 1.4](https://doi.org/10.1515/crll.2001.080) · [Exact replay](../scripts/verify_extracted_height_gap.gp)

## Which original power and prime survive together

For \((D_0,B_0,n)=(L,V,r)\) or \((M,U,s)\), put \(\epsilon=\mathbf1_{p\mid D_0}\). The actual whole power gives
\[
 p^{2\epsilon}D_0=a^n,\qquad |B_0|=p^\epsilon v^{\,n/\gcd(n,2)}
\]
for positive integers \(a,v\). In particular if \(p\mid D_0\), its \(p\)-depth is \(-2\bmod n\), which loses the designated exponent even for \(n=4\). If \(p\nmid D_0\), the prefactor retains \(n\), with a nonunit root exactly when \(D_0>1\). A prime \(q\mid\operatorname{sf}(X)\) always divides \(L\). More generally, any bounded odd \(q\mid X\) divides \(L\) to its **full original depth** once \(p>q+1\), since each \(q\ne p\) of \(V\) satisfies \(2p\mid q-(\frac{-FG}{q})\). The analogous statement on \(Y\) places its prime on \(M\). Neither prime can move across the coprime prefactors. [Complementary factors and reduction orders](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

Consider in particular \(\operatorname{sf}(Y)\in\{1,2\}\) with a bounded odd divisor \(q\) on \(X\), taking \(p>q+1\). In the row \(N'=N\), every odd divisor of the smaller \(M\) already divides the original smaller \(Y\), where the original smaller-summand theorem applies if the divisor is bounded. In the reversed row, both prefactors retain their exponents because \(p\mid h\). Now \(q\) divides the genuine nonunit smaller \(L\) and satisfies \((\frac qp)=1\), but the available bound is \(r\le M_{\rm small}(Np,q)\). Thus a bound for \(N'\) in terms of \(N\) on this placement would already bound \(p\). A prime supplied on \(C\) stays on the new height. These conclusions do not require three distinct labels or a height ceiling. [Smaller-summand exponent bound and its effectivity](SmallerSummandRoots.md#lowering-at-the-actual-prime)

The exponent estimate needs only one true smaller power. A strict Beal descent by minimality additionally needs the height \(C\) and both smaller summands to be nonunit higher powers on this very sum. If \(p\nmid LM\) and \(C\) itself has a reduced label, the earlier descent proves this, including the unit exceptions. The original label on \(C^p\) alone supplies no such label on \(C\). [Strict descent and units](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

## Effective subrange with a smooth descended coordinate

Fix a finite prime set \(S\). In the odd principal case \(p\ge5,\ p\nmid g\), if **any one** of \(L,M,C,|L-M|\) has all its prime factors in \(S\), then \(H\) has a computable upper bound depending only on \(N,S\). This includes a unit coordinate and a pure power of two for \(S=\{2\}\). If the smooth coordinate is \(|L-M|\), the same conclusion holds even for \(p\mid g\).

For a primitive sum \(a>b>0\) of invariant \(n=\operatorname{sf}(ab(a+b)(a-b))\), the four translates on \(y^2=x(x-n)(x+n)\) have abscissae
\[
 na/b,\quad -nb/a,\quad n(a+b)/(a-b),\quad -n(a-b)/(a+b).
\]
These follow by adding the three rational two-torsion points to the first chart, whose ordinate is \(n^2\sqrt{ab(a+b)(a-b)/n}/b^2\). Choose the chart with the smooth coordinate under the fraction bar. Its abscissa is \(S\)-integral, so its rational ordinate is also \(S\)-integral by the monic integral equation. Theorem 2.1(i) of Bérczes et al. effectively bounds the logarithmic height of this abscissa over \(\mathbb Q\), taking the places \(S\cup\{\infty\}\), polynomial \(x(x-n)(x+n)\), exponent 2 and coefficient 1. The three simple roots give reduced multiplicities \((2,2,2)\). Enumerating the bounded rationals and inverting each chart recovers the reduced fraction \(a/b\), hence both positive primitive integers. [Bérczes et al., Theorem 2.1(i)](https://arxiv.org/pdf/2310.09704#page=4)

Apply this first to \(\{a,b\}=\{L,M\}\). Here \(N'=N/J\) divides \(N\) if \(p\nmid g\). If \(p\mid g\) and \(|h|\) is smooth then \(p\in S\), so the formula for \(N'\) again gives an effective finite list. We obtain finitely many computable \(C=a+b\). Apply the same bound at \(n=N\) with denominator \(H=C^p\) and prime set consisting of the factors of these \(C\). This gives the asserted effective height cutoff, even with unrestricted primes on \(U,V\). The support hypothesis on a descended coordinate is extra.

## Even height

If \(C\) is even and \(p\ge5\), write \(X=Fx^2,Y=Gy^2\). Then \(F,G,x,y\) are odd, \(F+G\equiv0\bmod8\), \(FG\equiv7\bmod8\), and \((2)=\mathfrak P\bar{\mathfrak P}\) in \(K\). For \(z_0=(Fx+y\sqrt{-FG})/2\), the trace \(Fx\) is odd and the norm is \(FC^p/4\). Thus \(t_0=z_0/\bar z_0=(\sqrt X+i\sqrt Y)/(\sqrt X-i\sqrt Y)\) has valuations \(\pm(pv_2(C)-2)\) over 2. Neither is divisible by \(p\). An uncorrected extraction of the displayed real and imaginary coordinates would produce a \(p\)-th root of \(t_0\) in \(K\). Indeed for any rational positive squared coordinates \(L,M\) its ratio lies in \(\mathbb Q(\sqrt{-LM})\), which must equal \(K\) because it contains the nonrational \(t_0\). Even adjoining square roots only multiplies dyadic valuations by powers of two.

Explicitly, \((z_0)=\mathfrak a_F I^p\mathfrak P^{-2}\), with \(\mathfrak a_F\) invariant under conjugation. For \(h_K=h(K)\), let \(I^{h_K}=(\gamma)\) and \(\mathfrak P^{h_K}=(\pi)\). Then \(t_0^{h_K}(\pi/\bar\pi)^2=(\gamma/\bar\gamma)^p\) up to a unit, absorbable since the units here are \(\{\pm1\}\). Even when \(p>h_K\), the two opposite dyadic depths require this nonscalar correction. Hence the odd-height sum and its table do not follow in this placement. No fixed-\(N\) bound on all heights or exclusion of an isolated equality follows from the ordering test. [Dyadic ideal calculation](QuadraticPowerDescent.md#even-right-base)
