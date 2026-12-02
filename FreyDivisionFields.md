# Common division fields of the classical Frey curve

Let $X+Y=H$ be a least-height positive primitive Beal counterexample. Write $L_j=\mathbb Q(E[j])$ for $E:y^2=x(x-X)(x+Y)$, with $L_1=\mathbb Q$. Let $p\ge5$ be the largest reduced prime exponent and $m$ the lcm of the other labels coprime to $p$. A label is 4 or an odd prime. Repetitions add no factor to $m$. Write $s^*=(-1)^{(s-1)/2}s$ for an odd prime $s$.

**Theorem.** The image on $E[p]$ is $\mathrm{GL}_2(\mathbb F_p)$. If $m$ is odd, then $L_p\cap L_m=\mathbb Q$. If $m=4t$, then $t=1$ or $t$ is one smaller odd prime. In this case

$$
L_p\cap L_m =
\begin{cases}
\mathbb Q(\sqrt{p^*}) & \text{if an odd-labelled base is }p z^2\text{ or }pt z^2,\quad z\in\mathbb Z,\\
\mathbb Q & \text{otherwise}.
\end{cases}
$$

Here an odd-labelled base means a base with odd **exponent**. It may be even. The base need not carry the label $p$. The result allows every placement and arbitrary multiplicities.

## The equality supplies a transvection

In fact let $X+Y=H$ be any positive primitive sum with $8\mid XYH$, and fix any prime $s\ge5$. The full rational 2-torsion makes $E[s]$ irreducible. A rational $s$-line could be transported to $E/H_1$ for an order-two subgroup $H_1$. For another such subgroup $H_2$, the composite $E/H_1\to E\to E/H_2$ has cyclic kernel of order four, since the dual first map sends $(E/H_1)[2]$ onto $H_1$. Together the two kernels would give a rational cyclic $4s$-isogeny, excluded by the classification. [Chiloyan–Lozano-Robledo, Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8)

Some odd prime $\ell\mid XYH$ satisfies $s\nmid v_\ell(XYH)$. Otherwise reorder $X,Y,-H$ with the even term in the middle and absorb signs into the odd powers. They would give

$$
a^s+2^k b^s+c^s=0,\qquad n=v_2(XYH)\ge3,\quad k=n\bmod s,
$$

