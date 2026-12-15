# Counting only the poles of the trace parameter

[Research record](../research/results/traces.md#trace-quotient-with-restricted-prime-support) · [Arithmetic checks](../scripts/verify_projected_phases.py) · [Equal exponents](EqualExponentPhases.md)

## Statement

Take a primitive sum of positive nonunit powers in any placement, written
$$
 V^k-\varepsilon N=\delta Z^m,\qquad N=U^a,\qquad H=\max(N,V^k,Z^m)
$$
with independently reduced labels $a,k$ (four or odd primes) and $m>k$ prime. Write
$$
 d=\log\operatorname{rad}U,\qquad
 W=\prod_{\substack{q\mid U\\ k\nmid v_q(N)}}q,\qquad
 K=\mathbb Q(\zeta,\alpha),\quad b=[K:\mathbb Q]\le k^2,
$$
where $\alpha^k=\varepsilon N$ and $\zeta$ is a primitive $k$th root. Put $F_i=V-\zeta^i\alpha$. Suppose $A=F_j/F_0\notin K^{\times m}$ for $j=1$ or $2$. Then
$$
 \boxed{\log\log H\le 2^{13}D,\qquad D=b\big(d+m\log(kmW)\big).}       \tag{1}
$$
Only the primes left in the radicand after removing $k$th powers incur the factor $m$ on their logarithms. In particular when $N=U^k$ one has $W=1$ and can take $b=k-1$ for odd $k$ with the real choice of $\alpha$. Use the minimum with the [earlier trace estimate](TraceUnitHeight.md), which has a smaller absolute constant.

## Changing the representative

Keep the [trace construction](TraceUnitHeight.md#the-degree-m-field). Put $x^m=A$, $J=K(x)$, $n=[J:\mathbb Q]=bm$, $\xi$ primitive of order $m$, $M=K(\xi)$, $L=M(x)$, $P=1/(1-x)$. Write $\tau x=\xi x$ over $M$, $\psi(z)=\tau(z)/\tau^{-1}(z)$, and $u=P^m-(P-1)^m$. The key identity is
$$
 u=P^m(1-A)=\alpha(\zeta^j-1)P^m/F_0,\qquad
 \gamma=\psi(u)=\psi(P^m/F_0).
$$
Thus we may choose generators for the representative $P^m/F_0$, removing the common factor from $K$ before bounding the support. The [smaller group theorem](SmallTraceGroups.md#what-a-smaller-group-must-supply) applies to this same $\gamma$.

Let $S$ consist of the infinite places of $J$, all places above $km$, and just the places above $q\mid U$, $q\nmid km$, with $x\equiv1$. Then $P^m/F_0$ is an $S$-unit.

* Above $q\nmid kU$, at most one factor has positive valuation. If $v(F_0)>0$, then $v(x)=-v(F_0)/m<0$ and $v(P)=v(F_0)/m$. Otherwise $x$ is integral and cannot reduce to one since $F_j-F_0$ is a unit. The representative has valuation zero in both cases.
* At $q\mid U$, $q\nmid km$, the factors are units and $A\equiv1$. Above each place of $K$ there is exactly one place where $x$ reduces to one. Indeed this is a simple root and lifts uniquely in the base completion. Its local degree is one. All the other places have $v(P)=0$.

In particular, with $s=|S|$, $\omega=\omega(U)$ and $B=\max(m,\omega)$,
$$
 s\le3n+b\omega\le4bB,\qquad \sum_{\mathfrak p\in S_f}\log N\mathfrak p\le D.
$$
Here the selected places cost at most $b\log q$ over $q$. The [factorial bound](BinomialUnitHeight.md#counting-places) gives $\omega\log\omega\le2d$, hence $b B\log B\le2D$. As $b\le k^2$, $m\ge5$, we have $\log s,\log n\le4\log B$. Consequently
$$
 s\log s,\ s\log n\le32D.                                            \tag{2}
$$

## Discriminant and heights

The field $K$ is unramified outside $kW$ by replacing $\alpha$ by $\alpha/\prod q^{\lfloor v_q(N)/k\rfloor}$ and using separable reduction. Ramification outside $k$ is tame in $K$. Outside $km$, all valuations of $A$ are divisible by $m$ by the exact product, so $J/K$ is unramified there by removing powers of a uniformizer. The [local different bound](BinomialUnitHeight.md#the-field-used-for-the-estimate) gives
$$
 \log|\Delta_J|\le n\big(\log(kmW)+2\log n\big)\le5D.
$$
By the [regulator estimates](GlobalRootHeight.md#explicit-height-of-the-difference-ratio),
$$
 \log R_S\le \tfrac52D+n\log(5D)+D\le 10D.
$$
Indeed $\log(5D)\le \log(5n)+D/n$, $n\log n\le2D$ and $n\log5\le D$.

Take fundamental $S$-units $\epsilon_i$ as in the [generator bound](TraceUnitHeight.md#generators-from-the-smaller-field), with $\prod h(\epsilon_i)\le(s!)^2 n^{s-1}R_S$ and $h(\epsilon_i)\ge n^{-5}$. Here $h$ is absolute logarithmic height. Use every nontorsion $\psi(\epsilon_i)$ as a generator $\eta_i$, allowing dependencies. They generate $\gamma$ up to torsion and their number $r$ is positive since $\gamma$ is nontorsion. With $h(\psi(z))\le2h(z)$, omitting torsion images gives
$$
 \log\prod h(\eta_i)\le 2s\log s+6s\log n+10D+s\log2\le300D.
$$
Applying [the smaller group inequality](SmallTraceGroups.md) now yields
$$
 \log(1+h(P))\le8b(d+\log k)+128r\log(mr)+300D.
$$
For the final constant use $\log(mr)\le5\log B$, hence $r\log(mr)\le20bB\log B\le40D$. Recover $\log H\le2km(1+h(P))$ as in [the trace comparison](TraceUnitHeight.md#a-single-logarithmic-form). Since $\log(2km)\le D$, this proves (1).

The coefficient of $m\log W$ still comes from the field discriminant. Removing the primes from the unit representative does not remove ramification from $K$. In particular (1) alone does not give the desired uniform rate for an arbitrary $N$.
