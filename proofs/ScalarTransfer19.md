# The scalar lift as three norm equations

Let $K=\mathbb Q(\sqrt5)$, $\phi=(1+\sqrt5)/2$ and $\kappa=-3(1+5\phi)$. Write $E$ for the degree-27 bitangent field over $K$, $F$ for its nonic subfield, $R$ for the degree-36 residual triple field and $I/R$ for its incidence cubic. A prime on a field denotes base change to $K'=K(\sqrt\kappa)$. Norms below are equalities modulo squares. [Bitangent and incidence fields](MiddleIncidence19.md)

A global scalar lift is represented by a single $z\in E'^\times/E'^{\times2}$ satisfying
$$
N_{E'/F'}z=1,\qquad N_{I'/R'}(z|_{I'})=1,\qquad N_{E'/E}z=\beta.
$$
Here $\beta$ is the connecting class. The two representatives $z$ and $z\,\beta|_{E'}$ give the same lift. The absolute degree of $E'$ is 108. [Integral field equations](../data/NormFields19.json) · [Connecting class](Connecting19.md)

Assume $q=0$. There exists a solution with even valuations away from $2,3,5,19$ satisfying the odd-place tests below. Fix any such solution. For the explicitly certified $\rho\in E'$ the sign of the last Cassels–Tate entry is
$$
\boxed{\quad\exp(2\pi i P_1(\kappa,\eta))=-\prod_{P\mid2}(z_P,\rho)_{E'_P}.\quad}
$$
There are six factors. A product of $+1$ gives full 2-Selmer dimension three, rank two and exclusion of the exponent-19 branch. A product of $-1$ gives dimension five. The product for a global $z$ remains undetermined. One can choose $z$ split over $3,5,19$ and at infinity. For this choice the product is $+1$ exactly when the degree-one prime $\mathfrak P=(\rho+8(2\phi-1+3\theta))$ splits in $E'(\sqrt z)/E'$. Its absolute norm is a 735-bit prime. One ideal relation in a finite ray class quotient suffices to decide the splitting. [Existence of an odd-admissible lift](MiddleReciprocity19.md#the-remaining-pairing-can-be-evaluated-at-2) · [Rank obstruction](CuspLog19.md) · [Hilbert evaluator](../scripts/verify_dyadic19_adjoint.py)

## Transfer of the connecting class

Write $L=J[2]/\langle T\rangle$, $W=T^\perp/\langle T\rangle$, and choose $e\in L$ with scalar 1. Put $b_g=ge-e\in W$, and let $a_g\in\mathbf F_2$ denote the character $\kappa$. A cocycle above $a$ has the form $c_g+a_ge$ with
$$c_{gh}=c_g+gc_h+a_hb_g.$$
In $\mathbf F_2[G/\ker a]$ let $d=e_0+e_1$ be the sum of the cosets and use $e_1$ as a section of the augmentation. Its translate is $ge_1=e_1+a_gd$. A cocycle in $W\otimes\mathbf F_2[G/\ker a]$ of trace $b$ has the form $t_g d+b_ge_1$. Its identity is $t_{gh}=t_g+gt_h+a_g g b_h$. The involution $t_g=c_g+a_g b_g$ interchanges the identities. Lean checks this equivalence in both directions for every binary six-dimensional action. On $\ker a$ the coefficient on $e_0$ is $c_g$, precisely the Shapiro cocycle. [Lean proof](../lean/ScalarTransfer19.lean) · [Shapiro and corestriction, Milne, Chapter I](https://www.jmilne.org/math/Books/ADTnot.pdf)

A class with corestriction $[b]$ has a representative with trace exactly $b$ by lifting a degree-zero cochain through the augmentation. A coboundary preserving that trace comes from a vector of trace in $W^G=0$, so is a diagonal $W$-coboundary. On the scalar side there is also the coboundary of $e$, adding $b$ to $c$. This gives the indicated quotient by $\beta|_{K'}$. The normal order-three rotation of $W$ is still in the image over $K'$, since this image has index at most two. It has zero invariants. The proof of the two incidence norm equations therefore applies to the base-changed étale algebras as well. Naturality of Shapiro identifies corestriction with $N_{E'/E}$ in the bitangent coordinates.

Outside the exceptional set, inertia fixes all modules and lies in $\ker a$. The bitangent injection detects its $W$-valued homomorphisms. Thus even valuations of $z$ there are equivalent to unramifiedness of the lift. The transfer correspondence itself also applies to unrestricted lifts unconditionally. [Incidence proof and the rotation](MiddleIncidence19.md#the-global-cohomology-argument) · [Unrestricted existence](SelmerLift19.md#an-unrestricted-global-lift-exists)

## The field and its odd-place tests

Put $\theta=(1+\sqrt\kappa/\phi)/2$. Then $\theta^2-\theta=2-3\phi$ and $\theta^4-2\theta^3+\theta-11=0$. The relative quadratic discriminant $9-12\phi=-3(2\sqrt5-1)$ is supported with valuation one at the prime over 3 and at $19^-$, the place with $\sqrt5=-9$ in the residue field. Thus $K'$ has discriminant $-4275$. In $E'/E$ precisely the three primes of absolute norm 9 above 3 and the degree-three prime of absolute norm 19 above $19^-$ ramify. The relative discriminant has norm $3^6\cdot19$. The absolute signature of $E'$ is $(6,51)$. In the certified integral basis of $E$ the representative $b$ for $\beta$ has coordinates from $-21$ to $20$ and norm $2^{28}\,15114461^2\,102535261^2$. PARI verifies its square ratio with the geometric representative and the solubility over $E$ of $X^2-\kappa Y^2=bZ^2$. Both quadratic extensions $E(\sqrt b)$ and $E'$ have stored absolute equations of the form $p(X^2)$, with generator involution $X\mapsto-X$. [Field data](../data/NormFields19.json) · [Verification](../scripts/verify_scalar_transfer19.gp)

The relative maximal order is explicit. Put $J_0=\prod_P P^{\lfloor v_P(9-12\phi)/2\rfloor}$. Then
$$\mathcal O_{E'}=\mathcal O_E+J_0^{-1}(\theta-29).$$
Indeed $v=\theta-29$ satisfies $v^2+57v+(810+3\phi)=0$. The verifier checks $57\in J_0$ and $810+3\phi\in J_0^2$, which make the displayed lattice an order. Its discriminant ideal $(9-12\phi)J_0^{-2}$ is squarefree. The ideal-index discriminant formula proves maximality. This gives integral coordinates for a search over the full field.

| Place of $K$ | Required coordinates of $z$ |
|---|---|
| $3$ | Square at each of the three primes over the rational bitangents. |
| $19^+$ | Square at all eight primes of $E'$ over this place. |
| $19^-$ | Either square throughout, or the restriction of the word below. |
| $5$ and the real places | Every lift of the prescribed scalar is admissible. |

The nonzero word at $19^-$, in $E$ before restriction, is $1$ at $\xi=4,12$, the nonsquare unit $-1$ at $\xi=6$, and $\xi-8$ at both primes with $\xi=8$. Here $\xi$ is the compact generator and each equality labels a residue. The four degree-six factors split in $E'/E$, while the degree-three factor at $\xi=12$ ramifies. The local coordinate map for $W$ remains injective after this restriction. Indeed, coordinates of a class killed by restriction must be square at the four split factors. The remaining coordinate has even valuation by the inertia calculation, and a ramified quadratic extension preserves its unramified quadratic character. Injectivity over $E$ finishes the argument. At $19^+$ the scalar splits and the middle Kummer image is the kernel of the coordinate map. At 3 the three rational bitangents detect the quotient by the middle Kummer subgroup. Their coordinates for any local $W$-class are unramified and survive the ramified quadratic extension. At 5 and the real places the local $W$-cohomology vanishes. [Odd inertia](MiddleValuations19.md) · [Place over 3](Middle3Reduction19.md) · [Positive](Middle19Plus.md) and [negative](Middle19Minus.md) places over 19

For the affine translations in this table take the known point over 3 with inverse scalar $6\phi$ and the cusp class $[R-O]$ at $19^-$ with scalar $-19$. These are locally $\kappa$ modulo squares. Over $K'$ the scalar is square. Since the tritangent pairs split over the original odd bitangent fields, the coordinates of the restricted Kummer lift are evaluations of $L/L_2$ on the point minus the cusp $O$, for either tritangent $L$. After base change **all tested reference coordinates are square**. The verifier lifts the simple Hensel point at 3 to 222 digits and tests both tritangents at each of the eight relevant primes. It computes the planes modulo $p^{48}$. When the normalized pencil discriminant has valuation $h$, removing this valuation before the odd-prime square root leaves at least $48e-h$ digits. Each evaluated linear form has valuation strictly below that bound. [Local points and scalar values](Descent19.md) · [Pencil and contact calculation](Middle19Minus.md)

## The normalized dyadic functional

Write $j:W\hookrightarrow\mathbf F_2[S]$ for the Weil-pairing word on the 27 singular vectors. Its adjoint sends the basis vector at $s$ to $s$. Thus $(jj^*a)_s$ is the product of the 16 coordinates $a_t$ with $\langle s,t\rangle=1$. Take $a=a_{49}a_{504}a_{547}$ from the existing principal-ideal certificate, with indices starting at one. The verifier constructs this product over the 16 neighbors by certified interpolation over all embeddings. At 2 its result equals $j(\eta_2)$, namely the rotated boundary with a factor $-1$ at the two octics with $\xi=0,\phi$ in the residue field. Here $\sqrt{-19}=\sqrt5\,v$ with $v^2=-19/5$, $v=1\bmod4$. The local map $j$ is injective, so $j^*a=\eta_2$. These labels correspond to the normalized Frobenius values at 23 and 71. [Frobenius normalization](MiddleReciprocity19.md) · [Dyadic injectivity](DyadicMiddle19.md) · [Adjoint verifier and coefficients](../scripts/verify_dyadic19_adjoint.py)

All six components of $E'/E$ above 2 are unramified quadratic. The stored $\rho=C+Y\theta$ satisfies $N\rho=a$ modulo squares at each. For two local scalar lifts let $d$ be their difference represented in $H^1(K_2,W)$. Their restricted bitangent coordinates have ratio $j(\mathrm{res}\,d)$ up to the restricted boundary. Adjunction and the local projection formula give the sign of $d\cup\eta_2$ as the product of the six Hilbert symbols of that ratio with $\rho$. The boundary ambiguity contributes $+1$, because both the boundary and $\eta_2$ are in the self-annihilating local middle Kummer group. The evaluator works in the original degree-54 field. For $\rho=cX+b$ with $b,c\ne0$, the Steinberg relation applied to $-cX/b$ gives
$$(X,\rho)_{E'_P}=(NX,b)_{E_P}(-c/b,N\rho)_{E_P}.$$
Its base-field and proportional cases follow from the projection formula.

## Computing the reference sign

Take the dyadic point $P$ with normalized scalar $u=1+4\phi$. On the curve set $f=(L_1/L_2)/(L_1/L_2)(O)$. The double cover $y^2=f$ is the pullback of the isogeny $b:B^\vee\to J$ along $P\mapsto[P-O]$, with the point $(O,1)$ above zero. Indeed both covers correspond to $T$ under the Jacobian polarization, and this rational point fixes the twist.

For a bitangent choose either tritangent $L$ and denote its partner by $\bar L$. Define the normalized function $g=(L/L_2)/(L/L_2)(O)$. Let $s_0,s_1,s_2$ be the Prym-canonical sections and let $s_\ell=\ell(s_0,s_1,s_2)$ for its bitangent line $\ell$. Put $B=(s_\ell/s_0)/(s_\ell/s_0)(O)$. By the symmetroid product identity $g\bar g=B^2 f$. On the double cover the function
$$X=g+\bar g+2By$$
represents the restricted middle Kummer coordinate. Over the constant field splitting the tritangents this follows from $X/g=(1+By/g)^2$ and the Weil evaluation by $g$. Over the original bitangent field the only possible discrepancy is the constant character of that quadratic extension, by the kernel of restriction on squareclasses. Evaluation at $(O,1)$ gives $X=4$ and trivial Kummer class, fixing this discrepancy. The same argument applies in the split case. [Symmetroid identity](Connecting19.md#the-pair-of-tritangents) · [Prym-canonical sections](Prym19.md#from-the-tritangents-to-a-plane-quartic) · [Weil evaluation](https://math.mit.edu/~poonen/papers/genus3.pdf)

Let $M$ be the symmetric matrix whose quadratic form is proportional to $L\bar L$. Polarizing the form gives
$$
A=\tfrac12(g(P)+\bar g(P))=\frac{P^tMO}{O^tMO}\frac{L_2(O)}{L_2(P)}.
$$
Choose $\lambda_0\in K_2$ with $(9-12\phi)\lambda_0^2=u$. In $E'_P$, the two choices are $y=\pm\lambda_0(2\theta-1)$. For the first, the reference coordinate is $X=2(A-B(P)\lambda_0)+4B(P)\lambda_0\theta$. Both choices give
$$\prod_{P\mid2}(X,\rho)_{E'_P}=-1.$$
The norm of the reference coordinate is checked against $b$ at each prime. The integral projective approximation has 499 binary digits and the square root has 512. The verifier clears the two denominators in $A$ and $B(P)$. It computes integral representatives for $NX$, $b$ and $-c/b$ from the Steinberg formula modulo $2^{499}$, retaining the cancellations in those expressions. Each valuation plus $2e$ is strictly below $499e$, so every local squareclass is determined. This gives the minus sign in the boxed formula.

## A single prime and its ideal relation

Assume $q=0$. **The representative $z$ can be chosen split at every prime over $3,5,19$ and at every real place.** To see this, use the relaxed global localization image $G$ and its 93 visible coordinates from the middle reciprocity calculation. Setting the 66 dyadic coordinates to zero leaves 27 columns. Their rank is exactly 27. Hence an element of $G$ with zero dyadic localization has zero visible odd profile. The entire kernel of the visible map on local cohomology is the line $D_+$ at $19^+$. Such an element of $G$ lifts to a middle Selmer class, because $D_+$ is locally Kummer. Its global lift has trivial visible profile, so belongs to $Q^\vee=0$. Consequently $G$ injects at 2. Since $G=G^\perp$, the annihilator of its projection to the full odd local group at $3,19^+,19^-$ is zero. This projection is surjective. [Localization and duality](MiddleReciprocity19.md#why-the-two-remaining-profiles-are-attained-globally) · [Rank certificate](../scripts/verify_middle19_reciprocity.py)

Start with an $S$-unramified scalar lift and use this surjection to match the selected local references exactly at the three odd places. At $19^+$ use zero. At $19^-$ the cusp has square restricted coordinates at all five bitangent factors by the calculation above. At 3 the three rational factors have square restricted reference values. To treat the other six, use $\beta_3=0$ to choose a Galois-fixed local section of $L\to\mathbf F_2$. Every lift then has the form $y+\kappa e$ with $y$ a local $W$-class. Its six relative degree-four coordinates are unramified by the tame calculation and become square in the unramified quadratic extensions $E'_P/E_P$. At 5 and the real places $H^1(K_v,W)=0$, so a fixed section exists and restriction kills the scalar lift. This proves the simultaneous splitting. Conversely such splitting meets all the odd tests in the table. [Connecting class over 3](Connecting19.md#the-boundary-at-every-exceptional-prime-of-the-bitangent-field) · [Odd coordinate images](MiddleValuations19.md)

For any of the fields $L_0$ in the norm diagram, let $C(L_0)$ be the elementary 2-quotient of its idèle class group in which units outside $2,3,5,19$ and the full local multiplicative groups at $3,5,19$ and infinity are killed. For a product of fields take the product of these groups. Its characters are exactly the quadratic characters unramified outside 2 and split at those specified places. One finite ray modulus at 2 is $\prod_{P\mid2}P^{2e_P+1}$, since every unit congruent to one modulo this ideal is locally square. Write $j_{L_0,L_1}$ for extension of idèles and $N_{L_1/L_0}$ for their norm. Form the quotient
$$
D=C(E')\big/\big(j_{F',E'} C(F')+N_{I'/E'}j_{R',I'} C(R')\big).
$$
Artin reciprocity makes its characters precisely the split, supported squareclasses satisfying the two incidence norms. Imposing the third norm prescribes their restriction along $j:C(E)\to D$ to be $\chi_\beta$. The resulting set of characters is nonempty by the preceding argument. [Artin reciprocity and transfer, Milne, Chapter V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Let $a_\rho$ be the idèle equal to $\rho$ at the six dyadic primes of $E'$ and one elsewhere. It has the same class as the prime-to-$2,3,5,19$ part of the ideal $(\rho)$ in this exponent-two group, by the principal idèle relation. For every character in this fibre, $\chi_z(a_\rho)$ is the global factor in the boxed formula, hence is constant. Differences of characters in the fibre exhaust the annihilator of $j(C(E))$. Finite-dimensional duality therefore gives $[a_\rho]\in j(C(E))$ in $D$.

Let $\rho_* = \rho+8(2\phi-1+3\theta)$. The six dyadic components of $\rho$ are units, so $\rho_*/\rho\in1+8\mathcal O_{E'_P}$ is square at each of them. The verifier proves that $p=|N_{E'/\mathbb Q}\rho_*|$ is a 735-bit prime. Thus $(\rho_*)=\mathfrak P$ is a single degree-one prime. The principal idèle of $\rho_*$ gives $[a_\rho]=[\mathfrak P]$ in $C(E')$, since every other odd valuation is zero. For every fully split lift as above, the global factor in the boxed formula is its Frobenius character $\chi_z(\mathfrak P)$. The verifier identifies $\xi$ and $\theta$ in $\mathbf F_p$ and checks that $\beta$ is a square at the underlying prime of $E$. The norm and both residues are stored in the certificate. [Prime coordinates](../data/NormFields19.json) · [Norm and primality check](../scripts/verify_scalar_transfer19.gp)

Both Frobenius signs occur among unramified local lifts at the place $v$ of $K$ below $\mathfrak P$. Its residue degree is one, so $K'/K$ splits there and Frobenius $g$ fixes the nonzero bitangent vector $s$ marked by $\mathfrak P$. An unramified local twist $w\in W/(g-1)W$ changes the value at this coordinate by $(-1)^{\langle w,s\rangle}$. This linear form descends to the quotient since $gs=s$, and is nonzero by nondegeneracy of the Weil pairing. The computation of the global sign therefore requires information relating places.

In particular there exist idèle classes $v,t,u$ of $E,F',R'$ respectively with
$$
 [\mathfrak P]= j_{E,E'}v+j_{F',E'}t+N_{I'/E'}j_{R',I'}u
 \qquad\text{in }C(E').
$$
**Any verified instance of this one relation gives the Cassels–Tate sign $-\chi_\beta(v)$.** A value $\chi_\beta(v)=+1$ excludes the branch under $q=0$. This is equivalent to splitting of $\mathfrak P$ in $E'(\sqrt z)$. Inertia degree two gives full 2-Selmer dimension five and leaves the rank unresolved. The sign can also be obtained from an arbitrary global point on either of two explicit conics over $E$. The conic formulas compute the corrections for an unrestricted point. [Conic reduction](NormConic19.md)

Run the full arithmetic and Lean checks from the repository root.

```sh
uv run --python 3.12 verify_middle19_reciprocity.py --gp gp --lean /opt/lean/bin/lean
uv run --python 3.12 verify_scalar_transfer19.py --gp gp --lean /opt/lean/bin/lean
```
