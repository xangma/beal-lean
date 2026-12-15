# Results catalogue · Part 4

[Catalogue](../../Results.md) · [Questions](../CLAIMS.md) · [Notation](../NOTATION.md) · [Verification](../REPRODUCE.md)

## Cube and square comparison for an odd target

For either odd non-fourth term $T=z^r$ with any actual prime label $r\ge5$, write its companions as $U=ax^3$, $V=by^2$ with $a$ cube-free and $b$ squarefree. Minimize $\max(5,P(a),P(b),t_5)$ over both orders to obtain $C_T$, with $t_5$ the least prime of $T$ above three. If absent set $C_T=\infty$. At every height
$$
 r\le F(\min(B_T,C_T)).
$$
Here $B_T$ is the [quartic parameter](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes). The [mixed proof](../../proofs/MixedOddTarget.md) gives a sharper bound via the dimension of a space of weight-two cusp forms when $C_T$ is finite. The curve retains 3 when it divides the target, so 3 cannot replace $t_5$. [Bound record](../../research/results/quartic.md#odd-target-bound-from-a-cube-and-a-square)

**Simultaneous consequence.** Let $L\ge5$ cover all primes in $D=\operatorname{sf}(XYH)$. If an odd term has least label above $F(L)$ and a prime in $[5,L]$, each companion has a prime above $L$ of multiplicity indivisible by three and one above $L$ of multiplicity indivisible by four. They may differ, with respective multiplicities $4$ or $8$ and $6$ modulo twelve. If both odd labels exceed the threshold, parity and coprimality supply at least one such target unless both odd terms are squares. Two such targets force both tests on all three terms. [Proof](../../proofs/MixedOddTarget.md#simultaneous-growth-on-the-two-odd-terms) · [Growth record](../../research/results/congruences.md#simultaneous-large-odd-labels-and-companion-prime-depths)

The [controls](../../proofs/MixedOddTarget.md#gain-and-limitation) show arbitrarily different costs and missing small trace primes on weakened inputs. Neither has three global higher powers. Unbounded coefficients and trace primes still prevent a uniform bound.

At `a7db2e4` replayed `lake env lean lean/MixedOddTarget.lean` (six algebraic and arithmetic sublemmas with standard axioms) and `python3 -B scripts/verify_mixed_odd_target.py` (4,096 depth masks, 4,096 two-target tests, residues and lifting inputs). The conductor, level lowering, trace norm and global implications are written proofs.

## Two large exponents in any placement

For each term $W$, take its least reduced exponent $e(W)$, its least prime divisor $\tau(W)$ above three (infinite if absent), and $m(W)=\min(P_3(W),P_4(W))$. Here $P_d$ takes the largest prime whose multiplicity is indivisible by $d$, or one if none. With $D=\operatorname{sf}(XYH)$, the [median estimate](../../proofs/MedianTarget.md#two-prime-medians) at every height is
$$
 \operatorname{med}e\le F(\max\{5,P(D),\operatorname{med}\tau,\operatorname{med}m\}).
$$
The [common multiplicity theorem](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) ensures that at least two terms have prime divisors above three. The equality supplies no known uniform bound on the two medians. [Median record](../../research/results/remainders.md#median-label-from-two-prime-medians)

For $L\ge\max(5,P(D))$, any term with $e>F(L)$ and a prime in $[5,L]$ forces $m>L$ on **each** companion. Thus if two labels exceed the threshold, either both terms miss the interval or at least two terms have both kinds of large primes. A divisor 3 alone forces only $P_4>L$ on each companion. For the [even target](../../proofs/MedianTarget.md#the-even-target), 2 retains projective inertia of order $r$ for a large prime label $r$, preventing its use as a removed trace prime. [Even-target record](../../research/results/remainders.md#even-target-bound-from-mixed-and-quartic-comparisons) · [Pair record](../../research/results/congruences.md#median-exponent-from-mixed-and-quartic-comparisons)

[Missing primes and descent](../../proofs/MedianTarget.md#missing-trace-primes) narrow the all-missing case at least height when $\operatorname{med}m\le L$ and two labels are large. Only $D=2$ with large labels on the even and odd summands survives those tests. The [controls](../../proofs/MedianTarget.md#what-the-absence-of-small-primes-tests) preserve exact addition or all three higher powers separately.

At `c2f5ca5` replayed `lake env lean lean/MedianTarget.lean` (six sublemmas) and `python3 -B scripts/verify_median_target.py` (256 quartic configurations at depths 17–24, both mixed signs and 8,192 abstract placements). The 540 surviving flag combinations do not assert integer realizations. The local field, modular and descent proofs are written.

## Finiteness with two controlled power remainders

For each fixed $L\ge5$ only finitely many primitive heights have $P(D)\le L$ and $\operatorname{med}m\le L$. Here $D=\operatorname{sf}(XYH)$ and $m(W)=\min(P_3(W),P_4(W))$. No bound on the median least prime above three is required. [Finiteness record](../../research/results/remainders.md#finiteness-from-the-median-of-cube-and-fourth-power-remainders)

**Whole fourth power.** With only $P(D)\le L$, a whole fourth power gives label 4 and a different term supplies an odd prime label $r\le F(L)$. An odd nonsquare companion supplies an odd prime of $D$ for the quartic comparison. With a second square, the [classification](../../proofs/FourthPowerAndSquare.md) forces an even cube. Thus the whole-fourth branch alone gives finitely many heights at fixed $D$. [Proof](../../proofs/RemainderMedian.md#a-whole-fourth-power-gives-two-bounded-labels) · [Record](../../research/results/remainders.md#two-bounded-labels-with-a-whole-fourth-power)

**Boundary case.** Outside $L$ every term is a square. Extracting cubes on one or both selected terms gives indices $(6,4,2)$ or $(6,6,2)$. For $(4,4,2)$ without a whole fourth power, an odd member of the selected pair has a prime through $L$ of multiplicity indivisible by four. The other member permits the quartic comparison, bounding an odd prime label $r$ on the first. Use $(2r,4,2)$ instead. The [finite list](../../proofs/RemainderMedian.md#a-finite-list-of-proper-equations) has coprime roots and reciprocal sums at most $11/12$, so [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) gives finiteness without an effective height cutoff.

At fixed $D$, as heights tend to infinity, eventually no whole fourth power occurs. Beyond each fixed prime cutoff at least two terms must each have a prime of multiplicity indivisible by three and one of multiplicity indivisible by four. These primes may differ and the pair of terms can vary. [Scope](../../proofs/RemainderMedian.md#consequences-for-unbounded-heights)

Replayed `lake env lean lean/RemainderMedian.lean` at `80e896d`. The [six lemmas](../../lean/RemainderMedian.lean) check prime selection, divisibility, coefficient depths, the reciprocal inequality, coprimality and ratio uniqueness. The case split and finiteness deduction are written proofs.

## One controlled power remainder

Fix $L\ge\max(5,P(D))$ and a term $I$ with $m(I)\le L$. Call its companions $U,V$. Use $d=4$ if $P_4(I)\le L$ and $d=6$ otherwise. The [one-term question](../../research/results/remainders.md#finiteness-from-one-cube-or-fourth-power-remainder) remains open.

**Finite branches.** For each fixed bound on the least reduced label of either companion there are only finitely many heights. A bounded odd prime divisor on either companion suffices for $d=4$, and a bounded prime above three suffices for $d=6$. After the whole-fourth case, a bounded odd label $r$ gives indices $(2r,d,2)$ with reciprocal sum at most $11/12$. The resulting finiteness is ineffective. [Proof](../../proofs/OneRemainder.md#when-a-companion-supplies-a-bound) · [Record](../../research/results/remainders.md#one-controlled-remainder-and-a-bounded-companion)

**Remaining equations.** If heights tend to infinity, both companion labels and both least eligible primes tend to infinity. After the finite branches, write $U=Ax^2,V=By^2,I=Cz^d$ with $U$ odd. Then $AB$ divides 2 for $d=4$ or 6 for $d=6$. The [reduction](../../proofs/OneRemainder.md#a-finite-list-of-pairs-of-binary-forms) gives at most $72(4^{2\pi(L)+1}+6^{2\pi(L)+1})$ pairs of binary forms for $x,y$ with $z$ the absolute value of a quadratic form. All three original powers must hold at the same coprime parameters. Neither individual form passes the fourth transvectant test for Klein forms. [Paired forms record](../../research/results/remainders.md#paired-binary-forms-for-one-controlled-remainder)

At $D=2$ the [controls](../../proofs/OneRemainder.md#a-control-for-missing-target-primes) preserve exact addition, a genuine higher power on $I$ and both local companion power tests at any prescribed finite set of primes. Each companion has maximal exponent two globally. [Control record](../../research/results/remainders.md#missing-trace-primes-with-one-controlled-remainder)

At `d065ede` replayed `lake env lean lean/OneRemainder.lean` (seven algebraic and arithmetic lemmas) and `python3 -B scripts/verify_one_remainder.py` (24 signed allocations and 22 quadratic bases). The ideal, unit, modular, finiteness and local construction arguments are written proofs. No parameter or height search was performed.

## Simultaneous comparisons on the paired forms

**Necessary test.** In the [one-term branch](../../proofs/OneRemainder.md), any sequence of unbounded heights has a subsequence with fixed comparison forms and parameters shared by the two targets at each height. For each fixed common good prime $\ell$, both scaled projective traces $a_\ell^2/\psi(\ell)$ eventually equal the curve values in [formula (2)](../../proofs/JointRemainderTraces.md#from-residual-congruences-to-exact-traces). A discrepancy forces the corresponding prime label $p\le(8\ell)^{1+n^4}$ at level $n$. The threshold depends on the test prime. [Trace record](../../research/results/remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)

**Universal elimination fails.** At $D=2$ the parameter $(1,0)$ gives [reference pairs](../../proofs/JointRemainderTraces.md#a-pair-that-survives-in-each-degree) with $j=1728$ in degree four and $j=0$ in degree six. The controlled term vanishes at the boundary. For any finite test set, positive primitive specializations with a genuine higher power on that term can realize the same reductions and local companion powers. Both companions have maximal exponent two globally. These examples rule out the proposed test alone. [Boundary record](../../research/results/remainders.md#boundary-comparisons-for-the-two-companions) · [Refuted claim](../../research/results/remainders.md#simultaneous-traces-for-one-controlled-remainder)

At `cc7879d` replayed `lake env lean lean/JointRemainderTraces.lean` (six algebraic lemmas) and `python3 -B scripts/verify_joint_remainder_traces.py` (32 quartic pairs at primes 3, 5, 7, 17 and 28 mixed pairs at 5, 7, 17, including independent fixed-point counts for 20 inert reductions). The [Galois, modular and specialization arguments](../../proofs/JointRemainderTraces.md#checks) are written proofs.

## Global images and boundary comparisons

Use the [one-term reduction](../../proofs/OneRemainder.md#what-must-escape-together) with $I=Cz^d$, $U=Ax^2$ odd, $V=By^2$, $AB\mid2$ for $d=4$ or $AB\mid6$ for $d=6$. The [image tests](../../proofs/BoundaryImages.md#the-hypotheses-and-the-images-being-compared) assume both least target labels exceed $B_0(L)=\max(F(L),2\cdot10^{13},50J_L^2)$, with $J_L$ four times the product of primes through $L$. No CM choice follows from the equation. [Original question](../../research/results/remainders.md#global-images-against-the-boundary-comparisons)

**Quartic exclusion.** When $I$ is a summand the height curve is a strict degree-two non-CM curve over an imaginary quadratic field. [Le Fourn’s theorem](https://arxiv.org/pdf/1212.4713#page=2) gives full projective image. When $I$ is the height one target is even and its inertia at two precludes CM. This excludes every simultaneous quartic CM pair, including the [local boundary example](../../proofs/JointRemainderTraces.md#a-pair-that-survives-in-each-degree). [Proof](../../proofs/BoundaryImages.md#the-quartic-comparison) · [Record](../../research/results/covers.md#large-projective-image-at-a-quartic-height-target)

**Mixed restrictions.** Two CM matches require full nonsplit Cartan normalizers at the respective labels and $I=x^2-y^2$ for odd coprime $x>y$ prime to three. The [common 2-division field](../../proofs/BoundaryImages.md#both-division-fields-from-the-same-parameters) is determined by $a(x+y)$ for the cube-free part $a$ of $I$. Along an escaping sequence both CM fields must eventually be $\mathbb Q(\sqrt{-3})$. Only for the [specific mixed boundary](../../proofs/BoundaryImages.md#the-specific-mixed-boundary-at-three) does this argument force $a=12$ or $36$. At globally least height three must then divide the even member of $(x+y)/2,(x-y)/2$. Global compatibility remains open. [Record](../../research/results/covers.md#nonsplit-image-required-for-mixed-cm-comparisons)

At `2241b90` replayed `lake env lean lean/BoundaryImages.lean` and the five [prerequisite files](../../proofs/BoundaryImages.md#verification). The eight new declarations check algebra, divisibility and the lift of a congruence. The image, local inertia, modular and descent deductions are written proofs.

## Common division fields in the mixed comparison

All three height placements give the same action on the two actual mixed curves’ points of order two. Take $L≥5$ covering the primes in the cube-free part of $I$ and the squarefree parts of $U,V$. If both companion labels exceed the explicit $B_2(L)$, both lowered forms are rational and all their elliptic representatives share this irreducible action and field. This excludes reducible pairs and $I=4h^3$. For an odd whole cube only $I=|x^2-2y^2|$, $3\nmid IUV$ and the splitting field of $Z^3+3Z-2$ survive. No common-field contradiction follows. [Proof and replay](../../proofs/MixedTwoDivision.md) · [Original question](../../research/results/covers.md#shared-two-division-field-in-the-mixed-comparison) · [Transfer](../../research/results/division.md#effective-transfer-and-irreducibility-of-the-mixed-two-torsion) · [Odd cube](../../research/results/division.md#two-large-labels-off-an-odd-cube)

Run `lake env lean lean/MixedTwoDivision.lean` for the algebraic identities. The field and modular arguments are written proofs.

## Rational division on six marked curves

Write $h=\log H$ for a primitive sum $X+Y=H$ of three nonunit powers. At each prime $q≥7$ of $XYH$, let $r_q=v_q(XYH)$. Let $S_*$ consist of those primes where both equivariant maps of [Yao, Proposition 8.3](https://hexagonmath.org/pdf/2612.00786v1#page=27) exist and are nonzero for the term divisible by $q$. Then
$$
\sum_{q≥7,\ q\mid XYH,\ q\notin S_*}r_q\log q
\le 12\log\frac{2(h+\log 9)}{\log 2}.
$$
The two companion terms retain their full valuations at primes at least five where the branch index does not divide the depth. The smallest prime in a nontrivial division index gives a height gap of $(\log 2)/2$ on those division points. Neither step prescribes the prime support. The weighted product over $S_*\cup\{2,3,5\}$ required for an effective height bound is still uncontrolled. [Proof and support criterion](../../proofs/YaoDivision.md) · [Division record](../../research/results/division.md#companion-multiplicities-in-yao-rational-division) · [Higher quotients](part-04.md#higher-quotients-on-six-marked-curves)

Run `lake env lean lean/YaoDivision.lean` for the identities and inequalities and `uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py` for the records. The local, height and class-field arguments are written proofs.

## Higher quotients on six marked curves

For every primitive three-power equality and each $q\ge7$ dividing a term, let $k=\lfloor(v_q(XYH)-1)/2\rfloor$. On each of the two associated curves let $a$ be the number of rational divisions of the marked point by $q$, capped at $k$. For every $1\le d\le k-a$ the class group of $\mathbb Q(E[q^d])$ surjects equivariantly onto $E[q^d]$. Thus $q^{2d}$ divides its class number. The maps can be chosen compatibly under norms. When $a=0$ they kill the classes of all primes over $XYH$. This does not lift an arbitrary preselected map.

With $U=2(\log H+\log 9)/\log 2$, the sum of $a\log q$ over all six marks and their primes is at most $3\log U$. A missing level $d\le k$ costs at least $(k-d+1)\log q$ on that curve. For $q^2>U$ no loss is possible. Depths three and four give no higher test, and no bound follows on the primes passing all levels. [Written proof](../../proofs/HigherYaoQuotients.md) · [Higher quotients](../../research/results/division.md#higher-class-group-quotients-on-yao-curves) · [Norm obstruction](../../research/results/division.md#norm-descent-to-untwisted-yao-torsion-fields)

At `7feaf64` the seven new and ten prerequisite Lean checks passed. They cover algebraic and numerical steps. The CM action, local arguments and class-field theory are written proofs.

```sh
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Norm descent of the first two maps

For any primitive three-power sum and actual $q\ge7$ on the marked term, a nonzero scalar component of an existing first map survives pullback. It factors through the norm to the untwisted field $B_q$ of [Yao, Remark 7.8](https://hexagonmath.org/pdf/2612.00786v1#page=25) exactly when the actual torsion field lies in $B_q$. The quartic map never qualifies. For the sextic map the cyclic magnitudes must be $T,(2u)^3,v^6$ with $T,u,v$ odd, $3\mid T$ and $\operatorname{sf}(T)\in\{q,3q\}$. This condition also suffices for factorization of an existing sextic map. It permits at most one index and prime per equality. No occurrence is asserted. This rules out simultaneous norm transfer, leaving the original quotients and their weighted support open. [Proof](../../proofs/YaoNormDescent.md) · [Norm record](../../research/results/division.md#norm-descent-to-untwisted-yao-torsion-fields) · [Split support result](../../research/results/division.md#weighted-support-of-split-yao-quotients)

At `9789177` the three Lean files passed and PARI certified rank zero and six rational points on $y^2=x^3+1$. Lean checks the algebraic steps. The field, inertia and power arguments are written proofs.

```sh
lake env lean lean/YaoNormDescent.lean
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with cypari==2.5.7 python -B -c 'from scripts.verify_square_branch_cube_radical import check_repeated_cubes; check_repeated_cubes()'
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Split quotients and the height test

For every primitive three-power sum let $h=\log H$. Keep $2,3,5$. At each prime $q\ge7$ of $XYH$ put $k=\lfloor(v_q(XYH)-1)/2\rfloor$ and $m=\lceil k/2\rceil$. Keep $q$ if on both actual curves the class group of $\mathbb Q(E[q^k])$ surjects equivariantly onto $E[q^m]$ killing all prime classes over $XYH$. This top-level set lies inside the variable-level set and hence inside Yao’s first-layer set. For either split set $S$,
$$
\sum_{q\mid XYH,\ q\notin S}v_q(XYH)\log q\le12\log\frac{2(h+\log9)}{\log2}\le24(1+\log h).
$$
Writing $S=\{P_1>\cdots>P_t\}$, an upper bound $(\log P_1)(\log P_2)\prod_{j=3}^t P_j\le T h/(1+\log h)^{2+\eta}$ for fixed effective $T\ge1,\eta>0$ would give a computable cutoff. The equation supplies the omitted-mass estimate. Neither the upper bound nor any strict decrease of support has been proved. [Proof and explicit constants](../../proofs/SplitYaoSupport.md) · [Split support](../../research/results/division.md#weighted-support-of-split-yao-quotients) · [Radical obstruction](../../research/results/division.md#radical-cost-of-the-weighted-support-test)

At `c273a7a` eight new Lean checks and seventeen prerequisites passed. The field, local and unit-equation arguments are written proofs.

```sh
lake env lean lean/SplitYaoSupport.lean
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Limits of discarding primes

Let $R=\operatorname{rad}(XYH)$, $p_1>p_2$ its largest primes, $h=\log H$ and $U=2(h+\log9)/\log2$. For every primitive three-power equality, keep $2,3,5$ and allow any omissions of full logarithmic mass at most $12\log U$. Even after reordering the retained primes, their weight satisfies
$$
 W(S)\ge\max\left\{6\log5\left(\log\frac{R}{\gcd(R,30)}-4\log U\right)_+,\ \frac{R\log p_1\log p_2}{U^4p_1p_2}\right\}.
$$
The target $W(S)\le T h/(1+\log h)^{2+\eta}$ therefore requires $\log R/h=O_{T,\eta}((1+\log h)^{-2-\eta})$. For any fixed positive lower bound on this ratio, the proof gives an explicit height beyond which the test fails. It also bounds the contributions of separate terms. Failure of this sufficient condition eliminates no equality. [Proof and thresholds](../../proofs/WeightedRadicalCost.md) · [Cost record](../../research/results/division.md#radical-cost-of-the-weighted-support-test) · [Conditional bound](../../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent)

At `57d35d8` the eight new and eight prerequisite Lean declarations passed. The prime ordering, assignment to terms and asymptotic deductions are written proofs.

```sh
lake env lean lean/WeightedRadicalCost.lean
lake env lean lean/SplitYaoSupport.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Prime growth on all three bases

For any primitive sum of three nonunit powers with independent integer exponents at least three, put $R=\operatorname{rad}(XYH)$, $\rho=\log R/\log H$ and $\Delta=1-\max_{N\in\{X,Y,H\}}\log\operatorname{rad}(N)/\log R$. Let $P_*$ be the least of the largest prime divisors of the three bases. At every height,
$$
 \log\log\log H\le65536\rho^{-2}P_*,\qquad
 \log\log H\le65536\Delta^{-3}\rho^{-7}P_*.
$$
The second bound gives a rate depending only on $\rho$ and $P_*$ when $\Delta\ge c\rho^b$ for fixed effective $c>0,b\ge0$. This includes every fixed range $\rho\ge\gamma>1/3$. The numerical estimates alone admit coprime powers violating the proposed unrestricted double-log rate, but those triples fail exact addition. [Proof and control](../../proofs/LeastBasePrime.md) · [Proved bounds](../../research/results/support.md#triple-log-height-from-the-least-largest-base-prime) · [Conditional bound](../../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent) · [Exact divisibility test](../../research/results/support.md#simultaneous-binomial-approximation-at-the-selected-base)

At `27b8bf1` four new Lean declarations and two earlier signed identities passed. The applications of the superelliptic estimates, prime bounds and infinite control are written proofs.

```sh
lake env lean lean/LeastBasePrime.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem power_gap_signed_normalization /,/^$/p; /^theorem power_gap_signed_height_recovery /,/^$/p' lean/ThreePowers.lean; printf '#print axioms power_gap_signed_normalization\n#print axioms power_gap_signed_height_recovery\nend Beal\n'; } | lake env lean --stdin
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Simultaneous approximation at the selected base

For a primitive three-power equality with independent reduced labels, write $N=U^a$ and order the companions $V^k,Z^m$ with $m>k$. Put $m=bk+j$. At every prime $\ell\mid U$, the supplied fraction $V/Z^b$ approximates a signed binomial root at depth $a v_\ell(U)-v_\ell(k)$. For $k=4$ and dyadic depth three the root needs an unramified quadratic extension. In the nonrational case every positive diagonal Padé degree fails the strict determinant test from this fraction and the formal monomial lifts. The area guarantee for a second fraction has margin $(k-2)(n(k-2)-1)\ge0$. Even the cubic degree-one tie needs an extra saving. The proof does not rule out a better individual fraction or unexpected common factors. [Proof and thresholds](../../proofs/SimultaneousBinomial.md) · [Determinant obstruction](../../research/results/binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations) · [Open approximation question](../../research/results/support.md#simultaneous-binomial-approximation-at-the-selected-base) · [Factor ratio question](../../research/results/support.md#orders-from-binomial-factor-ratios-at-the-selected-base)

At `b84564f` seven new declarations, the earlier adjacent-determinant lemma and the finite arithmetic checks passed. The local, polynomial and lattice arguments are written proofs.

```sh
lake env lean lean/SimultaneousBinomial.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem pade_adjacent_separation /,/^$/p' lean/ThreePowers.lean; printf '#print axioms pade_adjacent_separation\nend Beal\n'; } | lake env lean --stdin
python3 -B scripts/verify_binomial_gap.py
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Order primes from a binomial factor root

For any primitive three-power equality write $N=U^a$ and $V^k-\varepsilon N=\pm Z^m$ with independently reduced labels and $m>k$ prime. For the specified orientation, put $\alpha^k=\varepsilon N$, $K=\mathbb Q(\zeta_k,\alpha)$ and $R=(V-\alpha)/(V-\zeta_k\alpha)$. The ideal of $R$ is an $m$th power exactly when $\gcd(k,Z)=1$. Extracting an element root also requires a trivial ideal class and vanishing unit residues.

If $R=t^m$ in $K$, the product of the full prime powers of $N$ where $t$ has residue order $m$ at some place is at least $H^{1-4k^2/m}$. Thus $m>4k^2$ forces a prime $\ell\mid U$ with $\ell\nmid km$, $m\mid\ell^{f_\ell}-1$, $f_\ell\le k$ and $\operatorname{rad}(k)\mid v_\ell(N)$. No placement or size restriction on $N$ is needed. Adjoining a missing root loses a factor $m$ in the finite contribution. [Proof and height consequences](../../proofs/BinomialFactorOrders.md) · [Conditional bound](../../research/results/binomial.md#mass-of-order-primes-from-a-binomial-factor-root) · [Open divisor question](../../research/results/support.md#orders-from-binomial-factor-ratios-at-the-selected-base) · [Missing-root test](../../research/results/binomial.md#unramified-combinations-of-binomial-factor-ratios) The [rank and inertia test](../../proofs/BinomialRatioInertia.md) treats the span of the conjugates at arbitrary height. [Inertia record](../../research/results/binomial.md#global-rank-and-inertia-of-the-binomial-ratio-span)

At `8820c6d` six new and four earlier Lean declarations passed. The field, ideal, unit and product formula arguments are written proofs.

```sh
lake env lean lean/BinomialFactorOrders.lean
lake env lean lean/LeastBasePrime.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

## Three simultaneous divisibilities in every degree

For a single primitive equality $X+Y=H$ with $R=\operatorname{rad}(XYH)$, the [three simultaneous divisibility conditions](../../proofs/ThreeContact.md) have an exact coefficient cost in every degree. Each step in the specified Taylor coefficient norm costs a factor $H/R$. For pairwise coprime labels, evaluating the residual powers of the bases changes only the first diagonal entry. The same minimum is sharp from auxiliary degree eight onward on the remaining inputs. This leaves the height estimate open. [Divisibility record](../../research/results/polynomials.md#three-divisibilities-in-every-degree) · [Lean](../../lean/ThreeContact.lean)

For pairwise coprime labels, [mixing weighted degrees](../../proofs/MixedContact.md) preserves the minimum at each order in the sum of the block norms. Cancelling $m$ orders costs at least $2m(H/R)^m$ times that minimum. For a unit transverse derivative the minimum lies between $2MD^n$ and $7MD^n$, where $D=XYH/R$ and $M$ measures three modular inverses. [Orders record](../../research/results/polynomials.md#mixed-weights-and-transverse-orders) · [Inverse record](../../research/results/polynomials.md#three-inverses-for-a-unit-transverse-derivative) · [Lean](../../lean/MixedContact.lean)

Each [inverse residue gives a height estimate](../../proofs/InverseHeight.md) with all exponents free. For a term $T=x^k$ and an inverse $v$ modulo the radical of another term, the estimate uses the primes occurring to orders indivisible by $k$ in $|v|$ or to odd orders in $|vT-1|$. Controlling this second set remains open. [Inverse height record](../../research/results/lattices.md#height-from-the-three-inverse-residues) · [Lean](../../lean/InverseHeight.lean)

For [the six shifts](../../proofs/SixShifts.md), a prime away from the displayed coefficient factors divides at most two entries. Yet all six can have separate large primes of odd order at arbitrary fixed congruence depth on the moving support, with the two shares arbitrarily close to any prescribed split. These examples have $X+Y<H$. [Incidence record](../../research/results/lattices.md#prime-sharing-among-six-shifts) · [Compatibility record](../../research/results/lattices.md#six-shifts-at-arbitrary-local-depth) · [Lean](../../lean/SixShifts.lean)

[Open height question](../../research/results/strategy.md#height-bound-for-three-exact-powers)

## Smaller groups containing one trace quotient

On the missing-root branch with $m>k$ prime, put $F=[K:\mathbb Q]\log(k\operatorname{rad}U)$ and use the [trace parameter and quotient](../../proofs/SmallTraceGroups.md#what-a-smaller-group-must-supply) $P,\gamma$. If any power of $\gamma$ of positive exponent belongs modulo torsion to the group generated by $r$ nontorsion elements $\eta_i$ in the splitting field $L$, then
$$
 1+h(P)\le e^{8F}(mr)^{128r}\prod_i h(\eta_i).
$$
A quadratic character product reduces the extension at the places where $P$ is large to degree at most two over $K$ locally. The group need not contain any of the other conjugates. If $\gamma$ or the trace unit $u$ is a $D$th power up to torsion in $L$, then $D\le4e^{8F}m^{129}$. [Group estimate](../../research/results/division.md#small-groups-for-one-trace-quotient) · [Power depth](../../research/results/division.md#power-depth-of-the-trace-quotient) · [Proof](../../proofs/SmallTraceGroups.md) · [Checks](../../scripts/verify_small_trace_groups.py)

On the irrational cubic branch with $j=1$, the independent [Frobenius comparison](../../proofs/RankOneCubicRatio.md) from `b56aae4` gives the sharper $D\le512[L:\mathbb Q]^4 B^8$, with $B$ the largest prime of $U$. It also gives the exact finite valuation test. [Cubic record](../../research/results/cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio) · [Local checks](../../scripts/verify_rank_one_cubic_ratio.py)

For odd $k$, every nontorsion product $z$ of conjugates of $u$ or root of such a product in $L$ satisfies $h(P)\le2D_u h(z)+2\log2$, where $D_u$ is the maximal power depth of $u$ modulo torsion. For $k=4$ at most two independent projections suffice for the group estimate. The proof also gives the exact covolume formula in the full multiplier case. [Orbit proof](../../proofs/TraceOrbit.md) · [Orbit record](../../research/results/traces.md#heights-in-the-saturated-trace-orbit) · [Conditional bound](../../research/results/abc.md#uniform-height-for-binomial-difference-units)

The [fixed-field control](../../proofs/TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) shows that the ambient regulators, all finite valuations and bounded extraction alone allow unbounded orbit covolume. These units can fail the exact inverse trace identity and are not Beal solutions. [Counterexample record](../../research/results/traces.md#fixed-field-controls-for-the-orbit-regulator)

## Comparing two binomial factorizations

Take $B^s-A^r=C^p$ with nonunit pairwise coprime signed bases and distinct odd primes $r<s<p$. Put $X^s=A,Y^r=B$ with real roots, $n=rs$, $D=(r-1)(s-1)$ and $K=\mathbb Q(\mu_n,X,Y)$. For primitive roots $\omega,\eta$ of orders $r,s$, the row and column products of $T_{ij}=\omega^iY-\eta^jX$ give the two ordinary factorizations. A rectangle ratio is $T_{ij}T_{hl}/(T_{il}T_{hj})$ for two distinct rows and two distinct columns.

* With $X,Y$ irrational, the row, column and rectangle classes modulo $p$th powers are independent summands, each zero or of dimension $r-1,s-1,D$ respectively. When all three are nonzero, fixing the two margin lists leaves every one of the $p^D$ rectangle patterns over a single place above any $q\mid AB$, $q\ne p$. [Proof](../../proofs/BinomialFactorGrid.md#independence-when-both-radicals-are-irrational) · [Record](../../research/results/binomial.md#independence-in-a-binomial-factor-grid)
* With or without irrationality, if every rectangle ratio has a $p$th root in $K$, then $p^{s+1}\mid A$, $p^{r+1}\mid B$, or $p\nmid AB$ and $(r-2)(s-2)\le2\lfloor p/n\rfloor-1$. In the third case the additional polynomial tests exclude all triples through $p=3000$, including $p\mid C$. This excludes extraction only. [Proof](../../proofs/BinomialFactorGrid.md#a-local-test-independent-of-irreducibility) · [Record](../../research/results/binomial.md#finite-logarithm-test-for-rectangles) · [Replay](../../scripts/verify_binomial_grid.py)
* Under that same extraction hypothesis a cross-ratio gives $\log\log H\le 2^{10}n^3\log\operatorname{rad}|rsAB|$ for $H=\max(|A|^r,|B|^s,|C|^p)$. [Proof](../../proofs/BinomialGridHeight.md#four-points-suffice-for-the-height) · [Record](../../research/results/binomial.md#height-from-binomial-rectangle-roots)
* Still assuming extraction, put $N=p^{n-1}$ and $R=8nN$. If $\log\max(|X|,|Y|)\ge100N^2R^2\log(2pNR)$, each of $A,B$ has at least $\lceil p^{D-1}/(2nD)\rceil-1$ distinct prime divisors $q\equiv1\bmod np$ splitting completely in $K$. [Proof](../../proofs/BinomialGridHeight.md#projecting-away-both-margins) · [Record](../../research/results/binomial.md#prime-divisors-from-binomial-rectangle-roots) · [Checks](../../scripts/verify_binomial_grid.py)

## Larger exponent and triple logarithm in every reduced degree

Let $N,V,Z>1$ be pairwise coprime with $V^k-\varepsilon N=\delta Z^m$ for signs $\varepsilon,\delta$, $k$ four or an odd prime, and $m>k$ prime. Require $N$ nonsquare for $k=4$, as [forced for three powers](../../proofs/FourthPowerAndSquare.md). With $g_q=\gcd(k,v_q(N))$ over primes of $N$ and $d=\log\operatorname{rad}N$,
$$
 m\le(100k)^{50k}(1+d)^{k+1}
 \left(\prod_{q\mid N}q^{(k-g_q)/2}\right)\max_{q\mid N}q^{g_q-1}.
$$
The product comes from a discriminant and the maximum from the local estimates. For odd $k$ this includes $N$ a $k$th power. In a primitive three-power sum choose any $N$ and order the reduced companion labels $k\le m$. Let $H$ be the largest term, $\rho$ the log radical of the product divided by $\log H$ and $P_*$ the least of the largest base primes.

For **all reduced degrees** the [norm and lattice argument](../../proofs/PrimeDegreeLattice.md) gives $\log m\le300 k(d+\log k)$ and $\log_3 H\le512 k(d+\log k)$, where $\log_3$ means three iterated natural logarithms. In particular $\log_3 H\le4096\rho^{-1}(P_*+\log(4/\rho))$. The trace bound still costs a factor $m$ at the double logarithm. [Exponent record](../../research/results/binomial.md#prime-exponent-cutoff-in-reduced-degrees) · [Height record](../../research/results/binomial.md#linear-degree-cost-for-the-triple-logarithm) · [Arithmetic and lattice checks](../../scripts/verify_prime_degree_lattice.py)

## Quadratic roots, quartic classes and two cubes

In a primitive positive sum of three nonunit powers write $V^k-\varepsilon U^a=\delta Z^m$ with reduced labels, $m>k$ prime, $H$ the largest term and $d=\log\operatorname{rad}U$.

For $k=4$ let $r$ be the dimension of the span of the four factor classes modulo $m$th powers. A [quadratic norm-one estimate](../../proofs/QuadraticPhases.md) gives $\log\log H\le2^{25}d$ for **every $r\le2$**, even if no pair coincides. At $r=3$ the [smaller trace field](../../proofs/QuarticTraceField.md) gives $\log\log H\le2^{14}(d+m\log(2mW))$ with $W$ the squarefree part of $U^a$. Only primes of odd depth retain the factor $m$ in the support cost. [Quadratic estimate](../../research/results/traces.md#two-stage-height-for-quadratic-norm-one-powers) · [Quartic application](../../research/results/traces.md#double-log-height-through-quartic-rank-two) · [Missing-root estimate](../../research/results/quartic.md#quartic-height-from-the-squarefree-part)

At dimension two the alternating relation makes $(V^2-\alpha^2)/(V^2+\alpha^2)$ an $m$th power in $\mathbb Q(\alpha^2)$, where $\alpha^4=\varepsilon U^a$. For a norm-one root $x$ in a quadratic field $E$, split the nonidentity $m$th roots of unity by quadratic character. First compare the two products at one, then use the resulting bound on the primes where $x$ reduces to one in a second comparison. This gives $\log(1+h(x))\le8192(\log(2m|\Delta_E|)+\sum_{q\in S_0}\log q)$ if $S_0$ contains the primes below the numerator of $1-x^m\ne0$. [Phase and trace checks](../../scripts/verify_quadratic_phases.py)

For $V^3-U^3=Z^m$ with signed nonunit bases and $m\ge5$ prime, [both cube bases](../../proofs/QuadraticPhases.md#two-cubes-including-a-target-divisible-by-three) satisfy $\log\log H\le2^{25}\min(\log\operatorname{rad}|U|,\log\operatorname{rad}|V|)$, including $3\mid Z$. [Two-cube record](../../research/results/traces.md#double-log-height-for-both-cube-bases)

## The fourth power in the smaller trace field

Use $V^4-\varepsilon U^a=\delta Z^m$ with the primitive nonunit hypotheses above, $m\ge5$ prime, $s^2=\varepsilon U^a$ and $(V^2-s)/(V^2+s)$ a nonpower modulo $m$th powers in $\mathbb Q(s)$. This includes every dimension-three case.

In the missing-root case, write $z=\delta Z$ and let $t_i$ be the roots of $D_m(T,z)-2V^2$ for the Dickson polynomial. [Their square classes](../../proofs/QuarticTraceSquares.md) after scaling by two have rank zero or $m-1$ over the field $L$ of the trace calculation. The product is a square, and it gives the only relation if $\varepsilon=-1$, $8\nmid Z$ or $m\mid V$. For $8\mid Z$ and $m\nmid V$, full rank forces an unramified extension of degree $2^{m-1}$ in which all primes above $Z$ split. Rank zero imposes prime tests for 46 pairs $(q,m)$. [Square classes](../../research/results/quartic.md#square-classes-of-the-quartic-dickson-traces) · [Class group](../../research/results/quartic.md#unramified-squares-at-deep-even-targets) · [Local tests](../../research/results/quartic.md#local-tests-for-a-square-dickson-trace)

For the sum $V^4+WY^2=Z^m$ with $W$ squarefree, $\gcd(V,WY)=1$ and $Z$ even, [unit signs in a fixed real field](../../proofs/QuarticTraceUnits.md) exclude every $W<128$ for $m=11,13$ and every $W<64$ for $m=17$, at any height. The same test excludes eight pairs at $m=5,7$. For Beal take $W$ to be the squarefree part of $U^a$. [Unit test record](../../research/results/quartic.md#unit-obstruction-in-even-quartic-sums)

In each fixed class of the quadratic factor, [reciprocity restricts the possible shifts](../../proofs/QuarticTraceSupport.md) of the negative trace signs to two progressions of length $\lfloor m/4\rfloor+1$, or one if $m\nmid V$. The ideal class at two and tests at primes of $W$ exclude eight more pairs. At $m=5$ these have $W=47,79,87,103,119,127$, and at $m=7$ they have $W=71,87$. At $m=5$ with $W=55,95$ one needs $8\mid Z$. [Sign record](../../research/results/quartic.md#shift-restrictions-for-quartic-traces) · [Exclusion record](../../research/results/quartic.md#prime-classes-in-even-quartic-sums)

For the primitive sum $V^4+U^a=Z^m$ with $Z$ even, $a\ge3$ and $W=\operatorname{sf}(U^a)$, the [perfect-power condition](../../proofs/QuarticTracePower.md) excludes five further pairs for every $a$. For $m=5,7$ and $W<128$, it excludes **all pairs whenever $a$ has a prime divisor at most 499**, at arbitrary height. The nine fields left by that sieve use the same unit exponents at several split primes. No upper bound for the prime divisors of $a$ follows. [Ramified prime](../../research/results/quartic.md#ramified-exponent-in-quartic-sums) · [Simultaneous power test](../../research/results/quartic.md#perfect-powers-in-nine-quartic-trace-fields)

In those nine fields, [counts on a projective line](../../proofs/QuarticProjectionBounds.md) bound the number of possible unit vectors and show that every sufficiently large split prime admits all vectors for fixed $p$. [Testing at $p$ itself](../../proofs/QuarticExponentPlace.md) confines the vectors to at most $p+1$ affine lines per class under a rank condition. This condition holds in all 441 cases with $211\le p\le499$. Each is excluded using $p$ and one suitable split prime. [Split prime bounds](../../research/results/quartic.md#size-of-the-split-prime-trace-test) · [Exponent prime record](../../research/results/quartic.md#unit-vectors-at-the-quartic-exponent-prime)

For the same primitive sum with $Z$ even, $m=5,7$ and $W<128$, write $U=WD^2$ and let $r$ be the largest prime of $W$. **For every $a\ge3$**, [the square part must have a prime](../../proofs/QuarticSupport.md) $q>17$ with $q\nmid W$ and $r\nmid v_q(D)$. For $(m,W)=(5,7)$ one can require $q>23$. This excludes squarefree $U$ and all $U$ supported on the primes of $W$ and the primes through 17. [Forced prime record](../../research/results/quartic.md#forced-outside-prime-in-nine-quartic-fields) · [Lean implications](../../lean/QuarticSupport.lean)

In each of the nine fields, [one outside prime can supply any prescribed list of the tested characters](../../proofs/QuarticRay.md) for odd $a\ge3$ prime to $r$. For $U=Wq^2$, infinitely many primes $q$ allow the same $Y=W^{(a-1)/2}q^a$ at every listed split prime, with local choices of $V,Z$. The missing condition is a single global direction. [Ray class record](../../research/results/quartic.md#one-outside-prime-for-quartic-characters) · [Lean local witnesses](../../lean/QuarticLocal.lean) · [Lean matrix certificates](../../lean/QuarticMatrices.lean)

For $m=5$ and $W=7,31,71,111$, [descent and Chabauty on genus-five curves](../../proofs/QuarticDescent.md) bound the number of primitive triples $(V,Y,Z)$ with $V^4+WY^2=Z^5$ and $Z$ even by $6,12,8,6$ respectively. Removing $(1,1,2)$ at $W=31$ leaves **at most 31 triples** that could contribute to Beal, across all exponents. Each remaining direction has a unique prescribed slope modulo $p^{251}$ for the largest prime $p\mid W$. These slope classes occupy at most twelve local neighbourhoods. [Rank and count](../../research/results/descent.md#chabauty-on-quintic-trace-curves) · [Slope congruences](../../research/results/descent.md#deep-directions-in-four-quintic-fields) · [Tangent limitation](../../research/results/descent.md#tangent-classes-on-quintic-trace-curves) · [Lean certificates](../../lean/QuarticDescent.lean)

For $m=5$, [a second descent and elliptic Chabauty](../../proofs/QuarticChabauty.md) exclude **$W=7$ and $111$ at every exponent and height**, even for arbitrary positive $Y$ in the primitive equation $V^4+WY^2=Z^5$ with $Z$ even. Both elliptic curves have rank one. Comparing logarithms forces the single slope $-1$ or $-3/5$ respectively, and each forces $V^2=5$. This reduced the bound to **at most 19 quintic triples** for Beal at $W=31,71$. [Rank record](../../research/results/descent.md#rank-one-in-two-quintic-trace-fields) · [Exclusion record](../../research/results/descent.md#two-quintic-exclusions-by-elliptic-chabauty) · [Lean certificates](../../lean/QuarticChabauty.lean)

**No primitive sum $V^4+U^a=Z^5$ exists for even $Z$, $\operatorname{sf}(U^a)<128$ and any $a\ge3$.** [Rank-three elliptic Chabauty](../../proofs/QuarticRankThree.md) settles the last two quintic cases without a height bound. For $V^4+WY^2=Z^5$ with $\gcd(V,WY)=1$ and $Z$ even, the only positive triples $(V,Y,Z)$ are $(1,1,2)$ at $W=31$ and $(44059,1107503003,9810)$ at $W=71$. Both have $W\nmid Y$. [Rank record](../../research/results/descent.md#rank-three-in-the-last-two-quintic-fields) · [Classification record](../../research/results/descent.md#primitive-quintic-sums-at-31-and-71) · [Lean certificates](../../lean/QuarticRankThree.lean)

For $V^4+U^a=Z^7$ with primitive positive bases, even $Z$, $a\ge3$ and $W=\operatorname{sf}(U^a)<128$, the first descent left $W=15,95,127$. [Two-descent and a comparison of logarithms at two places](../../proofs/QuarticSeptic.md) exclude 47 and 79 without an exponent cutoff and force $7\nmid V$ and $Z\equiv6\pmod8$ at 95. The twelve elliptic quotients have 2-Selmer dimensions from one to three. Five ranks were thereby determined to be one. [Descent record](../../research/results/descent.md#two-descent-in-five-septic-trace-fields) · [Exclusion record](../../research/results/descent.md#two-places-on-septic-trace-curves) · [Series record](../../research/results/descent.md#integration-of-ramified-logarithm-series) · [Lean certificates](../../lean/QuarticSeptic.lean) · [Lean logarithm estimates](../../lean/QuarticLogSeries.lean)

The next comparison left only $W=127$ in this septic family below 128. [Four local coordinates](../../proofs/QuarticSecond.md) exclude 15 and 95 at every exponent and height. Two additional points on each direct curve give rank three. The reverse curve at 95 (index 3) has rank one by second descent. Both pairings vanish at 127. [Rank and exclusion record](../../research/results/descent.md#four-coordinates-on-septic-trace-curves) · [Pairing record](../../research/results/descent.md#second-descent-at-95-and-127) · [Bounded search](../../research/results/descent.md#eight-septic-cover-searches) · [Lean certificates](../../lean/QuarticSecond.lean)

**No primitive sum $V^4+U^a=Z^7$ exists for even $Z$, $a\ge3$ and $\operatorname{sf}(U^a)<128$.** [Dyadic descent at 127](../../proofs/QuarticDyadic.md) completes the septic case. For arbitrary positive $Y$, the only positive triple $(V,Y,Z)$ satisfying $V^4+127Y^2=Z^7$, $2\mid Z$ and $\gcd(V,127Y)=1$ is $(1,1,2)$. Three distinct local orders detect the entire 2-Selmer group, forcing repeated global halving for any other direction. [Selmer record](../../research/results/descent.md#dyadic-detection-in-the-septic-field) · [Classification record](../../research/results/descent.md#dyadic-descent-at-127) · [Lean proof and certificates](../../lean/QuarticDyadic.lean)

**The exclusion now reaches $W<183$.** For the same even-target septic equation with $W<512$, [divided differences of dyadic logarithms](../../proofs/QuarticUniform.md) bound the total number of distinct triples $(V,Y,Z)$ with $U^a=WY^2$ by nine. Seven pairs $(W,Z\bmod8)$ allow at most one triple each. At $(479,2)$ a second divided difference bounds the count by two. Existence in every row remains undecided. [General criterion](../../research/results/quartic.md#dyadic-divided-differences-for-septic-traces) · [Count record](../../research/results/quartic.md#nine-septic-triples-below-512) · [Lean](../../lean/QuarticUniform.lean) · [Replay](../../scripts/verify_quartic_uniform.py)

For a single septic trace, [both elliptic quotients force the same nonzero Kummer class](../../proofs/QuarticKummer.md). Under the unit, sign and local hypotheses there, this class automatically lies in both 2-Selmer groups for arbitrary eligible $W$. Whether it lifts to both 4-Selmer groups is a separate test for a first global point. [Common class record](../../research/results/descent.md#one-forced-class-on-both-septic-curves) · [Lean](../../lean/QuarticKummer.lean)

The [paired Cassels test](../../proofs/QuarticJointLift.md) compares the two lifts on common companions using a single norm of $+7W$. A negative product excludes a trace in this unit branch. Finding a detecting companion remains open. [Paired test record](../../research/results/descent.md#paired-cassels-test-for-septic-traces) · [Lean](../../lean/QuarticJointLift.lean)

The [common Selmer space](../../proofs/QuarticLocalPair.md) has codimension at most $2t+d$ in each group, where $t$ counts prime divisors of $W$ congruent to $\pm1$ modulo seven and $d$ is zero or two according to the dyadic class. At common dimension one the paired product is always positive. [Local comparison record](../../research/results/descent.md#common-local-images-for-the-paired-descent) · [Lean](../../lean/QuarticLocalPair.lean)

The [sum of the two codimensions](../../proofs/QuarticCompanions.md) is at most $2t+1$, with exact parity determined by the dyadic class. The common dimensions at the unit rows of 15, 95 and 127 are 2, 3 and 2. At 95 two explicit companions pair negatively, yet every companion misses the forced class. [Global comparison record](../../research/results/descent.md#shared-loss-for-septic-selmer-groups) · [Companion record](../../research/results/descent.md#detecting-companions-on-the-septic-quotients) · [Lean](../../lean/QuarticCompanions.lean)

At $m=181$ the square alternative forces $5,7,19,29,31$ all to divide $UZ$, and all to divide $Z$ when $U$ is squarefree. [Finite checks](../../scripts/verify_quartic_trace_squares.py)

## A double logarithm for opposite quartic pairs

For a primitive sum $V^4-\varepsilon U^a=\delta Z^m$ of nonunit powers with reduced $a$ and prime $m\ge5$, take $\alpha^4=\varepsilon U^a$ and $F_j=V-i^j\alpha$. Use power classes modulo $m$th powers in $\mathbb Q(i,\alpha)$, $d=\log\operatorname{rad}U$ and $H$ the largest term.

For $k=4$, [any two factors in one power class](../../proofs/QuarticPairs.md) now suffice for $\log\log H\le2^{16}d$. When precisely the opposite pairs agree, their quotient lies in a quadratic field and only primes with different reductions for the two pairs enter its support. This case is impossible for fourth-power-free $U$ and $m\ge53$. Class dimensions two and three remain open. [Prime support record](../../research/results/quartic.md#quadratic-unit-from-opposite-quartic-factors) · [Height record](../../research/results/quartic.md#double-log-height-from-opposite-quartic-factors)

For two distinct classes $x^m=F_0/F_2$, $y^m=F_1/F_3$ give the norm-one quotient $D(x)/D(y)$ with $D(t)=(1-t)^m/(1-t^m)$. Its support consists exactly of the primes over odd $q\mid U$, $q\ne m$ where just one root reduces to one. These primes split in $\mathbb Q(\alpha^2)$ and satisfy $q\equiv\pm1\bmod m$. This gives a bound on the cost of the logarithmic form even when the two local phases differ. In this case $\log m\le8d$ and $\log\log H\le2^{11}d$. [Arithmetic replay](../../scripts/verify_quartic_pairs.py)

## Equal prime exponents without global extraction

Let $5\le k<m$ be primes. For pairwise coprime signed bases of absolute value greater than one with $V^k-U^k=Z^m$, let $H$ be the greatest absolute term, $d_A=\log\operatorname{rad}|A|$, $\rho=\log\operatorname{rad}|UVZ|/\log H$ and $P_*$ the least largest base prime. At every height,
$$
 \log\log H\le2^{15}k^3\min(d_U,d_V),\qquad
 \log\log H\le2^{21}\rho^{-4}P_* .
$$
No root or class number hypothesis is needed. [Proof](../../proofs/EqualExponentPhases.md) · [Height record](../../research/results/traces.md#equal-prime-labels-without-global-extraction) · [Checks](../../scripts/verify_projected_phases.py)

Above the [explicit logarithmic threshold](../../proofs/EqualExponentPhases.md#statement) each of $U,V$ has enough distinct primes $q$ with $m\mid q^{\operatorname{ord}_k(q)}-1$ to imply $m\log m\le(k-1)^2d_A$ for both bases. At $(7,73)$ each needs at least 1,799 primes $\pm1\bmod511$. This uses a space of at least two relations among conjugate ratios. [Projection proof](../../proofs/EqualExponentPhases.md#relations-from-conjugate-factors) · [Prime count record](../../research/results/traces.md#projected-phases-on-equal-prime-bases)

## Trace support and the limitation of counting root choices

For a primitive equality $V^k-\varepsilon N=\delta Z^m$ in nonunit powers, independently reduced labels, $m>k$ prime, put $\alpha^k=\varepsilon N$, $\zeta$ primitive of order $k$, $K=\mathbb Q(\zeta,\alpha)$, $F_i=V-\zeta^i\alpha$, $W=\prod_{k\nmid v_q(N)}q$. If $F_j/F_0$ for $j=1$ or $2$ has no $m$th root in $K$, then
$$
 \log\log H\le 2^{13}[K:\mathbb Q]\big(\log\operatorname{rad}N+m\log(kmW)\big).
$$
Dividing the trace unit by a base-field factor leaves just one relevant place above each place over $N$ away from $km$. [Trace proof](../../proofs/RestrictedTraceSupport.md) · [Trace record](../../research/results/traces.md#trace-quotient-with-restricted-prime-support) · [Checks](../../scripts/verify_projected_phases.py)

For irrational real $\alpha$ and odd prime $k$ with $F_1/F_0$ missing its root, every prime of $NV$ away from $m$ realizes all $m^{k-1}$ normalized lists on the corresponding lifts, using the rotated ratios at primes of $V$. This prevents a count of distinct primes based just on the presence of those lists. [Proof](../../proofs/FullPhaseFibres.md) · [Limitation record](../../research/results/binomial.md#full-phase-fibres-at-irrational-prime-degree)

## Prime divisors on both terms after extracting the binomial roots

Write $V^k-\varepsilon N=\delta Z^m$ for a primitive equality in nonunit powers, $k$ four or an odd prime, $m>k+1$ prime. Suppose each $V-\zeta^i\alpha$ has an $m$th root in $\mathbb Q(\zeta,\alpha)$ with $\alpha^k=\varepsilon N$ and $\zeta$ primitive of order $k$. For $m\ge16k^2\log_2 k$ (base two), the full prime powers with distinct reductions in the two orientations have product at least $\sqrt H$ on **each** of $N$ and $V^k$. Only primes with partial coincidences and the field support enter the unit estimate. [Proof](../../proofs/TwoBinomialDiscriminants.md) · [Research record](../../research/results/binomial.md#two-discriminants-and-partial-coincidences) · [Checks](../../scripts/verify_binomial_chords.py)

For $V^k-U^k=Z^m$ with odd prime $k$ and the same extraction, both bases have a prime $q$ with $f=\operatorname{ord}_k(q)$ odd and $m\mid q^f-1$ at every height. In particular for two cubes with $3\nmid Z$ each base needs a prime $1\bmod 3m$, with extraction automatic. The proof is independent of the preprint claiming the entire two-cube signature. [Proof](../../proofs/SplitBinomialChords.md) · [Research record](../../research/results/binomial.md#asymmetric-coincidences-at-equal-exponents) · [Checks](../../scripts/verify_binomial_chords.py)

Without requiring $N$ to be a $k$th power, retain extraction and put $n=m^{k-1}$, $r=8kn$. Once $\log\max(V,N^{1/k})\ge100n^2r^2\log(2mnr)$, every configuration without a reflection occurs on both sides. Each side needs a partial coincidence prime $1\bmod m$ and distinct primes $1\bmod km$ for the orbits of $k$-element subsets with trivial affine stabilizer. In particular at $(k,m)=(7,73)$ with $N=73^e d^7$, $e\ge3$, $7\nmid e$, $73\nmid d$, the earlier certificate supplies extraction. If $\log\max(V,N^{1/7})\ge10^{52}$, each of $d,V$ must have at least **309,895 distinct prime divisors $1\bmod511$**. [Proof](../../proofs/RequiredBinomialReductions.md) · [Research record](../../research/results/binomial.md#required-binomial-reductions-on-both-terms) · [Checks](../../scripts/verify_binomial_chords.py)

## Ramification in four degrees and a test on the multiplier

For pairwise coprime positive $N,V,Z$ satisfying $V^k-\varepsilon N=\delta Z^m$ in any placement, let $N=m^e d^k$, $e\ge3$, $(e,k)=1$, $m\nmid d$. Take prime $m$ in $[19,101],[29,101],[37,101],[53,73]$ for $k=3,4,5,7$ respectively. In all 57 pairs **$e\ge k+1$ and $d=1$ is impossible**, with no upper bound on $V$.

Let $D$ contain the full prime powers of $d$ passing the [factor degree test](../../proofs/RamifiedBinomialClasses.md#statement) and put $B=d/D$. Then $D>m^{1/7+(m-k-1)(e-k-1)/k}B^{(m-2k)/\binom{k}{2}-1}$. A logarithmic derivative modulo $m$ detects the unit class. The discriminant charges primes where two conjugates coincide. [Proof](../../proofs/RamifiedBinomialClasses.md) · [Research record](../../research/results/binomial.md#ramified-binomial-classes-and-distinct-reductions) · [Class, rank and endpoint checks](../../scripts/verify_ramified_classes.gp)

## Cubic units with varying radicands and exponents

Let $P=b^3-1$ be cube-free with $b\equiv2\bmod6$ and let $N=P^a d^3$, $a\ge2$, $3\nmid a$, $d\ge1$. Consider pairwise coprime positive $N,V,Z$ with $V^3-\varepsilon N=\delta Z^m$ in any placement.

For $b\ge2^{48}$, all but at most six primes $\sqrt b\le m\le b^{2/3}$ give $\max(N,V^3)>P^{am/9}$. The possible exceptions divide the class number of $\mathbb Q(\sqrt[3]P)$. The admissible $b$ have positive lower density. [Proof](../../proofs/CubicUnitFamily.md) · [Research record](../../research/results/cubic-units.md#cubic-unit-family-with-moving-exponent) · [Arithmetic checks](../../scripts/verify_cubic_family.py)

For $b\ge8$, if prime $m\ge73$ divides $P$ and avoids that class number, **there is no solution for $d\le P^{am/144}$**, even for arbitrarily large $V$. Eight certified pairs $(b,m)$ are $(8,73),(14,211),(20,421),(32,151),(38,1483),(44,283),(50,2551),(56,103)$. [Proof](../../proofs/CubicRamifiedExclusion.md) · [Research record](../../research/results/cubic-units.md#ramified-cubic-unit-exclusions) · [Class certificates](../../scripts/verify_cubic_ramified.gp)

For $b\ge2^{48}$, extend the prime range to **all $m\ge\sqrt b$** with $m\nmid h_{\mathbb Q(\sqrt[3]P)}$. For $V,Z>1$, no solution exists with $d\le P^{a m^{1/8}}$ at any cube size. More precisely $d>P^{am/450}$ for $m\le b^{2/3}$ and $d>P^{am/(1100(\log m)^4)}$ thereafter. At most six primes in this entire range can divide the class number. The real norm removes complex phases. At a totally ramified prime both comparison numbers reduce to cube roots of unity. [Proof](../../proofs/CubicNormExclusion.md) · [Record](../../research/results/cubes.md#all-large-primes-in-the-moving-cubic-family) · [Checks](../../scripts/verify_cubic_norm_exclusion.py)

## A cubic exponent bound from one ramified prime

Take $V^3-\varepsilon N=\delta Z^m$ with pairwise coprime positive $N,V,Z>1$, prime $m\ge5$, $3\nmid Z$, and any $q\mid N$ with $3\nmid v_q(N)$. Suppose $m$ avoids the class number of $\mathbb Q(\sqrt[3]N)$ and choose a norm-one unit $g$ generating its units modulo $m$th powers. Write $B=\max(1,h(g),\log q)$, $\lambda=v_q(N)\log q/\log N$, $T=10+\log m$ and $H=\log\max(N,V^3)/3$.

Then $m\le240000 B^2T^2/\lambda$. If $m>240000 B T^2/\lambda$ then $H\le40000 B^2T^2/\lambda$. For fixed cube-free $U$ and $N=U^a$, $3\nmid a$, this bounds the exponent independently of $a$ even for comparable terms, allowing the class number divisors separately. The unit height and the prime's share of the selected term remain variable for unrestricted bases. [Proof](../../proofs/CubicRamifiedPrimeBound.md) · [Record](../../research/results/cubic-units.md#cubic-exponent-from-one-ramified-prime) · [Checks](../../scripts/verify_cubic_norm_exclusion.py)

## A cubic exponent cutoff from prime support alone

For the same primitive signed equation with $N$ noncubic and prime $m\ge5$, let $R$ be the regulator of $\mathbb Q(\sqrt[3]N)$ and $T=10+\log m$. When $3\nmid Z$ and $m$ avoids the class number, for any $q$ with $3\nmid v_q(N)$ write $\lambda=v_q(N)\log q/\log N$. Then $m\le4\cdot10^7 R T^2/\lambda$. A basis change keeps the coefficients at most $5m$ while replacing the quadratic cost in the unit height by a linear one. [Proof](../../proofs/CubicUnitLattice.md) · [Record](../../research/results/cubic-units.md#linear-unit-cost-for-the-cubic-exponent) · [Checks](../../scripts/verify_cubic_unit_lattice.py)

With **no restriction on the class number or on $Z$ modulo 3**, write $D=\prod_{q\mid N,\ 3\nmid v_q(N)}q$ and $J=\operatorname{rad}(N)/D$. Then $m\le10^{35}D J^2(1+\log(DJ))^4$. For a cube-free base $U$ with $N=U^a$, $3\nmid a$, this has $J=1$. A third generator accounts for the two places above 3 when necessary. Norms control residue orders in the logarithm estimate even after extracting roots in the cubic field. The result bounds $m$ for fixed support but allows the primes of $N$ to grow. [Proof](../../proofs/CubicRadicalCutoff.md) · [Record](../../research/results/cubic-units.md#cubic-exponent-from-the-base-radical) · [Checks](../../scripts/verify_cubic_unit_lattice.py)

## Cubic exclusion for a family at exponent 23

Put $P=2^{23}-1=47\cdot178481$. For pairwise coprime positive $N,V,Z$ with $V^3-\varepsilon N=\delta Z^{23}$, $N=P^a d^3$, $a\ge2$, $3\nmid a$ and $d\ge1$, one has $\max(N,V^3)>P^{201a/100}$. For $d\le P^{101a/300}$ the cube exceeds this threshold. The class number of $\mathbb Q(\sqrt[3]P)$ divides 105. A Cauchy estimate improves the exponent from $11/8$. [Sharper proof](../../proofs/CubicPade23Sharp.md) · [Earlier proof](../../proofs/CubicPade23.md) · [Research record](../../research/results/phase.md#cubic-pade-exclusion-at-23) · [Class check](../../scripts/verify_cubic_pade_23.gp) · [Rational estimates](../../scripts/verify_cubic_family.py)

For $d=T^{23}$ with $1\le T\le P^{a/200}$, every remaining candidate satisfies $a\equiv1\bmod69$, class $i=1$ and nonzero phase $t$. The [infinite-place comparison](../../proofs/CubicPadeInfinity.md) at worker revision `7a7c4dc` excludes the centered branch in combination with the sharper lower bound and split residue tests. [Sieve proof](../../proofs/CubicClassSieve.md) · [Sieve record](../../research/results/cubes.md#surviving-cubic-class-at-23) · [Phase record](../../research/results/phase.md#infinite-places-of-the-cubic-comparison-at-23) · [Residue replay](../../scripts/verify_cubic_class_sieve.py) · [Phase replay](../../scripts/verify_cubic_pade_infinity.py)

For $T=1$, $a=1+69j$, $j\ge1$, the worker's calculation at revision `32c3b42` forces a product of full prime powers in $V+\varepsilon P^{23j}$ exceeding $(P/2048)V^{17/23}$. Their primes are $1\bmod69$ and split completely in $\mathbb Q(\sqrt[3]P)$. Separate primitive local points exist at every finite set of primes for either parity of $Z$. [Proof](../../proofs/CubicReferenceDifference.md) · [Research record](../../research/results/phase.md#prime-powers-in-the-cubic-reference-difference) · [Local checks](../../scripts/verify_cubic_reference_difference.py)

The worker's follow-up at revision `bda39d6` bounds this product by $1771\cdot2^{20}V^{20/23}$ and gives $\log G/\log V=9240/12167+o(1)$ with an explicit error. This is compatible with $17/23$. All 70 orbits of triples of distinct nonidentity roots occur when $\log V\ge2\cdot10^{17}$. The branch remains open. [Proof](../../proofs/CubicSplitMass.md) · [Research record](../../research/results/phase.md#size-of-the-cubic-reference-split-part) · [Orbit and dimension checks](../../scripts/verify_cubic_split_mass.py)

At worker revision `e5f528f`, the signed multiplicities at all $q\equiv1\bmod23$ dividing the reference difference determine a cyclotomic ideal that recovers the candidate. The quadratic class projection separates 55 mixed and 15 monochromatic orbits. A mixed occurrence at 277 of depth one requires compensation. For $\log V\ge8\cdot10^{17}$ the uniqueness statement survives deletion of the ten inverse-pair orbits and three other fixed good orbits. No individual compulsory orbit has been excluded. [Proof](../../proofs/CubicOrbitArithmetic.md) · [Research record](../../research/results/phase.md#global-constraints-on-the-70-cubic-orbits) · [Checks](../../scripts/verify_cubic_orbit_arithmetic.py)

The worker at revision `1e2141f` found eleven exact logarithmic depths at each factor of $P$. For fixed $j\ge1$, either sign and any fixed precision $k>11j$, arbitrarily large examples compensate the class at 277, match the prescribed local quotients at 47, 178481 and 23 and achieve bounded errors in all 106 orbit log weights. They fail rational cubic reconstruction. The shrinking archimedean condition and the common global root remain open. [Proof](../../proofs/CubicRayCompensation.md) · [Research record](../../research/results/phase.md#compensation-in-the-signed-cubic-ideal) · [Checks](../../scripts/verify_cubic_ray_compensation.py)

At worker revision `042e8ef`, the equation separates 23 possible limiting ratios of the pair sum to the squared trace of $2c$, and determines the norm by rounding. When $\log V\ge8\cdot10^{17}$ the primes and signed vectors on any nine fixed good orbits without inverse pairs determine at most one candidate. Exact reconstruction and shrinking proximity alone allow infinitely many relaxed examples that fail the ratio test. [Proof](../../proofs/CubicTraceRecovery.md) · [Record](../../research/results/phase.md#recovering-a-cubic-candidate-from-nine-orbits) · [Checks](../../scripts/verify_cubic_trace_recovery.py)

At worker revision `7d182ee`, the normalized trace $q$ is the exact common denominator of two continued fraction convergents for one of 23 phases. The 20 monomials through degree five give convergents with exact denominators $q^d$ in degree $d$. The two numerators satisfy simultaneous congruences modulo $q$, including a root test for a degree-23 polynomial with Galois group $S_{23}$. Possible $q$ have density zero among integers. This does not imply that the convergents miss them. [Proof](../../proofs/CubicTraceDenominator.md) · [Record](../../research/results/phase.md#the-recovered-trace-as-a-simultaneous-denominator) · [Checks](../../scripts/verify_cubic_trace_denominator.py)

## A finite exclusion for the simultaneous trace denominator

On the surviving exponent-23 branch with $P=8388607$ and $a=1+69j$, $j\ge1$, [92 determinant certificates](../../proofs/CubicDenominatorCutoff.md) force $q>2^{145000}$ and $V>10^{1000000}$. The four closed bands cover all 23 phases. Larger denominators remain open. [Finite exclusion record](../../research/results/phase.md#finite-exclusion-for-the-simultaneous-trace-denominator)

For the [two trace approximations](../../proofs/CubicTraceDenominator.md) with common denominator $q$, adding the numerators gives $|q(U+W)-p|<2^{39}q^{-21/2}$. A second coprime pair would give a nonzero integer of absolute value less than one anywhere in the certified bands. [Replay with rigorous intervals](../../scripts/verify_cubic_denominator_cutoff.py)

## A uniform count for simultaneous cubic approximations

On that same exponent-23 branch, [at most one simultaneous approximation per phase](../../proofs/CubicPhaseUniqueness.md) survives at arbitrarily large denominators. With the centered phase excluded, there are **at most 22 candidates** across all $j\ge1$ and both signs. The comparison needs two points and gives no upper bound for a lone denominator. [Uniqueness record](../../research/results/phase.md#one-simultaneous-denominator-per-cubic-phase)

For each fixed pair $(U,W)$ the count applies to all primitive triples $(q,p,r)$ with $q\ge2^{30}$ and both approximation errors below $2^{38}q^{-23/2}$. A four-column Wronskian certifies a nonzero derivative for a two-point comparison at every height ratio left by the finite bands. [Exact replay](../../scripts/verify_cubic_phase_uniqueness.py)

## A common size interval for different cubic phases

For $P=8388607$ and $a=1+69j$ on the surviving exponent-23 branch, [a comparison at 47 and 178481](../../proofs/CubicCrossPhase.md) leaves **at most one candidate across all phases and both signs** with $P^{2.01a}<V^3\le P^{46a/19}$. The overall ceiling remains 22. [Cross-phase record](../../research/results/phase.md#cross-phase-comparison-at-23)

At the two ramified primes all genuine candidates approach the same local roots. At infinity two distinct phase targets have 506 ordered conjugate pairs, limiting direct polynomial contact. The proof uses nine exact interpolation checks and a family of overlapping intervals for the ratio of logarithmic heights. [Replay](../../scripts/verify_cubic_cross_phase.py)

## Mixed contact at large cube sizes

For two distinct phases with both $V_i^3\ge P^{5a_i}$, [combining finite and infinite Taylor orders](../../proofs/CubicMixedContact.md) falls short of the direct degree cost after the known factors are removed. This limitation applies to polynomial products of any degree in the two oriented ratios. It leaves open cancellation and sharper denominator bounds. [Comparison record](../../research/results/phase.md#mixed-finite-and-infinite-contact-at-23)

On the same exponent-23 branch the [trace of a cubic quotient](../../proofs/CubicPairTrace.md) gives $\log V_2/\log V_1>31/15$ for any such pair ordered by height. Across the whole branch, removing at most one candidate leaves every ratio above $5/4$, and above $17/6$ when $a_1\le a_2$. The absolute count remains at most 22. [Spacing record](../../research/results/phase.md#height-separation-by-the-trace-of-a-cubic-quotient)

A [product of three ratios](../../proofs/CubicTriple.md) cancels the phases with total absolute weight at most ten. After the same possible exception is removed, any three phases in arithmetic progression modulo 23 require $\log V_3/\log V_1>5.27$ in height order. This rules out some configurations allowed by the pair bounds and leaves the count unchanged. [Triple record](../../research/results/phase.md#cancellation-of-three-cubic-phases)

After the same exception, [four phases](../../proofs/CubicPhaseSets.md) can add a restriction with total absolute weight four or six. With five or more phases the direct cost already exceeds the gain by the pair bounds. The inequalities admit abstract weights for all 22 phases. [Larger sets record](../../research/results/phase.md#cancellation-of-larger-cubic-phase-sets)

On the surviving branch at $P=8388607$, each nonconstant remainder earns less than 99.9% of the direct bidegree cost in this comparison. Each coordinate binomial breaks even and the difference factor satisfies the earlier pair estimate. The global ceiling remains 22. [Dimension and margin checks](../../scripts/verify_cubic_mixed_contact.py)

## Comparing two representatives and clearing cubic phases

In the [earlier parts](../../proofs/BinomialHeightGap.md), at most eight triples satisfy $h(w)\ge64\log(2^{14}m^4)$ per part for any $m\ge3$. There is at most one for $m\ge6$, and for $m=5$ after doubling the rounding denominator. The proof compares local gains from two consecutive Padé forms with a lower bound on the height ratio. No height ceiling is used. [Proof](../../proofs/BinomialPadeSeparation.md) · [Comparison record](../../research/results/binomial.md#pade-comparison-in-one-power-class) · [Count record](../../research/results/binomial.md#uniqueness-of-large-binomial-ratios) · [Checks](../../scripts/verify_binomial_pade.py)

For irrational cubic $\alpha$ on the missing-root branch, the worker's calculation at `1bb77b4` proves that all $m^2$ phase pairs occur. Clearing them for a fixed polynomial of degree $D$ gives total contact at most the product polynomial's actual degree $n\le mD$. The bound is sharp and leaves no strict gain from contact alone. [Proof](../../proofs/CubicPhaseContact.md) · [Record](../../research/results/phase.md#contact-after-clearing-both-cubic-root-phases) · [Exact jets](../../scripts/verify_cubic_phase_contact.py)

## Counts from the inverse trace and a height gap between triples

The [inverse trace](../../proofs/InverseTraceCount.md) bounds the number of units of specified norm in a fixed degree-$m$ extension by $\exp((6m)^{3m}(r+1))$, where $r$ is the relative unit rank for the allowed places. The worker's [one-line argument](../../proofs/InverseTraceLine.md) at `23d11e6` gives at most 1,470 integer exponents on the square control $17^3+2^7=71^2$ and isolates zero after a computable power depending on the direction. The [dyadic calculation](../../proofs/InverseTraceLine.md#a-sharper-count-at-two) improves the original-line bound to **434**. The square lies outside Beal. [Group record](../../research/results/traces.md#inverse-trace-on-the-relative-unit-group) · [Line record](../../research/results/traces.md#inverse-trace-count-on-one-unit-line) · [Replay](../../scripts/verify_inverse_trace_line.py)

Independently, let $D>1$ be squarefree. For fixed integers $3\le k\le m$ there are at most $(Dkm)^{64 k^2}$ pairwise coprime triples $N,V,Z>1$ with $\operatorname{rad} N\mid D$ and $V^k-\varepsilon N=\delta Z^m$ in all placements combined. Summing over $m\ge k$ gives at most $D^{100000 k^4}$. No power on $N$ is required. [Height gap proof](../../proofs/BinomialHeightGap.md) · [Record](../../research/results/binomial.md#height-gap-for-two-binomial-ratios) · [Replay](../../scripts/verify_binomial_height_gap.py)

Even an isolated candidate on the missing-root branch gives [a small target](../../proofs/SingleBinomialApproximation.md) of degree $m$ over $K$ and height at most $4\log(k\operatorname{rad}N)$. The local proximity sum differs from $h(V/\alpha)$ by at most $\log(16m)$. Saving one in the coefficient of the approximant height with the stated error would suffice for the open estimate. [Reduction record](../../research/results/binomial.md#small-targets-for-one-binomial-ratio) · [Height question](../../research/results/abc.md#uniform-height-for-binomial-difference-units)
