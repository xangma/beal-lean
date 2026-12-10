# An ordinary unit for the first scalar norm

Let $L=E(\sqrt\kappa)$. There is an explicit totally positive ordinary unit $\epsilon=\beta t^2$ in the degree-54 bitangent field $E$. Its 54 integral coordinates range from −476 to 428. The denominator of $t$ in the same basis is 3,099,530,407,018,642. The verifier checks the field identity and $N_{E/\mathbb Q}\epsilon=1$ exactly. A preimage under the relative norm computes the branch pairing under $q=0$. [Norm conics for the pairing](NormConic19.md) · [Coordinates and multiplier](../data/NormUnit19.json) · [Scalar field and norm equations](ScalarTransfer19.md)

## Principal ideals

Let $\mathcal P$ consist of the 587 primes of norm at most 4,314 outside $\Sigma=\{2,3,5,19\}$, together with all 27 primes above $\Sigma$. Every one of these 614 primes is principal in the ordinary class group of $E$.

Use the full integer valuations of the 587 existing principal ideals and extend the factor base to all 614 columns. The degree-18 subfield $F$ supplies 113 more principal ideals. For each prime of $F$ that contributes a row, PARI produces a generator, checks its ideal by Hermite normal form, and embeds it in $E$. Its absolute norm is exactly $p^{3f}$. The residue-degree-weighted valuations on $\mathcal P$ account for this entire norm. These identities certify each principal ideal independently of any class-number assumption used during its discovery. [Existing principal ideals](StrictClasses19.md) · [Arithmetic verifier](../scripts/verify_norm_units19.gp)

The row Hermite normal form of the resulting $700\times614$ integer matrix has every diagonal entry equal to one. Thus its rows span $\mathbb Z^{614}$, and each individual prime divisor is an integral combination of principal divisors. In particular, inverting $\Sigma$ preserves the entire ordinary class group.

To find $\epsilon$, take $J^2=(\beta)$. A short vector in the inverse of a product of $J$ with ideals at $\Sigma$ gives the stored intermediate multiplier $g$. The ideal $(\beta g^2)$ is integral and its absolute norm outside $\Sigma$ is $(599\cdot929\cdot1931\cdot2999\cdot3389)^2$. Each valuation of this ideal is even. Therefore $J(g)$ is supported on $\mathcal P$ and has a generator $h$. Multiplying $h$ by ordinary units to reduce the archimedean sizes produced the recorded $t=g/h$.

## Ordinary unit norms

Write $U_E=\mathcal O_E^\times$. The extension $L/E$ ramifies at four odd primes and complexifies three real places. Append the four local Hilbert symbols with $\kappa$ and the three real signs to each principal divisor parity row. Include the images of twelve explicit units of $F$, checking that they are units in $E$. The rank rises from 614 to 620. Every product of these generators with even valuations represents a global unit modulo squares, since its half-divisor is supported on principal primes. Consequently ordinary units realize six independent local norm characters. At every other place a unit is a local norm. Reciprocity bounds the rank by six, and the cyclic Hasse norm theorem gives
$$
 [U_E: U_E\cap N_{L/E}(L^\times)]=2^6.
$$

Chevalley’s ambiguous class number formula now gives the unconditional identity
$$
 |\operatorname{Cl}(L)^{\operatorname{Gal}(L/E)}|
 = h(E)\frac{2^7}{2\cdot 2^6}=h(E).
