# The rational points of $y^2=27-2x^6$

**Theorem.** The smooth projective curve $D:y^2=27-2x^6$ has exactly four rational points, $(\pm1,\pm5)$ with independent signs. Consequently no positive primitive equality in three nonunit powers can have a whole fourth power and even multiplicity at every prime above three in its term product. This holds at every height and for independently chosen reduced exponents.

## The height value

A rational point has $x=m/n,\ y=z/n^3$ with coprime integers $m,n$, $n>0$, and $z^2=27n^6-2m^6$. There is no rational point over zero or infinity, since $27$ and $-2$ are nonsquares. Reduction modulo eight gives $m,n,z$ odd. If $3\mid m$, the right side has valuation three at three. Thus $3\nmid mz$, and $3\mid n$ is allowed.

Use the minimal elliptic quotients

$$
 \phi_1(x,y)=(-2x^2,-2y)\in E_1:\ Y^2=X^3+108,\qquad
 \phi_2(x,y)=(3/x^2,y/x^3)\in E_2:\ Y^2=X^3-2 .
$$

The certified algebraic 2-descents give rank one on both rational groups, and the exact torsion computations give trivial torsion. The point $(1,5)$ has infinite-order images on both. At $p=7$ the curve has good reduction and the two quotient groups have orders 13 and 7. Their traces $-5,1$ give ordinary reduction. We use the unit-root heights and the branch of $\log_7$ with $\log_7 7=0$. [Rank certificate](../scripts/verify_fourth_power_square_branch.py) · [Bianchi–Padurariu, published Theorem 2.4](https://doi.org/10.1090/conm/796/16003) · [Preprint Theorem 2.3](https://arxiv.org/pdf/2212.11635#page=8)

Write $\lambda_{q,i}$ for the local heights on these minimal models. For a rational point $P$, the quadratic Chabauty height $\rho(P)$ equals the sum over $q\ne7$ of

$$
 -\lambda_{q,1}(\phi_1(P))+\lambda_{q,2}(\phi_2(P))-2v_q(x)\log_7 q .
$$

At $q\nmid 42$ the two local heights are $\max(0,-2v_q(x))\log_7q$ and $\max(0,2v_q(x))\log_7q$. The summand vanishes, including at denominator primes. At three put $h=v_3(n)$. The first height is $2h\log_7 3$. For $h=0$ the first image reduces to a nonsingular point since $2Y$ is a unit, and for $h>0$ its abscissa has valuation $-2h$. The second ordinate $z/m^3$ is a unit, so its height is zero. The contribution at three again vanishes.

At two, the first image has $v_2(X)=v_2(Y)=1$. In the local height algorithm for the short model $Y^2=X^3+108$, the valuations of $3X^2,\ 2Y,\ 3X^4+12\cdot108X$ are $2,2,4$. This is the additive case $4<3\cdot2$, giving $\lambda_{2,1}=-(4/4)\log_7 2$. The second abscissa is a unit and $3X^2$ is odd, so $\lambda_{2,2}=0$. Thus every rational point satisfies **$\rho(P)=\log_7 2$**. [Bianchi–Padurariu, Proposition 2.2 and proof of Theorem 2.3](https://arxiv.org/pdf/2212.11635#page=7) · [Local height algorithm in the authors’ source](https://github.com/bianchifrancesca/QC_bielliptic/blob/209117b1647f1114e10abb99c720bf911eb10e6f/qc_g2_bielliptic.sage#L174-L189)

The authors start their second quotient at $(27/x^2,27y/x^3)$ on $Y^2=X^3-1458$. Its coordinates are $9X,27Y$ on our second model, and its discriminant is $3^{12}\Delta(E_2)$. In the formal group its parameter is $t_{\rm raw}=t_{\min}/3$. The local height at seven consequently changes by $\lambda_{7,\rm raw}-\lambda_{7,\min}=2\log_7 3$, by the normalization $-2\log_7(t)+O(t)$. The elliptic logarithm rescales by $1/3$, which cancels in $\alpha_2\operatorname{Log}^2$, where $\alpha_2=h_7(G)/\operatorname{Log}^2(G)$. Thus the raw target would be $\log_7 2-2\log_7 3$. The authors’ implementation subtracts $\log_7(\Delta_{\rm raw}/\Delta_{\min})/6$ from the second local height, so we supply the minimal-model target $\log_7 2$. [Model correction](https://github.com/bianchifrancesca/QC_bielliptic/blob/209117b1647f1114e10abb99c720bf911eb10e6f/qc_g2_bielliptic.sage#L1115-L1122)

## All zeros at seven

The twelve residue disks have $x=1,\dots,6,\ y=\pm2\bmod7$. The two sign changes preserve $\rho$, since the local heights and squared elliptic logarithms are even and $\log_7(-1)=0$. Take representatives with $x_0=1,2,4,\ y_0=2\bmod7$. In $x=x_0+7t$ the certified reductions of $\rho-\log_7 2$ and their roots are

| $x_0$ | Series modulo 7 | $t\bmod7$ |
|---:|---|---|
| 1 | $2t^2+2t$ | 0, 6 |
| 2 | $2t^2+5t+3$ | 2, 6 |
| 4 | $2t^2+4t$ | 0, 5 |

The replay computes all twelve series using the published routine at precision 22. It checks the polynomials on every sign translate, with $t\mapsto-1-t$ when $x_0$ becomes $7-x_0$. The parameter $x-x_0$ is valid throughout since $2y$ is a unit. In Proposition 3.12 the computed minimum $\epsilon$ is $-2$. With $M=22$, Lemma 3.13 gives valuation at least $22-\lfloor\log_7 22\rfloor-\lfloor\log_7 21\rfloor-2=18$ for every omitted coefficient after substituting $7t$. The first 22 coefficients are integral, with absolute precision at least 16 on the two disks above $x_0=6$ and at least 18 elsewhere. All six displayed roots are simple. Hensel's lemma gives two zeros per disk and precisely one in each displayed class modulo 49. This checks completeness, including multiplicities, without recognizing approximate roots as rationals. [Bianchi–Padurariu, Proposition 3.12 and Lemma 3.13](https://arxiv.org/pdf/2212.11635#page=17) · [Series and root certificate](../scripts/verify_square_branch_rational_points.py)

## Comparing the same two elliptic images at seven and 31

Put $G_1=(6,18)$ and $G_2=(3,5)$. Neither is seven times a rational point. Indeed $G_1\bmod7$ has order 13, and $13G_1$ has formal parameter $-X/Y$ of valuation one. Thus $G_1\bmod49$ has order 91, the full group order by good reduction. Similarly $G_2\bmod7$ generates a group of order seven, and $7G_2$ has parameter of valuation two, giving $G_2\bmod49$ order seven. The rational groups are torsion-free of rank one, so each $\langle G_i\rangle$ has index prime to seven. In particular a rational point on $E_2$ must reduce modulo 49 to $\langle G_2\bmod49\rangle$, since the ambient group has order 49. These checks suffice independently of the indices at other primes.

For any rational $P\in D$, write $\phi_i(P)\equiv k_iG_i\bmod 7E_i(\mathbb Q)$. The first discrete logarithm modulo 49 determines $k_1\bmod7$, since the first reduction group is cyclic of order 91. On the second rational image modulo 49 the discrete logarithm gives $k_2\bmod7$. Hensel lifting $y\bmod49$ is unique at the chosen sign. Here are all representatives from the preceding table.

| $(x,y)\bmod49$ | First log mod 91 | Second log mod 7 | Test at 31 |
|---|---:|---:|---|
| $(1,44)$ | 88 | 6 | passes |
| $(43,16)$ | 23 | outside rational image | |
| $(16,16)$ | 64 | outside rational image | |
| $(44,23)$ | 38 | 3 | excluded |
| $(4,30)$ | 69 | 5 | excluded |
| $(39,16)$ | 4 | outside rational image | |

At 31 both elliptic reduction groups have order 28. Multiplication by four kills $7E_i(\mathbb F_{31})$, and $4G_i$ has order seven. Thus the logs of $4\phi_i(P)$ to the bases $4G_i$ at 31 must be the **same** $k_i\bmod7$. Both $27$ and $-2$ are nonsquares modulo 31, so there is no point over zero or infinity to add. Enumerating all 24 points of $D(\mathbb F_{31})$ gives precisely the pairs

$$
 (\pm1,\pm3),\qquad(\pm2,\pm2),\qquad(\pm3,\pm1)
 \quad\text{in }\mathbb F_7^2
$$

with independent signs. This excludes $(38,3)\equiv(3,3)$ and $(69,5)\equiv(-1,-2)$. The remaining residue $(1,44)$ contains $(1,-5)$, so simplicity identifies its unique zero of $\rho-\log_7 2$. The sign changes recover exactly the four rational points. The sieve uses the elliptic quotient groups and their certified seven-primary indices throughout. [Finite group replay](../scripts/verify_square_branch_rational_points.py)

## Companion and scope

Every rational point gives $|m|=n=1,\ |z|=5$. Its companion $27n^6+2m^6=29$ is prime. The signed reduction proved previously requires this same integer to be a nonunit proper power, leaving no equality in the fourth-power branch at any height. The reconstructed primitive sum is $5^4+6^3=29^2$. For the full conjecture, the cases with collective multiplicity gcd one, and those with gcd two and no whole fourth power, remain. [All-height reduction and converse](FourthPowerSquareBranch.md#converse-and-the-remaining-rational-points) · [Fourth-power record](../research/results/squares.md#fourth-power-on-the-square-branch-at-any-height)

Run `sage -python verify_square_branch_rational_points.py` (tested with SageMath 10.9). An optional file argument supplies the authors' source offline. The replay verifies the SHA-256 of the pinned source, uses its height series, and replaces its point-recognition stage with the finite checks above. It adapts the old infinity convention by verifying that the weighted projective model has no such point at seven. The rank-input replay is `uv run --python 3.13 --with cypari==2.5.7 python -B verify_fourth_power_square_branch.py`. [Pinned source](https://github.com/bianchifrancesca/QC_bielliptic/blob/209117b1647f1114e10abb99c720bf911eb10e6f/qc_g2_bielliptic.sage) · [Rational-point record](../research/results/squares.md#rational-points-on-the-square-branch-fourth-power-curve)
