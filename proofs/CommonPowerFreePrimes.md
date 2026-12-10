# One prime in the cube-free and fourth-power-free parts

Let $X+Y=H$ be a positive primitive equality of three nonunit powers. Fix any presentation with labels $r,s,u$, independently $4$ or an odd prime. Put $V=XYH$ and $R=\operatorname{rad}(V)$. Call $q$ a common prime if $q\ge5$ and neither $3$ nor $4$ divides $v_q(V)$. Primitivity puts $q$ on a single term. Its label must be a prime $p\ge5$. The following results apply at every height and in every placement. Minimality is unnecessary.

## A size test on the actual bases

**Theorem.** If at most one term carries the cube label and there is no common prime, then $R^{11}<H^7$. More precisely, for each term $T$ of label $a$ let $b(a)=a$ for $a=3,4$ and $b(a)=3a$ for $a\ge5$. Absence of a common prime gives
$$
 R\le 6^{2/3}\prod_T T^{1/b(a)} .
$$
Indeed, the label of a high-labelled base $U$ is coprime to twelve. Each prime divisor outside $2,3$ therefore has multiplicity divisible by $3$ or $4$ in $U$, hence at least three. Prime by prime, $\operatorname{rad}(U)^3\le \gcd(6,\operatorname{rad}(U))^2 U$. The three bases are pairwise coprime, so the small-prime factors cost at most $6^2$ in total. On a cube- or fourth-labelled base use $\operatorname{rad}(U)\le U$. This also covers repeated prime labels and extra powers of any base.

