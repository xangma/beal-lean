# A third norm conic for the exponent-19 sign

Put $M=E(\sqrt\epsilon)$, where $\epsilon$ is the certified totally positive ordinary unit representing $\beta$. The conic
$$
 u^2-\epsilon v^2=\alpha w^2
$$
has a point over $E$, since $(\epsilon,\alpha)$ splits at every place and $M/E$ is cyclic. Under $q=0$, **any** such point determines the Cassels–Tate sign. The command `verify_norm_conic19.py --point point.json` accepts the norm label `alpha_from_sqrt_epsilon`. The input vectors represent the two coefficients of $y=u+v\sqrt\epsilon$ in this order. The verifier checks that $N_M y/\alpha$ is a nonzero square. [Unit and its multiplier](NormUnits19.md) · [Local symbols and other two conics](NormConic19.md)

Write $S=\{2,3,5,19,\infty\}$ and $X=C+Y\theta$ for the stored dyadic reference in $L=E(\sqrt\kappa)$. At each $P\mid2$ take $h_P^2=N_LX/\epsilon$ and put
$$
 D_P=2C+Y+2h_P\sqrt\epsilon.
$$
The sign is
$$
 \prod_{P\mid2}(D_P,y)_{M_P}\;
 \prod_{P\mid3,5,19,\infty}(\kappa,u+v\sqrt{\epsilon_P})_{E_P}\;
 \chi_\kappa\big((u,v)^{(S)}\big).
$$
In the second product $\sqrt{\epsilon_P}$ denotes either local square root of $\epsilon$. A Hilbert symbol over a split algebra denotes the product over its two factors. The ideal $(u,v)$ may be fractional.

## Proof

Choose a global scalar lift $z=A+B\sqrt\kappa$ that is unramified outside $S$ and split at the odd exceptional and real places. Its existence uses $q=0$. Write $N_Lz=\epsilon j^2$. The nonsquare global norm class forces $B\ne0$. Set $z^*=2(A+j\sqrt\epsilon)$. The identities
$$
 N_M z^*=4\kappa B^2,\qquad zz^*=(z+j\sqrt\epsilon)^2
$$
hold in the indicated fields. Lean checks both polynomial identities. The same construction for $X$ gives $D_P$ with norm $\kappa(Y/\phi)^2$, since $\theta=(1+\sqrt\kappa/\phi)/2$. [Lean identities](../lean/NormConic19.lean)

At each dyadic place the ratios $z/X$ and $z^*/D_P$ have square norms. By Hilbert 90, their squareclasses come from scalars $t,s\in E_P^\times$, respectively. The identities above identify those classes after passage to $L_PM_P$. Thus $s/t$ belongs to the span of $\kappa,\epsilon$ modulo squares, also when one quadratic algebra is split. Both generators have trivial Hilbert symbol with $\alpha$. For the known dyadic norm preimage $r$ of $\alpha$, the projection formula now gives
$$
 (z/X,r)_{L_P}=(t,\alpha)_{E_P}=(s,\alpha)_{E_P}=(z^*/D_P,y)_{M_P}.
$$
The product on the left over $P\mid2$ is the desired sign. Apply global Hilbert reciprocity to $(z^*,y)$ over $M$.

At good primes, $LM(\sqrt z)/E$ is unramified locally, since $L/E$, $M/E$ and the character of $z$ are unramified there. It contains $M(\sqrt{z^*})$. The two roots of $T^2-\epsilon$ are distinct at every good split prime. The valuation of $y$ has parity $\min(v_Pu,v_Pv)$ in both factors, as their sum is even. At a good inert prime, the residue basis $1,\sqrt\epsilon$ gives that minimum directly. Evaluating the unramified character and using $N_M z^*=\kappa$ modulo squares gives the displayed content factor.

At each odd exceptional or real place $M_P$ splits and $z$ is square in $L_P$. The identity over $L_PM_P$ implies that both components of $z^*$ have class in $\{1,\kappa\}$. Their product has class $\kappa$. Consequently their pairing with $y$ gives the second product. Either component of $y$ has the same sign against $\kappa$, since $(\kappa,N_My)=(\kappa,\alpha)=1$.

## Finite dyadic computation

The stored integral vector $h_0$ satisfies $h_0^2\equiv N_L X/\epsilon\pmod {16\mathcal O_E}$. Hensel's lemma selects $h_P$ with $v_P(h_P-h_0)\ge3e_P$. Both $2C+Y$ and $Y$ are units, so replacing $h_P$ by $h_0$ changes $D_P$ by a square factor in every component. Reversing the exact root multiplies its squareclass by $\kappa$, whose pairing with $y$ is trivial by projection. The verifier evaluates the resulting symbol in $E_P$. For $y=mD_P+n$ and $mn\ne0$, Steinberg and corestriction give $(N_M D_P,n)(-m/n,N_My)$. For $m=0$ use $(N_M D_P,y)$, and for $n=0$ use $(N_M D_P,-m)$. The same identity works for split quadratic algebras. [Certificate](../data/NormConic19.json) · [Verifier](../scripts/verify_norm_conic19.gp)

