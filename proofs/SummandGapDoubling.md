# Rational doubling and the even exponent

Let $X>Y>0$ be coprime, $H=X+Y$, $g=X-Y$, and $NV^2=XYHg$ with $N$ positive squarefree and $V>0$. Suppose the unique even term is $E=w^s$ with $s=4$ or an odd prime. Thus $k=v_2(E)\ge3$. On $\mathcal E_N:y^2=x^3-N^2x$ put $P=(NX/Y,N^2V/Y^2)$ and $T_e=(e,0)$ for $e=0,N,-N$. The detecting point $Q$ is respectively $P,P+T_0,P+T_{-N}$ for $E=Y,X,H$. For $\delta=v_2(N)$ and $\epsilon=\mathbf1_{E=H}$ it satisfies
$$
 -v_2(x(Q))=k-\delta-\epsilon\ \ge 2.
$$
These hypotheses hold at every height of a primitive three-power equality. The two odd terms can have independently chosen exponents and unrestricted support. [Point, translations and dyadic cancellations](SummandGapValuation.md#which-translate-records-the-even-term)

## Rational halves

**Theorem.** No translate of $Q$ by rational two-torsion is a double in $G=\mathcal E_N(\mathbb Q)$. Only the even power is needed.

For an affine point with nonzero ordinate on this split cubic, rational halving is equivalent to the three entries $x,x-N,x+N$ all being rational squares. For an affine two-torsion point the same criterion allows zero as a square. This is the usual 2-descent test. For nonzero coordinates its classes modulo squares are unchanged on adding a double. For example, evaluating the secant polynomial at each root shows that the corresponding three factors for two points and their sum have square product. [Bekker–Zarhin, Theorem 2.1](https://arxiv.org/pdf/1702.02255#page=2)

Here are representatives of the three square classes. Indeed, if $(A,B,C,D)$ permutes $(X,Y,H,g)$ then $NA/B=CD(A/V)^2$.

| Point | $[x]$ | $[x-N]$ | $[x+N]$ |
| --- | --- | --- | --- |
| $P$ | $Hg$ | $XH$ | $Xg$ |
| $P+T_0$ | $-Hg$ | $-Yg$ | $YH$ |
| $P+T_N$ | $XY$ | $2XH$ | $2YH$ |
| $P+T_{-N}$ | $-XY$ | $-2Yg$ | $2Xg$ |

The two negative abscissae belong to the nonidentity real component. For $P+T_N$ and an even summand, one of $2XH,2YH$ has valuation one at 2. If $H$ is even, a square $XY$ would force both odd summands to be squares by coprimality, giving $H\equiv2\bmod8$. For $P$ with $H$ even, $v_2(g)=1$ makes $Xg$ nonsquare. For $P$ with $X$ even, square classes $XH$ and $Hg$ would force $X,H,g$ to be squares because $X,H,g$ are pairwise coprime. The odd squares $g,H$ cannot sum to $2X\equiv0\bmod8$.

Suppose $Y=w^s$ is even and $P$ has a rational half. The three positive odd integers $g,X,H$ are pairwise coprime, so the first row is trivial exactly when $g=a^2,X=b^2,H=c^2$, with $0<a<b<c$ odd. The coprime positive integers $i=(c+a)/2$, $j=(c-a)/2$ have opposite parity and satisfy $i^2+j^2=b^2$ and $Y=2ij$. If $l$ is the odd leg, $(b+l)/2$ and $(b-l)/2$ are coprime with square product, so they are $m^2,n^2$ with $m>n>0$ coprime of opposite parity. Hence $\{i,j\}=\{m^2-n^2,2mn\}$ and
$$
  w^s=4mn(m-n)(m+n).
$$
The four positive factors $m,n,m-n,m+n$ are pairwise coprime. In particular the gcd of $m-n$ and $m+n$ divides 2 and both are odd. For odd $s$, the odd member of $\{m,n\}$ and both $m\pm n$ are whole $s$th powers. Write $m-n=u^s,m+n=v^s$. If $m=z^s$ we get $v^s+u^s=2z^s$. If $n=z^s$ we get $v^s+(-u)^s=2z^s$. These are primitive signed triples, all entries nonzero, with $v>1$ even if $m-n=1$. Darmon–Merel's Main Theorem, part 1, excludes both for every $s\ge3$. If $s=4$, the right triangle with legs $i,j$ has area $Y/4=(w^2/2)^2>0$, contrary to Fermat's square-area theorem. [Darmon–Merel, Main Theorem and the definition of trivial solutions](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Fermat, Observation XLV](https://fr.wikisource.org/wiki/Page:%C5%92uvres_de_Fermat,_Tannery,_tome_1,_1891.djvu/389)

## The first dyadic digit

Put $\mathcal U=\{O\}\cup\{W\in\mathcal E_N(\mathbb Q_2):|x(W)|_2>2\}$ and $\Gamma=G\cap\mathcal U$. The normalized elliptic logarithm gives an additive isomorphism $\lambda:\mathcal U\longrightarrow2\mathbb Z_2$, with
$$
 -v_2(x(W))=2v_2(\lambda(W))\qquad(W\ne O).
$$
This uses the integral short model also when $2\mid N$. The open subgroup has finite index in the compact local group. Thus $\Gamma$ is torsion-free, of the full rational rank $\rho$. The existence of the detecting point forces $\rho\ge1$. Define
$$
 \mu=\min_{W\in\Gamma,\ W\ne O}v_2(\lambda(W))\ge1,\qquad
 \chi:\Gamma/2\Gamma\longrightarrow\mathbb F_2,\quad
 \chi([W])=2^{-\mu}\lambda(W)\bmod 2 .
$$
The character is surjective. Choose $W_0$ attaining $\mu$. Every representative of a class with $\chi=1$ has pole depth exactly $2\mu$. For a class with $\chi=0$, represented by $W$, the points $W+2jW_0$, $j\in\mathbb Z$, realize **every** logarithm valuation $h\ge\mu+1$. Indeed $2\lambda(W_0)$ generates $2^{\mu+1}\mathbb Z_2$ topologically, so one can solve $\lambda(W)+2j\lambda(W_0)\equiv2^h\bmod 2^{h+1}$. [Bosser–Surroca, §4.2, (10)–(12)](https://arxiv.org/pdf/1208.2693#page=8)

**Doubling in the two groups.** If $v_2(\lambda(W))\ge2$ then $W$ has a local half in $\mathcal U$, by dividing its logarithm by two. If $W$ also has a rational half, every local half is rational, since their differences lie in $\mathcal E_N[2](\mathbb Q)$. Hence such a $W$ is a rational double exactly when it is in $2\Gamma$. For a shallow point of logarithm valuation one the full-group square-class test can still succeed while halving in $\Gamma$ is impossible. In fact $(\Gamma\cap2G)/2\Gamma$ meets $\ker\chi$ trivially and has size at most two. Any nonzero class there requires $\mu=1$ and $N$ even. If $N$ is odd and $x$ is a square of valuation $-2$, then $4(x-N)\equiv5\bmod8$ in $\mathbb Z_2$. For a shallow example at $N=6$, the rational double of $(-3,9)$ has $x=25/4$. It lies in $\Gamma\cap2G$ outside $2\Gamma$.

There is no further exclusion of a nonzero class in $\ker\chi$ by the translated halving tests. Each representative there is locally a double and is globally outside $2G$. If $W+T$ were a rational double for rational $T$ of order two, then $T$ would be locally a double. For $T_0$ the two nonzero differences in the square-class test have ratio $-1$. For $T_{\pm N}$ their ratio is 2 or its inverse. None of those ratios is a square in $\mathbb Q_2$.

**Height-independent range.** When $\chi([Q])=1$ there is the exact formula
$$
   s\,v_2(w)=k=2\mu+\delta+\epsilon .
$$
In particular $s$ divides this integer. At rank one this covers **all** equalities. In fact $\Gamma$ is infinite cyclic and $Q\notin2G$ forces it to be an odd multiple of its generator. The conclusion is effective on the rank-one promise even without a supplied generator. Enumerate rational points until finding a nonzero point of $\Gamma$, which exists at positive rank. Half it inside $\Gamma$ as long as possible using the rational square test, the explicit halves and the valuation test. Each halving lowers the logarithm valuation by one. The final point is an odd multiple of the generator at rank one and gives $\mu$ exactly. Even the first point's pole depth gives an upper bound for $2\mu$ at any positive rank. With a certified Mordell–Weil basis, $\Gamma$, its character and its classes are computable by finite-index subgroup arithmetic and rational pole valuations. For instance the local quotient exponent is at most 120, so the multiples by $\operatorname{lcm}(1,\ldots,120)$ of all basis points lie in $\Gamma$ and the remaining cosets can be tested finitely. [Local quotient bound](SummandGapValuation.md#the-estimate-on-the-fixed-curve) · [Rational half formulas, Bekker–Zarhin, §2](https://arxiv.org/pdf/1702.02255#page=2)

## What survives at higher rank

At rank $\rho\ge2$ there are exactly $2^{\rho-1}-1$ **nonzero** classes in $\ker\chi$. Nondivisibility excludes the zero class. Each of the other kernel classes permits arbitrarily deep poles even after imposing nondivisibility of all four translates. The coset retains its real component, since adding a real double preserves the component. On the positive component take $Q=P$, giving $X/Y=x(Q)/N>1$. On the negative component choose $P=Q+T_0$ or $Q+T_{-N}$, giving respectively $X/Y=-N/x(Q)$ or $(N-x(Q))/(N+x(Q))$, both greater than one. Reducing the chosen ratio gives one primitive sum. The curve equation gives $XYHg/N$ a rational square, hence $\operatorname{sf}(XYHg)=N$. Changing the sign of the point if necessary gives $V>0$ and preserves its class modulo $2\Gamma$. At logarithm valuation $h$, the valuations of these ratios (and of $1+X/Y$ in the last chart) give precisely the designated even owner, with $k=2h+\delta+\epsilon$.

Within such a coset and chart the four individual squarefree parts are fixed. Indeed the three classes of $P$ in the first table row are fixed. Each odd prime dividing $N$ occurs to odd multiplicity on just one of $X,Y,H,g$ by primitivity. Its three parities in $(Hg,XH,Xg)$ distinguish the four owners. At 2 the fixed placement gives the parity of $k$ and $v_2(g)$ by the dyadic formula. Recovering all three true powers still requires the following conditions on the *same* reconstructed primitive integers. For $T=d z^2$ with $d$ squarefree, an odd label $r$ requires $z=d^{(r-1)/2}u^r$ for an integer $u>0$. Label four requires $d=1$ and $z$ a square.

For an exact control take $49+32=81$. Here $N=34$, $g=17$, $Y=2^5$, $H=3^4$, and $Q=P=(833/16,18207/64)$. Its three square classes are $(17,1,17)$ and its logarithm valuation is two. On the same curve $(153/4,867/8)$ has valuation one for its logarithm, so $\mu=1$. This exhibits a nonzero kernel class without computing the rank. Its ordinary primitive sums have $X,H$ square, $Y$ twice a square and $g$ seventeen times a square, through every logarithm depth $h\ge2$. The displayed member retains the actual even and height powers. The larger summand $49=7^2$ fails every whole exponent above two at 7, though it is an odd-prime power locally in $\mathbb Z_2^\times$ for any odd prime label. In the whole coset $k=2h+1$ can be made divisible by any prescribed odd prime, and raising a dyadic unit to an odd power is bijective. These local depth and unit conditions give no global roots for the other representatives. [Exact group and square-class checks](../scripts/verify_summand_gap_doubling.gp)

## Finiteness from one bounded label

For $T=Y,X,H$ choose the chart with abscissa $NX/Y,-NY/X,-Ng/H$ respectively and write it as $A/B_T^2$ in lowest terms, $B_T>0$. At both summands the numerator cancels exactly $\gcd(N,T)$. At odd primes of the height, $g\equiv-2Y$ is a unit. At an even height $v_2(g)=1$ and $v_2(H)\ge3>1+\delta$. This proves the full identity
$$
 B_T^2=\frac{T}{2^{\mathbf1_{T=H,\ 2\mid H}}\gcd(T,N)} .
$$
In particular, for $T=E=w^s$ and $B=B_E$ we have $2v_\ell(B)=v_\ell(E)$ at every $\ell\nmid 2N$. For fixed $N$ and $s$, put $f=s/\gcd(2,s)>1$. Then $f\mid v_\ell(B)$ away from $2N$. Define
$$
 b=\prod_{\ell\mid2N}\ell^{v_\ell(B)\bmod f},\qquad B=b u^f .
$$
There are at most $f^{\omega(2N)}$ choices for $b$; its primes can occur in $u$. The rational isomorphism $(x,y)\mapsto(b^2x,b^3y)$ gives the integral model $y'^2=x'^3-b^4N^2x'$. Its reduced abscissa is $A/u^{2f}$ since $\gcd(A,B)=1$. Thus its denominator root is an actual $f$th power, including $u=1$.

Everest–Reynolds–Stevens, Theorem 0.1, gives only finitely many such rational points for each fixed integral model and each fixed $f>1$, with arbitrary integer $u$. Reversing the scaling and translation recovers $X/Y$ from each point, hence at most one primitive sum per placement. The same proof applies with **any** term of fixed label as denominator, by choosing the chart with that term under the fraction bar. Consequently fixed $N$ and a finite set containing a label of at least one term give finitely many heights at every rank. In particular fixed $N$ of rank one gives finitely many heights with all labels free, as does the first-digit-one range at any rank. The exponent restriction there is effective on the stated data. The denominator finiteness uses Faltings and gives no height cutoff, even with a basis supplied. Their effective theorem requires a given set in a nontrivial isogeny image and a denominator supported on one prime. [Everest–Reynolds–Stevens, arXiv Theorems 0.1–0.2](https://arxiv.org/pdf/math/0606003#page=2) · [Published Theorem 1.1](https://doi.org/10.1112/blms/bdm061)

Thus along any sequence with $H\to\infty$ at one $N$, all three least labels must tend to infinity, the rank must exceed one, and eventually the detecting class is nonzero with first digit zero. Whether the three global integer roots bound the even depth in those classes remains open. A least-height equality may also have a new value of $N$.

[Standing question](../research/results/gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · [Nondivisibility](../research/results/gaps.md#no-rational-half-on-the-summand-gap-curve) · [Dyadic depth classes](../research/results/gaps.md#first-dyadic-digit-on-the-summand-gap-curve) · [Finiteness](../research/results/gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve) · [Formal sublemmas](../lean/SummandGapDoubling.lean)
