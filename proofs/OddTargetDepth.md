# Dyadic depth from the two odd targets

**Above depth six, the two cubic factors have the rational square classes of their respective targets at 2.** If none of the allowed pairs has these images, the even valuation is at most six. There are fixed coefficients for which a pair realized by one primitive integer sum passes at unbounded depths on the same 2-adic triple, with three distinct odd prime labels.

Write the absolute even term as \(E=au^3\) and the odd terms as \(O_i=b_iv_i^3=s_i z_i^2\), where \(a,b_i\) are positive cube-free and \(s_i\) are positive squarefree. The three term supports are disjoint in a primitive integer equality. Original reduced labels \(e_0,e_1,e_2\) on \(E,O_1,O_2\) are independently 4 or odd primes. This applies at every height. Isolate the positive target in each orientation as
\[
 O_i=\sigma_i E+\tau O_j,\qquad j\ne i,\qquad \sigma_2=-\tau\sigma_1 .
\]
Here \(\tau=-1\) when the even term is the total and \(\tau=1\) when it is a summand. Put \(K_j=\mathbb Q[\theta_j]/(\theta_j^3-a^2b_j)\) and \(\alpha_i=\sigma_i au+\tau\theta_jv_j\). Its norm is \(a^2s_i z_i^2\).

## Global classes for a squarefree target

Use maximal-order ideal valuations. If \(a=b_j=1\), use \(K_j=\mathbb Q\times\mathbb Q(\zeta_3)\) with \(\theta_j=(1,\zeta_3)\). Otherwise a prime of \(a^2b_j\) has valuation indivisible by three, so the algebra is a cubic field. In either case the primitive equation gives the following rules.

- At \(q\nmid3ab_j\) dividing \(O_i\), both companion coordinates are units. The cubic order is étale at \(q\). Precisely the degree-one prime with \(\theta_j\equiv-\sigma_i au/(\tau v_j)\bmod q\) divides \(\alpha_i\), with valuation \(v_q(s_i)+2v_q(z_i)\). This follows by reduction and the norm. Thus every \(q\mid s_i\) away from 3 contributes **one specified** odd prime-ideal valuation. If only the coefficients are known, allow each possible degree-one choice. Other primes above \(q\) have valuation zero. At \(q\nmid3ab_j O_i\) all valuations vanish.
- At \(q\mid ab_j\) the target is a unit by primitivity. The nonintegral valuation \(v_q(a^2b_j)/3\) of \(\theta_j\) forces total ramification. The unique valuation of \(\alpha_i\) is \(2v_q(a)\). This includes 2 and 3 when they divide the coefficients.
- At \(3\nmid ab_j\) let \(m=v_3(O_i)\). For \(m=0\) all valuations vanish. If \(m\ge2\), the signed rational root candidate \(-\sigma_i au/(\tau v_j)\) has cube congruent to \(a^2b_j\bmod9\), by the equation. Thus \(a^2b_j\equiv\pm1\bmod9\) is a cube in \(\mathbb Q_3\), and the algebra there is \(\mathbb Q_3\times\mathbb Q_3(\zeta_3)\). For the rational root \(\rho\), \(\sigma_i au+\tau\rho v_j\) is divisible by 3. Replacing \(\rho\) by \(\zeta_3\rho\) gives uniformizer valuation one, so the two valuations in the indicated order are \((m-1,1)\). In particular, for \(3\mid s_i\) only the quadratic prime has odd valuation. If a relaxed target has \(m=1\), the locally split case would make both valuations positive. The nonsplit polynomial translated by its residue root is Eisenstein at 3, and the sole valuation is one. An original power with label at least three cannot have \(m=1\).

