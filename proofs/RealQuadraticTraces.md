# Real quadratic traces at the smallest dyadic coordinates

Let $A^r+B^p=H$ be a primitive positive integer equality with $H$ even, $A,B>1$, and $p$ an odd prime. Write $A^r=Fx^2$, $B^p=Gy^2$ and $H=WZ^2$ with $F,G,W$ squarefree. The two left bases are odd and $\gcd(FG,H)=1$. In the statements about varying pairs of squarefree parts, $r,p$ are distinct odd primes, so $F,G$ are also the squarefree parts of $A,B$.

**Dyadic exclusion.** For **every** odd squarefree $F>1$ and odd prime $p$, one can effectively find a squarefree integer $M(F,p)$, coprime to $2Fp$, such that
\[
                    (F a^2)^r+B^p=2^n,\qquad M(F,p)\mid B                 \tag{1}
\]
has no primitive positive solution for any odd $r\ge3$ and any $n\ge3$. Its prime factors may all exceed any prescribed bound. In particular this eliminates every pair of squarefree parts $F,G$ with $M(F,p)\mid G$, for all square factors on both sides. The intrinsic test below uses the primes of the actual bases and often needs fewer primes than this simultaneous certificate for both parities of $n$.

These exclusions reach actual balanced **index-one** representations at $n=2+2^j$, $\gcd(n,rp)=1$. One coordinate can already be the required $r$-th power and the other a $p$-th power over every $\mathbb Q_\ell$ used to exclude it. Its integer factorization must then have a wrong multiplicity at a different prime. For example, with $F=5,p=7$ one can take $M=631$, for every odd $r$ and both parities. The proof for varying $F,p$ is below.

## The common trace and its two possible outcomes

Assume $WF>1$. In $K=\mathbb Q(\sqrt{WF})$ let $h=(p-1)/2$ and put
\[
      \gamma=WZ+x\sqrt{WF},\qquad \xi=W^h\gamma,\qquad N(\xi)=(WB)^p .
\]
Both conjugates are positive. At $\ell\mid B$ the trace $2W^{h+1}Z$ is a unit. The prime splits, and exactly one prime above it divides $\xi$, with valuation $p v_\ell(B)$. At $\ell\mid W$ the unique prime is ramified, also at 2 if $2\mid W$. With integer-normalized valuation, $WZ$ has valuation at least two and $x\sqrt{WF}$ has valuation one. Thus $v_{\mathfrak l}(\xi)=p$. The norm accounts for every other prime. In particular $[\xi]$ belongs to the finite vector space
\[
 V_p(K)=\{z\in K^\times:v_{\mathfrak l}(z)\equiv0\bmod p
                    \text{ for every finite }\mathfrak l\}/K^{\times p}.
\]
The map $(z)=I^p\mapsto[I]$ has image $\mathrm{Cl}(K)[p]$ and kernel $\mathcal O_K^\times/\mathcal O_K^{\times p}$. The latter has dimension one. Conjugation inverts every class in $V_p(K)$ because its rational norm is a signed $p$-th power. This retains the possible nonprincipal ideals and the real unit.

If $[\xi]=0$, take $\eta^p=\xi$ in $K$. The root is integral and totally positive. At every prime of $W$ it has valuation one, hence $W\mid\operatorname{Tr}\eta$. Put $\alpha=\eta/\sqrt W$, $\beta=\bar\eta/\sqrt W$, and $L=\operatorname{Tr}\eta/W$. Then
\[
  \alpha\beta=B,\qquad \alpha+\beta=\sqrt W L,\qquad
  \alpha^p+\beta^p=2\sqrt H,\qquad
  LV_p=2Z,\quad V_p=\frac{\alpha^p+\beta^p}{\alpha+\beta}.                 \tag{2}
\]
Here $L,V_p$ are positive integers. The odd trace quotient is an integer polynomial in $(\alpha+\beta)^2=WL^2$ and $\alpha\beta=B$. Two bounds on it are
\[
               V_p\ge B^{(p-1)/2},\qquad V_p\ge H^{(p-1)/(2p)}.             \tag{3}
\]
For the first, subtract $(\alpha\beta)^h(\alpha+\beta)$ from the numerator to obtain $(\alpha^h-\beta^h)(\alpha^{h+1}-\beta^{h+1})\ge0$. For the second, the power mean gives $(\alpha+\beta)/2\le H^{1/(2p)}$.