with nonzero coprime signed roots and $v_2(b)=\lfloor n/s\rfloor$. Fermat's last theorem excludes $k=0$. Ribet's Theorem 3 excludes $2\le k<s$. For $k=1$, the inequality $n\ge3$ forces $b$ even, so the second assertion of the same theorem applies. If $s$ is a label, the witness $\ell$ divides a term with a different label. This gives a direct proof of the nonempty odd support used in the earlier level argument. [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3) · [Modularity over $\mathbb Q$](https://doi.org/10.1090/S0894-0347-01-00370-8) · [Earlier multiplicity test](ThreePowers.md#a-modular-restriction-on-prime-multiplicities)

At each odd $\ell\mid XYH$, the displayed model has $\Delta=16(XYH)^2$ and $c_4=16(X^2+XY+Y^2)$ a unit. It is minimal and multiplicative there, with good reduction at all other odd primes. At the witness, pass to an unramified extension to split the torus and adjoin $\mu_s$. The ramification index is one for $\ell\ne s$ and divides $s-1$ for $\ell=s$. Thus the Tate parameter still has valuation prime to $s$, since its original valuation is $2v_\ell(XYH)$. Adjoining its $s$th root gives a totally ramified cyclic extension of degree $s$. In the Tate basis of $E[s]$ its generator acts by a nonidentity transvection. This also covers a witness at the residual characteristic itself. [Tate uniformization, Silverman, Appendix C §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=456)

Irreducibility gives a conjugate transvection with a different fixed line. In a basis of the two lines their powers exhaust the upper and lower elementary matrices, since $\mathbb F_s$ is prime. These generate $\mathrm{SL}_2(\mathbb F_s)$. The Weil pairing gives the full determinant and hence the asserted full image. In particular, at every $s\ge5$ a classical CM newform, even after a scalar twist or coefficient-field extension, cannot realize this residual representation. Its residual representation over a splitting coefficient field is induced from a character of a quadratic field. Its projective image lies in a group of order prime to $s$ consisting of diagonal classes and their swaps. The Frey transvection has projective order $s$. [Bennett–Skinner, proof preceding Lemma 4.7](https://doi.org/10.4153/CJM-2004-002-2)

## The intersection

For a smaller odd prime $j<p$, the order $j(j-1)^2(j+1)$ of $\mathrm{GL}_2(\mathbb F_j)$ is prime to $p$. The image at 4 is a 2-group since it acts trivially modulo 2. By the Chinese remainder theorem $p\nmid[L_m:\mathbb Q]$. Restriction to $J=L_p\cap L_m$ therefore kills all order-$p$ elementary matrices in the full image at $p$. They generate the determinant kernel, so $J\subseteq\mathbb Q(\zeta_p)$. For every odd $j$ with full image, $L_j^{\rm ab}=\mathbb Q(\zeta_j)$, where the superscript denotes the largest abelian subfield over $\mathbb Q$. Indeed conjugation by $\mathrm{diag}(-1,1)$ inverts each elementary matrix, putting it in the commutator subgroup in odd characteristic.

Even if the image at 3 is reducible, $L_3^{\rm ab}$ is unramified at every prime $s\ge5$. At good $s$ the whole field is unramified. At multiplicative $s$ inertia on $E[3]$ is trivial or generated by a transvection by the Tate description. In the latter case an irreducible group is full by the two-line argument above. In a reducible group, use the stable line to triangularize. A matrix of determinant $-1$ acts by inversion on the unipotents because its diagonal ratio equals its determinant in $\mathbb F_3^\times$. Again inertia dies in the abelianization.

It follows by induction that the division fields at **any finite set of distinct odd primes** are jointly linearly disjoint for every primitive sum above with $8\mid XYH$. Adjoin the primes in increasing order. At each new $s\ge5$ the smaller fields have product Galois group by induction, so their maximal abelian subfield is the compositum of their abelian subfields. All are unramified at $s$. Their intersection with $L_s$ lies in $\mathbb Q(\zeta_s)$ by the prime-to-$s$ argument. Every nontrivial subfield of $\mathbb Q(\zeta_s)$ ramifies at $s$, proving the induction step.

Now take $m=4t$. The halves of the rational order-two points give

$$
L_4=\mathbb Q(i,\sqrt X,\sqrt Y,\sqrt H).
$$

For $t=3$, a fourth power anywhere in a least counterexample forces full mod-3 image by the marked-half theorem. This is the only use of least height. For every allowed $t$ we consequently have $L_t^{\rm ab}=\mathbb Q(\zeta_t)$. The commutator of $\mathrm{Gal}(L_4L_t/\mathbb Q)$ maps trivially to the abelian first factor and onto the commutator of the second. Thus $(L_4L_t)^{\rm ab}=L_4\mathbb Q(\zeta_t)$ even if the lower fields intersect. [González-Jiménez–Lozano-Robledo, Corollary 2.5](https://arxiv.org/pdf/1511.08578#page=4) · [Full mod-3 image with a fourth power](ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves)

Since $\mathbb Q(\zeta_t)\cap\mathbb Q(\zeta_p)=\mathbb Q$, the cyclic extension $J$ keeps its degree over $\mathbb Q(\zeta_t)$. There it lies in a multiquadratic extension, so $[J:\mathbb Q]\le2$. The unique candidate is $\mathbb Q(\sqrt{p^*})$. By the formula for $L_4$ it occurs exactly when $[p^*]$ is in the rational squareclass span of $-1,X,Y,H$ and, for $t>1$, $t^*$. Indeed $[t^*]$ generates the kernel on rational squareclasses after adjoining $\zeta_t$. Removing signs, a product of selected positive squarefree parts of $X,Y,H$ must equal $p$ or $pt$. Their prime supports are disjoint. The selected part containing $p$ must itself equal $p$ or $pt$, and either value suffices. A fourth power has squarefree part one and an odd power has the square class of its base. This proves the criterion.

The joint image is the product of the two actual images when $J=\mathbb Q$. In the exceptional case it is exactly the index-two subgroup of pairs acting alike on $\sqrt{p^*}$, with the $p$-side character given by the Legendre symbol of the determinant. Within the lower level $4t$ for $t>1$, the same argument gives $L_4\cap L_t=\mathbb Q(\sqrt{t^*})$ precisely when an odd-labelled base has squarefree part $t$, and $\mathbb Q$ otherwise. Comparison representations that realize the individual torsion actions inherit these relations. This test leaves full-image non-CM targets and gives no additional exclusion of primitive equalities by their bases. [Earlier comparison of traces and signs](JointFreyComparisons.md)

Both intersection degrees already occur with two exact powers. For any prime $p\ge5$ and $k\ge1$, take $Y=2^{4k(p-1)}$. With $X=p^p$ the field $L_4$ contains $\sqrt{p^*}$, whereas with $X=3^p$ we have $H=X+Y\equiv4\bmod p$ and $p\nmid XYH$, giving $L_p\cap L_4=\mathbb Q$. Both sums are primitive. These controls impose no power condition on $H$.

Lean checks the dyadic coefficient and parity, the vanishing of every prime-to-$p$ quotient of $\mathrm{SL}_2(\mathbb F_p)$, the chord identity for the halves, and the squarefree-carrier divisibility step. The local, Galois and modular-form arguments above are written proofs. [Four certificates](ThreePowers.lean)
