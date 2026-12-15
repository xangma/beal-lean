# Ordinary tests and three power factors

[Minimum record](../research/results/abc.md#ordinary-test-minimum) · [Application record](../research/results/abc.md#height-for-three-power-factors) · [Lean](../lean/OrdinaryTest.lean) · [Standalone paper](https://github.com/xangma/power-sum-vanishing/blob/main/main.tex)

**How much does divisibility cost?** We can write the same element using a term of the sum or the factors that make it up. For example, if $X=W_1U_1^3$, then $X^2=W_1^2U_1^6$ is divisible by $U_1^5$. Written as $X^2$ it has weight $2x'$. The formula below says that no nonzero multiple has a cheaper representative when this is the only test. The argument uses a normal form to show that the three costs add even though the third term is the sum of the first two.

## The minimum

For integers $d_i\ge1$ and $g_i\ge0$ put $L=(X,Y,X+Y)$ and work over any field $F$ in
$$A=F[X,Y,W_1,W_2,W_3,U_1,U_2,U_3]/(W_i U_i^{d_i}-L_i)_{i=1}^3.$$
Give $X,Y$ weights $0\le x'\le y\le1$ and each $W_i,U_i$ weight 1. Set $v=(x',y,y)$. The minimum of the maximum monomial weight among polynomial representatives of nonzero elements of $\bigcap_i U_i^{g_i} A$ is
$$\sum_i v_i\lceil g_i/d_i\rceil.$$

Replacing $W_i U_i^{d_i}$ by $L_i$ does not increase weight. The resulting expression $\sum C_{a,b}(X,Y)W^a U^b$ has $b_i<d_i$ whenever $a_i>0$. It is unique since substituting $W_i=L_i U_i^{-d_i}$ gives Laurent exponents $j_i=b_i-d_i a_i$ that determine $a_i=\max(0,\lceil-j_i/d_i\rceil)$ and then $b_i$. Nonzero coefficients stay nonzero.

Fix a nonzero coefficient. For a multiple of $U_i^{g_i}$, each contribution to this coefficient has used at least $c_i=\max(0,\lceil(g_i-b_i)/d_i\rceil)$ replacements at index $i$. Thus $L_i^{c_i}$ divides $C_{a,b}$ for each $i$. The three forms are pairwise relatively prime, so their product with these powers divides it. Highest-weight components multiply in a domain. Consequently the term has weight at least $\sum_i(a_i+b_i+v_i c_i)\ge\sum_i v_i\lceil g_i/d_i\rceil$. The product of the $L_i$ raised to the latter rounded exponents attains the bound. The same normal form shows that $Y^a A\cap (X+Y)^b A$ has minimum $(a+b)y$.

## The application

For coprime positive $X\le Y$, $X+Y=H$, suppose $L_i=W_iU_i^{d_i}$ with positive integer factors, $1\le d_i\le512$ and $(\prod W_i U_i)^{105}\le H^{71}$. For example [Reyssat's triple](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcEnVI.pdf#page=6) has $2+109\cdot3^{10}=23^5$ and product $15042$. It is outside the Beal statement.

Use [the scaled argument](AbcVanishing.md) with the same parameters and the given factors. Write $x=\log X/\log H$, $x'=\max(x,10^{-4})$, $y=\log Y/\log H$. For $H\ge2^{1000}$ we have $1-y\le1/1000$. At stage zero
$$\sum_i g_i\log U_i/\log H\ge D(x+y+1-71/105)-4n^2(x+y+1)>\Gamma_0+D/1000.$$
This follows from $(d_i-1)\log U_i=\log L_i-\log(W_iU_i)$ and $d_i\log U_i\le\log L_i$. Only the third form can lose weight in the ordinary minimum compared with this test sum, by at most $(g_3/d_3)(1-y)\le D/1000$. Thus the ordinary stage zero has zero image at the permitted weight. Stage one would then cost at least $2y(3\kappa+2)>\Gamma_1$. This rules out exactly the ordinary version of the two stages at these parameters.

For the Witt argument the displayed lower estimate supplies the stage-zero inequality in place of the exact-power cost bound. The certificate works for all slot choices and the rest of the scaled transfer is unchanged, with $H$ homogenized to degree $M$. Under the same two project 11 inputs we therefore obtain $\log H<2^{10603537275271177900005}$ and $H<2^{2^{2^{74}}}$. The smaller heights satisfy these bounds directly. Lean checks the component arithmetic, the attaining divisibility, the example and the separate filtered cancellation. The [general Witt lemma](WittTransport.md) is also formalised. The normal form proof, the application’s support bounds and the two stages of vanishing remain written arguments.
