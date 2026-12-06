# Unit pairs from the three integer roots

Let $X=A^r,\ Y=B^s,\ X+Y=H=C^u$ be a positive primitive equality of nonunit powers. Fix the three bases from the chosen reduced presentation (four or an odd prime), in particular from the least labels when those are requested. Put $\Gamma=\langle-1,A,B,C\rangle\subset\mathbb Q^\times$. The disjoint nonempty prime supports give a unique signed exponent vector for every element. The group of ordered pairs has rank six. Beukers–Schlickewei's Theorem 1.1 applies even to its divisible hull and bounds the number of ordered solutions of $v+(1-v)=1$ in $\Gamma^2$ by $2^{56}$. We use the original group throughout. [Beukers–Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1)

For $t=X/H$, let
$$
 \mathcal O(t)=\{t,1-t,1/t,1/(1-t),(t-1)/t,t/(t-1)\}.
$$
These first coordinates give six distinct ordered pairs. They are the signed rearrangements of the primitive integer triple $\{X,Y,H\}$. The only positive primitive sum with two equal terms is $1+1=2$, which has three rearrangements.

## All signed Laurent identities

For **any** positive $r,s,u$, the only identities $f+g=1$ of signed Laurent monomials in $a,b,c$ on the torus surface $a^r+b^s=c^u$ in characteristic zero are the six above with $t=a^r/c^u$.

**Proof.** Write $x=a^r,\ y=b^s,\ h=c^u=x+y$ over $\overline{\mathbb Q}$. Over the ring $R=\overline{\mathbb Q}[x^{\pm1},y^{\pm1},(x+y)^{-1}]$, adjoining $a,b,c$ with these three equations gives a free module with basis $a^i b^j c^k$, $0\le i<r,\ 0\le j<s,\ 0\le k<u$. This follows by successive division by monic polynomials, and all three roots are already units. This presentation is the Laurent coordinate ring of the surface. It is a domain because $a^r+b^s$ is squarefree in $\overline{\mathbb Q}[a,b]$, and Eisenstein at any of its irreducible factors applies to $c^u-(a^r+b^s)$. The free basis therefore also detects identities at the generic point. It also covers an identity on the whole positive real sheet, since its resultant in $c$ with the defining polynomial would vanish on an open set of $(a,b)$.

Each Laurent monomial occupies one basis component with a nonzero coefficient. Comparing with 1 shows that both monomials must occupy the trivial component. Thus their exponents are separately multiples of the three original labels. Substitute $x=ht,\ y=h(1-t)$. Comparing powers of the independent scale $h$ in the same way leaves $f,g$ of the form $\pm t^i(1-t)^j$. A constant solution is impossible since the only constants of this form are $\pm1$.

As a rational map of the projective line, $f$ takes the values $0,1,\infty$ only at $0,1,\infty$, because $f$ and $1-f$ are units away from those points. Each of the three values has a preimage, hence exactly one distinct preimage. Permute the source points so these preimages are $0,1,\infty$ in that order. The zero and pole imply $f=\lambda t^d$ with $d\ge1$, and $f(1)=1$ gives $\lambda=1$. In characteristic zero $t^d=1$ has $d$ distinct roots, so $d=1$. Undoing the permutation gives precisely $\mathcal O(t)$. This classification permits all three root variables and integral exponents of either sign.

## All signed rational powers of a seed ratio

Allow any $v\in\Gamma$ for which $v^j=\pm w^i$ for some $w\in\mathcal O(t)$ and integers $j>0,i\ne0$. This also tests opposite signs and rational roots of any powers. The following classification holds at the integer point.

* The six seed pairs always occur.
* There are two further first coordinates in this test exactly when **two equal labels have consecutive bases**, say $M=N+1$. They are $M/N$ and $N/M$. Their full orbit is the six rearrangements of $1+N=M$.
* If exponent zero and torsion are allowed, $v=-1$ works exactly when **one actual base is 2**. Its full orbit consists of $-1,2,1/2$. The value $1$ has zero complement.

Consequently the total after allowing rearrangements is exactly
$$
 6+6[\text{a pair of equally labelled bases differs by one}]
   +3[\text{some base equals }2]. \tag{1}
