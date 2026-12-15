# Cube factors and the first Wronskian layer

[Research record](../research/results/polynomials.md#cube-factors-on-the-first-wronskian-layer) · [Open ratio](../research/results/polynomials.md#uniform-integer-derivative-ratio) · [Lean checks](../lean/CubeWronskian.lean)

## Scope and signs

Use the [large prime reduction](../proofs/WronskianLifts.md) for any primitive positive $X+Y=H$ in nonunit powers with independent reduced labels. Write $L=\log_2 H$, $R=\operatorname{rad}(XYH)$ and
$$
 W=XY(z_Y-z_X),\quad z_N=\sum_{l\mid N}v_l(N)\psi_l/l,\quad
 W=\Delta,\quad \nu=R\Delta/(XYH),\quad M_*=H\nu/(R\sigma).
$$
Here $\Delta$ is the least positive attained Wronskian, and $\sigma$ is the real interval factor of the earlier proof. The earlier proof gives an effective asymptotic for the integral minimum $M$ off the retained range. Take $P>H^{8/25}$ the largest support prime, retaining also the second prime $Q$ if $Q>H^{3/10}$. Each retained prime $p$ occurs once in the base of a separate cube. The earlier result reduces $M/M_*=1+o(1)$ to bounding the least maximum compatible first-layer lift $T_1\le(1+o(1))M_*$ effectively.

At a retained cube write $x=pa$, allowing signs, $U=\operatorname{rad}(|a|)$ with radical of 1 equal to 1. The forced equation is $3(R/p)\psi_p\equiv\nu F\pmod p$ where $F=-H,H,Y$ for the cube in position $X,Y,H$ respectively. By addition the other two terms are equal up to sign modulo $p$. Thus either supplies $F$ with the appropriate sign. This includes the placement of a fourth power without taking a fourth root of a negative number.

## Only one cube

Let the other terms be $b^s,c^u$, with $V=\operatorname{rad}(b)$ and $C=\operatorname{rad}(c)$. Write $F\equiv\eta b^s\equiv\theta c^u$ with signs as above. Cancellation in the residue field gives
$$
 \psi_p\equiv\frac{\eta\nu(b/V)b^{s-1}}{3UC}
 \equiv\frac{\theta\nu(c/C)c^{u-1}}{3UV}\pmod p.
$$
These fractions still contain the opposite radical. For instance, if the first fraction is an integer then $C\mid\nu$ by coprimality. In that case
$$
 \frac{P}{M_*}=\frac{\sigma P^2 U V C}{H\nu}
 \le L H^{-1/12},
$$
since $p=P$, $P^2 U\le |x|^2\le H^{2/3}$ and $V\le H^{1/4}$. The same holds for the other fraction with $V,C$ exchanged, provided both other labels exceed three as assumed here. Thus direct integral division here already puts the point in the asymptotically easy size range ($D\le L^3$ in the earlier $PD/2$ bound). In the unresolved one-cube signatures $(3,5,7),(3,4,11)$ there is no second prescribed cube to furnish the following factorization.

## Two cubes

Normalize signs to $x^3+y^3=c^q$, $c>0$. The [signed cube result](../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) supplies $q>10^9$, $c$ odd, one even cube base, and coprime positive $c_1,c_2$ with
$$
 c=c_1c_2,\qquad 3\mid c_1,\qquad S=x+y=c_1^q/3,\qquad B=x^2-xy+y^2=3c_2^q.
$$
Write $V=\operatorname{rad}(|y|)$, $C_i=\operatorname{rad}(c_i)$, $C=C_1C_2$, $e_y=y/V$. All radicals are positive. For the cube $x$ choose $\eta$ by $F\equiv\eta y^3\pmod p$ using the original positions. In particular for two positive cube summands $X=x^3,Y=y^3$ the sign is minus at $X$ and plus at $Y$ after exchange. Now
$$
 \psi_p\equiv\frac{\eta\nu e_y y^2}{3UC}
 \equiv\frac{\eta\nu e_y S^2}{3UC}
 \equiv\frac{\eta\nu e_y B}{3UC}\pmod p.
$$
Indeed $p\mid x$ and $p\nmid 3UCV$. The last two substitutions are congruences, with $S^2-B=3xy$.

**Exact division test.** The $S^2$ fraction is an integer exactly when $U C_2\mid\nu$. The $B$ fraction is an integer exactly when $U C_1\mid\nu$. In fact $3C_1\mid S^2$ including the factor at three, and $3C_2\mid B$. In each case the remaining denominator is coprime to $e_y$ and the remaining power factor. Even if a test passes, its value can require further reduction and a compatibility check. For example the absolute $B$ fraction is at least
$$
 \frac{x^2}{4UC}\ge\frac{p^2}{4C}>p,
$$
using $B=(y-x/2)^2+3x^2/4$, $C\le H^{1/q}$, $p>H^{3/10}$ and $H\ge2^{80}$. This comparison concerns its ordinary real size.

**Which factors survive?** Write $f_i=\gcd_{l\mid N_i}(m_l R_i/l)$ in the notation of the [layer proof](../proofs/WronskianLifts.md#residues-and-compatible-lifts), with blocks now indexed by $x,y,c$. In particular $R_x=pU,R_y=V,R_c=C$. With $g$ the additivity content,
$$
 g\nu=\gcd(C f_x f_y,V f_x f_c,pU f_y f_c),
 \qquad f_x=3\gcd(U,F_a),\qquad
 F_a=\gcd_{l\mid U}\big(v_l(|a|)U/l\big)
$$
with empty gcd zero. Indeed $f_x/3=\gcd(U,pF_a)$ and $p\nmid U$. This retains contributions at primes $l\mid U$ with $l\mid v_l(|a|)$.

* For $l\mid C$, $l\mid\nu$ exactly when $l\mid q v_l(c)$. For $l\ne3$, $f_x$ is a unit there, hence so is the $x$ block content $(|x|^3/R_x)f_x$ and thus $g$. The gcd formula then requires precisely $l\mid f_c$. At 3, $v_3(f_x)=1$, $3\mid f_y$, and the $c$ block content contains $3^2$, so $v_3(g)=1$. The same test follows after removing that one factor. In $f_c$ only the entry at $l$ needs testing modulo $l$.
* For $l\mid U$ with $l\nmid f_y$ or $l\nmid f_c$, the corresponding nonowner block content is a unit there. Thus $l\nmid g$ and the formula gives $l\mid\nu$ exactly when $l\mid v_l(|a|)$, since $3\nmid U$. If both primes are retained this applies to every $l\mid U$, as $f_y\mid3V$ by the same computation. In particular a single prime of depth one on either cofactor blocks **both** substitutions there.
* If $x$ is even, $f_c$ is odd. Indeed $c$ is odd and cannot be square by the [even-exponent exclusion](../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes), so some $v_l(c)$ is odd. Hence odd $v_2(x)$ (valuation of the absolute value) blocks both substitutions even without a second retained prime. Even depth at two removes only this parity obstruction.

For either substitution reduce the signed fraction to $n/d$ with $d>0$. When $d>1$, every integer lift $z$ has $dz=n+kp$ with $k\ne0$, hence
$$
 |z|\ge (p-|n|)/d.
$$
More precisely $k\equiv-n/p\pmod d$ and a lift with $|z|\le M_*$ exists before joint compatibility exactly if that class meets $|n+kp|\le d M_*$. This tests the correction even when the lower bound is vacuous. The two substitutions give the same class modulo $p$. Choosing between them does not supply a second independent residue.

## Shorter compatible periods

Here is a sufficient size test even when neither division works. It also applies to one cube. Use the earlier remaining-block periods $D_i$ (zero for no remaining coordinates), $D$ their positive lcm ignoring zeros. For every retained $p$ define a positive integer $b_p$ as follows.

* If $|a|>1$, set $b_p=F_a/\gcd(F_a,U)$. A change of $p k$ in $\psi_p$ can be compensated entirely inside its own block exactly when $F_a\mid Uk$, since the remaining row ranges over $(3F_a/U)\mathbb Z$. Thus $b_p$ is the least positive such $k$. Equivalently it is $D_x/\gcd(D_x,3)$ by the [common translation test](../proofs/WronskianLifts.md#residues-and-compatible-lifts). In particular $b_p\mid D$ and $b_p$ divides every $v_l(|a|)$, since $F_a\mid Uv_l(|a|)$. If $|a|$ is not a proper power, $b_p=1$.
* If $|a|=1$, treat this prime first. Recompute the integral translation periods of the other two **full** blocks, freeing any second retained coordinate. Their periods are $f_i/\gcd(f_i,R_i)$ by intersection with the integers. Let $J$ be their lcm. A change of $pk$ now forces common translation $3k$ and is possible exactly for $J\mid3k$. Set $b_p=J/\gcd(J,3)$. There is at most one such singleton by the [placement bound](../proofs/WronskianLifts.md#which-primes-need-to-be-retained). Each full period divides the corresponding remaining period, since freeing a coordinate enlarges the group. Thus again $b_p\mid D$.

Start with any integral first-layer point, which exists by the definition of $\Delta$. Center the singleton if present in its progression of step $p b_p$, allowing the other blocks to adjust. Then center each nonsingleton in its progression of step $p b_p$ by its own block alone. This preserves all three row differences, additivity and $W$. In particular
$$
 T_1\le\tfrac12\max_{p\ \mathrm{retained}}p b_p\le PD/2.
$$
No independent centering modulo $p$ is assumed when $b_p>1$. For exact simultaneous feasibility relative to initial coordinates $f_p^{(0)}$, the proposed lifts must be $f_p^{(0)}+p k_i$ with one integer $\tau$ satisfying $\tau-3k_i\in D_i\mathbb Z$ on every block ($k_i=0$ elsewhere). This also applies to any integer candidates from the cube factors.

## Size in terms of the cofactors

For two cubes, let $d_x=|x|/\operatorname{rad}(|x|)$ and $d_y=|y|/\operatorname{rad}(|y|)$ be the radical deficits. For each retained prime use its own ordering $x=pa$. Then
$$
 \frac{p b_p}{2M_*}
 =\frac{\sigma b_p C}{2\nu |a|d_xd_y}\frac{|x|^2|y|}{H}
 \le\frac{\sigma b_p C}{2\nu |a|d_xd_y}.
$$
Thus it suffices that $\sigma b_p C\le 2\nu |a|d_xd_y$ at each retained prime. One may retain the displayed size factor for a sharper test. For $|a|>1$, even $b_p\le d_x$ follows since any prime of $a$ contributes at least $2^{b_p-1}\ge b_p$ to the deficit. For one cube the corresponding exact test uses
$$
 \frac{P b_P}{2M_*}=\frac{\sigma b_P |x|^2 V C}{2\nu |a|d_x H},
$$
with $V,C$ from the one-cube case.

These tests certify the first layer whenever $\max p b_p\le2M_*$, and give the effective asymptotic with a uniform effective $1+o(1)$ slack. This enlarges the sufficient range algebraically. For example, with two cube labels and all retained cofactors nonunit and not proper powers, $b_p=1$ throughout while $3\mid D$ since the remaining cube radicals are prime to three. The new test covers the interval $P\le 2M_*<PD$ missed by the old ceiling. No claim of an actual counterexample realizing that interval is made.

The [prior reduction](../proofs/WronskianLifts.md#higher-layers-and-the-gap) still leaves the one-cube signatures $(3,5,7),(3,4,11)$ and the signed two-cube tail wherever the size tests fail and the compatible corrections are uncontrolled. The factor identities alone give no estimate here for the required modular inverses. The effective uniform derivative ratio remains open. It would not itself settle Beal.
