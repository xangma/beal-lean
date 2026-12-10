# The middle Kummer line at the second place above 19

Let $H=[E_1-3O]$ and let $\xi$ be the compact bitangent generator. At $\sqrt5\equiv-9\pmod{19}$ a local middle Kummer lift of $H$ spans the one-dimensional Kummer group. Its bitangent coordinates are as follows. All five residue fields are $\mathbf F_{19}$. [Compact field](CubicTower19.md#a-compact-bitangent-field) · [Local dimensions](SelmerLift19.md#the-local-middle-conditions)

| Residue of $\xi$ | Degree | Number of places | Squareclass |
|---:|---:|---:|---|
| 4 | 6 | 1 | $1$ |
| 6 | 6 | 1 | $-1$ |
| 8 | 6 | 2 | $\xi-8$ |
| 12 | 3 | 1 | $1$ |

At both places with residue 8, $\pi=\xi-8$ has valuation one. The resulting character takes value $(\pi,\pi)=(\pi,-1)=-1$ on $\pi$, since $-1$ is a nonsquare in $\mathbf F_{19}$. Thus any proposed nonzero localization taking value $+1$ on this uniformizer at either place is excluded. At $\sqrt5\equiv9$ the lift of $H$ has square coordinates in all four bitangent fields. The coordinate map there has a one-dimensional kernel. [Odd-place coordinate map](MiddleValuations19.md#odd-place-calculation)

## From the divisor to the middle Kummer line

Take $k=\mathbf Q_{19}$ at either base place. Write $[2]=b\lambda\pi_J$, where $\pi_J:J\to B$ is the quotient by $U=\langle T\rangle$. The $b$-Kummer value of $H$ is $-3$, which is square in $k$ by $-3\equiv4^2\pmod{19}$. Thus take $Q\in B^\vee(k)$ with $bQ=H$ and $S\in J(\bar k)$ with $\lambda\pi_J S=Q$. Then $[2]S=H$ and $\sigma S-S\in\ker(\lambda\pi_J)=U^\perp$. Its projection to $W=U^\perp/U$ represents $\delta_\lambda(Q)$, an element of the local middle Kummer image. [Scalar evaluation on $H$](Descent19.md) · [The isogeny factorization](SelmerLift19.md#the-pairing-that-decides-selmer-liftability)

Over each bitangent completion, its pair of tritangent planes splits. If $L$ is one of the planes and $E_L$ its contact half, $z=[E_L-E_2]$ lifts the corresponding singular vector of $W$. Pairing the projected cocycle against this vector gives the Weil pairing of $\sigma S-S$ against $z$. Since $\operatorname{div}(L/L_2)=2(E_L-E_2)$, its squareclass is the evaluation of $L/L_2$ on $H$. Changing the plane adds $T$ to $z$, whose evaluation on $H$ is square. Changing $Q$ adds the connecting class, which is square in every bitangent completion above 19. The ramified evaluation in the table is nonzero. The local Kummer dimension one therefore identifies the entire line at $-9$. [Tritangent pairs and their splitting fields](Connecting19.md#the-pair-of-tritangents) · [The Weil-pairing injection](Prym19.md#the-injection-and-local-conditions) · [Connecting class above 19](Connecting19.md#the-boundary-at-every-exceptional-prime-of-the-bitangent-field)

## Contact norm and precision

The contact cubic gives $K[E_1]=K[x]/h$. The exporter constructs projective coordinates in this algebra from the linear remainder recovering the ordinate. It checks both canonical equations and the first tritangent. If $C_i$ are the four coordinate multiplication matrices, then $\det(\sum_iL_i C_i)$ evaluates the norm of $L$ on $E_1$. Set $F(L)=L_3\det(\sum_iL_iC_i)$ using $O=(0,0,0,1)$. The squareclass of $(L/L_2)(E_1-3O)$ is $F(L)F(L_2)$. The common denominator used to clear the four $C_i$ cancels modulo squares. [Contact equations](../scripts/verify_tritangent19.py) · [Exact exporter](../scripts/verify_middle19_minus.py)

The symmetroid construction gives the symmetric rank-two pencil matrix $M$. With matrix indices starting at 1, set $D=M_{12}^2-M_{11}M_{22}$, $X=M_{1,*}$, and $U_0=M_{12}X-M_{11}M_{2,*}$. The verifier checks exactly that $D M_{11}\ne0$ and $U_0^tU_0-DX^tX=-D M_{11}M$. Hence $U_0\pm\sqrt D X$ cut out the two tritangent planes. [Geometric pencil construction](Connecting19.md#the-pair-of-tritangents)

At a bitangent prime $\mathfrak p$, the verifier scales $M$ to minimum entry valuation zero. It then reduces the integral coefficients modulo $19^{192}$, giving at least $A=192e$ digits at $\mathfrak p$, where $e=v_{\mathfrak p}(19)$. Every normalized $D$ has valuation zero and square residue. Newton iteration gives a root with square error of valuation at least $A$. The two roots are distinct modulo $\mathfrak p$, so the approximate plane coefficients agree with exact coefficients modulo $\mathfrak p^A$. The integral polynomial $F$ preserves this precision, and its evaluated valuation is checked to be strictly below $A$ for both signs. Their leading units and squareclasses are therefore determined. PARI checks both signs against the recorded squareclass by a local-square test at each of the nine primes. [PARI local power test](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#nfislocalpower) · [Precision and place checks](../scripts/verify_middle19_minus.gp)

## An individual contact on the pointed twist

Work over $k=K_{19^-}$. The contact cubic $h$ has a root $b=2+19u$, $u\equiv17\bmod19$. Let $x$ be its point of $E_1$. If $P(s,X)$ is the eliminant for $L_1-sL_2$ and $P(0,X)=c h(X)^2$, the squareclass of the $O$-pointed function at $x$ is represented by
$$G(b)=-cP_s(0,b)L_1(O)L_2(O).$$
This follows by using $h$ as parameter at the contact and multiplying the leading coefficient by a square. The exporter computes $h,G$ over $K$ before local evaluation. At $b$ the valuation of $G$ in $k$ is 15 and its unit part is $8\bmod19$. Since $-8=11\bmod19$ is a square, $G(b)$ has squareclass $-19$. This is also the value at $R$, so $x$ and $R$ both lift to the cover pointed over $R$. [Contact leading coefficient](Descent19.md#a-second-independent-class) · [Cusp squareclass](../scripts/verify_tritangent19.py)

At the degree-six bitangent prime with $\xi\equiv6$, evaluation on $[x-R]$ for either plane $L$ has squareclass represented by
$$L(x)L_2(x)L(R)L_2(R).$$
Both products have even valuation and nonsquare unit. The verifier uses an integer $b_0$ in the indicated residue disk. In the bitangent completion, write $v(19)=6$ and $d=v(h'(b_0))$. It checks integrality of the coefficients of $h,G$, $d=6$ and $v(h(b_0))>2d$. Hensel's lemma in the base field gives the root with $v(b-b_0)\ge v(h(b_0))-d$. Multiplication by each projective coordinate in the integral contact matrices has first column equal to its coefficients in $1,b,b^2$. Substituting $b_0$ therefore gives those coordinates to the same precision. All four evaluated linear factors have valuation below both this bound and the precision of the local planes. Their squareclasses are exact. The two nonsquare evaluations certify the nonzero middle Kummer direction for the $R$-pointed Prym. [Exporter](../scripts/verify_middle19_minus.py) · [Hensel checks and both local square tests](../scripts/verify_middle19_minus.gp) · [Transfer to the original pointed Prym](JointPoints19.md#an-isogeny-to-the-twist-pointed-over-the-other-cusp)

```sh
uv run --python 3.12 verify_middle19_minus.py --pari-input /tmp/beal19-minus.gp
gp -s 500M -q -f /tmp/beal19-minus.gp verify_bitangent19_arithmetic.gp verify_middle19_minus.gp </dev/null
```
