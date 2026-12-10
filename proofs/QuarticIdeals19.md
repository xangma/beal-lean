# A quartic norm witness with one auxiliary prime

Fix **any** of the twelve ideals $I$ of the quartic field $D$ with relative norm $(k_0)$. There is an integral $w\in D$ with $N_{D/F} w\in k_0 F^{\times2}$ and
$$(w)=I P_1P_2,\qquad N_{D/\mathbb Q}w=-171p^2.$$
The auxiliary factors have absolute norm $p$ and lie over the same completely split prime of $F$. Infinitely many choices of $p$ work for each fixed $I$. This gives no numerical upper bound for the least one. If the ordinary class number $h(E)$ is odd, an odd power of each $I$ itself has a generator of the required norm squareclass. [The field, exact norm and twelve ideals](QuarticNorm19.md)

## Moving the auxiliary divisor

Let $N/F$ be the $S_4$ normal closure. The quartic field $D$ corresponds to a vertex, the sextic $M$ to an unordered edge and the cubic $E$ to a pair of complementary edges. Write $\bar m$ for exchange of complementary edges. In conjugate coordinates define $\sigma(z)_{ij}=z_i z_j$ and $\tau(m)_i=\prod_{j\ne i}m_{ij}$. On ideals use extension to the field of an incident vertex and edge followed by norm to the target. Write $j$ for extension of ideals. The incidence formulas give
$$N_{D/F}\tau(m)=(N_{M/F}m)^2,\qquad
\sigma\tau(m)=N_{M/F}(m)\,m/\bar m,\qquad
\tau(j_{M/E}b)=j_{D/F}(N_{E/F}b).$$
They hold for elements and fractional ideals. [Tignol, `2](https://arxiv.org/pdf/1704.04072)

For a prime of $F$, let $A$ be a decomposition-group orbit of edges. Let $i$ represent a vertex orbit and let $e_A,e_i$ denote the inertia orbit lengths. The exponent at $i$ in the transfer of the prime for $A$ equals $e_i\#\{a\in A:i\in a\}/e_A$, by extending the valuations to $N$. The checker constructs the resulting integer matrices and takes the gcd of their maximal minors. The index shown is inside the lattice $\sum_i f_i d_i\equiv 0\bmod 2$. Here $f_i$ is the vertex residue degree. [Integer lattice checker](../scripts/verify_quartic_ideals19.py)

| Local type | Relative vertex $(e,f)$ | Index of the edge image |
|---|---|---:|
| Unramified identity | $(1,1)^4$ | 1 |
| Unramified transposition | $(1,2),(1,1)^2$ | 1 |
| Unramified double transposition | $(1,2)^2$ | 1 |
| Unramified 3-cycle | $(1,3),(1,1)$ | 3 |
| Unramified 4-cycle | $(1,4)$ | 1 |
| Ramified transposition | $(2,1),(1,1)^2$ | 1 |
| Totally ramified Klein four | $(4,1)$ | 1 |

The two ramified rows exhaust the relative ramification. At odd exceptional places the quartic has a linear factor, so the local action is the action on a fixed vertex and the three partitions. The cubic discriminant ideal has absolute norm $19^2$ and its squareclass is $-19$. The two primes over 19 with odd ramification index in $F/\mathbb Q$ consequently have cubic discriminant exponent one each and tame inertia a transposition. At the degree-16 dyadic place the three nontrivial quadratic characters of the Klein four all ramify, so inertia is the whole group. At the smaller dyadic place the quadratic characters are unramified. [Cubic discriminant and prime degrees](CubicTower19.md) · [Dyadic conductors](QuarticNorm19.md)

At the 3-cycle the columns are $(2,0),(1,3)$. Adding the base-ideal column $(1,1)$ fills the lattice. Hence every fractional $D$-ideal of square relative ideal norm is $\tau(B)j_{D/F}(C)$ for ideals of $M,F$. One can take $C$ principal. Indeed $E/F$ is a non-Galois cubic and intersects the Hilbert class field of $F$ trivially. Artin reciprocity and Chebotarev give surjectivity of $\mathrm{Cl}(E)\to\mathrm{Cl}(F)$ under norm. Choose $J$ of $E$ with $C/(N_{E/F}J)=(c)$ and absorb $j_{D/F}(N_{E/F}J)$ into $\tau(B)$ by the incidence formula. [Hilbert class fields and norm functoriality](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Take a field-norm solution $N_{D/F}z=k_0$ and write $(z)/I=\tau(B)(c)_D$. Choose a degree-one prime $Q$ of $M$ in $[B]$, away from the target, splitting completely in $N/M$. Such primes have positive density among primes of $M$. Indeed $\operatorname{Gal}(N/M)=\langle(12),(34)\rangle$, and conjugates of tame inertia over 19 give both transpositions as relative inertia groups. Thus $N$ meets the Hilbert class field of $M$ in $M$ and Chebotarev gives the stated splitting together with the ideal class. Primes of absolute residue degree greater than one have density zero. The underlying $F$-prime also splits completely in $N/F$ since its residue degree to $Q$ is one. Now take $(m)=B/Q$. The element $w=z/(c\tau(m))$ generates $I\tau(Q)$ and has the desired norm squareclass. The split row gives precisely the two distinct factors $P_1,P_2$ in $\tau(Q)$. The rational norm has negative sign since $N_{F/\mathbb Q}k_0=-171$.

For a concrete split prime, take $p=239$ and $y=191$ in the residue field. The four compact $D$-generator residues are $169,205,211,226$. For each fixed $I$, their six pairs give candidate ideals of norm $9{,}767{,}691$. The certificate gives an integral generator $h$ of the base prime with $N_{F/\mathbb Q}h=-239$. The four relative generator residues are $32,171,16,20$ in the same order. A generator $w$ of one of the six ideals has $N_{D/F}w/(k_0h^2)$ an ordinary $F$-unit. It is a witness precisely when that unit is square. The auxiliary place splits, squares are norms at the dyadic places, and $h$ is a unit at all remaining unramified places. The places with a linear factor have surjective norm. The quartic Hasse norm theorem therefore gives an exact field norm for $k_0h^2$. Success with one of the six integral ideals at this particular $p$ is open. [Base generator](../data/QuarticField19.json) · [Prime and embedding check](../scripts/verify_quartic_ideals19.py)

## When the auxiliary prime can be removed

Write $\mathcal K$ for the group of $D$-ideals of square relative ideal norm. The quotient
$$\mathcal T=\mathcal K/\big(j_{D/F}(\mathrm{Prin}_F)\,\tau(\mathrm{Prin}_M)\big)$$
is finite because it is an image of $\mathrm{Cl}(M)$. Define $o(I)=[(z)/I]$ using the exact solution above. This class is independent of the initial solution. For any $a\in D^\times$ with $N_{D/F}a=s^2$, the element $\sigma(a)/s$ has norm one to $E$. Hilbert 90 writes it as $m/\bar m$. The incidence identity implies $\sigma(a/\tau(m))$ is scalar. Equality of all six nonzero endpoint products forces all four vertex values to agree, hence $a=c\tau(m)$ for $c\in F^\times$. Consequently, for each odd positive $t$, the ideal $I^t$ admits a generator of norm squareclass $[k_0]$ exactly when $o(I)^t=1$.

Only three finite primes ramify in $M/E$, all over 2, and all real places split. The local unit norm tests for $M/E$ have rank two on ordinary $E$-units. The three symbols have product one, and two explicit $F$-units already realize independent symbol rows. Chevalley's ambiguous class number formula and the cyclic Hasse norm theorem give
$$|\mathrm{Cl}(M)^{\operatorname{Gal}(M/E)}|=h(E)\,\frac{2^3}{2\cdot 2^2}=h(E).$$
If $h(E)$ is odd, the fixed subgroup of the 2-primary part of $\mathrm{Cl}(M)$ has odd order. Orbit counting for the involution then gives odd $h(M)$. Every $o(I)$ has odd order. Applying the same argument with $I=1$ to a field norm that is an ordinary $F$-unit shows that all ten permissible unit squareclasses come from ordinary $D$-units under this hypothesis. The strict class condition $q=0$ concerns a quotient of $\mathrm{Cl}(E)/2$. [Unit witnesses and the ten squareclasses](QuarticNorm19.md) · [Ambiguous class number formula](https://arxiv.org/pdf/2001.11413)

There is also an exact sequence of ordinary ideal class groups
$$\mathrm{Cl}(M)\xrightarrow{\tau}\mathrm{Cl}(D)\xrightarrow{N\bmod 2}\mathrm{Cl}(F)/2\longrightarrow0.$$
Indeed, if $N A=C^2(s)$, then at every unramified place $s$ is a local norm times a square. Its valuation satisfies that condition by the ideal identity, and unramified norms are surjective on units. At the places with a linear factor the norm is surjective. At the large dyadic place the two independent base units allow multiplication by a global unit $u$ to make $su$ a local norm modulo squares there as well. Tignol's local identity then makes $su$ a local $M/E$ norm everywhere. The cyclic Hasse norm theorem and the global identity give $su=t^2N_{D/F}a$. Thus $A/(a)\in\mathcal K$, which proves exactness in the middle. The primitive non-Galois quartic $D/F$ intersects the Hilbert class field of $F$ trivially, so its ideal class norm is surjective. In particular, odd $h(E)$ also implies odd $h(D)$, since $h(F)$ divides $h(E)$ and $h(M)$ is odd in this case. [Quartic norm identity, Proposition 3.1](https://arxiv.org/pdf/1704.04072)

For a more explicit computation of $o(I)$, write $R_1,R_2,R_3$ for the ramified primes of $M/E$. The kernel of $\mathrm{Cl}(M)\to\mathcal T$ is
$$j_{M/E}\ker\big(N_{E/F}:\mathrm{Cl}(E)\to\mathrm{Cl}(F)\big)
\cdot\langle[R_1R_2],[R_1R_3]\rangle.$$
An ideal class in the kernel has a representative $B$ with $\tau(B)$ a principal base ideal. Applying $\sigma$ and taking $M/E$ norms of ideals in the incidence identity gives $B=\bar B$. Every invariant ideal has the form $j_{M/E}(J)\prod R_i^{a_i}$. Each $\tau(R_i)$ is the square of the unique $D$-prime over the large dyadic place, while the base prime extends to its fourth power. Thus $\sum a_i$ must be even. The three $E$-primes below the $R_i$ are principal and have relative norm the underlying base prime, which is therefore principal. This gives $[R_i]^2=1$ and leaves precisely the condition that $N_{E/F}J$ be principal. Conversely these conditions give a principal base ideal under $\tau$. The ramified quadratic $M/E$ meets the Hilbert class field of $E$ in $E$, so its class norm surjects onto $\mathrm{Cl}(E)$. Every displayed kernel generator has square or principal ideal class norm. Hence $\mathcal T$ surjects onto $\mathrm{Cl}(E)/2$, and $\mathcal T$ has odd order exactly when $h(E)$ is odd. A particular $o(I)$ can still have odd order when $h(E)$ is even. [Principality at 2](NormUnits19.md#principal-ideals)

Run `python3 -B verify_quartic_ideals19.py` to reproduce the integer indices and the split place at 239. The interactive quartic model returns the six ideal matrices for target $i$ using `q_auxiliary_ideals(quartic_ideals[i])`. This ideal argument and the quadratic representative theorem give separate existence results. Whether a single witness has both forms is open. [Interactive model](QuarticNorm19.md#reproduction) · [Quadratic representatives](QuadraticNorm19.md)
