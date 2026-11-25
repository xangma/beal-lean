# A class-group test for the exponent-19 rank calculation

Let $M=\operatorname{Sel}^{\lambda}(B)$ and $m=\dim_{\mathbf F_2}M$. The sharp 2-Selmer argument requires $m=2$ and a nonzero pairing row. One can test a necessary condition first by computing the dimension $q$ of an explicit ideal class quotient. **If $q\ge3$, then $m\ge3$ and this sharp bound is impossible.** The value of $q$ remains open. [Rank criterion](SelmerLift19.md) · [Two global norm equations](MiddleIncidence19.md)

## The quotient

Put $\Sigma=\{2,3,5,19\}$ and write $C_L=\mathrm{Cl}(\mathcal O_{L,\Sigma})$ for the ordinary ideal class group after inverting these primes. In the bitangent tower $E/F$ and marked-triple tower $I/R$, let $j_{L,L'}$ denote extension of ideals from $L$ to $L'$. Set

$$Q= C_E\big/\big(2C_E+j_{F,E}C_F+N_{I/E}j_{R,I}C_R\big),\qquad q=\dim_{\mathbf F_2}Q.$$

An unramified quadratic character of $E$ split at the real places and above $\Sigma$ is a character of $C_E$. For such characters corestriction to $F$ is dual to extension of ideals. Restriction to $I$ followed by corestriction to $R$ is dual to $N_{I/E}j_{R,I}$. Thus $Q^\vee$ is exactly the subgroup of $H^1(K,W)$ whose bitangent coordinates are everywhere unramified and split at all these places. This uses the global equality with the simultaneous kernel of both norms. [Global norm proof](MiddleIncidence19.md#the-global-cohomology-argument) · [Artin reciprocity and transfer, Milne, Chapter V §3](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Let $M_0$ denote the elements of $M$ with zero $W$-localization above $\Sigma$. Away from $\Sigma$ the isogeny has good reduction in odd residue characteristic, so the Kummer subgroup consists of the unramified classes. Inertia acts trivially on $W$ and on the permutation module $P$. The injection $W\hookrightarrow P$ stays injective on homomorphisms from inertia, so unramified coordinates imply an unramified $W$-class there.

At 2, 3 and the place $\sqrt5\equiv-9\pmod{19}$, the map on local cohomology into bitangent coordinates is injective. The local group at 5 and the real local groups vanish. At the other place above 19 the kernel is an unramified line. Consequently $M_0$ is the kernel of the localization of $Q^\vee$ to that one line. In particular

$$\dim M_0=q-\epsilon,\quad \epsilon\in\{0,1\},\qquad \max(1,q)\le m\le q+12.$$

For the lower bound, the known class $\beta\in M$ is detected at 2 and is independent of $M_0$. The upper bound uses the local Kummer dimensions $8+2+1+1$. A small value of $q$ would leave the ramified classes and the Cassels–Tate pairing to compute. [Dyadic injectivity](DyadicMiddle19.md) · [Odd-place kernels](MiddleValuations19.md) · [Boundary at 2](Connecting19.md#the-boundary-at-every-exceptional-prime-of-the-bitangent-field)

## Computing the ideal relations

For a rational prime $p$ where the compact point and both compact trace polynomials are separable, factor them modulo $p$. A degree-$d$ trace factor defines a prime $\mathfrak r$ and a cubic in its residue field. If a point factor $g$ of degree $e$ has greatest common divisor of degree $k$ with that cubic, its ideal exponent in the pushed-forward relation is $dk/e$. Indeed each of the $d$ conjugate triples contains $k$ points from the orbit of $g$, and each of its $e$ conjugate points occurs equally often. The nine spread triples give extension of ideals from $F$, and the 36 residual triples give $N_{I/E}j_{R,I}$. This computation only needs finite fields. [Compact cubic equations](MiddleIncidence19.md#equations-and-verification) · [Verifier and relation export](verify_class_relations19.py)

At 23 there are three degree-two and six degree-eight primes of $E$. Every character in $Q^\vee$ is trivial on all six octic primes, and its values on the three quadratic primes have even parity. At 73 it is trivial on all five primes. Lean checks the four possible sign patterns at 23 from the 15 verified relations. [Lean certificate](MiddleIncidence19.lean)

The previous PARI trial used the norm bound 4,314. Within that bound the separable models cover 534 prime ideals at 189 rational primes outside $\Sigma$. Cubic relations alone have binary rank 81 on these columns. Both norm maps together give rank 148 after eliminating the primes of larger norm. Hence the images of these 534 prime ideals in $Q$ span a space of dimension at most 386. These counts give relations on a finite sample. An upper bound on $q$ from this computation requires principal ideal relations and a certificate that the ideal classes used generate the quotient. For an early exit in the opposite direction it suffices to exhibit three independent unramified characters satisfying the stated splitting and norm conditions.

Run `uv run --python 3.12 verify_class_relations19.py --output /tmp/beal19-relations.json` to reproduce the calculation. The export identifies each prime by its irreducible factor in increasing coefficient order, records the binary relations, and lists primes skipped because two roots coincide in a model.
