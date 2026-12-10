# Prime valuations of the middle Selmer group at level 19

Let $M=\operatorname{Sel}^{\lambda}(B)$, $m=\dim M$, and let $E/F$ be the cubic extension of bitangent and triple fields. For rational primes $R$, write $c_{L,R}=\dim_{\mathbf F_2}\mathrm{Cl}(\mathcal O_{L,R})[2]$. Put $\Sigma=\{2,3,5,19\}$. Then

$$m\le\min\{12+c_{E,\Sigma}-c_{F,\Sigma},\;8+c_{E,\{5,19\}}-c_{F,\{5,19\}},\;20+c_{E,\varnothing}-c_{F,\varnothing}\}.$$

Every squareclass in the image of $M$ in $E^\times/E^{\times2}$ has even valuations away from 19. The parity vectors at the two places above 19 each span at most a line. At $\sqrt5=9\bmod19$, the only possible nonzero vector is supported on the degree-one and degree-two primes. At $\sqrt5=-9\bmod19$, the only possible nonzero vector is supported on two of the three degree-six primes over the degree-six triple-field prime.

The previous norm-square candidate space had dimension exactly $33+c_{E,\Sigma}-c_{F,\Sigma}$. Thus the Selmer group has **codimension at least 21** inside that space, for every value of the unknown class ranks. The subsequent reciprocity calculation gives $m=q+2$ and shows that the global middle classes have square coordinates at every prime above 19. [Exact middle dimension](MiddleReciprocity19.md) [Original candidate dimension](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Pairing criterion](SelmerLift19.md) · [Exact cohomology test](MiddleIncidence19.md)

## Odd-place calculation

At 3 and 19 the ramification indices on the 27 singular vectors are prime to the residue characteristic $p$. Wild inertia is normal in inertia and has trivial orbits because their sizes divide these indices. It acts trivially on $W$ and admits no homomorphism to its additive group. Write $t,f$ for the actions of tame inertia and Frobenius, $q$ for the residue cardinality, and $N_j(t)=1+\cdots+t^{j-1}$. A cocycle with values $a,b$ on the two generators satisfies

$$(1+t^q)b=N_q(t)a+fa.$$

For a decomposition orbit represented by $s$, let $e$ be its inertia orbit size and $d$ its residue degree. Choose $k$ with $t^kf^ds=s$. The pulled-back quadratic character at this prime has inertia and Frobenius values

$$\langle N_e(t)a,s\rangle,\qquad \langle N_k(t)a+t^kN_d(f)b,s\rangle.$$

Its inertia value is the parity of its valuation. The verifier checks all $t,f$ consistent with the local orbit degrees in the order-1296 stabilizer of the global spread. It checks simultaneous changes of basis and replacements of a Frobenius lift by an inertia multiple only once. The ranks of the squareclass image, its valuation projection and the image of unramified $W$-classes are $(4,0,2)$ at 3, $(1,1,0)$ at $19,+9$ and $(2,1,1)$ at $19,-9$. The remaining exceptional odd place over 5 has $H^1(K_v,W)=0$.

At 2 the good abelian schemes give a finite flat middle kernel $\mathcal W$. Each $u\in W(E_w)$ extends to an integral section by properness. Pairing the integral Kummer torsor against $u$ gives a $\mu_2$-torsor over $\mathcal O_{E_w}$, hence a unit squareclass. The same integrality holds away from $\Sigma$ by good reduction. [Česnavičius, Selmer groups as flat cohomology groups](https://arxiv.org/abs/1301.4724)

## Global dimensions

The global map from $H^1(K,W)$ into squareclasses is injective and has square norm to $F$. A quadratic character unramified at all finite places, trivial at the real places and trivial at all primes above $R$ is a character of $\mathrm{Cl}(\mathcal O_{L,R})$. Corestriction maps these characters for $E$ to those for $F$ and splits by restriction since $[E:F]=3$. Its kernel has dimension $c_{E,R}-c_{F,R}$.

Corestriction preserves unramified characters even at primes ramified in $E/F$. Under local reciprocity it evaluates a character of $E_w^\times$ on the image of $F_v^\times$, which sends units to units. Sum over $w\mid v$. Restriction also preserves unramified and split characters, and corestriction after restriction multiplies by three. [Functoriality of local reciprocity, Milne, Chapter III](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

For the first bound, impose zero localizations at $2,3,19+,19-$, costing at most $8+2+1+1=12$ dimensions. The resulting characters are unramified everywhere and split above $\Sigma$ and at every real place.

For the second bound, require an unramified $W$-localization at 2 and zero at both places above 19. The unramified subgroup at 2 has dimension $\dim(W^I)_{\mathrm{Frob}}=\dim W^{G_v}=2$. This group lies in the Kummer image. Indeed its cocycles on an unramified extension have integral values by properness and define integral finite flat torsors by descent. Lang's theorem and Hensel lifting give $H^1(\mathcal O_v,\mathcal B)=0$, so these torsors are Kummer classes. The conditions cost at most $(8-2)+1+1=8$. At 3 all projected characters are already unramified by the calculation above. The residual characters split over 5 and 19 and at all real places.

For the third bound, imposing even valuations at the primes above 19 costs at most two dimensions. The group of squareclasses with even valuations everywhere is an extension of ordinary ideal two-torsion by unit squareclasses. The norm on each term splits by inclusion. The ordinary unit squareclass ranks are 30 and 12, yielding the constant $2+30-12=20$.

## A finite modulus for the remaining characters

The two norms also isolate the unramified contribution in a quotient of the ideal class group. Its dimension gives a lower bound for $m$ and an early test of the sharp rank-two route. [Ideal class quotient](StrictClasses19.md)

Let $T_{19}$ consist of the two possible primes above $+9$ and the three degree-six primes above the degree-six block at $-9$. Every candidate from $M$ gives a quadratic ray class character of $E$ of conductor dividing

$$4\mathcal O_E\prod_{\mathfrak q\in T_{19}}\mathfrak q.$$

At a dyadic prime the squareclass has a unit representative $u$. The order generated by $\sqrt u$ has discriminant $4u$, so the relative discriminant divides $(4)$. At odd primes all possible ramification is tame and supported on $T_{19}$. Quadratic conductor–discriminant equality gives the stated modulus. Each real place splits, as do all primes above 5. This gives a finite character computation to which the two global norms and the remaining local Kummer conditions apply. [Local conditions](SelmerLift19.md#the-local-middle-conditions) · [Valuation verifier](../scripts/verify_middle19_valuations.py)
