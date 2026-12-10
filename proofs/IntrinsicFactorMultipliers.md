# Multipliers in the three intrinsic factor fields

The height multiplier has a computable finite list depending only on the three square classes. For each nonsplit summand the entire remaining choice is **one ordinary real unit exponent modulo its own label**. A finite list for the height and one summand is equivalent to an effective bound on the smaller of the two centered residues. There is an all-height case where the companion powers settle this choice by detecting the real unit at an actual companion prime, including the residual characteristic. The unrestricted bound on the smaller residue remains open.

## The ideals at every finite prime

Write $M_1+M_2=M_3$, $M_i=B_i^{r_i}=d_i z_i^2$, for positive pairwise coprime nonunit powers, with each chosen $r_i$ equal to four or an odd prime. Put $A=(d_1,d_2,-d_3)$ and $s_i=A_i z_i^2$. For cyclic $(i,j,k)$ let $\lambda^2=-A_jA_k$, $K_i=\mathbb Q(\lambda)$ and
$$
 h_\pm=A_jz_j\pm\lambda z_k,\qquad R_i=h_+/h_-,\qquad
 h_+h_-=-A_j s_i,\quad h_++h_-=2A_jz_j .
$$
Both factors are nonzero. The two signs are conjugate in a quadratic field. In the rational case they are two separate rational numbers. Reversing $\lambda$ inverts the ratio. [Original factorization](ConicPowerFactors.md#the-exact-reduced-denominators)

Use integer-normalized prime-ideal valuations. For a rational prime $\ell$ put $n=v_\ell(M_i)$ and $c=v_\ell(2)$. The following lists the two factor valuations at each place, in either order.

| Condition | Valuations of $h_+,h_-$ | Reason |
|---|---|---|
| $n>0$, $\ell$ odd | $0,n$ | $A_j z_j,z_k$ are units. The norm vanishes and the trace is a unit. The congruence $\lambda^2\equiv(A_jz_j/z_k)^2\bmod\ell$ splits the prime in the quadratic case. This includes $\ell\mid d_i$ and $\ell=r_i$. |
| $n>0$, $\ell=2$ | $1,n-1$ | $n\ge3$. The other signed terms sum to zero modulo eight and their coordinates are odd, so $-A_j A_k\equiv1\bmod8$. In both dyadic embeddings $\lambda$ is odd. Both factors are even and their sum has valuation one. Their valuations sum to $n$. |
| $n=0$, $\ell\mid d_j$ | $1,1$ | The squarefree radicand has $\ell$-valuation one. The prime ramifies, $v(\lambda z_k)=1$ and $v(A_jz_j)\ge2$, including at $2$. |
| $n=0$, $\ell\nmid d_j$ | $0,0$ | The product is a unit, including at primes of $d_k$. |

For a quadratic $K_i$, each divisor $\ell$ of $B_i$ thus splits. Orient $\mathfrak p_\ell$ to be the prime with the larger valuation on $h_+$. At its conjugate the two valuations are reversed. The signed ratio valuations are $n-2c$ and $-(n-2c)$. When $\ell=2$, the chosen place satisfies $\lambda\equiv-A_jz_j/z_k\bmod4$. For rational $\lambda$ use the sign $\sigma_\ell=+1$ or $-1$ of $v_\ell(R_i)$ at the one rational place. [Earlier dyadic height calculation](HeightBaseFrobenius.md#the-two-residue-formulas)

## Ordinary units and the exact finite-list criterion

Put $h=\operatorname{lcm}_i h(K_i)$ and $m=2h$ as in the question. In a quadratic field define $J_i=\prod_{\ell\mid B_i}\mathfrak p_\ell^{v_\ell(B_i)}$. Put $P_i=\mathfrak p_2$ if $M_i$ is even and $P_i=(1)$ otherwise. The table gives
$$
 (R_i)=(J_i/\bar J_i)^{r_i}(P_i/\bar P_i)^{-2}.
$$
Fix generators $\pi$ of $P_i^h$ for the possible dyadic orientations once for the field, taking $1$ for the unit ideal and conjugate generators for opposite orientations. Define
$$
 \Delta_i=(\pi/\bar\pi)^{-4},\qquad
 (\alpha_i)=J_i^h,\qquad \beta_i=(\alpha_i/\bar\alpha_i)^2.
$$
The $\Delta_i$ range over at most three fixed elements. The ideal identity makes $R_i^h(\pi/\bar\pi)^2(\bar\alpha_i/\alpha_i)^{r_i}$ an **ordinary norm-one unit**. Squaring it gives
$$
                 R_i^m=\Delta_i\,u_i\,\beta_i^{r_i},
                 \qquad u_i\in(\mathcal O_{K_i}^{\times,N=1})^2. \tag{1}
$$
Changing $\alpha_i$ changes $u_i$ by an $r_i$th power of a unit. Class numbers, fundamental units, and generators of these fixed principal ideals are effective quadratic-field computations. [PARI class groups, principal ideals and certified units](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify)

* **Height.** $K_3=\mathbb Q(\sqrt{-d_1d_2})$ is imaginary. The fixed list $\Delta_3\mu(K_3)^2$ over its dyadic orientations works for every height label. For $r_3\ge5$ prime the roots of unity can all be absorbed. The list also covers the Gaussian and Eisenstein units at small labels.
* **Split summand.** Here the other summand and the height have square class one. Put $\Delta_i=2^{-2m\sigma_2}$ for $M_i$ even and $1$ otherwise. Then $R_i^m/\Delta_i=(\prod_{\ell\mid B_i}\ell^{m\sigma_\ell v_\ell(B_i)})^{r_i}$. This uses both rational factors and the positivity supplied by even $m$.
* **Real nonsplit summand.** Choose the ordinary fundamental unit $\nu_i>1$ in one embedding. The residual square in (1) is $\nu_i^{k_i}$, where $k_i$ is even, and divisible by four if $N(\nu_i)=-1$. Its class $\kappa_i=k_i\bmod r_i$ is independent of the generator $\alpha_i$. For odd labels these factors of two give no restriction modulo $r_i$. For a fourth-power label $\Delta_i$ is itself a fourth power, so $1,\nu_i^2$ suffice, and $1$ suffices if $N(\nu_i)=-1$.

Let $c_i=\min_{n\equiv\kappa_i\bmod r_i}|n|$ for a real nonsplit summand, and $c_i=0$ for a split summand. **There are computable lists as in the question if and only if there is a bound on $\min(c_1,c_2)$ computable from $(d_1,d_2,d_3)$, for all the same points and chosen presentations.** A bound $C$ gives the height list above paired with $\Delta_i\nu_i^n$ for $|n|\le C$, or the split list. In particular a fixed upper bound on either chosen summand label suffices. This includes a fourth power selected on a summand.

For necessity allow *arbitrary* finite lists of field elements. For each proposed summand multiplier $b$ and each possible $\Delta_i$ compute the largest absolute finite valuation of $b/\Delta_i$ (zero for a unit). If $b$ works, each valuation is a multiple of $r_i$ by (1). Either $r_i$ is at most the maximum just computed, or $b/\Delta_i$ is an ordinary unit. In the latter case write it as $\pm\nu_i^j$. Taking the free coordinate in the unit group gives $k_i\equiv j\bmod r_i$, since any field root of a unit is a unit. Taking the maximum over the finite lists proves necessity, including the possibility that the working summand changes with the point. The height coordinate can always be chosen from its own fixed list.

## What the two companion powers impose

The exact equations on this very point are
$$
 \frac{(R_i+1)^2}{R_i}=-4s_j/s_i,\qquad
 \frac{(R_i-1)^2}{R_i}=4s_k/s_i . \tag{2}
$$
They follow by squaring the sum and difference of $h_\pm$. Thus, given the signed $s_i$, the right integrality and power tests on its companions are exactly that the two recovered signed values have magnitudes $B_j^{r_j},B_k^{r_k}$ with the original coprimality and nonunits. The two real traces $t_i=R_i+R_i^{-1}$ obey $(t_1+2)(t_2-2)=-16$ since these factors are $-4s_2/s_1$ and $4s_1/s_2$.

Suppose $r_i=p\ge5$ prime. At **every** place $\mathfrak l$ over $\ell\mid M_j M_k$, $R_i$ is a unit. Equation (2) gives the full depths
$$
 2v_{\mathfrak l}(R_i+1)=e_{\mathfrak l}\big(2v_\ell(2)+r_jv_\ell(B_j)\big),\qquad
 2v_{\mathfrak l}(R_i-1)=e_{\mathfrak l}\big(2v_\ell(2)+r_kv_\ell(B_k)\big).
$$
Hence $R_i$ is a local $p$th power at every such place. At $\ell\ne p$ it reduces to $1$ or $-1$ and Hensel lifts the simple root, also at $2$. At $\ell=p$ one of the depths is at least $3e_{\mathfrak l}/2$ by the true companion power. Since $e_{\mathfrak l}\le2$ and $p\ge5$, this integral depth is at least $e_{\mathfrak l}+1$. The local logarithm identifies $1+\mathfrak l$ with $\mathfrak l$ since $1>e_{\mathfrak l}/(p-1)$. Its $p$th powers contain $1+\mathfrak l^{e_{\mathfrak l}+1}$. [Local logarithm, §8.6](https://warwick.ac.uk/fac/sci/maths/people/staff/cwilliams/lecturenotes/lecturenotes.pdf#page=111)

Consequently in the product of $K_{i,\mathfrak l}^{\times}/K_{i,\mathfrak l}^{\times p}$ over the **whole companion support**, a real nonsplit summand satisfies
$$
                    [\Delta_i]+\kappa_i[\nu_i]=0 . \tag{3}
$$
For an **odd** summand $\Delta_i=1$. If $\nu_i$ fails to be a local $p$th power at even one such place, then $\kappa_i=0$ and the single summand multiplier $1$ works with the height list. At $\ell\ne p$ the test is in the residue-field unit group. At $\ell=p$ it amounts to $\nu_i^{\,N\mathfrak l-1}\not\equiv1\bmod\mathfrak l^{e_{\mathfrak l}+1}$ by the same logarithm. For an even summand (3) either determines one residue when $[\nu_i]\ne0$, or requires $[\Delta_i]=0$ and allows every residue. The unique residue in the first alternative can depend on the point. The equality guarantees an odd summand and (3) when its chosen label is $p\ge5$. It supplies no detection of $\nu_i$ in this argument. [Earlier real-unit detection for a dyadic height](RealQuadraticTraces.md#the-common-trace-and-its-two-possible-outcomes)

At an actual $\ell\mid B_i$ let $\sigma$ be the sign of $v_{\mathfrak l}(R_i)$. The less divisible factor is $2A_jz_j$ minus the more divisible one. Its square divided by $-A_js_i$ gives $R_i^{-\sigma}$. Thus
$$
 R_i^{-\sigma}=-\frac{4s_j}{s_i}(1+\theta)^2,\qquad
 v_{\mathfrak l}(\theta)=v_\ell(M_i)-2v_\ell(2).
$$
The principal unit is a local $p$th power, including at $\ell=p$ where $v_p(M_i)\ge p$. Also $s_i$ and $-s_k/s_j$ are local $p$th powers (for the latter use $-s_k/s_j=1+s_i/s_j$). Thus the class here is $[4s_j]=[4s_k]$, with signs absorbed for odd $p$. A companion sharing $p$ removes its base class. At distinct labels the maps given by $r_j,r_k$ are invertible on the local exponent-$p$ quotient. Comparing the two expressions gives the same residue on this base.

To conclude the unrestricted list theorem one would have to use the *global* simultaneous powers in (2) to bound the smaller centered unit residue. For example, (3) on the odd summand allows the fundamental unit to be a local power on both entire companion supports. The following integer family realizes this alternative with an arbitrary residual exponent on the designated summand.

## A primitive integer control with arbitrary real unit residue

Fix the allocation $(89,1,17)$, so both summand fields are real nonsplit and distinct. For **every** prime $p>163$ with $p\equiv19\bmod68$, every prescribed $\kappa\in\mathbb F_p$, and any integers $J\ge4$, $T\ge1$, there is a primitive positive sum
$$
                   89^p+y^2=17z^2
$$
with $\kappa_1=\kappa$, $v_2(y)=J$, $v_{17}(z)=T$ and $p\nmid yz$. One can require simultaneously $v_3(y)=v_{163}(z)=1$. Thus the designated odd summand is a genuine $p$th power, and the other two terms each have a prime of multiplicity two. For independent proposed odd prime labels $r,s>p$ take $J=r$, $T=(s-1)/2$. Both terms then meet their prescribed full valuation tests at $2,17,89$ and are actual local $r$th and $s$th powers at all of $2,17,89,p$. At these rational primes the unit groups have no obstruction for such $r,s$. The fixed progression contains arbitrarily large primes. [Dirichlet's theorem](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf#page=1)

Put $t=\sqrt{17}$, $\nu=4+t$, $E=\nu^2=33+8t$ and $\delta=8+3t$. The ordinary fundamental unit is $\nu$ of norm $-1$. Indeed a unit $1<u<\nu$ in the given embedding would have $u=(a+bt)/2$ with $0<b=(u-\bar u)/t<2$, since $\nu+\nu^{-1}=2t$. Then $a^2=17\pm4$, impossible. The three class numbers for $\mathbb Q(\sqrt{17}),\mathbb Q(\sqrt{1513}),\mathbb Q(\sqrt{-89})$ are $1,2,12$, respectively, giving $m=24$. The replay certifies all three with PARI. [Class and local checks](../scripts/verify_intrinsic_factor_multipliers.py)

For $k\ge0$ set $y+zt=E^k\delta^p$. Its norm is $-89^p$. The ideal $(\delta)$ has norm $89$ and is distinct from $(\bar\delta)$, since a common prime would divide $\delta+\bar\delta=16$. Thus $89$ cannot divide both $y,z$, and reduction of the norm modulo $89$ shows it divides neither. Any common prime of $y,z$ would divide $89$. Both coordinates are positive, and $17\nmid y$ by the norm. This gives a primitive triple of nonunits. The norm and unit calculation on its first summand gives exactly
$$
 R_1^m=\nu^{4mk}\big((\delta/\bar\delta)^m\big)^p .
$$
As $89$ is the only base prime of this summand and $\Delta_1=1$, the displayed unit exponent is the ordinary residue in (1).

Impose the following congruences on this **one** $k$.

1. Prescribe $4mk\equiv\kappa\bmod p$ and $k\equiv p\bmod \operatorname{lcm}(p-1,3,82\cdot163)$. The latter modulus has 2-part exactly two and is prime to $17p$. At $p$, $17$ splits as a quadratic residue since $(17/p)=(2/17)=1$. Reduction in the split algebra gives $E^k\delta^p\equiv(E\delta)^p\equiv672+163t\bmod p$, proving $p\nmid yz$. At $3$, $E^2=2177+528t$ is scalar modulo $3$, hence $E^6$ is a unit scalar modulo $9$. Since $k-p$ is a multiple of six, the rational coefficient of $E^k\delta^p$ has the same 3-depth as that of $(672+163t)^p$. Its term linear in $672$ has valuation one and all remaining rational terms have at least three. At $163$, $17$ is a nonsquare because $(17/163)=(10/17)=-1$. The norm-one group over $\mathbb F_{163}$ has order $164$, so $E^{82}$ is a scalar $\pm1$ modulo $163$. Raising to $163$ gives a unit scalar modulo $163^2$. The coefficient of $t$ in $(672+163t)^p$ has valuation one there. This proves both asserted failures of the global powers.
2. For odd $k$, $16\mid y$ and $z$ is odd. Indeed modulo $16$ the rational coefficient of $\delta^p$ is $8$ and $E^k\equiv1+8kt$. In $E^{2^a}=A+Bt$ one has $A$ odd and $v_2(B)=3+a$ by repeated squaring. Once $2^{3+a}\mid y$, multiplying by $E^{2^a}$ switches divisibility of $y$ by $2^{4+a}$ since the new rational coefficient is $Ay+17Bz$. Starting at $a=1$ gives a residue class of odd $k$ prescribing any exact $J\ge4$. Larger multiples of the resulting period preserve that depth.
3. At $17$ the rational coefficient stays a unit. In $E^{17^a}=A+Bt$ one has $v_{17}(B)=a$. In a seventeenth power the linear term $17A^{16}B$ has depth $a+1$ and all higher odd terms have greater depth, including $17^8B^{17}$ at the endpoint. For $0\le j<17$, the ratio of the $t$ coefficient to the rational coefficient of $(A+Bt)^j$ is $jB/A\bmod17^{a+1}$ by expansion and $t^2=17$. When $17^a\mid z$, multiplication by this unit changes $z/y$ by $jB/A\bmod17^{a+1}$. Starting at $a=0$ sets each digit and gives a congruence on $k\bmod17^{T+1}$ prescribing the exact depth $T$.

The only overlap of the dyadic and odd-prime prescriptions is the required odd parity of $k$. The Chinese remainder theorem gives positive $k$ meeting them all. On this family every prime of the two companions is different from $p$, so the Hensel test (3) holds at **all** those primes for the true first label. In particular any nonzero choice of $\kappa$ makes $\nu$ a local $p$th power on their entire support. Taking centered residue $(p-1)/2$ defeats every fixed list for this *one* summand on the relaxed family by the necessity proof above. The summand $y^2$ has maximal exponent two since $v_3(y)=1$. The maximal exponent of $17z^2$ is one, since its multiplicities $v_{163}(17z^2)=2$ and $v_{17}(17z^2)=1+2T$ are coprime. This construction supplies neither a three-power equality nor a refutation of the disjunction between its two summands.

There is also a check on a proposed identity using all three roots. Over $\overline{\mathbb Q}(v,t)$ take $M_1,M_2,M_3$ to be the squares of $v(1-t^2),2vt,v(1+t^2)$ and divide those square roots by $\sqrt{d_i}$ for the conic coordinates. Adjoin roots of the three respective terms of distinct odd prime degrees $p_1,p_2,p_3$ all prime to $2m$, and grant in addition a $p_3$th root of $R_3^m$. Up to inversions the real ratios are $-((t+1)/(t-1))^2$ and $t^2$. For $i=1,2$ the other radical adjunctions have degree prime to $p_i$ after adjoining the $p_i$th root of $M_i$, so the norm descends any proposed $p_i$th root to that last field. Kummer theory then requires the base-field class of $R_i^m$ modulo $p_i$th powers to be a multiple of $[M_i]$. At $v=0$ the orders of $M_i$ and $R_i$ are two and zero, forcing that multiple to be zero. A double zero of $R_i$ then contradicts $p_i\nmid2m$. Every nonzero constant already has a $p_i$th root. Thus even granting the height ratio a root does not give an identity of this kind for either summand. This check keeps exact addition and all three formal powers. Its function field does not impose the arithmetic of ordinary units at a primitive integer point. [Earlier three-root calculation](LeastHeightDescent.md#can-the-three-exact-powers-force-one-class-to-vanish)