## The slope at 19

Fix the unit $\epsilon$ used by the evaluator. At the unique prime of $F$ above 19 with ramification index six and residue field $\mathbf F_{19}$, there are three primes of $E$. Their rows $(\xi\bmod P,v_P(\alpha),\epsilon\bmod P)$ are $(6,0,7)$, $(8,1,5)$ and $(8,1,6)$. The verifier identifies their common restriction using a two-generator ideal in the embedded field $F$.

A point has $v\ne0$ by the odd valuations of $\alpha$. Put $t=u/v$. At either prime with odd valuation, $v_P(t)<0$ would give $v_P(t^2-\epsilon)=2v_P(t)$, contradicting the parity of $\alpha(w/v)^2$. Hence $t$ is integral at both and its residues are respectively $\pm9$ and $\pm5$. A slope in $F$ would take the same residue at both primes. So would any polynomial in the compact generator $\xi$ with rational coefficients integral at 19, since $\xi$ reduces to 8 at both primes. In particular, the denominator of the slope in the rational power basis of $\xi$ is divisible by 19. [Field of definition](NormConic19.md#fields-of-definition-of-the-three-points)

There is also a restriction in the power basis of $\epsilon$ itself. Write a prospective slope as $P(\epsilon)/Q(\epsilon)$ with $P,Q\in\mathbf Q[T]$, and scale their coefficients to be integral at 19 with at least one unit. Set $H=P^2-TQ^2$. Its reduction $\bar H$ is nonzero because $T$ has odd valuation at zero in $\mathbf F_{19}(T)$. Then
$$
 (T-5)(T-6)^4(T-11)\mid\bar H \qquad\text{in }\mathbf F_{19}[T].
$$
In particular, a quotient of two polynomials in $\epsilon$ of degrees at most two cannot supply a point, at any coefficient height.

Indeed $H(\epsilon)$ has the squareclass of $\alpha$. The verifier checks odd valuations of $\alpha$ at primes with residues $\epsilon=5,6,11$. This gives the three distinct roots. At one prime with residue 6, the normalized valuations of $19,\epsilon-6,\alpha$ are $(6,2,1)$. If $m$ is the multiplicity of 6 in $\bar H$ and $m\le2$, Taylor expansion around 6 gives $v_P(H(\epsilon))=2m$ because the coefficients of the lower powers are multiples of 19. At another prime these three valuations are $(6,1,0)$. Here $m=3$ would give $v_P(H(\epsilon))=3$. Both conclusions contradict the required parity, so $m\ge4$. [Arithmetic checks](../scripts/verify_norm_conic19.gp)

For the first degrees allowed by this divisibility, the verifier also excludes every ratio of cubics $P,Q$ with integer coefficients of absolute value at most 9, including common factors and fractional slopes. The nonzero polynomials give 65,160 choices for each of $P,Q$ up to sign. Matching $P^2$ to $TQ^2$ modulo the degree-six divisor leaves 1,638 pairs. At eight good degree-one primes the additional condition that $\alpha H(\epsilon)$ reduce to a square, allowing zero, excludes every pair. The verifier checks each prime by reducing at a simple root of the defining polynomial of $E$. Run with `--subfields` to reproduce the enumeration. [Cubic slope sieve](../scripts/verify_norm_conic19.py)

## Search in the full integral basis

At each of the six primes $P$ where $v_P(\alpha)$ is odd, the slope is a local unit and $t^2\equiv\epsilon\bmod P$. At the two primes above 3 the residue field is $\mathbf F_9$ and $\epsilon$ reduces to 2. At the four above 19 the residue field is $\mathbf F_{19}$ and the residues are $5,6,11,11$. There are therefore 64 choices for $t$ modulo the product of the six primes, whose norm is $9^2\,19^4=10{,}556{,}001$. The Chinese remainder theorem gives all 64 residue classes. For integral projective coordinates the necessary conditions are $u\equiv\pm\sqrt{\epsilon}\,v\bmod P$, including the case where both reduce to zero.

In the ordered integral basis of $E$, let each of $u,v$ use at most two nonzero coefficients, each of absolute value at most eight. Both coordinates are nonzero by the odd valuations. Independent signs preserve the conic equation, giving $54\cdot8+\binom{54}{2}\cdot8\cdot16=183{,}600$ choices per coordinate. Of the resulting **33,708,960,000 coordinate pairs**, 160,717 satisfy the six residue tests. These counts include proportional pairs. The thirty previously stored good primes exclude all survivors by testing whether $\alpha(u^2-\epsilon v^2)$ reduces to a square, allowing zero.

The verifier computes every basis residue in PARI. For each coordinate it records the unordered pair of opposite residues at each exceptional prime. Matching these records for $u$ and $\sqrt\epsilon\,v$ selects the eligible pairs directly. [Full-field verifier](../scripts/verify_switched_slopes19.py) · [Residue maps](../scripts/switched_slope_residues19.gp) · [Thirty good primes](../data/NormUnit19.json)

~~~sh
uv run --python 3.12 verify_switched_slopes19.py --gp gp
~~~
