# Simultaneous prime witnesses for the six shifts

[Incidence record](../research/results/lattices.md#prime-sharing-among-six-shifts) · [Compatibility record](../research/results/lattices.md#six-shifts-at-arbitrary-local-depth) · [Lean](../lean/SixShifts.lean) · [Height estimate](InverseHeight.md)

## How a prime can be shared

Take a primitive equality $X+Y=H$ in three positive nonunit powers with labels at least three. Put $R_T=\operatorname{rad}T$. Use the three inverse representatives of the [six choices](InverseHeight.md#six-choices), with $aH\equiv1\bmod R_X$, $bX\equiv-1\bmod R_Y$, $cX\equiv1\bmod R_H$. In columns indexed by the powered argument, the signed shifts are
$$
\begin{array}{c|ccc}
 & X&Y&H\\ \hline
 1&-bX-1&aY-1&aH-1\\
 2&cX-1&-cY-1&-bH-1 .
\end{array}
$$
Define $\Delta=(a+b)(b+c)(c+a)(ab+bc+ca)$.

**Incidence bound.** A prime away from $\Delta$ divides at most two of the six shifts. Indeed a double hit in a column equates the two coefficients. If there is a hit in every column, repeated use of the same inverse forces the remaining argument to be zero modulo the prime, incompatible with its hit. The two remaining patterns have one of each inverse. For example $aY=-bH=cX=1$ gives $1/a+1/b+1/c=0$ by addition. The other cycle negates all three reciprocals.

Consequently for bounded $M=\max(|a|,|b|,|c|)$ and any fixed finite list of primes, every sufficiently large equality with $\Delta\ne0$ requires **at least three distinct primes outside that list** occurring to odd order among the shifts. The threshold is effective. Enlarge the list by all primes up to $24M^5$, which covers the coefficients and all prime divisors of $\Delta$. Apply [the height argument including its smaller-side case](InverseHeight.md#proof-of-the-bound) separately to all six. If any shift had only even orders off the enlarged list, the corresponding $L$ would be bounded. Above the six bounds each position therefore needs a witness, and a prime covers at most two. If just three primes cover all six, the positions must pair off. For $\Delta=0$ there are still at least two distinct primes off the enlarged list at sufficiently large height. Some column has unequal coefficients since $a+b=b+c=c+a=0$ is impossible for nonzero integers. A large prime cannot cover that column alone.

There is also an exact cancellation at **full precision**. For any of the [simultaneous Bézout lifts](InverseHeight.md#what-lifting-changes) with $aY-bX=1$, $c=-a-b$, the six entries in row order become
$$
        -aY,\quad bX,\quad -cX,\quad -aH,\quad bH,\quad cY.
$$
The product is $-(abcXYH)^2$. So the squarefree part of the absolute product loses every odd-order witness. This identity concerns the simultaneous lifts. Reducing their entries to the three centered residues at the radicals need not preserve it.

## Can all six requirements hold together?

**Theorem.** Fix any odd labels $r,s,u\ge3$ with $29\nmid rs$ and any real $0<\lambda<1$. Given a depth $n\ge3$, a bound $B$, a positive integer $m$ and a tolerance $\epsilon>0$, there are arbitrarily large pairwise coprime powers $X=x^r,Y=y^s,H=z^u$ satisfying all of the following.

* Each base has a prime divisor above $B$. With $R=\operatorname{rad}(XYH)$ one has $R^n\mid H-X-Y$.
* Both shares approach prescribed values from below, with $0<\lambda-X/H<\epsilon$ and $0<1-\lambda-Y/H<\epsilon$.
* The centered inverses are $(1,1,-29)$, using the positive choice at a tie. Here $\Delta\ne0$.
* Each of the six shifts has at least $m$ distinct prime divisors above $B$ outside $R$, each with odd valuation and dividing none of the other five shifts.

In particular the six prime requirements are compatible with one another, the exact powers, arbitrary fixed precision on the actual prime support and arbitrary real accuracy. **The defect is strictly positive.** The theorem does not address joint solubility with the exact sum or with precision growing as fast as the heights of the terms.

## Producing a fresh prime

For any integers $A_0>0,b>1$, either sequence $A_0 b^i\pm1$ has primes of odd valuation outside every finite prime set $S$, even after restricting $i$ to any increasing arithmetic progression. Absorb the starting exponent and step into $A_0,b$, then pass to even indices and start late enough to write the sequence as $F_i=A b^{2i}\pm1$ with $A>(b^P)^4+1$, $P=\prod_{p\in S}p$.

If $F_0,\ldots,F_P$ had all outside valuations even, each could be written as $D z_i^2$ for some positive divisor $D$ of $P$. Two indices $i<j$ would use the same $D$. Put $q=b^{j-i}$. Then $|F_j-q^2 F_i|=q^2-1$, yet two distinct multiples $D y^2,D x^2$ differ by at least $Dx$ for $x,y$ nonnegative integers. Squaring the gap with $x=qz_i$ gives $(q^2-1)^2\ge q^2 F_i$, impossible since $F_i>q^4$. This proof supplies the prime without an estimate on how primes are distributed in the sequence.

## Building the local data

Use positive exponents in the forms
$$
 X=2^A p^E,\qquad Y=3^J19^C q^G,\qquad H=59^U h^D,\qquad G=s\,59^n.
$$
The auxiliary primes will satisfy $B<h<p<q$, all above 59. We arrange one independent arithmetic progression for each of $A,J,C,U$ after fixing $E,G,D$ and the primes. Require each exponent to be at least $n$ whenever its base prime is used as a modulus. We can take positive multiples of all the indicated step sizes as late as necessary. Prime choices in reduced progressions use [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2017fa/LectureNotes18.pdf#page=1). The signs of half powers below use [Euler's criterion and quadratic reciprocity](https://courses.mai.liu.se/GU/TATA54/Lectures/lecture6.pdf).

1. Choose $A_0$ divisible by $rG\,3^n19^n$ with $A_0\equiv1\bmod58$. This gives a progression since the required divisor is coprime to 58. By the fresh-prime argument take such an $A_0$ and a prime $h\mid29\cdot2^{A_0}+1$ above $\max(B,59,3^{29\cdot2^{n+1}})$.
2. Choose $p>h$ congruent to $-1$ modulo $4\cdot29\cdot59$ times the product of all odd primes dividing $h-1$. Then $p\equiv3\bmod4$ and $59$ is a square modulo $p$. Write $\phi_p=p^{n-1}(p-1)$. We have $\gcd(\phi_p,h-1)=2$ and $29\nmid\phi_p$.
3. Take $C$ a positive multiple of $G\phi_p$ with $C+G\equiv13\bmod58$. This is possible since $\gcd(G\phi_p,58)=2$ and $G$ is odd. Take $J$ a positive multiple of $29G\phi_p$ with
$$
                 3^J19^{C+G}\equiv59\bmod 2^n.                         \tag{3}
$$
Indeed $59/19^{C+G}$ is one modulo eight, and $29G\phi_p/2$ is odd. Powers of 9 to any odd multiple of the exponent generate all units one modulo eight. For the direct lifting proof, $9^{d2^i}-1$ has order $i+3$ for odd $d$, by successive squaring. Adding $2^i$ to the exponent of $9^d$ therefore toggles precisely the next available digit.

4. Set
$$
       Q_0=-2^{A_0/G}19^{-C/G}3^{-J/G}\pmod {h^n}.
$$
We can insist that $Q_0\not\equiv1\bmod h$. Increasing $J$ by $29G\phi_p 2^n$ preserves (3) and changes $Q_0$ modulo $h$. Otherwise the order of 3 there would divide $\gcd(h-1,29\phi_p 2^n)\le29\cdot2^{n+1}$, contrary to the size of $h$.
Choose $q>p$ satisfying
$$
 q\equiv Q_0\bmod h^n,\quad q\equiv1\bmod p^n,\quad
 q\equiv19\bmod 2^n\cdot59,\quad q\equiv-1\bmod29,
$$
and $q\equiv-1$ modulo every odd prime divisor of $h-1$ other than $29,59$. The moduli give compatible unit classes. In particular $(q-1)/2$ is odd and prime to $29h(h-1)$. Both $2,59$ are nonsquares modulo $q$, since $q\equiv3\bmod8$ and $19^{29}\equiv1\bmod59$.

5. For odd $\ell$ put $d_\ell=\ell^{n-1}(\ell-1)/2$. Choose $A$ an odd multiple of $d_q$ with $A\equiv A_0$ modulo $\operatorname{lcm}(58,rG3^n19^n,\varphi(h^n))$. This works because $d_q$ is prime to $58\varphi(h^n)$ and any remaining common factor divides $A_0$. Choose $U\equiv1\bmod2^n$ divisible by $u\,3^n19^n d_p d_q$, an odd number. Finally take $E$ a multiple of $r$ and $D$ a multiple of $u$, making $p^E,h^D$ one at precision $n$ at every other support prime by Euler's theorem. Both may be fixed from here on.

Here are the local checks. At $2,p$ we have $X=0$ and $Y=H$ in the respective residue rings of depth $n$. At two use (3) and $U\equiv1\bmod 2^n$. At $p$ both units are one by the choice of $J,C,q,U$. At $3,19,q$ we have $Y=0$ and $X=H=-1$, since $2,59$ are nonsquares at all three primes and $A,U$ are odd multiples of their $d_\ell$. The half power at depth $n$ is $-1$ by Euler's criterion and lifting. At $59$ we have $Y=-X$, since $19^{13}=-2\bmod59$, $J$ is divisible by $58\cdot59^{n-1}$ and $C+G,A$ are divisible by $59^n$ with respective residues $13,1\bmod58$. Equivalently compare both powers with $(19^{13})^{59^n}$ and $2^{59^n}$ modulo $59^n$. At $h$ the definition of $Q_0$ raised to the odd power $G$ gives $Y=-2^{A_0}=-X$. Thus $R^n$ divides the defect.

We have $H=1\bmod 2p$, $X=-1\bmod 57q$, and $-29X=1\bmod59h$, proving the centered claim. All the checks persist on a product of infinite progressions. For each of the four variable exponents preserve its label divisibility and the periods of its base at all the other support primes to depth $n$.

## Separating the witnesses and setting the shares

With these inverses the absolute shifts in the three columns are
$$
        (X+1,29X+1),\qquad(Y-1,29Y-1),\qquad(H-1,H+1).
$$
For a chosen entry vary $A,C$ or $U$ alone according to its column. Temporarily fix the other exponents at admissible values. In the fresh-prime argument exclude all primes through $\max(59,B)$, all support primes, previously chosen witnesses and all primes dividing the four fixed shifts in the other columns. The other shift in the same column cannot share the new prime, since it would divide 28 or 2. At a witness of order $e$ refine all four progressions through their present values by the periods modulo the witness to power $e+1$. This preserves the exact order and all five nondivisibilities. Iterating finitely often provides the requested private witnesses.

Finally the logarithms of the remaining variable factors have steps that are positive integer multiples of $\log2,\log3,\log19,\log59$. The ratio of any two steps is irrational by unique factorization. Choose $U$ arbitrarily large and $A$ so that $X/H$ lies just below $\lambda$, using density of irrational rotations. More explicitly, as $U$ advances, the target $\log(\lambda H)$ modulo the step for $\log X$ visits every open interval infinitely often. Choose a small positive remainder and round down. To approximate $(1-\lambda)H$ from below by $Y$, first choose a finite initial segment of the $C$ progression whose logarithmic residues form a sufficiently fine net modulo the step for $J$. Such a net exists by the same density, which follows by taking two multiples arbitrarily close modulo one by pigeonhole and stepping around the circle by their difference. For every sufficiently large $H$ this finite set allows a small strictly positive remainder and a positive $J$ after rounding down. This gives the two strict share inequalities independently. No exact equality is produced.

## Verification

`lake build SixShifts` proves the generic three-column obstruction over a field, the incidence count, signed full product, square-gap and finite prime-witness lemmas, dyadic lifting, the small modular powers and the odd-power sign transfer. The selection of progressions by reciprocity and CRT, iteration avoiding the other shifts, and the final real approximation are written arguments. The proof uses no finite range of exponents or heights.