$$
In particular, the two ordinary class numbers have the same parity. If a finite 2-group is nontrivial, any involution acting on it has a nontrivial fixed point by counting orbits. The existing finite zero-free condition for all nontrivial quadratic characters of the ordinary $\Sigma$-class group of $E$ suffices for both class numbers to be odd. The condition for the smaller quotient $Q$ alone establishes $q=0$. [Li and Yu, Example 2.5(1)](https://arxiv.org/pdf/2001.11413) · [Finite zero test](StrictZeros19.md)

If $h(E)$ is odd, every element of $U_E\cap N(L^\times)$ is the norm of an ordinary unit of $L$. Indeed, for $Nz=u\in U_E$ one has $(z)=A/\sigma A$ with $\sigma$ the nontrivial automorphism. Choose an odd $k$ for which $A^k=(a)$. Then $z^k\sigma(a)u^{(1-k)/2}/a$ is a unit with norm $u$. The ordinary norm map modulo squares consequently has rank $30-6=24$ and kernel dimension $57-24=33$. A preimage of the explicit unit $\epsilon$ in this map solves the conic with norm label `beta`.

```sh
uv run --python 3.12 verify_norm_units19.py --gp gp
```

## Testing unit norms at 30 primes

Quadratic residue symbols at 30 stored degree-one primes give an isomorphism $U_E/U_E^2\longrightarrow\mathbf F_2^{30}$. Appending their values to the 614 divisor parity columns increases the joint rank to 644. Each zero-divisor-parity combination gives the same residue word as an ordinary unit, since clearing its half-divisor divides by a square and all probe primes are outside the support. The unit squareclass space has dimension 30 by Dirichlet’s theorem. Thus the 30 bits completely determine the class. For $\epsilon$ the first stored prime gives the least significant bit, with one for a nonsquare, and the full word is `0x2b31455b`. Given ordinary units of $L$, searching products whose norms have this word is linear algebra over $\mathbf F_2$. Any such product supplies a point on the $\beta$-conic. [Probe primes and target](../data/NormUnit19.json)

The certificate also records 30 **principal** degree-one primes of norm at most 311. Their quadratic residue symbols give a second isomorphism on ordinary unit squareclasses. At these primes some divisor witnesses have positive valuation, so the verifier divides by the corresponding power of the rational prime before reduction. Every quadratic extension unramified at finite places and split at infinity splits at all 30 principal primes. This excludes every nontrivial unit from the strict quartic enumeration. [Proof and rank check](StrictClasses19.md#excluding-the-unit-quartics)

### The 16 coordinates needed for the conic

Set $F'=F(\sqrt\kappa)$. For $w\in U_L$ put $w_0=w\,N_{L/F'}w$, viewing the second factor in $L$. If $b=N_{L/E}w$, norm transitivity gives
$$
 [N_{L/E}w_0]=[b\,N_{E/F}b]\quad\text{in }U_E/U_E^2.
$$
On squareclasses this operation kills the units pulled back from $F$ and fixes the kernel of $N_{E/F}$, since $[E:F]=3$. The target $[\epsilon]=[\beta]$ lies in that kernel. [Cubic norm equation](CubicTower19.md)

Let $V$ be the space of ordinary $E$-unit classes which are norms of field elements from $L$. Its dimension is $30-6=24$. The twelve stored units from $F$ give twelve independent residue words, the full unit squareclass space of $F$. Their norm-obstruction symbols have rank four. Hence their span intersects $V$ in dimension eight. Quotienting by this intersection leaves **16 independent bits**. These dimensions hold unconditionally.

For an ordinary unit $w$ in $L$, apply the stored sixteen parity masks to the 30-bit word of $Nw$. Matching the stored target `0x3fd8` in all sixteen positions is **equivalent** to $Nw_0=\beta$ modulo squares. Indeed both classes lie in $V$, and their words agree after the quotient precisely when $[b/\epsilon]$ comes from $F$. The cubic projection then gives $[Nw_0]=[\epsilon]$. Conversely, if their projections agree, $[b/\epsilon]$ is the pullback of its norm to $F$. The verifier eliminates the 614 divisor parities and the local norm obstructions, then chooses sixteen independent coordinates modulo the subfield units. Mask order is least significant bit first. [Masks and target](../data/NormUnit19.json) · [Binary projection](../scripts/verify_norm_units19.py)

Thus products of known $L$-units can be tested by linear algebra on these sixteen bits. A product giving the target already supplies the conic point after the cubic projection. Under odd $h(E)$ the projected unit norms span all sixteen dimensions. One can also use fractional field elements and the 614 principal primes. Take $w_i\in L^\times$ for which the ideals of $b_i=N_{L/E}w_i$ are supported on those primes. Record the 614 valuation parities of $b_i$ and its sixteen masked residue bits at the probe primes. If a product $W$ cancels all 614 parities and matches the target, the half-divisor of $N W$ is principal. Dividing by the square of its generator gives an ordinary unit in $V$ with the same probe values, since the probe primes lie outside the support. It follows that $W\,N_{L/F'}W$ solves the $\beta$-conic up to squares. This test and construction require no class-number assumption. An explicit product giving the target remains to be found.

## A lower bound for traces of a unit preimage

Suppose $z\in\mathcal O_L^\times$ has relative norm exactly $\epsilon$, and let $t=\operatorname{Tr}_{L/E}z$. Its normalized trace height satisfies
$$
 \sum_{\sigma:E\hookrightarrow\mathbf C}\frac{|\sigma(t)|^2}{|\sigma(\epsilon)|}>399.
$$
Indeed $t^2-4\epsilon=(9-12\phi)v^2$ for $v\in E$. Since $t$ is integral and $\epsilon$ is a unit, at each of the four odd ramified primes $P$ this gives $t^2\equiv4\epsilon\pmod P$. There are sixteen Chinese remainder classes, or eight up to simultaneous sign. The verifier checks their representatives and a full integral basis of the product of the four prime ideals. At 38 good degree-one primes, reduction of $(9-12\phi)(t^2-4\epsilon)$ must be square, allowing zero.

Certified complex intervals bound the difference between the weighted embedding norm and the triangular integer form used for enumeration. The eight translated lattices with the stored bounds cover every trace of height at most 399. Exact integer enumeration visits 2,134,616 distinct traces up to sign and the residue tests exclude all of them. The bound concerns an integral preimage with the specified norm. Each conic evaluator also accepts fractional points and a square multiple of the norm. [Trace lattice and bounds](../data/UnitTrace19.json) · [Interval and arithmetic verification](../scripts/verify_unit_trace19.py) · [Integer enumeration](../scripts/unit_trace19.cpp)

~~~sh
uv run --python 3.12 verify_unit_trace19.py --gp gp --enumerate
~~~
