# Sharing the local costs in the three Siegel estimates

[Record](../research/results/abc.md#shared-local-siegel-cost) · [Lean](../lean/JointSiegel.lean) · [Previous bounds and notation](CoupledSiegel.md)

In a primitive sum of three powers of nonunit bases, let $r\le s\le u$ be the reduced exponents, $h$ the logarithm of the largest term, $C=3^{2^{420}}$ and $E=2^{55}$. The [first estimate](CoupledSiegel.md) used the effective Siegel theorem of project 06 three times and gave $u\le400C^6$. We can charge two contributions at a prime together. Below $e$ and $f$ denote the ramification index and residue degree. The Beal application is now superseded by [the external theorem](BealComparison.md). For the three estimates alone one gets $u\le150 C^4 B$, where $B=2^{426E+1}$ and $2\le B\le C$.

At a place above $p$ the tame part of the different bound and the unit-set indicator $t$ cost $f(e-1)+ft\le ef$ in units of $\log p$. Sum over the field and normalize by the degree. Thus the support and tame part cost at most $\log p$ jointly. The extra cost per potentially wild prime is at most the log degree as before. The second bracket now costs at most $h/s+h/u+3\log r+(1+2\log r)^E$, and the third at most $h/u+5\log(rs)+(1+2\log(rs))^E$.

Use $r\le5C$, $rs\le C^5$ and the previous overhead estimate before its last relaxation to $C$. This gives
$$h\le rCh/s+rCh/u+r(2+CB),\qquad h\le rsCh/u+rs(3+CB).$$
If $u>150 C^4 B$, then $2h\ge u$ makes each of the last two terms in the first inequality at most $h/4$. Hence $s\le 2rC$ and $rs\le 50 C^3$. The second inequality gives $u\le rs(6+C+2CB)\le 150 C^4 B$, a contradiction.

A limitation on a different coupling is elementary. For subfields $K,L$ of a common Galois extension, let $a,c\in K^\times$, $b,d\in L^\times$ and $ab+cd=1$. If an automorphism preserving $K$ and fixing $L$ moves $a$ or $c$, the two equations have nonzero determinant by `twoRows`, so $b,d\in K\cap L$. This only constrains separated products. Lean checks the local arithmetic, determinant identities and scalar height elimination. The number field estimates are on paper.
