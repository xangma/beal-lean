# The ten projections of a primitive sextic point

Let \(m+n=H\) be a positive sum with \(\gcd(m,n)=1\). Write its three terms as \(c_i x_i^6\) with positive sixth-power-free \(c_i\). Put \(\kappa=(c_1,c_2,-c_3)\), \(s=(m,n,-H)\), and \(P=(x_1:x_2:x_3)\) on \(C:\sum\kappa_i X_i^6=0\). Write \(H_C\) for a line section and \(e_w\) for the rational projector indexed by a positive weight of sum six. [Projectors on the full Jacobian](DiagonalSextic.md#the-ten-factors-over-the-rationals)

**Theorem.** The ten points \(Q_w=(36e_w)(6[P]-H_C)\) are independent of infinite order in \(J_C(\mathbb Q)\) whenever \(m,n>1\). Among *all* primitive positive sums, a torsion projection occurs only in the following rows, up to exchange of the summands and their weight coordinates. Every listed projection is zero. All unlisted projections have infinite order.

| Sum | Weights of the zero projections |
| --- | --- |
| \(1+1=2\) | \((1,1,4),(2,2,2)\) |
| \(1+3=4\) | \((1,3,2)\) |
| \(1+8=9\) | \((1,2,3)\) |

## Quotient maps and the line divisor

Use \(E_D:\mathcal Y^2=\mathcal X^3+D\) with origin \(O\) at infinity and \(h=\mathcal X^3/D\). All the maps below are defined over \(\mathbb Q\) on the given coefficient twist. The displayed functions extend to morphisms from the smooth projective curve \(C\) to \(E_D\).

**Weights \(3,2,1\).** Give \(i,j,k\) these respective weights, in each of the six orders. Set \(R=X_j/X_k,\ S=X_i/X_k,\ a=\kappa_j/\kappa_k,\ b=-\kappa_i/\kappa_k\). Then \(bS^6=1+aR^6\). Take
\[
 (\mathcal X,\mathcal Y)=(abR^2,ab^2S^3),\qquad D=a^2b^3,
 \qquad h(P)=s_j/s_k .
\]
For \(g=(g_1,g_2,g_3)\in\mu_6^3/\mu_6^{\rm diag}\), the two coordinate multipliers are \((g_j/g_k)^2,(g_i/g_k)^3\). Their quotient, the eigenvalue on \(d\mathcal X/(2\mathcal Y)\), is \(g_i^3g_j^2g_k\). The six points of \(X_k=0\) are simple and are poles of order two of \(\mathcal X\).

**Weights \(4,1,1\) and \(2,2,2\).** Fix \(i\), with \(j,k\) the other indices. Set \(R=X_j/X_i,\ S=X_k/X_i,\ a=-\kappa_j/\kappa_i,\ b=-\kappa_k/\kappa_i\) and
\[
 u=aR^6,\qquad v=bS^6,\qquad z=RS,\qquad d=-4ab.
\]
Now \(u+v=1\), \(uv=abz^6\), and \((u-v)^2=1+dz^6\). These identities give two maps.

| Weight | \((\mathcal X,\mathcal Y)\) | \(D\) | \(h(P)\) |
| --- | --- | --- | --- |
| \(w_i=4,\ w_j=w_k=1\), each \(i\) | \((z^{-2},(u-v)z^{-3})\) | \(d\) | \(-s_i^2/(4s_js_k)\) |
| \((2,2,2)\), take \(i=3\) | \((dz^2,d(u-v))\) | \(d^2\) | \(-4s_1s_2/s_3^2\) |

Writing \(\eta=g_jg_k/g_i^2\), the differential multipliers are respectively \(\eta\) and \(\eta^2\), exactly the indicated characters. In the first row \(\mathcal X\) has poles of order two on \(X_j=0\) and \(X_k=0\). In the second it has poles of order four on \(X_i=0\). Each of these coordinate lines meets \(C\) transversely in six geometric points, since it cuts out a separable binary sextic with nonzero coefficients. No two coordinate lines meet on \(C\).

In each construction the scalings on \((\mathcal X,\mathcal Y)\) define origin-preserving automorphisms of \(E_D\). Since \(\mathcal X\) on \(E_D\) has pole divisor \(2[O]\), the pole counts give degrees \(M=6,12,12\), respectively. In every case a *single* coordinate line above maps entirely to \(O\). Its pushforward is \(6[O]\), also when \(\mathcal X\) has poles of order four. Pushforward counts the points of the line section with their residue degrees.

For one such map \(\phi\), equivariance gives \(\phi_*e_w=\phi_*\) and \(e_w\phi^*=\phi^*\) up to isogeny. Indeed each \([g]\) intertwines with the corresponding elliptic automorphism on pushforward and pullback, and the sum defining \(e_w\) acts as the identity on the elliptic differential by character orthogonality. Endomorphisms in characteristic zero are determined by their differential. Thus \(\phi^*(E_D)\) is the one-dimensional image of \(e_w\). From \(\phi_*\phi^*=[M]\) we get \(\phi^*\phi_*=M e_w\) in \(\operatorname{End}^0(J_C)\). Since \(M\mid36\) and the endomorphism ring is torsion-free, we have integral identities
\[
 Q_w=[36/M]\,\phi^*([6]\phi(P)),\qquad \phi_*Q_w=[216]\phi(P).
\]
Here \(\phi_*(6[P]-H_C)=[6]\phi(P)\) by the line computation. This identifies the projection even when two weights give isogenous elliptic curves. Rescaling the three curve coordinates by sixth roots to reach the Fermat model preserves the line class and the diagonal action. The formulas already incorporate the coefficient twists over \(\mathbb Q\). Changing the sign of any coordinate leaves \(h\) invariant, as does the elliptic rescaling \((\mathcal X,\mathcal Y,D)\mapsto(\lambda^2\mathcal X,\lambda^3\mathcal Y,\lambda^6 D)\).

## Rational torsion and the exceptional sums

For \(D\in\mathbb Q^\times\), an affine rational point of \(E_D\) is torsion exactly for \(h=-1,0,-4,8\), of orders \(2,3,3,6\), respectively. To see the exponent bound, let \(N\) be the order of a torsion point and \(N'\) its prime-to-six part. By Dirichlet choose a good prime \(\ell\equiv5\bmod36,\ \ell\equiv1\bmod N'\) away from \(6D\) (including its denominator). Then \(\ell\nmid N\), and cubing is bijective modulo \(\ell\). Counting one abscissa per ordinate gives \(\#E_D(\mathbb F_\ell)=\ell+1\). Injectivity of prime-to-\(\ell\) torsion on reduction gives \(N\mid\ell+1\). This forces \(N'=1\), and both 2 and 3 occur in \(\ell+1\) to depth one. Compare the published torsion classification. [Gebel–Pethő–Zimmer, Proposition 1, p. 338](https://doi.org/10.1023/A:1000281602647)

Order two means \(\mathcal Y=0\). For \(\mathcal Y\ne0\) the duplication formula is
\[
  \mathcal X(2Q)=\frac{\mathcal X(\mathcal X^3-8D)}{4(\mathcal X^3+D)}.
\]
Equating this to \(\mathcal X\) detects order three and gives \(h=0,-4\). For order six there is rational two-torsion, hence \(D\) is a rational cube. The order-three point \(2Q\) cannot then have cubed abscissa \(-4D\), and must have abscissa zero. Duplication forces \(h(Q)=8\). Conversely, \(h=8\) doubles to a point of order three and is itself outside the two order-three fibers. This proves the assertion and shows from the integral identities that every torsion \(Q_w\) is zero.

It remains to solve the four rational fibers, including unit summands.

- For \(h=s_j/s_k\), nonzero terms summing to zero exclude \(0,-1\). The value \(-4\) requires \(H\) to be four times a summand. The value \(8\) requires one summand to be eight times the other. Primitivity gives \(1+3=4\) and \(1+8=9\) with exactly the weights in the table.
- Weight four on \(H\) gives \(h=-H^2/(4mn)\le-1\), with equality exactly at \(m=n=1\). The value \(-4\) requires \(\rho=m/n\) to satisfy \(\rho^2-14\rho+1=0\), of discriminant \(192\). Weight four on summand \(m\) gives positive \(h=m^2/(4nH)\). The only candidate \(8\) requires \(\rho^2-32\rho-32=0\), of discriminant \(1152\). Neither discriminant is a rational square. Exchanging \(m,n\) covers the other placement.
- The central weight has \(h=-4mn/H^2\in[-1,0)\), reaching \(-1\) only at \(1+1=2\).

Equivalently, the exceptional fractions \(m/H\) in lowest terms are \(1/2,1/4,3/4,1/9,8/9\). Each recovers its unique primitive triple by taking the numerator, the denominator minus the numerator, and the denominator. Among their terms \(1,2,3,4,8,9\), only \(8=2^3\) has a nonunit presentation of an allowed reduced label. Each exceptional equality has a unit summand. This checks every independent label, repeated labels, fourth powers, and either placement of the even term. There is no height assumption. [Symbolic fibers and rational point orders](../scripts/verify_sextic_projections.py)

## Rank and the height test

In any integral relation among the infinite-order \(Q_w\), applying \(36e_v\) kills every other summand and multiplies \(Q_v\) by 36. Thus those points are independent even if some factors are isogenous. In particular \(\operatorname{rank}J_C(\mathbb Q)\ge10=g(C)\) for every primitive sum with both summands greater than one. Already \(2+3=5\) has \(P=(1:1:1)\) on the tuple \((2,3,5)\) and ten infinite-order projections. The central ratio is \(-24/25\).

A certified rank-zero elliptic isogeny factor at a proposed tuple therefore excludes every such ordinary sum as well as every Beal candidate there. Whenever a tuple is realized, the classical Chabauty inequality \(\operatorname{rank}J_C(\mathbb Q)<g(C)\) fails. At multiplicity one the Dem’janenko–Manin inequality on that elliptic target fails too. At higher multiplicity, independence in \(J_C\) does not determine the relations of the images on a *common* target. A height argument there still needs its separate rank and height comparisons. No global power condition entered the rank lower bound. Testing the original powers on positive-rank tuples remains necessary in every signature. [Dem’janenko–Manin rank condition](https://people.maths.ox.ac.uk/flynn/arts/art17.pdf#page=2)