For $H=2^n$ we have $W\le2$ and $L\ge2\sqrt{B/W}>1$. Thus $L$ is an even divisor of $2Z$. The polynomial in (2) at $WL^2=0$ equals $p(-B)^h$, so $V_p$ is odd. By (3) it exceeds one. This contradicts $LV_p=2Z$. **The actual $\xi$ is a nonzero class**, including for $p=3$, independent of the coordinate index or balance. If $WF=1$, the two positive rational factors $Z\pm x$ are coprime odd integers and their product is $B^p$. Both are $p$-th powers, and (2) gives the same dyadic contradiction directly.

The opposite real factor is $\gamma'=WZ+y\sqrt{WG}$. In the compositum the common trace gives the identity
\[
              2\gamma\gamma'=(WZ+x\sqrt{WF}+y\sqrt{WG})^2.
\]
It follows from $WFx^2+WGy^2=(WZ)^2$. It holds even for integer coordinates without the two prescribed outside powers. The obstruction in (2) uses the odd-power ideal, the positive roots and the prime factors of the common trace.


## The prime ideals in the two real fields

There is also a joint restriction when both real fields have degree two. Fix $A,B,F,G,W$ with $G>1$. Consider all pairs of totally positive factors with the ideal shapes and norms of $\gamma,\gamma'$ that satisfy the common square identity **in square classes**. At each $\ell\mid G$, label the two primes of $K$ in any fixed order. Once the oriented ideals at **all** primes of $A$ in $K'=\mathbb Q(\sqrt{WG})$ are specified, **at most four vectors of choices at the primes of $G$ in $K$ can occur**. This accounts for every unit and does not require the oriented ideals to be principal individually. For an equality the chosen reduction of $\sqrt{WF}$ at $\ell\mid G$ must equal $-WZ/x\bmod\ell$.

To see the four possibilities, compare two eligible pairs in $D=\mathbb Q(\sqrt{WF},\sqrt{WG})$. Their first-factor ratio $\delta$ has norm one and is totally positive. Write $z=1+\delta$. Then $\delta=z/\bar z$ and $[\delta]=[N z]$ modulo squares in $D$. At $\ell\mid G$ the sum of the two valuations of $z$ has the same parity as their difference. Switching changes the valuation of the factor by $p v_\ell(B)$, which is odd, so the parity of $v_\ell(N z)$ is precisely the change of orientation. The second-factor ratio is a totally positive unit because its entire ideal is fixed. Choose a generator $\varepsilon$ of the totally positive units of $K'$. Its square class is represented by $N(1+\varepsilon)=2+\operatorname{Tr}\varepsilon$. Thus the two rational norm classes must have square product in $D$. The rational classes becoming squares in $D$ are spanned by $WF$ and $WG$, from its quadratic subfields. Restricted to the primes of $G$, their valuation vectors are zero and the all-ones vector. Relative to one eligible pair, every change vector therefore belongs to
\[
  \left\langle \mathbf1,
       \big(v_\ell(2+\operatorname{Tr}\varepsilon)\bmod2\big)_{\ell\mid G}
  \right\rangle_{\mathbb F_2}.
\]
The argument still applies if primes of even multiplicity in $B$ change orientation. Interchanging the fields gives the opposite restriction.

