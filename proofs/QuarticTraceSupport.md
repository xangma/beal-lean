# Restrictions on the signs of quartic traces

[Sign record](../research/results/quartic.md#shift-restrictions-for-quartic-traces) · [Exclusion record](../research/results/quartic.md#prime-classes-in-even-quartic-sums) · [Checks](../scripts/verify_quartic_trace_support.py) · [Previous unit test](QuarticTraceUnits.md)

Consider positive integers with
$$
                 V^4+WY^2=Z^m,\qquad \gcd(V,WY)=1,
$$
where $W$ is squarefree, $Z$ is even and $m\ge5$ is prime. Then $W\equiv7\pmod8$. Write $E=\mathbb Q(\sqrt{-W})$, $j=h(E)$ and fix one prime $\mathfrak p$ over two. Choose the sign of $f=V^2\pm Y\sqrt{-W}$ so $v_{\mathfrak p}(f)=1$. Write $b^m=f$, $t=b+Z/b$ and $F=\mathbb Q(t)$.

## How many fields need to be tested?

As in the [field construction](QuarticTraceUnits.md#fixing-the-field),
$$
               (f)=(\mathfrak p/\bar{\mathfrak p})\mathfrak a^m
$$
for an integral ideal $\mathfrak a$. Thus $[\mathfrak p]^2$ is an $m$th power in $C=\mathrm{Cl}(E)$, and so is $[\mathfrak p]$ since $m$ is odd. If $m\mid j$ this forces
$$
               \boxed{W\le 2^{j/m+2}-1.}                              \tag{1}
$$
Indeed $\mathfrak p^{j/m}$ is principal. Its generator $(a+d\sqrt{-W})/2$ is neither rational nor divisible by two, and $a,d$ are odd. Its norm gives $a^2+Wd^2=2^{j/m+2}$.

There are at most $|C[m]|$ possible classes of $f$ modulo $E^{\times m}$. The possible $[\mathfrak a]$ form a coset of $C[m]$ if nonempty. Two equal ideal classes give elements $f$ differing by an $m$th power since the only units are $\pm1$. This explains the single field when $m\nmid j$ and allows the sign bounds below even for $m\mid j$.

Fix one class represented by a solution $f_0$. Write $f=f_0 y^m$, $y\in E$, and choose $b=b_0y$ with $b_0^m=f_0$. All traces lie in the same degree-$m$ real field fixed by conjugation in $E(b_0)$, by the argument for $t$ in the field construction. At two this field is totally ramified with completion $\mathbb Q_2(2^{1/m})$. Order the embeddings by sending $b_0$ over $E$ to $\exp(2\pi i l/m)b_0$. For some shift $s\bmod m$, the negative signs of $2t$ are exactly
$$
        B_s=\{l:m<4((l+s)\bmod m)<3m\}.
$$
Indeed $|\arg f|<\pi/2$. When using the earlier explicit $\beta$ model the coordinate $l$ is $j^{-1}i$, with a possible common translation.

## The rank of the unit test

Work over $\mathbb F_2$, representing negative signs by 1. Choose any finite list of global units and let $R$ send a binary vector of embeddings to its dot products with their sign vectors. Put $r=\operatorname{rank} R$. For each allowed finite case form the vector of products of the finite Hilbert symbols against these units, also in bits. Let $D$ be the span of those vectors, of dimension $d$. Then
$$
 d\le3,\qquad
 \#\{s\text{ passing the unit tests for some case}\}\le m-r+d
 \quad\text{if }r>d+1.                                               \tag{2}
$$
For $m\nmid V$ alone, $d\le2$. For $8\mid Z$ and $m\nmid V$ one has $d=0$.

To see this, the [local calculation](QuarticTraceUnits.md#the-finite-symbols) applies to each $t$ independently of the construction of $F$. At odd primes only $m\mid V$ can contribute, and it gives one fixed vector from the two primes over $m$. At two put $B=2^{1/m}$ and $x=B^{m-2}$. The four local classes are represented by $1,1+x,1+2x,1-x$. The last is the product of the middle two modulo squares since
$$
             (1+x)(1+2x)-(1-x)=4x+2x^2
$$
has valuation greater than two with $v(2)=1$. Use bilinearity of the [Hilbert symbol](https://math.uchicago.edu/~may/REU2016/REUPapers/Kirsche.pdf#page=8).

The cyclic blocks $B_s$ have even length $L$ equal to one of $(m\pm1)/2$. Their indicators have only the all-ones relation. Indeed taking successive differences in a vanishing linear combination forces coefficients separated by $L$ to agree, and $L$ is coprime to $m$. Each passing indicator belongs to $R^{-1}(D)$ of dimension at most $m-r+d$. If this is below $m-1$, the indicators there form a proper subset and are independent. This proves (2). For instance full unit signature rank allows at most two shifts when $m\nmid V$, and none when also $8\mid Z$.

## An unconditional restriction on simultaneous shifts

In one fixed class of $f$, the shifts of actual solutions with $m\nmid V$ lie in a single progression
$$
         s_0,\ s_0+2,\ \ldots,\ s_0+2\lfloor m/4\rfloor\pmod m.         \tag{3}
$$
Allowing $m\mid V$ as well, two such progressions suffice. No lower bound on unit signature rank is used. The conclusion concerns distinct shifts, not the number of solutions within a shift.

For two solutions put $u=2t$, $u'=2t'$. At two the Hilbert symbol $(u,u')$ is trivial. First $(u,u)=(u,-1)=1$ there by global reciprocity. The real negative count is even, all odd finite orders are even except possibly at two primes of residue size $m$ with odd orders, and these two contributions against $-1$ cancel. The same holds for $u'$. For distinct nontrivial local classes in the preceding list, at least one of them or their product is $1+2x$ modulo squares. After bilinearity and the self-pairings, it suffices to pair $1+2x$ with $1\pm x$. In general $(1+A,1+C)=1$ if both increments have positive valuation and $v(AC)>2$. Indeed $1+A+AC$ differs from $1+A$ by a square factor by lifting, and the Steinberg relations pairing these elements with $-A(1+C)$ and $-A$ give the assertion. Here $v(2x^2)=3-4/m>2$.

All odd places outside $m$ contribute trivially. If $m\nmid V$, then $2t$ is a local square over $m$ by $t^m\equiv2V^2$ in the residue fields. If $m\mid V$ for both solutions, fix a uniformizer at each of the two primes over $m$. For each solution take the product of the two quadratic residue signs of the unit parts of $2t$. When these products agree, the symbol product over $m$ is one. Indeed at each prime the odd-odd Hilbert symbol contributes the two unit characters times the character of $-1$, which occurs twice. This divides the $m\mid V$ solutions into at most two groups. Each can be combined with all the $m\nmid V$ solutions.

Within either group, reciprocity now forces $|B_s\cap B_{s'}|$ even. For shortest circular distance $a\le(m-1)/2$ this intersection has length $L-a$, so $a$ is even. Divide the shifts by two modulo $m$. All pairwise distances are now at most $k=\lfloor m/4\rfloor$. Translate one to zero, placing all representatives in $[-k,k]$. The extremes differ by at most $2k<m-k$, so their circular distance bound forces a difference at most $k$. Doubling gives (3).

## Tests at primes of the squarefree part

Suppose $m\nmid j$ and use the [explicit field](QuarticTraceUnits.md#fixing-the-field) with $\omega,\lambda,\beta,T=\beta+\beta^{-1}=X/2^c$ and $b^j=y\beta$. Here $y$ denotes the element of that construction. For any odd $q\mid W$, $q\ne m$, and any prime $Q$ of $F$ over $q$, one has
$$
     2t\equiv 2w D_k(T,1)\pmod Q,\quad
     k=j^{-1}\bmod m,\quad w=V^2/Z^{(m-1)/2}.                       \tag{4}
$$
The residue of $w$ is a nonzero square since $w^2=Z$ and $w^m=V^2$ modulo $q$. Indeed $q\nmid VZ$. Reduce in an extension containing $b$ and $\beta$. Then $\lambda\equiv1$ as conjugation is trivial on the residue of $E$. The elements $b/w$ and $\beta$ reduce to $m$th roots of unity. Also $y/w^j$ reduces to an $m$th root by $b^j=y\beta$ and has square one by $y\bar y=Z^j$ and ramification in $E$. Hence $y/w^j\equiv1$ and $b/w\equiv\beta^k$. Substituting in $t=b+Z/b$ proves (4).

Thus one can test an algebraic integer $e$ generating $Q$ instead of a unit. For $m\nmid V$ the only extra finite sign outside two is the quadratic residue sign of $2D_k(T,1)$ at $Q$. More generally a product of powers of primes above such $q$ gives their corresponding characters with multiplicities. This detects cases where testing just the units leaves a compatible sign vector.

## New exclusions and checks

Apply (1) to the class numbers computed by [reduced forms](QuarticTraceUnits.md#fixing-the-field). The pairs skipped by the previous unit calculation in its stated ranges all fail.

| $m$ | $W$ | $j$ |
|---|---|---|
| 5 | 47, 79, 103, 127 | 5 |
| 5 | 119 | 10 |
| 7 | 71 | 7 |

For the following pairs the previous test leaves only $m\nmid V$. The [replay](../scripts/verify_quartic_trace_support.py) gives one explicit $e$ per pair as a rational polynomial in $X$. Its integral characteristic polynomial, valuation one at a single $Q$ and absolute norm equal to the norm of $Q$ certify the required ideal. The real, dyadic and $Q$ signs below must have product $+1$.

| $m$ | $W$ | $q$ | $(Z\bmod8,s)$ and signs in this order |
|---|---|---|---|
| 5 | 55 | 11 | $(0,4)$ gives $+++$. $(6,2)$ gives $+-+$. |
| 5 | 87 | 3 | $(0,1)$ and $(6,4)$ both give $++-$. |
| 5 | 95 | 19 | $(0,3)$ gives $-+-$. $(4,1)$ gives $++-$. |
| 7 | 87 | 3 | $(2,3)$ gives $++-$. |

Together these arguments exclude eight further pairs at all heights. They also force $8\mid Z$ for $m=5$, $W=55,95$. Combined with the preceding 45 exclusions, 53 of the 67 pairs with $W\equiv7\pmod8$ in the tested ranges are excluded. The remaining pairs have only necessary conditions. No bound on $W$ or $m$ for arbitrary primitive solutions follows.
