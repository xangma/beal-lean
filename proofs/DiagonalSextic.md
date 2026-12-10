# Rational elliptic factors of the diagonal sextic

Let \(C:c_1X_1^6+c_2X_2^6=c_3X_3^6\) with nonzero rational coefficients. Its Jacobian is isogenous **over \(\mathbb Q\)** to ten elliptic curves. For the primitive positive sum
\[
    2^7q+13^5=5^{11},\qquad q=378569\text{ prime},
\]
**all ten are pairwise nonisogenous over \(\mathbb Q\)**. Hence \(\operatorname{rank}\operatorname{Hom}_{\mathbb Q}(J_C,D)\le1\) for every elliptic curve \(D/\mathbb Q\) at this tuple. The two odd powers are genuine and have distinct reduced labels. The even term has valuation one at \(q\). [Integer seed](OddTargetDepth.md#a-simultaneous-control-with-three-odd-labels)

## The ten factors over the rationals

Put \(G=\mu_6^3/\mu_6^{\rm diag}\), the group of order 36 acting by coordinate scalings over \(\mathbb Q(\zeta_6)\). For each ordered positive triple \(w=(r,s,t)\) of sum six put \(\chi_w(g)=g_1^rg_2^sg_3^t\). The curve is smooth of genus ten. By adjunction its canonical forms correspond to the ternary monomials of degree three. On \(X_3=1\) a basis is
\[
 \omega_w= x^{r-1}y^{s-1}\,dx/(6c_2y^5).
\]
Pullback by \(g\) gives eigenvalue \(\chi_w(g)\). The conjugate differentials give the inverse characters in \(H^1(C(\mathbb C),\mathbb C)\). The twenty characters are distinct, since the positive representatives of an inverse triple sum to twelve. This accounts for the entire cohomology. The character decomposition for the complex Fermat curve is classical. [Koblitz–Rohrlich, §1](https://doi.org/10.4153/CJM-1978-099-6)

In the group algebra acting on the Jacobian take
\[
  e_w=\frac1{36}\sum_{g\in G}
         (\chi_w(g)+\chi_w(g)^{-1})[g].
\]
This projects onto the indicated pair of eigenspaces. The numerator coefficients are integers, and Galois acts on the coordinate scalings either trivially or by inversion. Thus \(36e_w\) descends to an endomorphism over \(\mathbb Q\) of this very Jacobian. Its image \(D_w\) is an elliptic curve over \(\mathbb Q\), since it has a one-dimensional cotangent space. The ten projectors are orthogonal and sum to the identity on \(H^1\). Consequently the sum map \(\prod_w D_w\to J_C\) is a rational isogeny. Each geometric factor admits an automorphism of order three since \(G\) preserves it and its character has order three or six. In particular all ten have geometric \(j=0\). Rational isogeny comparisons require the coefficient twists. [Exact character check](../scripts/verify_diagonal_sextic.py)

## Distinguishing the coefficient twists

For any prime \(\ell>3\) put \(n_i=v_\ell(c_i)\). The inertia image on \(V_2(D_w)\) has exact order
\[
             \frac{6}{\gcd(6,r n_1+s n_2+t n_3)}.                 \tag{1}
\]
Indeed, multiplying coordinate \(i\) by \(c_i^{1/6}\) identifies \(C\) with \(X_1^6+X_2^6=X_3^6\) and respects all ten projectors. The latter model is smooth and proper at \(\ell\), so its Jacobian has unramified 2-adic Tate module there. The maximal unramified local extension contains \(\mu_6\) and sixth roots of all coefficient units by Hensel's lemma. Adjoining \(\ell^{1/6}\) gives a cyclic totally ramified extension of degree six. A generator multiplies the chosen coordinate radicals by \((\zeta_6^{n_1},\zeta_6^{n_2},\zeta_6^{n_3})\). The two eigenvalues on the transported factor are therefore \(\zeta_6^{\pm(r n_1+s n_2+t n_3)}\), by comparison with the geometric character action. Inverting the twisting isomorphism only exchanges the eigenvalues. This proves (1), including for the coefficient on the right of the equation. A rational isogeny preserves the inertia action on the rational Tate module. [Serre–Tate, Theorem 1](https://annals.math.princeton.edu/1968/88-3/p05)

In particular suppose the \(c_i\) are pairwise coprime positive integers. For each \(i\) take the gcd of 6 and the valuations \(v_\ell(c_i)\) at the rational primes \(\ell>3\) dividing \(c_i\), using 6 if there are none. If all three gcds are one, **every rational elliptic isogeny factor occurs once**. To see this, take the lcm of (1) over the primes of each coefficient. The resulting order on axis \(i\) is \(6/\gcd(6,w_i)\), since the valuations generate the unit ideal modulo six. Up to the indicated permutations the ten ordered triples and their orders are
\[
\begin{array}{c|c|c}
 w &\text{orders on the three axes}&\text{number of orderings}\\\hline
 (4,1,1)&(3,6,6)&3\\
 (3,2,1)&(2,3,6)&6\\
 (2,2,2)&(3,3,3)&1 .
\end{array}
\]
Every ordered profile is different. This proves pairwise nonisogeny of all ten factors. More generally, any repeated pair must agree in (1) at *every* prime \(\ell>3\). One necessary condition is a term whose valuations at those primes are all even or all divisible by three. Agreement of the inertia orders alone does not construct an isogeny.

At the seed the global sixth-power-free coefficients are \((2q,13^5,5^5)\), and \((2:1:5)\) is the point on \(C\). At the fixed rational primes \((q,13,5)\) the respective coefficient valuations are \((1,5,5)\), all prime to six. Thus these three primes already give the ten distinct ordered profiles in the table. For any elliptic \(D/\mathbb Q\), differentiation at zero embeds \(\operatorname{End}_{\mathbb Q}^0(D)\) into \(\mathbb Q\) because every nonzero endomorphism is separable and has nonzero derivative. Hence this algebra equals \(\mathbb Q\). Every nonzero homomorphism between elliptic curves is an isogeny. Thus a target isogenous over \(\mathbb Q\) to one displayed factor has Hom rank one, and every other target has Hom rank zero. Choosing the given rational point as origin for the Abel–Jacobi map identifies this Hom group with rational maps \(C\to D\) modulo the constants \(D(\mathbb Q)\). The calculation therefore covers maps from the full curve. [Seed and all 36 characters](../scripts/verify_diagonal_sextic.py)

## Consequence for the height proposal

An extra coefficient symmetry can supply two maps. For example, when \(c_1=c_2\), the rational involution exchanging the summands identifies \(D_{(4,1,1)}\) with \(D_{(1,4,1)}\). Their two projections are independent by orthogonality. For pairwise coprime coefficients this symmetry requires \(c_1=c_2=1\). To obtain a height bound by Dem’janenko–Manin one still needs the target's rational Mordell–Weil rank strictly below the number of independent maps and effective height comparisons for those maps. Even one map to a certified rank-zero factor could still help at fixed coefficients. The seed calculation determines multiplicities and leaves the Mordell–Weil ranks open. [Flynn–Wetherell, §1](https://people.maths.ox.ac.uk/flynn/arts/art17.pdf#page=2)

For a genuine primitive equality take \(c_i\) from the valuations of its actual terms modulo six. This uses no restriction on their labels, multiplicities, or which term is even. Conversely, at a rational point take primitive integral coordinates, form \(T_i=c_i|X_i|^6\), and require all three \(T_i>1\), coprime terms, and \(e_i\mid v_\ell(c_i)+6v_\ell(|X_i|)\) for every prime and every original reduced label \(e_i\) on term \(i\). The seed satisfies the coefficient identity, primitivity and both odd powers. Its even term fails the global power condition at \(q\). Thus the coefficient identity, primitivity and the two odd powers do not guarantee two independent maps to a common elliptic curve. Whether the additional even power in an actual counterexample forces a repeated factor remains open, as does the height bound for unrestricted coefficients.

The marked point supplies an independent rank lower bound. Each of the ten elliptic factors has positive rational rank whenever the coefficients come from a primitive positive sum with both summands greater than one, including the seed above. [Ten projected points and the exceptional sums](SexticPointProjections.md)
