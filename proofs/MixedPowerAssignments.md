# Both power tests on one term

Let $X+Y=H$ be positive and primitive, with all three terms nonunit powers of independently chosen reduced exponents (4 or an odd prime). Write $T_0=T/(2^{v_2(T)}3^{v_3(T)})$. The question is whether some $T_0$ is neither a cube nor a fourth power. Its two witnessing primes may differ.

**Theorem.** If this fails, exactly one of the three terms is a genuine cube or fourth power. It is the odd term prime to 6. The even term and the odd multiple of 3 must be powers of **distinct** primes at least five. In particular the requested witnesses exist on one term at every height if two terms are genuine cubes or fourth powers, if $3\nmid XYH$, or if 6 divides one term. The table below gives 54 remaining signed coefficient equations up to exchanging summands. The earlier finiteness theorem covers these equations but permits isolated points. [Finiteness outside fixed primes](CommonPowerFreePrimes.md#what-must-grow-on-one-term)

The subsequent primitive-list comparison excludes all three placements of $2x^3,3y^3,z^4$, leaving 51 signed equations in the table below. [Classification and exclusions](MixedPrimitiveLists.md)

## A cube and a fourth power

**Proposition.** For a prime $p\ge5$, a primitive signed equation $u^4+v^3=c^p$, with $|u|,|v|,|c|>1$, forces $\gcd(c,6)=1$. All placements of a positive equality with these labels are included. Multiply its signed relation by the sign of the fourth power and absorb the other two signs into their odd roots. The signed $(3,4,5)$ theorem excludes $p=5$. At $p=7$ the complete primitive $(2,3,7)$ list has no nonzero solution with its square coordinate a square in absolute value. [Siksek–Stoll, Theorem 1.1](https://arxiv.org/pdf/1103.1979#page=2) · [Poonen–Schaefer–Stoll, Theorem 1.1](https://math.mit.edu/~poonen/papers/pss.pdf#page=1)

For $p\ge11$ use the signed equation $A^2+B^3=c^p$. Freitas–Naskręcki–Stoll prove irreducibility and give a global quadratic twist $d\in\{\pm1,\pm2,\pm3,\pm6\}$ for which the $p$-torsion of $F:y^2=x^3+3Bx-2A$ matches a listed rational elliptic curve. Their Tables 1–3 restrict this *same* twist and curve at 2 and 3. This input is unconditional, including $p=11,13$. [Freitas–Naskręcki–Stoll, Lemma 2.3 and Proposition 2.4](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5) · [Local tables](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=9)

*Even target.* Choose the sign of the odd $A$ so $A\equiv1\bmod4$. Then $B\equiv-1\bmod8$. Table 1, row 1 gives $54\mathrm{a}1$ and $d=1,-3$, both squares modulo 7. Its model $y^2+xy=x^3-x^2+12x+8$ has trace $-1$ at 7. If $7\mid c$, the Frey curve is multiplicative with $v_7(\Delta)=p v_7(c)$, since $\Delta=-1728c^p$ and $c_4=-144B$ is a unit. The Tate representation at a multiplicative prime $q\ne p$ has residual trace $\pm(q+1)$ and is unramified when $p\mid v_q(\Delta_{\min})$. At 7 this gives $\pm8$, incompatible with $-1$ modulo $p$. At good reduction, if $A\in\{0,1,2,4\}\bmod7$, the possible traces are exactly
$$
                  -5,-3,0,1,2,4.
$$
This count uses every $B\bmod7$ with $A^2+B^3\ne0$, including $7\mid AB$ where applicable. Thus the chosen $A$ must be a nonsquare unit at 7. For $A=u^2$ it is a square and already $1\bmod4$. The same contradiction holds for $A=-3u^2$ with $u$ odd, since $-3\equiv4\bmod7$. [Exact point counts](../scripts/verify_mixed_power_assignments.py) · [Lean check of the good-fibre trace at 7](../lean/ThreePowers.lean)

*Target divisible by three.* Take $A=u^2$ and $3\mid c$. We may take $c$ odd by the even-target proof. Primitivity and reduction modulo 9 give $B\equiv-1\bmod3$, $A\equiv\pm1\bmod9$. Since $A$ is a unit square it is $1\bmod9$. Table 2, row 1 forces $96\mathrm{a}1$ and $d=-3,6$. An even $u$ gives $4\mid A$, incompatible with this curve by Table 1, row 2. Hence $A$ is odd, $B$ even. The only compatible dyadic row is 5, so $B\equiv2\bmod8$ and the global twist is $d=6$.

The model $96\mathrm{a}1:y^2=x^3+x^2-2x$ has trace $-6$ at 17. For $p\ne17$, take all $A=u^2\bmod17$, all $B\bmod17$ of good reduction and both signs of the multiplicative trace $18$ if $17\mid c$. The absolute differences from $-6$ for the 6-twist are
$$
                    1,2,3,4,6,7,8,9,10,12,13,14,24 .
$$
Thus $p=13$, or $p=17$ where we made no trace comparison. At 3 the two minimal discriminant valuations for the twisted Frey curve and $96\mathrm{a}1$ are $-3\bmod p$ and 2. The isomorphism is symplectic exactly when $(-6/p)=1$. At 2 Lemma 5.2, row $i_2=5$, forces it to be symplectic for either value of $(2/p)$. An unramified quadratic twist in this dyadic statement is trivial on inertia, where the type is already determined. A global isomorphism has one square class for its Weil-pairing multiplier. For $p=13,17$, $-6$ is a nonsquare, a contradiction at both remaining exponents. [Multiplicative comparison at 3](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=17) · [Lemma 5.2 at 2](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=18) · [Trace and square-class replay](../scripts/verify_mixed_power_assignments.py)

The signed exclusions for $(3,3,4)$ and $(3,4,4)$ show that the whole target $|c|^p$ can be neither a cube nor a fourth power. Since $c$ is prime to 6, the target itself supplies both required primes at every height in this family. [Signed exclusions](ReciprocalRadical.md#the-partition)

## The remaining coefficient equations

Suppose the term test fails. Every term is a cube or fourth power outside 6. For each such choice $d_T\in\{3,4\}$ reduce its 2- and 3-valuations modulo $d_T$. The uniform all-cube and all-fourth assignments are impossible by the two prime-existence theorems. For each mixed tuple in the original order $X,Y,H$, either prime has $1+\sum_T(d_T-1)$ possible assignments of its remainder by primitivity. This gives $3\cdot8^2+3\cdot9^2=435$. The roots at this stage are unrestricted integers. [Cube-free prime](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) · [Fourth-power witness on an odd term](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

Two genuine cubes are impossible in a failure. For a remaining prime label at least five the signed two-cube theorem already gives both witnesses on its target, and two cubes with third label 3 or 4 are excluded. Two genuine fourth powers on opposite sides are excluded by the difference theorem. On the same side their sum cannot be even, since the sum of two odd fourth powers has 2-valuation one. The sum is prime to 3, since at most one of the two roots is divisible by 3. Its being prime to 6 forces the whole sum to be a cube or fourth power under failure, excluded by the sum-of-fourths theorem or Fermat. With a genuine cube and a genuine fourth power, their companion would have a prime label $p\ge5$. The proposition makes that companion prime to 6, so it too would be a cube or fourth power. This proves there is at most one genuine power of either low degree. [Signed two-cube theorem](CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) · [Published small-signature inputs](ReciprocalRadical.md#the-partition) · [Bennett, §1](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1)

At least one term is prime to 6, and each such term is a genuine cube or fourth power. Thus 2 and 3 must belong to different terms $E,M$, respectively. Write $O$ for the third term. In every auxiliary presentation of a failure,
$$
 E=2^i x^a,\qquad M=3^j y^b,\qquad O=z^g,\qquad
 0<i<a,\quad 0<j<b,\quad a,b,g\in\{3,4\}.
$$
The original exponents of $E,M$ are primes $P,p\ge5$. A common label would give a signed sum of two $p$th powers equal to a cube if $g=3$, or to the square $(z^2)^2$ if $g=4$. This contradicts Darmon–Merel, using modularity over $\mathbb Q$ for the cube case. This argument also applies to any common prime label in alternative presentations of $E,M$. The label originally selected for $O$ can be different from $g$. [Darmon–Merel, Main Theorem (2)–(3)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Modularity over the rationals](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1)

The original powers give the exact depths and unit factors
$$
  E=2^{Pk}u^{aP},\qquad M=3^{ph}v^{bp},\qquad O=w^\gamma,\qquad
  Pk\equiv i\bmod a,\quad ph\equiv j\bmod b,                    \tag{1}
$$
where $k,h\ge1$, $u,v,w$ are positive and prime to 6, $w>1$, and the three terms are pairwise coprime. If $r$ is the originally selected label on $O$, take $\gamma=\mathrm{lcm}(g,r)$ and $z=w^{\gamma/g}$. This follows valuation by valuation, including when $r$ equals $P$ or $p$. Likewise $P,p$ are prime to 12, so every valuation outside 6 on the respective original base is divisible by $a,b$. No upper bound on a valuation or restriction on repeated prime factors has entered.

* The two odd terms cannot both have auxiliary degree 4, by the odd-term theorem. If $a=g=3$, the relation modulo 9 requires $2^i\equiv\pm1\bmod9$, since $9\mid M$ and the unit cubes are $\pm1$. Neither $i=1$ nor $i=2$ works.
* If $a=g=4$, reduction modulo 3 forces $M=E+O$ for odd $i$, and $M=|E-O|$ for $i=2$. In the first case $z^4+2(2^{(i-1)/2}x^2)^2$ is a $p$th power. Bennett–Ellenberg–Ng's only positive coprime solution at exponent at least four has fourth-power root 1. Here $z>1$. In the second case the two odd signed factors $z^2+2x^2,\ z^2-2x^2$ are nonzero and coprime and their product is a signed $p$th power. Their difference $(2x)^2$ would be a signed sum of two coprime $p$th powers, excluded by Darmon–Merel. [Bennett–Ellenberg–Ng, Theorem 1](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1) · [Darmon–Merel, Main Theorem (2)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2)
* If $g=3,\ a=4,\ i=2$, then $E=(2x^2)^2$ and $x$ is even because $v_2(E)=Pk\ge5$. With $M$ the signed $p$th-power target, $A=2x^2$ is $0\bmod4$, inconsistent with $96\mathrm{a}1$ at $p\ge11$ since $3\mid M$. For $p=7$ the complete list has no nonzero target divisible by 3. Hence $p=5$.
* If $g=3,\ b=4,\ j=2$, then $M=(3y^2)^2$. With the even $P$th-power target $E$, take $A=-3y^2$ in the trace test at 7. This excludes $P\ge11$. At $P=7$ the only nonzero even target base in the list has $|A|=71$, impossible for $3\mid A$. Hence $P=5$. The two requirements of exponent five cannot coincide. [Complete exponent-seven list](https://math.mit.edu/~poonen/papers/pss.pdf#page=1)

Each entry allows three choices of height $H$, namely $E,M,O$. The other two terms add to it. The counts include these three placements.

| $(a,b,g)$ | $(i,j)$ | Additional label restrictions | Signed equations |
|---|---|---|---:|
| $(3,3,4)$ | $\{1,2\}\times\{1,2\}$ | $P\ne p$ | 12 |
| $(4,3,3)$ | $\{1,2,3\}\times\{1,2\}$ | $P\ne p$, and $i=2$ forces $p=5$ | 18 |
| $(4,4,3)$ | $\{1,2,3\}^2\setminus\{(2,2)\}$ | $P\ne p$, and $i=2$ forces $p=5$, $j=2$ forces $P=5$ | 24 |

For an originally selected high label $r$ on $O$, Darmon–Merel also excludes $r=p$ when $E$ is a square and $r=P$ when $M$ is a square. This applies in particular at $a=4,i=2$ and $b=4,j=2$, respectively. Every row can still be tested with $r=g$.

There are 108 ordered assignments after the stated tests, 60 of type $(3,3,4)$ up to permutation and 48 of type $(3,4,4)$. Exchanging summands gives exactly two assignments per table entry and placement because the three coefficient roles are distinct. The argument applies to every auxiliary presentation. Each of $E_0$ and $O$ must have a unique degree among 3 and 4, since choosing $a=g$ was excluded for either degree. Consequently $r=g$ or $r$ is a prime at least five, and $\gamma$ is respectively $g$ or $gr$. A twelfth power for $E_0$ or $O$ is impossible under failure. In particular the term test holds whenever $E$ is a power of two. Multiple descriptions of $M$ may occur. The counts describe coefficient equations.

## What the local conditions leave open

Fix any table entry, height placement, permissible labels $P,p,r$, and positive $k,h$ satisfying (1). At 2 at least one odd term has cube degree, so its unit occurs to an odd exponent $bp$ or $\gamma$. Fix the other units at 1 and solve for that one using the odd-power automorphism of $\mathbb Z_2^\times$. The required right side is a unit for each sign placement, including after division by $3^{ph}$. At 3, $a,g$ are different. Write the equality with signs on $E,M,O$. Set $v=1$ and choose the sign of the cube-degree unit among $E,O$ to make the equation hold modulo 3 with the fourth-degree unit equal to 1. The derivative in the latter variable is a unit because its exponent is 4 or four times a prime at least five. Hensel's lemma gives an exact solution over $\mathbb Z_3$. Both constructions have the original depths $Pk,ph$. The Chinese remainder theorem realizes the two local data to arbitrary prescribed finite precision with positive $u,v,w$.

These are local points. What is missing is an integer point exclusion with the **two different prime powers in (1) on the same primitive addition**. For example, $2^{Pk}u^{3P}+3^{ph}v^{3p}=z^4$ with $Pk,ph\not\equiv0\bmod3$ still requires this global step. The finite-height theorem does not identify all of its possible exceptional points. Even after eliminating every remaining equation, the two witnessing primes on one term could still be distinct and Beal would remain open.

Run `python3 -B verify_mixed_power_assignments.py` for both Frobenius counts, the ordered inventory and local lifts four digits beyond both depths in every row, for $r=g$ and $r=19$. Adding `--list` prints the 54 rows. The Lean declarations `Beal.mixed_fourth_trace_seven` and `Beal.mixed_fourth_difference` verify the good-fibre calculation at 7 and the signed quartic factor identities. The full source (SHA-256 `fbd9395f86ac4cc333688359412de437b534b941da2f6e9ac970e463569cb54d`) passed on `len` with Lean 4.36.0, using `/opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin` from `/opt/lean/physlib`. The modular comparison, integer exclusions and general local lifting have written proofs above. [Checker](../scripts/verify_mixed_power_assignments.py) · [Lean source](../lean/ThreePowers.lean)