Separate norm equations can admit more choices. For any odd squarefree $F>1$, choose three distinct odd primes split principally in $\mathbb Q(\sqrt F)$, using primes split completely in its Hilbert class field. At a large dyadic $Z$, choose an odd $a$ with $0<F a^2<Z^2$ and $v_\ell(Z^2-Fa^2)=1$ at these primes, by simple-root lifting and CRT. Put $A=Fa^2$ and $B=Z^2-A$. The two factors $(Z+\sqrt A)^p$ and $(Z+\sqrt B)^r$ have the specified individual norms, are coprime to their conjugates and satisfy the common square-class condition for odd $r,p$. For each chosen prime, let $\pi$ generate the prime dividing $Z+\sqrt A$. Multiplying the first factor by $(\operatorname{sgn}(N\pi)\bar\pi/\pi)^p$ flips just that orientation and preserves integrality, positivity and norm. The eight independent choices solve the separate ideal conditions. At most four satisfy the joint condition under any unit twists, and the original choice passes. The checker constructs all eight positive primitive factors at $F=3$, $Z=2^{33}$ and the primes $61,5147,19813$. These norm data leave open the required common trace after raising to the two powers. [Hilbert class fields](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=172)

## Testing all possible ideal and unit classes

At every prime above $\ell\mid A$ with $\ell\ne p$, $\xi$ reduces to $W^{h+1}Z$. Its square is $W^p H\equiv (WB)^p\bmod\ell$. Squaring is injective on the residue group modulo $p$-th powers, so the unit itself is a $p$-th power there. Hensel lifting makes $[\xi]$ locally zero. At $\ell\mid B$, $\ell\ne p$, the *unit* conjugate reduces to $2W^{h+1}Z$, whose square reduces to $4W^pH$ and has local class $[4H]$. The other conjugate has inverse class. Consequently $[\xi]$ vanishes at both primes when $4H$ is a $p$-th-power residue modulo $\ell$. At $p\mid B$ the split unit factor agrees with $2W^{h+1}Z$ modulo $p^{p v_p(B)}$, since the other factor has that valuation. Here the corresponding test requires $4H$ to be a $p$-th power modulo $p^2$, the criterion on rational $p$-adic units. We may omit $p$ from the localization.

Localize $V_p(K)$ at the indicated actual primes of $A,B$. On a dyadic equality this map must have a **nonzero kernel**. For arbitrary $H$, injectivity forces (2)–(3). The conclusion is symmetric upon interchanging $(A,r,F)$ and $(B,p,G)$ when $r$ is an odd prime.

Here is why the dyadic exclusion (1) is nonempty for *every* $F,p$, with all ideal classes accounted for. For each $W=1,2$ take $K=\mathbb Q(\sqrt{WF})$. Start with an abelian number field $T/\mathbb Q$ containing $K,\mu_p$. The map $K^\times/K^{\times p}\to T^\times/T^{\times p}$ is injective. Indeed, a nonpower stays a nonpower over $K(\mu_p)$ by the norm, so adjoining a root there has degree $p$ by Kummer theory. Over $K$ its real $p$-th root then generates a nonnormal degree-$p$ field, which cannot be contained in the abelian extension $T/K$.

Adjoin $2^{1/p}$ to $T$. The map stays injective on $V_p(K)$ because Kummer theory kills only the line of $[2]$ and the valuations of 2 in $K$ are 1 or 2. More generally one may adjoin $p$-th roots of any finite set of rational numbers. A rational product whose valuations in $K$ are multiples of $p$ is already a rational $p$-th power, since all ramification indices are 1 or 2 and $p$ is odd. One may also enlarge the resulting field by a Galois extension of degree prime to $p$, using the norm again. Denote the resulting base field by $E$, chosen Galois over $\mathbb Q$.