With at most one cube, the sum of the three weights $1/b(a)$ is at most $27/44$. With one cube and one fourth, the remaining prime is at least 11 after the established exclusions of $(3,4,5)$ and $(3,4,7)$, giving $1/3+1/4+1/33=27/44$. With a cube and two high labels it is at most $1/3+2/15$. Without cubes and with at least one high label it is at most $1/2+1/15$. The signatures using only labels 3 and 4 are excluded in all placements. Now $7/11-27/44=1/44$ and $6^{22}<2^{60}$, so the published floor $H\ge2^{80}$ absorbs the factor $6^{2/3}<H^{1/44}$. [Signature and sign exclusions](ReciprocalRadical.md#the-partition) · [Height floor](FullConjecture.md#a-height-estimate-that-would-suffice)

**A prime of multiplicity exactly the label.** For a term $U^p$ with prime label $p\ge5$, let $D=\operatorname{rad}(6rsu)$ and $J=\prod_{q\nmid D,\ v_q(U)=1}q$. Write $T_d,T_e$ for the other terms of labels $d,e$. Counting each prime in $\operatorname{rad}(U)^2$ gives
$$
 R^2\le D J U\,T_d^{2/d}T_e^{2/e}
       <D J H^{1/p+2/d+2/e}.
$$
Every prime in $J$ has $v_q(V)=p$ and differs from every label. Under $H^{103}\le R^{156}$ the established partition gives the following conclusions. [Published partition and two-cube residue restrictions](ReciprocalRadical.md#the-partition) · [Earlier margins for odd terms](FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering)

* At $(3,5,7)$ the two high bases have $J_5>H^{153/910}/210$ and $J_7>H^{101/910}/210$. Both exceed one since $80\cdot101/910>8$ and $2^8>210$. The two witnesses are distinct.
* At $(3,4,11)$ the eleven-labelled base has $J>H^{9/143}/66$. Even at the height floor it has $J>1$. Indeed $R<\operatorname{rad}(U)H^{7/12}$ gives $\operatorname{rad}(U)>H^{1/13}>66$. Put $d_0=\gcd(66,\operatorname{rad}(U))$, $s_0=\operatorname{rad}(U)/d_0$. Then $s_0\ge5$. If $J=1$, then $d_0s_0^2\mid U$. Since $d_0^2\le66^2<5^9\le s_0^9$, we get $(d_0s_0)^{13}\le(d_0s_0^2)^{11}\le U^{11}\le H$, a contradiction.
* At $(3,3,p)$ let $M$ be the smaller of the two cube terms in the **original positive** triple. Then
  $$
      M>\frac{H^{51/52-3/(2p)}}{(6pJ)^{3/2}}.
  $$
  This follows by keeping $T_dT_e\le HM$ in the preceding bound. At least one substitution is strict since the three terms have only one maximum. In particular $M\le H^{49/50}$ forces $J>1$. The remaining $p$ exceed $10^9$ and $H\ge2^p$. We have $51/52-49/50=1/1300$ and $\log_2(12p)<p/1950$ for $p\ge10^9$. The latter holds at $10^9$ since $12\cdot10^9<2^{34}$, and the difference $p/1950-\log_2(12p)$ increases thereafter. These give $H^{1/1300-3/(2p)}>(6p)^{3/2}$.

## Both multiplicity conditions on the target of two cubes

**Theorem.** In any primitive signed $x^3+y^3=c^p$ with $|x|,|y|,c>1$ and prime $p\ge5$, the base $c$ has a prime $q\ge5$ of multiplicity indivisible by three and a prime $\ell\ge5$ of multiplicity indivisible by four. If there is no common prime, they are different, $q^{4p}\ell^{3p}\mid c^p$, and **both** are at least $(\sqrt p-1)^2$. In particular an equality on this branch with at most one prime of $c$ outside six of multiplicity indivisible by twelve always has a common prime. These conclusions require no radical or size condition.

To place the term $c^p$ on the right, negate the cube root of each term that changes sign. For example $c^p+A^3=B^3$ gives $B^3+(-A)^3=c^p$. The two cubes account for no cube-free witness, so the established cube-free theorem puts $q$ on $c$. Chen–Siksek's Theorem 2 allows us to assume $p>10^9$. By their Proposition 2.1 and Lemma 2.3, after exchanging $x,y$, $c$ is odd, $x$ is even, $3\mid c$, and there are coprime positive $c_1,c_2$ with
$$
 c=c_1c_2,\qquad 3\mid c_1,\qquad x+y=c_1^p/3,\qquad x^2-xy+y^2=3c_2^p .
$$
Positivity of the quadratic cofactor gives $x+y>0$ even when one cube root is negative. [Cube-free witness](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) · [Chen–Siksek, Theorems 1–2, Proposition 2.1 and Lemma 2.3](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=2)

Suppose all primes of $c$ outside six occur to multiples of four. Write $c_1=3^\alpha u^4$, $c_2=v^4$ with $\alpha\ge1$ and $u,v$ odd and prime to three. For $t=x-y$ the identity $4(x^2-xy+y^2)=(x+y)^2+3t^2$ gives
$$
 (2v^{2p}-t)(2v^{2p}+t)=3^{2p\alpha-3}u^{8p}.
$$
Both factors are positive and odd. Their gcd divides $4v^{2p}$. A prime dividing $v$ and $t$ would divide $x^2-xy+y^2$, which reduces to $x^2$ modulo that prime, contrary to primitivity. Thus the factors are coprime. Thus the two factors in some order are $s^{8p}$ and $3^{2p\alpha-3}w^{8p}$. Their sum is $4v^{2p}$. Modulo 16 it gives $1+3^{2p\alpha-3}\equiv4$. The order of 3 modulo 16 is four, so $2p\alpha-3\equiv1\bmod4$ and $\alpha$ is even. Now $c=3^\alpha(uv)^4$ is a square. The original equation is a primitive sum of two cubes equal to a power of exponent $2p\ge3$. Its divisor $2\equiv2\bmod5$ puts it in Chen–Siksek's Theorem 1(I), a contradiction. Finally their Corollary 2.2 gives $p\le(\sqrt\ell+1)^2$ at every prime $\ell\ge5$ of $c$. [Chen–Siksek, Theorem 1(I)](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=2) · [Corollary 2.2](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=4)

## What must grow on one term

**Theorem.** Fix any finite set $S$ of primes containing 2 and 3. Only finitely many primitive three-power heights admit a choice $d_T\in\{3,4\}$ for each term $T$ such that $d_T\mid v_\ell(T)$ at every prime $\ell\notin S$. The choice may differ between terms. The assertion is uniform over all original labels and prime multiplicities.

Write $T=c_Tt_T^{d_T}$, with the prime divisors of $c_T$ in $S$ and its exponents reduced modulo $d_T$. For each prime of $S$, primitivity gives at most $1+\sum_T(d_T-1)\le10$ coefficient choices. If at least one $d_T=4$, then $\sum_T1/d_T\le11/12$. In the original positive ordering the same addition gives $c_Xt_X^{d_X}+c_Yt_Y^{d_Y}=c_Ht_H^{d_H}$ with pairwise coprime coordinates. Darmon–Granville gives finite proper integral solutions for each fixed coefficient and label triple. If all $d_T=3$, the cube-free part of $V$ is among at most $3^{|S|}$ integers. The fixed-cube-free-product theorem gives finite heights here using the three **original** powers. For $S=\{2,3\}$ the last case is empty. The odd-term fourth-power theorem also excludes choosing 4 on both odd terms at this $S$. The remaining possible choices use both labels. These finiteness proofs give no effective final height cutoff. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) · [Fixed cube-free product](CubicSupport.md#finiteness-at-fixed-cube-free-product) · [Odd-term fourth-power witness](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

Consequently, outside a finite set of heights depending only on $S$, disjointness forces **a single** term $U^p$, $p\ge5$, with two distinct primes $q,\ell\notin S$. On this base $4\mid v_q(U)$, $3\nmid v_q(U)$, $3\mid v_\ell(U)$ and $4\nmid v_\ell(U)$. Otherwise each term has a choice $d_T$ as in the theorem. A cube- or fourth-labelled term always has such a choice. Along any sequence of disjoint triples with $H\to\infty$, one can therefore choose both primes eventually above any prescribed bound, with their term and its label free to vary. In particular, if each high-labelled base has at most one prime outside $S$ of multiplicity indivisible by twelve, only finitely many disjoint heights occur, with arbitrary valuations at 2 and 3.

There is an all-height consequence. Suppose on each high-labelled base $U$ the valuations at 2 and 3 are multiples of twelve (zero allowed) and at most one prime outside six has multiplicity indivisible by twelve. If the supports were disjoint, that last prime would allow a choice of 3 or 4 for the **whole** base. Every term would now be a genuine cube or fourth power. With two cubes use Chen–Siksek for the signed placement of the remaining fourth power. With two fourth powers use Poonen if they sum to a cube and Bennett if their positive difference is a cube. The pure cases are Fermat's theorem at 3 and 4. This proves a common prime under the stated hypotheses, allowing all three high labels to vary. [Signed exclusions and sources](ReciprocalRadical.md#the-partition)

## Remaining implication

In a disjoint equality each base $U$ of prime label $p\ge5$ has the form $2^i3^j A^3 B^4$, with $A,B$ coprime and prime to six. Assign all multiplicities divisible by three to $A$ outside six and the remaining ones to $B$. When both kinds occur on this base, $A$ has a prime of multiplicity indivisible by four and $B$ is nonunit. Keeping $U^p$ in the original addition now leaves two independently varying factors on that term. The fixed-coefficient argument supplies no fixed set for them. Its finite set in the other case can still contain the least counterexample.

At a common $q\ne p$, $v_q(\Delta_{\min})=2v_q(V)$ on the classical Frey curve is divisible by $p$. This is a removed prime at its **own** label and yields the signed trace congruence for a lowered form. At $q=p$ the multiplicative finite-flat criterion applies and there is no away-from-$p$ trace at $q$. Every prime counted by $J$ avoids this exception. The cubic comparison at $p>163$ may still depend on $q$ and the cube-free companion coefficients. [Classical lowering and the Tate criterion](JointFreyComparisons.md#the-two-lowered-levels) · [Cubic comparison](CubicSupport.md#the-comparison-at-a-divisor-of-the-designated-power)

## Verification

Run `python3 -B verify_common_power_free_primes.py` for the radical margins and all odd residues modulo 16. Run `python3 -B verify_reciprocal_radical.py` for the published partition's arithmetic. The full `lake env lean ThreePowers.lean` run on `len` checked four declarations, `Beal.common_power_free_simple`, `Beal.common_power_free_eleven`, `Beal.common_power_free_margins` and `Beal.common_power_free_cube_pair`. They cover a factorization valuation, the inequality on the eleven-labelled base, numerical constants, and the signed polynomial identity. The applications of the cited Diophantine theorems, the prime-product estimates and the finiteness result have written proofs above. [Lean file](../lean/ThreePowers.lean) · [Exact arithmetic replay](../scripts/verify_common_power_free_primes.py)
