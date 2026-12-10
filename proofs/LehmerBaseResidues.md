# Complementary powers modulo the full odd right base

The two residue tests can both pass on the entire base \(C\). The primitive norms with \(C=2^3+5^5=3133\) below pass for every prime \(p\equiv7\bmod60\), although their second Lehmer factor is never a fifth power.

## Signed criterion

Start with a positive primitive \(A^r+B^s=C^p\) in nonunit bases. Retain the branch with \(C\) odd, \(p\ge5\) prime and principal oriented ideal class in \(K=\mathbb Q(\sqrt{-FG})\), where \(A^r=Fx^2,\ B^s=Gy^2\) and \(F,G\) are squarefree. Principality follows if \(p\nmid h(K)\). The labels \(r,s\) are independently 4 or odd primes. No further power in \(C\) is required. The same calculation applies when testing a primitive norm candidate supplied by the principal parametrization. [Ideal and factor identities](ComplementaryLehmerPowers.md#the-exact-power-test)

Write \(C=L+M\) with \(L=Ff^2,\ M=Gg^2\) coprime, and the original terms \(LV^2,MU^2\). Put \(k=(p-1)/2,\ d_e=e/\gcd(e,2)\), and \(c_L=p^{\mathbf1_{p\mid L}},\ c_M=p^{\mathbf1_{p\mid M}}\). Both corrections are units modulo \(C\). At most one equals \(p\), on exactly the side whose original base is divisible by \(p\). Assume the powered prefactors \(c_L^2L=a^r,\ c_M^2M=b^s\), which the original equality supplies. Use the actual signs \(\sigma_V=\operatorname{sgn}(V),\ \sigma_U=\operatorname{sgn}(U)\).

Let \(\Gamma^d\) denote the \(d\)-th powers in \(\Gamma=(\mathbb Z/C\mathbb Z)^\times\). The tests on \(|V|/c_L,\ |U|/c_M\) pass **if and only if**
\[
 \sigma_V\,2^{p-1}c_L^{-p}\in\Gamma^{d_r},
 \qquad
 \sigma_U(-1)^k\,2^{p-1}c_M^{-p}\in\Gamma^{d_s}.                 \tag{1}
\]
Indeed the even and odd binomial sums in \(V,U\) both give \(W=2^{p-1}L^k\bmod C\), since \(-M\equiv L\) and the sums of their coefficients before sign substitution are \(2^{p-1}\). In particular both factors are units. Substitute \(L=a^r/c_L^2\) on the first side and \(L\equiv-b^s/c_M^2\) on the second. Removing the powers \(a^{rk},b^{sk}\) gives (1), using \(2k+1=p\). This uses the entire modulus \(C\) without any squarefreeness assumption. Interchanging \(L,M\) takes \((V,U)\) to \((-1)^k(U,V)\), giving the same absolute-factor tests with the labels exchanged.

For each \(q^v\Vert C\), put \(N=q^{v-1}(q-1)\). A unit \(z\) passes its degree-\(d\) test there exactly when \(z^{N/\gcd(N,d)}\equiv1\bmod q^v\) by cyclicity. The Chinese remainder theorem combines these tests with the same integer sign at every place. Here \(d\) is 2 or an odd prime. For \(d\ne q\) it suffices to test modulo \(q\), since the reduction kernel has \(q\)-power order. For \(d=q\) the test is automatic at \(v=1\). At every \(v\ge2\) it is exactly \(z^{q-1}\equiv1\bmod q^2\), by lifting the exponent in \((z^{q-1})^{q^{v-2}}\). This includes a prime of \(C\) equal to either companion label. [Cyclicity, Conrad, Theorem 1.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf)

- For an odd side label \(e\), signs are \(e\)-th powers. With its correction \(c\), (1) says \([2]^{p-1}=[c]^p\) in \(\Gamma/\Gamma^e\). If \(c=1\), this is exactly **\(e\mid p-1\) or \(2\in\Gamma^e\)**. Thus a non-\(e\)-th-power residue of 2 at even one actual \(q^v\Vert C\) forces \(e\mid p-1\) on that uncorrected side. This includes \(e^2\mid C\) with \(2^{e-1}\not\equiv1\bmod e^2\). The same conclusion holds if \(c=p\) and \(p\) is an \(e\)-th power at the obstructing place. When \(e=p\), either correction gives exactly \(2\in\Gamma^p\).
- At \(q=p\), both corrections equal 1. A different odd label gives automatic passage there, since it either divides \(p-1\) or is prime to \(p^{v-1}(p-1)\). For \(e=p\) and \(p^2\mid C\), passage there requires \(2^{p-1}\equiv1\bmod p^2\). There is no inverse of \(p\) to take at this place.
- For a fourth-power label the criterion is that \(\sigma_V c_L\), respectively \(\sigma_U(-1)^k c_M\), be a square at every \(q\mid C\). This follows since \(2^{p-1}\) is a square and \(-p\) is odd as an exponent. It applies also at \(q=p\). The signs are determined before reducing.

In particular if both labels are odd, 2 fails the respective power test somewhere on \(C\) for **each** label, and neither label divides \(p-1\), the principal case is impossible regardless of \(p\mid AB\). At least one side is uncorrected. An actual equality in this range would force \(p\mid h(K)\). The two failed tests may be at different primes. The occurrence of either kind of divisor is an extra arithmetic condition on \(C\).

## Comparison with the original congruence

The bare congruence \(A^r\equiv-B^s\bmod C\) with freely chosen units is soluble exactly when \(-1\in\Gamma^{\gcd(r,s)}\), by Bézout. It contains no \(p\). Once the *particular* norm terms and powered prefactors are supplied, \(LV^2=a^r(V/c_L)^2\). For odd \(r\), testing that term for an \(r\)-th power modulo \(C\) is equivalent to its side of (1), since squaring is invertible on \(\Gamma/\Gamma^r\). For \(r=4\), testing only the term permits \(V/c_L\in\Gamma^2\Gamma[2]\), with \(\Gamma[2]\) the square roots of 1. This can admit different signs at different primes. The absolute factor requires its one actual sign. The same statements apply to \(U\).

For example, take \((L,M,p)=(25,8,5)\). The corrected prefactors are \(5^4\) and \(2^3\). The signed factors are \(V=-1055,\ U=1189\). The actual norm terms are \(25,8\bmod33\), which are \(7^4,2^3\bmod33\). But \(|V|/5=211\equiv2\bmod11\) is nonsquare. Exchanging summands gives the other correction position.

## A fixed base with passing and failing indices

Take \(F=2,\ G=5,\ f=2,\ g=25\), giving \(L=8=2^3,\ M=3125=5^5\) and \(C=3133=13\cdot241\). This odd base has no higher-power presentation. For every prime \(p\ge7\), the generator \(4+25\sqrt{-10}\) gives the conjugate pair \(2\sqrt2\pm25\sqrt{-5}\) and a global integer norm \(8V_p^2+3125U_p^2=3133^p\). Both corrections are one. Both summands exceed one and are coprime, since any common prime would divide \(C\), where \(2LMV_pU_p\) is a unit. Replacing a generator by its negative or conjugate to make the original coordinates positive preserves these factor tests.

The two residues pass on the whole \(C\) exactly for \(p\equiv1\bmod3\). Indeed \(2^4\equiv3\bmod13\), so 2 is a noncube at the prime 13 of this base. Fifth powers exhaust the units modulo 13, and \(2^{12}\equiv-1\bmod241\) gives \(2^{48}\equiv1\bmod241\), so 2 is a fifth power at 241 too. More generally, suppose an actual equality has a cubic summand, \(C\) is odd and divisible by 13, and \(p\equiv14\bmod39\). Even a correction leaves the cubic obstruction at 13, since \(p\equiv1\bmod13\) and \(3\nmid p-1\). Such an equality requires \(p\mid h(K)\).

For every prime \(p\equiv7\bmod60\), the fifth-power test *fails globally*. For odd \(n\), define \(V_n,U_n\) by the same binomial sums, starting at \(V_1=U_1=1\). Multiplication by \((f\sqrt F+g\sqrt{-G})^2\) sends \((V_n,U_n)^t\) to \((V_{n+2},U_{n+2})^t\) by the matrix
\[
 \begin{pmatrix}L-M&-2M\\2L&L-M\end{pmatrix}
 \equiv\begin{pmatrix}7&9\\5&7\end{pmatrix}\pmod{11}.
\]
Its distinct eigenvalues 6 and 8 imply its tenth power is the identity modulo 11. Now \((p-1)/2\equiv3\bmod10\). The cube of the matrix takes \((1,1)^t\) to \((2,4)^t\bmod11\). Thus \(U_p\equiv4\bmod11\), and neither sign is a fifth power there. This prime witnesses the missing global power on the second summand. The tests on \(13\) and \(241\) have already passed. Dirichlet’s theorem makes the prime indices unbounded. For \(p=67\) the *actual absolute* residues of both factors are \(1175\equiv128^3\equiv200^5\bmod3133\). [Dirichlet’s theorem](https://kskedlaya.org/18.785/dirichlet.pdf) · [Exact replay](../scripts/verify_lehmer_base_residues.py)

On this same base even full-depth original congruences permit \(p\equiv2\bmod3\). Start \(b\equiv1\bmod3133\). The derivative of \(8+3125b^{10}\) is a unit at 13 and 241. Hensel lifting and CRT give odd positive \(b\) with \(8+(5b^2)^5\equiv C^p\bmod C^{p+1}\) for every \(p\ge7\). The two summands are genuine coprime powers of the same squarefree parts, and their sum has valuation exactly \(p\) at both primes of \(C\). Taking \(b\) large makes their sum strictly greater than \(C^p\). Thus these congruences alone also miss the principal restriction \(3\mid p-1\).

Passage extends to varying labels. For any \(r,s\), take \(F=G=1,\ f=2^{d_r},\ g=3^{d_s}\). Then \(L=f^2,\ M=g^2\) have the required nonunit powers, and \(-1\equiv(f/g)^2\bmod C\). For every prime \(p\ge5\) congruent to 1 modulo every odd companion label, both tests pass, including any fourth-power signs. This uses no choice of primes of \(C\). With distinct odd \(r,s\) and \(p>30\) in this progression, the earlier CRT construction can also prescribe a valuation-one prime on each full factor, with \(F=G=1\) and the same powered-prefactor and coprimality conditions. Those external primes certify failure globally. Formula (1) guarantees passage at **all** prime powers of the resulting \(C=f^2+g^2\). [Construction](ComplementaryLehmerPowers.md#what-first-valuations-leave-open)

Consequently failure at every primitive norm candidate with powered prefactors is refuted. Deciding the two whole integer powers for an actual equality still requires global information. The cutoff in terms of \(F,G\) alone and the separate even-right-base branch retain their prior scope.