$$
Before rearranging the two additional contributions are respectively 2 and 1. In particular, for three distinct least labels above five and no base 2, this entire test produces exactly the seed orbit. The counts apply to the tested constructions, at every height.

**Membership on one pair.** Choose two original terms with bases $P,Q$, labels $i,j$, and let $S$ be the third base with label $k$. Put $d=\gcd(i,j)$ and order the two magnitudes so that
$$
 M=P^{i/d}>N=Q^{j/d}>1.
$$
Set $F_n^- = M^n-N^n$ and $F_n^+=M^n+N^n$. The seed gives $F_d^\delta=S^k$ with sign $-$ for a pair containing the height and $+$ for the two summands. Either sign of $(M/N)^n$, $n\in\mathbb Z\setminus\{0\}$, is permitted. An integral exponent vector rationally proportional to $(i,-j,0)$ is an integer multiple of $(i/d,-j/d,0)$. In particular any extra rational roots that require a proper root of an individual generator are outside this fixed group.

Inverting $v$ preserves the test since $1-v^{-1}=-(1-v)/v$. For $n>0$, the numerator of $1-v$ in absolute value is $F_n^-$ for positive $v$ and $F_n^+$ for negative $v$. Its denominator $N^n$ is already in $\Gamma$. Both numerators are coprime to $PQ$. The precise requirement is therefore
$$
                    F_n^\pm=S^b,\qquad b\in\mathbb Z_{\ge0}. \tag{2}
$$
In particular, for $b>0$ its prime support must equal the entire support of $S$, with every valuation the **same integer multiple** of that on $S$. This uses primitivity and the actual generators even when a base is nonsquarefree or itself a perfect power.

**Positive exponent in (2).** For $F>1$ equal to one of the binomials, let $o(F)$ be the maximum of the orders of $M/N\bmod l$ over primes $l\mid F$. For every $n\ge3$,
$$
 o(F_n^-)=n,\qquad o(F_n^+)=2n.
