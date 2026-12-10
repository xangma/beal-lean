# No real isogeny for the direct companion curve

Let \(X>Y>1\) be coprime, \(H=X+Y,\ g=X-Y\). Choose \((T,S)=(X,Y)\) or \((H,g)\). **If \(H\ge 2^{15}\), each direct signed auxiliary elliptic curve is geometrically nonisogenous to its complex conjugate.** The distinguishing prime is a divisor of this very \(T\). Consequently no sign, twist or finite extension gives an isogeny to an elliptic curve defined over a totally real number field.

This theorem on ordinary sums covers every primitive Beal equality at every height. The three independently supplied nonunit powers enter through the known height floor \(H\ge2^{80}\). The replay also discharges the much smaller interval \(H<2^{15}\) independently, by forming the entire set of nonunit integer powers of exponent at least three below \(2^{15}\) and testing coprime sums. Neither part uses minimality or the rank of the gap curve. [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Height floor for these reduced exponents](FullConjecture.md#a-height-estimate-that-would-suffice) · [Exact replay](../scripts/verify_direct_companion_isogeny.gp)

## The curve and its conjugate at the same place

Write \(t=T/S>1\), and fix the embedding into \(\mathbb C\). Up to common scaling the original three squared roots are \(S,S+T,S-T\). Divide the signed roots by the first. Up to geometric isomorphism the auxiliary curve has model
\[
 F_{u,v}:\ y^2=(x-1)(x-u)(x-v),\qquad
 u=\pm\sqrt{1+t},\quad v=\pm\sqrt{1-t}.
\]
Scaling the roots permits a quadratic twist. Overall negation gives the same geometric curve and leaves four relative sign choices. The field \(K=\mathbb Q(u,v)\) is biquadratic when \(u\) is irrational, since \(\mathbb Q(u)\) is real and \(v^2<0\). The four choices then form one Galois orbit of signed pairs. When \(u\) is rational, \(K\) is imaginary quadratic with two sign orbits distinguished by \(u\). Complex conjugation always fixes \(u\) and takes \(v\) to \(-v\). [Direct chart and original scaling](CompanionGapDenominators.md#which-signed-cubics-have-real-models)

Put \(a=u-1,\ b=v-1\). The translated cubic has
\[
 j=2^8\frac{(a^2-ab+b^2)^3}{a^2 b^2(a-b)^2}.
\]
An integral \(j\) characterizes potentially good reduction, including in residue characteristic two. Isogenous curves over a local field have isomorphic rational Tate modules at any auxiliary prime different from the residue characteristic. Thus a place with one integral \(j\) and one pole excludes every geometric isogeny. The distinction persists over a finite extension defining the proposed isogeny and giving the first curve good reduction. If \(F_{u,v}\) were isogenous to a curve defined over a totally real field, complex conjugation would fix that curve. Composing the isogeny with the dual of its conjugate would then give \(F_{u,v}\sim F_{u,-v}\). [Serre–Tate, Theorem 1](https://annals.math.princeton.edu/1968/88-3/p05) · [Silverman, VII.5.5 and VII.7.2](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=213)

## All odd divisors of the designated term

Let \(\ell\mid T\) be odd. We have \(\gcd(X,Y)=1\) and \(\gcd(H,g)=\gcd(H,2Y)=\gcd(H,2)\), so \(S\) is a unit. Both \(1+t\) and \(1-t\) are squares in \(\mathbb Q_\ell\) by Hensel lifting at 1. Thus \(\ell\) splits completely in \(K\), even if it divides \(N=\operatorname{sf}(XYHg)\). At any one place, write \(d=v_\ell(T)>0\). Two of \(1,u,v\) with the same reduction have difference of valuation exactly \(d\), since their sum is a unit and their squared values differ by \(\pm t\) or \(\pm2t\). Opposite reductions give unit differences.

* If \(u\equiv1\bmod\ell\), exactly one of \(v,-v\) also reduces to 1. On that curve all three differences have depth \(d\). Dividing the differences by \(\ell^d\) gives an integral \(j\). On its conjugate exactly one difference has depth \(d\) and the other two are units, giving \(v_\ell(j)=-2d\).
* If \(u\equiv-1\bmod\ell\), both curves have a single collision and \(v_\ell(j)=-2d\) for each.

For irrational \(u\), the two embeddings of its real quadratic field in \(\mathbb Q_\ell\) give both reductions. Either extends to \(K\). Hence **every odd divisor of \(T\)** distinguishes the conjugates at some place for every geometric sign choice. For rational \(u=\sigma m/n\), \(m,n>0\) coprime and \(\sigma=\pm1\), the odd test succeeds exactly at odd divisors of \(|\sigma m-n|\). Each divides \(T\), as the following factorization shows. At the other odd divisors of \(T\) the two pole depths agree.

## The rational square and the dyadic place

Suppose \((S+T)/S=m^2/n^2\). Reducing this fraction with \(c=\gcd(S,T)\) gives
\[
 S=cn^2,\quad S+T=cm^2,\quad T=c(m-n)(m+n).
\]
The middle column follows from the chart and coprimality. The last column imposes the three original whole powers.

| Placement | Primitive integers forced by the rational square | Original power constraints |
|---|---|---|
| \(T=X\) | \(c=1,\ H=m^2,\ Y=n^2,\ X=m^2-n^2\) | Both \(m,n\) are nonunit proper powers. The difference is the full designated power. |
| \(T=H\) odd | \(c=1,\ g=n^2,\ X=m^2/2,\ H=m^2-n^2\) | \(m\) is even and \(n\) odd. Since \(\operatorname{sf}(X)=2\), its label \(r\) is odd and \(m=2^{(r+1)/2}w^r\) for an integer \(w>0\). Also \(Y=m^2/2-n^2\) is its own nonunit power. |
| \(T=H\) even | \(c=2,\ g=2n^2,\ X=m^2,\ H=2(m^2-n^2)\) | \(m,n\) are odd, \(m\) is a nonunit proper power, and \(Y=m^2-2n^2\equiv7\bmod8\) must have an odd label. Here \(8\mid H\) gives \(v_2(g)=1\). |

For an ordinary coprime sum with even \(H\), \(m\) is odd and \(n\) can be even. Then \(m-n\) and \(m+n\) are both odd, so the size bound below gives a distinguishing odd prime for each sign. In the three-power case \(8\mid H=2(m^2-n^2)\) forces \(n\) odd. The square root of a squared nonunit Beal term retains its odd label, or is itself a square for label four. The gap carries no prescribed power. These constraints allow both signs of \(u\).

In either chart \(m^2>H/2\) and \(m^2>2n^2\), by \(X>Y\) and \(T>S\). Hence \(4n<3m\), and when \(H\ge2^{15}\) both \(m-n,m+n\) exceed \(m/4>32\). For odd \(T\), both factors are odd, so each sign has an odd distinguishing prime. If the given sign has none, \(|\sigma m-n|=2^j\) with \(j\ge6\). Now \(m,n\) are odd and the other factor has dyadic depth exactly one. As it also exceeds 32, it has an odd divisor. At 2 the *same signed* \(u\) satisfies
\[
 u\equiv1\bmod4,\qquad d=v_2(t)=j+1\ge7 .
\]
In particular 2 divides the designated \(T\).

Whenever \(d\ge7\), both radicands are \(1\bmod8\) and \(K\) splits completely at 2. Fix a place with \(u\equiv1\bmod4\). Of \(v,-v\) exactly one is \(1\bmod4\). In that choice the three differences have depths \(d-1,d-1,d\), from their squared differences and sums of depth one. In the conjugate choice the depths are \(d-1,1,1\). In each case divide \(a,b\) by their common power of two in the formula for \(j\). The numerator factor \(a^2-ab+b^2\) after division is odd. The two \(j\)-valuations are therefore
\[
             8-2=6,\qquad 8-2(d-2)=12-2d<0 .
\]
This distinguishes the curves when the rational signed numerator is a power of two. It also handles the last irrational case, when \(T\) has no odd divisor. Indeed \(T\) is then a power of two and \(T\ge X>H/2\), while \(v_2(S)\le1\) since \(\gcd(T,S)\mid2\). Thus \(d\ge7\), and one can choose a place with the specified irrational \(u\equiv1\bmod4\) by changing its embedding. This completes the geometric proof. In particular the obstruction requires neither a prescribed odd divisor nor a new denominator.

## What the comparison says modulo an original exponent

For the exponent application \(T=b_0^e\) has an odd \(q\mid\operatorname{sf}(T)\). The equality puts \(q\) on \(N\), and \(v_q(T)=e\,v_q(b_0)\) is odd, so its reduced label \(e\) is an odd prime. At an odd distinguishing \(\ell\ne e\), the multiplicative pole order \(2v_\ell(T)\) is a multiple of \(e\). Hence this pole alone supplies no element of inertia of order \(e\).

There is a conditional trace bound for the **two conjugate models** over \(K\). If their \(e\)-torsion semisimplifications agree over \(K\), then \(e\le(1+\sqrt{\ell})^2\) at any odd distinguishing prime \(\ell\). For \(\ell=e\) the inequality is immediate. Otherwise pass locally from \(K_{\mathfrak l}=\mathbb Q_\ell\) to \(\mathbb Q_\ell(\sqrt{\ell})\), with unchanged residue field. On the aligned curve shift the first root to zero and divide the abscissa by \(\ell^d\) and ordinate by \((\sqrt{\ell})^{3d}\). This gives unit discriminant. The mixed curve has multiplicative reduction, possibly nonsplit. Quadratic twists defined over \(K\) give the same two types here, since a local twisting class becomes a unit modulo squares in this extension. Frobenius traces must agree modulo \(e\). One is an integer of absolute value at most \(2\sqrt\ell\) and the other is \(\pm(\ell+1)\) by the Tate representation. Their nonzero difference proves the bound. Over a further field of residue degree \(f\) the corresponding comparison uses \(\ell^f\). In particular a supplied \(q\) bounds an exponent **conditional on this congruence** if \(u\) is irrational or \(q\mid|\sigma m-n|\).

At the distinguishing dyadic place write \(d=v_2(T)-v_2(S)\). For \(e\ge5\) prime, the pole has depth \(2d-12\), indivisible by \(e\) unless \(e\mid 12+2v_2(S)\). The latter integer is 12 on \(T=X\) and 14 on \(T=H\), since in this calculation \(T\) is even with high dyadic depth. Except for \(e=7\) on the height chart, the multiplicative side has inertia of order divisible by \(e\) and the potentially good side has inertia order dividing 24. This distinguishes the full residual modules over \(K\) and under local extensions with ramification prime to \(e\). Local semisimplification can discard a unipotent action. [Freitas–Siksek, Lemma 3.4](https://arxiv.org/pdf/1307.3162#page=10)

No identification of these global residual modules follows from the construction. The squarefree part of \(T\) supplies no bounded odd comparison prime when it is 1 or 2. The geometric theorem applies in both cases. Other congruences and the known real auxiliary curves with a second pole retain their previous scope. A companion-exponent bound at fixed \(N\) and exclusion of an individual Beal equality remain open. [Existing two-pole exponent theorem](CompanionGapDenominators.md#effective-cutoff-and-outstanding-case)

## Verification

PARI computes the \(j\)-invariants and their ideal valuations exactly on the two charts of \(5^7+52947=2^{17}\). The missing whole power is certified by \(v_{37}(52947)=1\). Two further primitive sums put \(T=12^7\) first on \(X\) and then on \(H\), with \((m,n)=(6283,1909),(4235,139)\) respectively. One rational sign has two poles at every place over 3. At 2 its \(j\)-valuations are \(6,-16\) and \(6,-14\) respectively. In the first case both companions have maximal exponent two. In the second, \(X\) has maximal exponent two and \(Y\) has exponent one. The latter control also shows why \(e=7\) is exceptional in the dyadic inertia test. The verification includes all four relative signs, all places in the specified root fields and the complete small-height check. [Arithmetic replay](../scripts/verify_direct_companion_isogeny.gp) · [Four formal identities and inequalities](../lean/DirectCompanionIsogeny.lean)

From a built checkout of the pinned Mathlib environment, run

```sh
lake env lean DirectCompanionIsogeny.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_direct_companion_isogeny.gp")'
uv run --with-requirements research/requirements.txt python -B verify_research_records.py
```