These rules also apply componentwise in the split rational algebra. At 2 the odd target is a unit, so its factor has only the coefficient contribution above. For a chosen parity ideal \(J\), use all ideal classes \([I]^2=[J]^{-1}\), a generator of \(JI^2\), and all unit classes modulo squares, retaining norm class \([s_i]\). This finite calculation includes every possible \([\alpha_i]\) because the half ideal differs from its class representative by a principal ideal. Allow only parity choices compatible with the input, including the unique term occupied by 3 if prescribed. The witness below realizes both choices globally before localization. [Ideal-class construction](FourthPowerCovers.md#the-cubic-square-classes)

## The local criterion

Set \(d=v_2(E)\). In **each field factor** of \(K_j\otimes\mathbb Q_2\), normalize the valuation by \(v(2)=1\). Then
\[
 v\!\left(\frac{\sigma_i au}{\tau\theta_jv_j}\right)=\frac{d}{3}.
\]
This uses \(v(v_j)=0\) and \(3v(\theta_j)=2v_2(a)\). For \(d\ge7\), the correction to 1 in \(\alpha_i/(\tau\theta_jv_j)\) has valuation greater than two. Hensel's lemma makes that quotient square. Also \((\tau\theta_jv_j)^3=a^2\tau O_j\), and taking a cube preserves a square class. Finally \(O_i/(\tau O_j)=1+\sigma_i E/(\tau O_j)\) is square in \(\mathbb Q_2\). Consequently
\[
                  [\alpha_i]_2=[\tau O_j]_2=[s_i]_2.                \tag{1}
\]
Here \([s_i]_2\) denotes the image of the **same rational scalar in every local factor**. In particular, if no allowed pair of global classes localizes to \(([s_1]_2,[s_2]_2)\), a genuine equality satisfies \(v_2(E)\le6\) and hence \(e_0\le6\).

More precisely, fix the signs, labels and one allowed pair of global classes. For each \(d\ge7\) the simultaneous primitive 2-adic test is soluble exactly when the pair has the images (1) and
\[
 d\equiv v_2(a)\pmod3,\qquad e_0\mid d,\qquad
 S_2\cap\tau S_1\ne\varnothing ,
\]
where \(S_i\) consists of the odd residues modulo 16 congruent to \(s_i\bmod8\), restricted to \(1\bmod16\) if \(e_i=4\). Raising to an odd power permutes the 2-adic units. Unit squares are \(1\bmod8\), and unit fourth powers are \(1\bmod16\), as also follows by lifting \((1+4t)^2\) and \((1+4t)^4\). This proves necessity. For sufficiency use \(E=2^d\), select one odd \(O_1\) in a compatible residue and set \(O_2=\sigma_2 E+\tau O_1\). Integer representatives can be taken positive and greater than one in the required ordering. Both odd cube roots of \(O_i/b_i\), both square roots of \(O_i/s_i\), and the prescribed local power roots exist. The valuation congruence gives a common \(u\) with \(au^3=E\). Equation (1) gives both specified classes. These are local tests for fixed coefficients and labels compatible with the original integer presentations. In particular a genuine cube has cube-free part one and an odd fourth power has squarefree part one.

Thus **any passing depth above six gives unbounded passing depths** for the very same labels, signs and classes, by adding multiples of \(\operatorname{lcm}(3,e_0)\). For a least counterexample of depth at least seven, even its own pair of classes would have this property.

## A simultaneous control with three odd labels

Let \(q=378569\), a prime. The primitive positive sum
\[
             2^7q+13^5=5^{11}
\]
supplies both global classes. Take the even term as the summand, order the odd terms as displayed, and fix
\[
        (a,b_1,b_2,s_1,s_2)=(2q,169,25,13,5).
\]
These are the **actual integer coefficients of this sum**. Its cubic coordinates are \(u=4, v_1=13,v_2=125\). Both odd terms have their indicated global powers. The even term is a seventh power over \(\mathbb Q_2\) and has multiplicity one at \(q\), which prevents any global power of exponent above one. The coefficient \(a\) itself is compatible with a global seventh power, for example \(a^7=a(a^2)^3\).

For targets \(13^5\) and \(5^{11}\) take respectively
\[
             \delta_1=125\theta_2-4a,\qquad \delta_2=4a+13\theta_1.
\]
Their norms are \(a^2 13^5\) and \(a^2 5^{11}\). Each factor has valuation two at the unique primes over 2 and \(q\). The first has valuation five at the prime \((13,\theta_2-9)\) locally at 13, zero at the two other primes over 13. The second has valuation eleven at the prime \((5,\theta_1-1)\) locally at 5, zero at the degree-two prime over 5. All other ideal valuations vanish by the norms. In particular neither global class is represented by a rational scalar, since valuations of such a scalar agree across these unramified primes. By (1) their dyadic images are the required rational classes of 13 and 5. These units are nonsquares over the rationals at 2 and stay nonsquare in the odd-degree dyadic fields. [Exact PARI replay](../scripts/verify_odd_target_depth.gp) · [PARI local square test](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#nfislocalpower)

The same tuple and classes also admit a local seventh power at \(q\). Take \(E'=a^7\), retain \(O_1=13^5\), and set \(O'_2=O_1+E'\). The ratio \(O'_2/5^{11}\) lies in \(1+q\mathbb Z_q\), so it has square, cube and eleventh roots congruent to 1 there. Both factor classes at \(q\) stay equal to the seed classes. Indeed the correction to \(\tau\theta_jv_j\) has positive valuation \(v_q(E)/3\) for both even terms, and \(q\) is odd. At 3, 5 and 13 the seed itself gives all three original local powers since raising units to the seventh power is bijective at those places. These are checks at the coefficient primes and 3, with a common triple in each completion.

The unbounded lifts can even keep **both odd powers as ordinary integers**. Fix \(p\ge5\) prime and take any \(d\ge7\) with \(p\mid d,\ d\equiv1\bmod3\). Choose a positive integer \(t\) satisfying
\[
      5^{11}t^{66}\equiv13^5+2^d\pmod{2^{d+1}},\qquad
      t\equiv1\pmod{13q^2}.
\]
The required unit ratio is \(1\bmod8\), hence a square and a 66th power in \(\mathbb Z_2^\times\). The Chinese remainder theorem now gives \(t\). The odd terms \(13^5,(5t^6)^{11}\) retain their four coefficients over \(\mathbb Z\). Their positive difference \(E\) has depth exactly \(d\), is prime to both, and has \(v_q(E)=1\) because \(E\equiv2^7q\bmod q^2\). It has a local \(p\)-th root and \(E/a\) has a local cube root. Taking the same \(u\) in both orientations gives (1) with \([\delta_1],[\delta_2]\). Thus even with the fixed independent labels \((7,5,11)\), all depths \(7+21j\), \(j\ge0\), pass. The integer controls fail the global even power at the named prime. In the lifted family the even cube-free part is prescribed at 2, and only the seed is asserted to have exactly \(a\) globally. The replay takes \(d=28\) and checks both classes on that triple. Its 16-bit unit root lifts by Hensel, and (1) justifies using the lift for the square-class calculation.

All three labels can also vary in these integer controls. For any two primes \(e_1,e_2\ge5\) prime to \(6q(q-1)\), choose positive multiples \(m_i\) of \(e_i\) congruent to \(5,11\), respectively, modulo \(6q(q-1)\). Use \(13^{m_1},5^{m_2}t^{6e_2}\) in the same construction. The residues modulo six preserve all four odd-term coefficients, and Euler's theorem preserves the seed difference modulo \(q^2\) for \(t\equiv1\bmod 13q^2\). The dyadic unit image of the \(6e_2\)-th power map is again the unit squares. The prescribed labels on the odd terms are global, and all three labels may be chosen distinct. Neither odd term is a cube or fourth power, as its valuation at 13 or 5 is \(5\bmod6\).

The five coefficients of a genuine equality hold at **all** primes. In particular the two odd pairs determine two sixth-power-free coefficients by the valuation residues modulo two and three. Imposing these globally together with \(E=au^3\) gives a fixed signed equation of signature \((3,6,6)\), with coprime coordinates. Darmon–Granville gives finiteness for each such set of coefficients. That finiteness supplies no effective maximum here. The two localized norm tests do not enforce the even power at the other primes and give no ceiling for the displayed tuple. No primitive Beal equality is excluded on that tuple by the control. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)