$$
The second formula also holds for $n=2$. Every order divides the displayed index, and Bang–Zsigmondy at index $n$ or $2n$ supplies a prime of exactly that order. At $2n$ the primitive prime lies in $M^n+N^n$. The exceptional pair $(2,1)$ at index six is excluded by $N>1$. At $n=1$ the minus binomial, when nonunit, has maximum order one, and the plus binomial has maximum at most two. At $n=2$ the minus binomial has maximum at most two, including when $M+N$ is a power of two and index two has no primitive prime. [Zsigmondy, *Zur Theorie der Potenzreste*](https://doi.org/10.1007/BF01692444) · [Elementary proof and both exceptions](https://bartmichels.github.io/files/zsigmondy_en.pdf#page=1)

Two positive powers of $S$ have equal $o$. If $d\ge3$, the order determines both the binomial and index except for interchanging $F_h^+$ and $F_{2h}^-$ at a common order $2h$. Here $h\ge2$. The identity $F_{2h}^-=F_h^- F_h^+$ would make $F_h^-$ and $F_h^+$ powers of $S$. Their gcd divides 2 since $M,N$ are coprime. Powers of one base are ordered by divisibility, while the smaller $F_h^-$ is greater than 2. This rules out the interchange. At reduced labels $d\ge3$ means the labels actually coincide.

If $d=1$, the seed has maximum order at most two. The only possibilities other than the seed are the opposite sign at index one and $F_2^-$. In the latter case, dividing $F_2^-=F_1^-F_1^+$ by the seed again makes the other factor a nonnegative power of $S$. If **both** $F_1^-,F_1^+$ are positive powers of $S$, the same gcd argument forces $M-N=2$, $S=2$ and $M+N=2^j$. This forces $N=2^{j-1}-1>1$. At $d=1$, $N$ is an original whole power of exponent at least three. Yet $2^h-1$ for $h\ge2$ is $3\bmod4$, and $x^l+1=2^h$ for odd $l>1$, $x>1$, would have an odd cofactor greater than one after division by $x+1$. This treats the dyadic case without invoking a primitive prime at index two.

**Unit numerator.** The only possible $F_n^\pm=1$ is $n=1$, sign minus, $M=N+1$. At $d=1$, these would be two consecutive original nonunit whole powers. Mihăilescu's theorem gives only 8 and 9 among consecutive perfect powers, and 9 has no exponent at least three. This also excludes a unit cofactor in the preceding $F_2^-$ case at $d=1$. For equal labels $M,N$ are the actual bases, and $1-M/N=-1/N$ gives the asserted new pair when they are consecutive. If the original seed ratio is negative, its square has the desired positive $2d$-th root in $\Gamma$. [Mihăilescu, *Primary cyclotomic units and a proof of Catalan's conjecture*](https://doi.org/10.1515/crll.2004.048)

Finally $2\in\Gamma$ exactly when one generator is 2, by its valuation vector and the disjoint supports. In particular a generator $2^h$ with $h>1$ has the right prime support but the wrong multiplicity. All three labels cannot coincide by Fermat's Last Theorem, so there is at most one equal-label pair. The normalized triples for the three orbits are respectively $\{X,Y,H\}$, $\{1,N,N+1\}$ with $N>1$, and $\{1,1,2\}$. They are distinct. This proves (1). [Wiles](https://annals.math.princeton.edu/1995/141-3/p01) · [Taylor–Wiles](https://annals.math.princeton.edu/1995/141-3/p02)

## The remaining arithmetic condition

For example, at a shared odd label $p$ the factor $M\pm N$ divides $S^k=M^p\pm N^p$. A primitive order-$p$ or order-$2p$ prime of $S$ misses that lower factor. If the lower factor exceeds one, neither it nor its complementary cofactor belongs to $\Gamma$. Membership of the complementary factor would make the lower factor a power of $S$ too. The same product argument applies whenever one tests both factors of a seed binomial, including the doubling factorization at label four. If $M-N=1$, the factor 1 and the entire third term remain and give precisely the consecutive-root case for that difference. Dividing these factors by monomial denominators does not change membership. A concrete control for both distinct and repeated arbitrarily large odd primes $r,s$ is
$$
 5^r+7^s=K,\qquad K\equiv4\bmod8,\qquad \Gamma_0=\langle-1,5,7,K\rangle .
$$
It has exact primitive addition and two genuine prime labels. Its even height cannot have a Beal label because its dyadic depth is two. On the three signed ratio lines (using height label one) there are exactly six pairs. For each difference seed the smaller binomial exceeds two. For the sum seed the distinct odd terms differ by an even integer, and $v_2(K)=2$ with $K>4$ rules out a pure power of two. At a repeated label the bases 5 and 7 have gap two. The same order and gcd proof applies. For $r=s$ the lower factor 12 uses only primes of $K$ and misses a primitive prime of $K$. At $r=s=7$ the ratio $7/5$ has exact order 14 modulo $29\mid K$. This control makes no assertion about other unit pairs in $\Gamma_0$.

There is an exact description of where another solution in the **full** $\Gamma^2$ could occur. Clear the negative base exponents in $v,1-v,1$ by subtracting the minimum exponent on each of $A,B,C$. At each base this minimum is attained at least twice, by the valuation at any prime of that base in $v+(1-v)-1=0$. After signs and ordering, the result is a primitive positive sum $I+J=K$ in which each base occurs, to one common integral power throughout its support, on at most one term. Conversely every such sum yields the corresponding orbit. If all three terms exceed one then each uses exactly one base, and a seventh pair of this type needs a second signed equality in powers of these same integer bases (the new exponents may be one or two). For a different all-nonunit triple the ratio of the two exponents must change on **every** pair of bases. Indeed, an unchanged ratio on a pair would put its corresponding unit on a tested line, where the only all-nonunit orbit is the seed. If one term is 1, the other two are consecutive products of powers of disjoint subsets of the bases. For example, two consecutive bases supply such a pair even with different labels, outside the tested ratio lines in that case.

The equation has not been shown to force either additional arithmetic relation in general. The ratio construction gives at most fifteen ordered pairs including rearrangements, independently of the smallest label. A counting contradiction requires more than $2^{56}$ pairs above an effective label cutoff. A lower count tending effectively to infinity would suffice. Producing a new primitive equality of three higher powers is a stronger requirement than producing an additional unit pair. [Earlier amplification test](PrimitivePowerAmplification.md#polynomial-substitutions-using-the-third-root)