Now $\operatorname{Gal}(E(\sqrt[p]{V_p(K)})/E)$ is the full dual $\operatorname{Hom}(V_p(K),\mu_p)$. The composite extension over $\mathbb Q$ is Galois because the two automorphisms of $K/\mathbb Q$ preserve $V_p(K)$ and $E/\mathbb Q$ is Galois. For each member of a dual basis, Chebotarev gives a distinct rational prime $\ell$ splitting in $E$ and a prime above it with exactly this Frobenius. Avoid $2Fp$ and the supports of the finitely many representatives. The primes can be found by computing units and the class group, then testing split primes by residue powering. If they all divide $B$, the unit-conjugate computation forces $[\xi]$ to pair trivially with the entire basis, since 2 and hence $4H$ are $p$-th powers there. Either choice of the prime above $\ell$ gives the same vanishing. This contradicts dyadic nonvanishing. Taking the union of the prime sets for both $W$ proves (1). The size of the certificate and its prime divisors depend on the field and on $p$. [Kummer pairing](https://kskedlaya.org/cft/root-1-2.html) · [Milne, Chebotarev density theorem V.3.23](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=173)

### Balanced controls and an exact certificate

Fix distinct odd primes $r,p$ and any odd squarefree $F>1$. Choose the witnesses for both parities to split in $\mathbb Q(\sqrt F)$. A single such $M$ admits the following controls for every prime $r$ larger than its prime divisors, since $r$-th powering permutes their residue units and $2^n$ is a square. To obtain the controls for any prescribed $r\ne p$, also include $\mu_{2r}$ in $T$, adjoin $2^{1/(2r)}$ by an extension of degree dividing $2r$, and avoid $\ell=r$. The resulting exclusion still applies to every odd $r$. For $j\equiv1\bmod\operatorname{ord}_{rp}(2)$ put $n=2+2^j$, so $\gcd(n,rp)=1$. At each $\ell\mid M$, $F$ is a square. In the refined construction 2 is a $2r$-th power. In either construction $(F a^2)^r\equiv2^n\bmod\ell$ has a unit root with nonzero derivative in $a$. Lift it to solve
\[
                  (F a^2)^r\equiv 2^n-\ell^p\bmod\ell^{p+1}.
\]
Choose odd $a$ in the resulting progression just above the value making $(F a^2)^r=2^{n-1}$. Its step is independent of $j$. The two positive shares of $X=(Fa^2)^r$ and $Y=2^n-X$ tend to $1/2$. Both are nonsquares, since $\ell$ has odd valuation $p$ in $Y$. Their index is one because it is an odd divisor of $n-2=2^j$. At **every** witness, $Y/\ell^p\equiv1\bmod\ell$, so $Y$ is a genuine local $p$-th power. Yet (1) implies $Y$ has a prime **outside $M$** whose valuation is indivisible by $p$. Indeed if $Y=B^p$, every $\ell\mid M$ divides $B$. No factorization of $Y$ is needed. Choosing fresh witness primes gives unbounded $G=\operatorname{sf}(Y)$ as well as unbounded allowable $F,r,p$. When $r,p\ge5$, $p>2r+1$ and $F$ is prime to $rp$, one can also keep $rp$ prime to $AY$. At either prime choose a unit $a$ avoiding $Y=0$, possible since $a^{2r}$ is nonconstant on the units. [Index and its hypotheses](DyadicCoordinateIndex.md)

For $F=5,p=7$, the fields for even and odd $n$ have radicands 5 and 10. The first has class number one by the Minkowski bound. For discriminant 40 every class has an ideal of norm at most $\sqrt{10}$. The ramified prime over 2 squares to $(2)$, and $N(2+\sqrt{10})=-6$ identifies one class over 3 with its inverse at 2. Hence neither class group contributes 7-torsion. The units $(1+\sqrt5)/2$ and $3+\sqrt{10}$ have norm $-1$. At 631 choose the roots $219,237$ respectively. The units reduce to $110,240$, whose 90th powers are $427,21$. The 90th power of 2 is 1. Since $631-1=7\cdot90$, each unit detects the whole one-dimensional space. Thus $631\mid B$ excludes (1) for this $F,p$ at every $n$. The checker gives an index-one middle-third control at $r=11$, $n=2050$. Its $Y$ is a seventh power locally at both 631 and 7 and $\gcd(77,AY)=1$. [Minkowski bound](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Exact certificate](../scripts/verify_real_quadratic_traces.py)

## Varying even right bases

For $p\ge5$ define $Z_p$ to be the full part of $Z$ at odd primes $\ell\nmid pWF$ satisfying $p\mid \ell-(WF/\ell)$, where the symbol is the Legendre symbol. If $[\xi]=0$, then
\[
       V_p\mid p Z_p,\qquad Z_p\ge H^{(p-1)/(2p)}/p.                       \tag{4}
\]
Indeed a prime of $V_p$ is prime to $B$. Write $S=WL^2$. The odd trace polynomial is
\[
  V_p=\sum_{i=0}^{h}(-1)^i
        \frac{p}{p-i}\binom{p-i}{i}B^i S^{h-i}.
\]
This follows from the power-sum recurrence. Its intermediate coefficients are multiples of $p$ and its terminal coefficient is $(-1)^h p$. Thus at a prime of $S$ only $p$ can divide $V_p$, and then with valuation one since $h\ge2$ and $p\nmid B$. If $p\nmid S$, $V_p\equiv S^h\bmod p$. At any remaining prime $\ell\mid V_p$, $\eta,\bar\eta$ are units and $-\eta/\bar\eta$ has exact order $p$ in the residue field. Its $p$-th power is one by (2), and order one would give $\ell\mid S$. Such a prime cannot be 2 since its residue field has at most four elements. It is prime to $F$ by $V_p\mid2Z$. At a split prime the order divides $\ell-1$, and at an inert prime it divides $\ell+1$ by conjugation. This proves (4), including the single possible factor $p$.

If both localizations are injective, use $Z_r$ from the other ordering. Both $Z_p,Z_r$ divide the **same** $Z$, hence
\[
  \gcd(Z_p,Z_r)\ \ge\ \frac{Z_p Z_r}{Z}
       \ \ge\ \frac{\sqrt W}{pr}\,H^{(1-1/p-1/r)/2}\qquad(p,r\ge5).         \tag{5}
\]
This requires an actual common divisor with both residue properties, at every relative size of the summands. It applies independently of the power content of $H/4$.

In particular, if every odd prime of $H$ has odd valuation, $Z_p=1$. Then $[\xi]$ must be nonzero since $V_p\ge B^h\ge3^h>p$. For every even $C$ with squarefree odd part greater than one and every odd $u\ge3$, this applies to $H=C^u$. The odd valuations of $H$ equal $u$ at its odd prime divisors, and $\gcd(u,u v_2(C)-2)=1$, so $H/4$ has no common power exponent above one. For any $F$ coprime to $C$ and any $p\ge5$, the witness construction with $W=\operatorname{sf}(C)$ and $2^{1/p},C^{1/p}$ supplies exclusions for all these $u$ at once. Both the right support and the left fields can vary. Even multiplicities in the odd part admit the primes counted in (4)–(5). A fourth power on the left uses $F=1$ and the other odd exponent, with the rational-factor case above when $W=1$.

**Remaining implication.** A dyadic solution would have to avoid the injectivity test in both real fields. Chebotarev supplies possible witnesses, while their divisibility in the actual bases remains open. If $p$ exceeds $\ell+1$ for every $\ell\mid AB$, all the odd-order localizations at those primes give zero on the entire virtual-unit space. Unit residues in degree at most two have order dividing $\ell^2-1$, and all the valuations are multiples of $p$. A real quadratic field still supplies its unit line. The joint square-class test can reject orientations, but it leaves a compatible choice in the norm construction above. No height bound follows for all surviving pairs. At prime coordinate index $t$, the case $t\nmid ST$ yields a smaller unweighted equality. The case $t\mid S$ gives $t^{r-2}s^r+b^p=2^{d+2}$, and likewise for $t\mid T$. Neither balance nor coprimality of the new right exponent follows. The exclusions here use the original equality directly. [Prime-index descent](DyadicCoordinateIndex.md#consequences-for-an-actual-equality)

The ideal, unit, splitting and field arguments are written proofs. Lean checks the normalized norm, the common square, both real inequalities, the divisor overlap, dyadic divisibility and the split-prime certificate. [Lean lemmas](../lean/ThreePowers.lean)
