# One auxiliary polynomial with three simultaneous divisibilities

[Degree theorem](../research/results/polynomials.md#degree-cost-of-three-coordinate-divisibilities) · [Evaluation lattice](../research/results/polynomials.md#kernel-cost-of-three-local-divisibilities) · [Replay](../scripts/verify_auxiliary_divisibility.py)

Assume a least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit roots and independent reduced labels (4 or odd primes). Write $R=\operatorname{rad}(ABC)$ and $T=XYH$. The arguments do not use minimality or any separation among the labels. We test one integer polynomial and its one integer value. The universal and pointwise conditions give different coefficient spaces.

## Universal degree cost

Give $a,b,c$ weights $1/r,1/s,1/u$ and set
$$
 S=\mathbb Z[a,b,c]/(G),\qquad G=c^u-a^r-b^s.
$$
Use maximum monomial weight for degree and let $S_{\le d}=0$ for $d<0$. Monic division in $c$ gives a free $\mathbb Z[a,b]$ basis $1,c,\ldots,c^{u-1}$. Each reduction preserves weight termwise, allowing cancellation. Consequently the reduced degree is the minimum degree among representatives. Equivalently clear all weight denominators by their lcm and use the resulting grading.

For **every** $i,j,k\ge0$, let $P=a^ib^jc^k$, $w=i/r+j/s+k/u$. Then
$$
 (a^i)\cap(b^j)\cap(c^k)=(P),\qquad
 S_{\le d}\cap(P)=P S_{\le d-w}.
$$
Indeed the first two ideals intersect in $(a^ib^j)$ by the free basis. If $k>0$, modulo $c^k$ use instead the free basis $1,b,\ldots,b^{s-1}$ over $(\mathbb Z[c]/c^k)[a]$. Multiplication by $a$ is injective there, as is multiplication by $b^s=c^u-a^r$ since its leading coefficient in $a$ is a unit. Thus $a^ib^j$ is regular modulo $c^k$, proving the first identity. For $k=0$ this step is empty. In $S$ itself $a,b$ are regular by freeness, and $c^u=a^r+b^s$ is regular for the same reason. So multiplication by $P$ kills no top nonzero homogeneous component and increases its degree by exactly $w$, proving the filtered assertion even for mixed weights.

Hence the sharp degree for a nonzero class is $w$, with equality **only** for $zP$, $0\ne z\in\mathbb Z$. In unreduced polynomials of degree at most $w$ this means $zP+GQ$ with $\deg Q\le w-1$ or $Q=0$. For arbitrary $d$ the rank is the number of reduced monomials of weight at most $d-w$. Evaluating the class gives $A^iB^jC^k$ times an integer, also clear from the three divisibilities and primitivity. Equality in absolute nonzero value with that product requires the residual class to evaluate to $\pm1$, which at the minimum degree means $z=\pm1$.

For $(i,j,k)=(r,s,u)$, the degree is three and the minimum example reduces to $a^{2r}b^s+a^rb^{2s}$. Its two actual monomial values sum to $T$. The crude majorant $H^3$ per term misses their actual size, but even the exact sum gives no strict saving.

## Conditions imposed only at the point

Fix any real budget $d\ge0$, possibly chosen after seeing the point. Enumerate the reduced monomials
$$
 m=a^p b^q c^h,\qquad p,q\ge0,\quad 0\le h<u,\quad p/r+q/s+h/u\le d
$$
as $m_0=1,\ldots,m_{n-1}$. Let $v_j=m_j(A,B,C)$, $v_0=1$, and $e_j$ be the coordinate vectors. The three reductions at the actual point have kernel
$$
 \Lambda=\{z\in\mathbb Z^n:v\cdot z\equiv0\pmod T\}
 =K\oplus\mathbb Z T e_0,
 \qquad K=\bigoplus_{j>0}\mathbb Z(e_j-v_j e_0).
$$
Indeed CRT applies by primitivity, and constants already surject onto the three residue rings together. Subtract the indicated kernel vectors to reduce any coefficient vector to its constant value. Thus the Smith factors of the inclusion are $1$ repeated $n-1$ times and $T$ once. The exact-zero kernel $K$ has rank $n-1$, and the quotient evaluates isomorphically onto $T\mathbb Z$. Equivalently the pointwise ideal before truncation is $(a-A,b-B,c-C,T)$ in $S$. The kernel even has a triangular basis $e_j-D e_l$ where $m_j$ is a variable times $m_l$ and $D$ is that variable's actual root. Order by weight and choose any one parent for each nonconstant monomial. All parents occur, and triangular elimination leaves only constants. These relations are nonzero classes. A coefficient bound of $\max(A,B,C)$ in sup norm already supplies $n-1$ independent zeros.

## The transverse cost

For any positive diagonal scaling $D$ of coefficients put $b=D^{-1}v$. Then
$$
 \det(D\Lambda)=T\det D,\quad
 \operatorname{covol}_{b^\perp}(DK)=\det D\,\|b\|_2,\quad
 \operatorname{proj}_{\mathbb R b}(D\Lambda)=\frac{T}{\|b\|_2}\mathbb Z\frac{b}{\|b\|_2}.
$$
Indeed the last basis vector projects to the displayed generator, and base times perpendicular spacing gives the full determinant. This includes the empty kernel basis at $n=1$. Thus the determinant gain from increasing dimension cannot also be credited in the one remaining direction. For a symmetric convex body $B$ in scaled coordinates with support $h_B(b)=\sup_{x\in B}|b\cdot x|$, any dilation $tB$ meeting $D\Lambda$ outside $DK$ must have $t h_B(b)\ge T$. This applies also to tilted bodies, and to the last successive minimum since $n$ independent vectors cannot all lie in $DK$. For the unscaled sup norm the required radius is at least $T/\sum v_j\ge T/(nH^d)$. For a Euclidean ball after scaling it is at least $T/\|b\|_2$. The strict evaluation budget is incompatible with either guarantee, even if one uses cancellation in the actual evaluation instead of a majorant.

The exact cost for the triangle estimate $L(z)=\sum_j v_j|z_j|$ is $T$, attained by $T e_0$. The same holds replacing $v_j$ by $H^{\deg m_j}$ since these weights dominate the actual values and leave the constant unchanged. In the actual weights **all successive minima** of $\Lambda$ are the sorted multiset
$$
 \{T\}\ \cup\ \{v_j+\operatorname{dist}(v_j,T\mathbb Z):j>0\},
$$
with multiplicities. Below $T$ only kernel vectors occur. A nonzero coordinate $j>0$ then costs at least $2v_j$ by cancellation, attained by its kernel basis vector. This agrees with the formula below $T$ because $v_j\ge T/2$ gives an entry at least $T$. At radius at least $T$ the constant direction is available. Using coordinate $j$ once costs at least $v_j+\operatorname{dist}(v_j,T\mathbb Z)$ by reducing the other terms modulo $T$, and using it more than once costs at least $2v_j$. Correcting $e_j$ by the nearest constant attains the former cost, independently for each available coordinate together with $T e_0$. Counting ranks at each radius proves the formula. The first escape can precede the last minimum when some monomials are large.

## Why a volume surplus can be real

At degree budget one let $W_j=H^{\deg m_j}$. The weighted cross-polytope $\sum W_j|z_j|\le T/2$ has volume divided by $2^n\det\Lambda$ equal to
$$
 \frac{T^{n-1}}{2^n n!\prod_j W_j}
 \ \ge\ \frac{(T/H)^{n-1}}{2^n n!}
 \ \ge\ \frac12\left(\frac{H}{4n}\right)^{n-1}.
$$
Here $XY\ge H-1\ge H/2$ and $n!\le n^{n-1}$. Since each label is at most $\log_2 H$ and $n\le(1+\log_2 H)^3$, this exceeds one for $H\ge2^{80}$ ($H>8(1+\log_2 H)^3$ there by monotonicity, and $n\ge2$). The usual half-body pigeonhole argument really gives a nonzero lattice vector. In fact $2H\le T/2$ here, so every one of the $n-1$ kernel basis differences $e_j-v_j e_0$ fits. All vectors in this body evaluate to zero.

For comparable summands $X,Y\ge H/3$ one even has $2H^3/9\le T\le H^3/4$. Every budget $d$ with $2H^d<T$ puts all the kernel differences strictly below the escape cost in either triangle norm. Beyond that regime the exact minima and projection still apply, with no fixed-degree or distinct-label hypothesis. In particular no estimate on the first nonzero class, however strong, implies an evaluation in the open interval $0<|v\cdot z|<T$.

## Scope

The [earlier approximation determinant](../proofs/SimultaneousBinomial.md#decision) compares two fractions and leaves open a saving on an individual lattice point. For this single evaluation even the individual transverse spacing is exact. An independent nonvanishing theorem for a sufficiently small polynomial forced by additional structure would itself have to exclude the input. Nonzero class, primitivity of coefficients and extra dimension do not supply it. These identities use no radical saving and give no new height restriction, including in the comparable range. The [target](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) $H^6\le2^{96}R^7$ would still give $H^{19}<2^{1440}$ from $R^{105}<H^{71}$, contrary to $H\ge2^{80}$. Neither it nor a weaker independent height bound follows here. Stop this construction.

Run `python3 -B scripts/verify_auxiliary_divisibility.py`. The general arguments are written proofs. Finite modular ranks, synthetic weighted balls and sums allowing squares check the algebra and arithmetic only. There is no Lean formalization or assumed three-power example.
