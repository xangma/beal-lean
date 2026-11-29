# Arithmetic derivatives of three exact powers

Suppose $X=A^r$, $Y=B^s$, $H=C^u=X+Y$, where $A,B,C>1$ are pairwise coprime and squarefree and $r,s,u>3$ are distinct primes. Put $R=ABC$ and $P=\max_{\ell\mid R}\ell$ over primes. The estimate below identifies the least norm at which the two summands have unequal relative derivatives. It applies with unrestricted prime support and without a balance assumption.

An arithmetic derivative assigns integers $\psi_\ell$ to the primes dividing $R$ and sends $n$ to
$$
d_\psi n=n\sum_{\ell\mid n}\frac{v_\ell(n)}{\ell}\psi_\ell .
$$
Use assignments additive on the given equality, so $d_\psi X+d_\psi Y=d_\psi H$. Define $\|\psi\|=\max|\psi_\ell|$, the Wronskian $W=X d_\psi Y-Y d_\psi X$, and $M=\min_{W\ne0}\|\psi\|$. For each pair $(e,V)=(r,A),(s,B),(u,C)$ put $S_V=e\sum_{\ell\mid V}1/\ell$. Write
$$
\begin{aligned}
\sigma&=\min\{S_A+S_B,\ (H/Y)(S_A+S_C),\ (H/X)(S_B+S_C)\},\\
\nu&=\prod_{(e,V):\,e\mid V} e,\qquad L=rsu/\nu,\qquad S_0=\min(S_A,S_B,S_C).
\end{aligned}
$$

**Theorem.** The exact image of $W$ is $(XYH\nu/R)\mathbb Z$. The least norm satisfies
$$
\frac{H\nu}{R\sigma}\ \le\ M\ \le\
\frac{H\nu}{R\sigma}+\frac{L}{2S_0}+P .
$$
In particular the relative error in approximating $M$ by its lower bound is $O(H^{-141/385}(\log H)^4)$ with an absolute constant.

**Image.** On the block $V$ the possible values of $d_\psi(V^e)$ form $g_V\mathbb Z$, with $g_V=eV^{e-1}$ because $\gcd_{\ell\mid V}(V/\ell)=1$. The three $g_V$ have gcd one. A prime can divide at most one base and cannot equal the other two distinct exponents. Apply the integer minor formula for $W$ on the kernel of the additivity relation. It gives $\gcd(Hg_Ag_B,Yg_Ag_C,Xg_Bg_C)=(XYH/R)\gcd(rsC,ruB,suA)$. The final gcd equals $\nu$ since a prime outside the three exponents cannot divide all three entries, and each exponent contributes exactly once if it divides its own base. In particular an exponent dividing another base adds no factor. [Laniewski–Müller, Lemma 4.1](https://arxiv.org/html/2610.26490v1#S4)

**Norm.** Write $z_A=d_\psi X/X$, $z_B=d_\psi Y/Y$, $z_C=d_\psi H/H$. Then $z_B-z_A=W/(XY)$ and $z_C=(Xz_A+Yz_B)/H$. The three bounds $|z_V|\le\|\psi\|S_V$ give the stated lower bound. For the upper bound take the least positive image value, and put $D=H\nu/R$. The offsets of $z_A,z_B,z_C$ from $z_A$ are $0,D,(Y/H)D$. Over the reals the least possible $\max_V |z_V|/S_V$ is $D/\sigma$. Each coordinate bounds the common translation to an interval. The three intervals intersect exactly when each pair intersects.

Each $z_V$ ranges over $(e/V)\mathbb Z$. At the chosen value of $W$ at least one triple is attainable, and the allowable common translations of it form
$$
(r/A)\mathbb Z\cap(s/B)\mathbb Z\cap(u/C)\mathbb Z=L\mathbb Z .
$$
This follows prime by prime by taking the maximum of the three valuations. Rounding the optimal real translation to the nearest admissible one increases the weighted maximum by at most $L/(2S_0)$.

To recover actual integer coordinates with bounded norm, set $m=Vz_V/e$ in each block. We need $\sum_{\ell\mid V}(V/\ell)\psi_\ell=m$. For each $\ell$ round $z_V/S_V$ down to the residue class $m(V/\ell)^{-1}\bmod\ell$. Then $z_V/e-\sum\psi_\ell/\ell$ is an integer by squarefreeness and lies in $[0,\omega(V))$, where $\omega(V)$ counts distinct prime factors. If the gap is $k$, add $\ell$ to the coordinate at each of any $k$ distinct primes. This realizes $z_V$ exactly and gives $|\psi_\ell|\le |z_V|/S_V+P$. This proves the upper bound.

To see uniformity, $P\le H^{1/5}$, $S_0\ge5/P$, $L\le(\log_2 H)^3$ and $\sigma\le S_A+S_B\le\log_2 H$ using $1/\ell\le(\log_2\ell)/2$. Also $R<H^{1/5+1/7+1/11}=H^{167/385}$. Thus the main term is at least $H^{218/385}/\log_2 H$ and the additive error is at most $H^{1/5}(1+(\log_2 H)^3/10)$.

**Consequence for a height bound.** Pastén's unconditional small-derivative theorem gives a derivative of norm $<H^{1/2+\epsilon}$ for all but finitely many triples, with at least one nonzero evaluation. In this power regime there is always an explicit derivative with all three evaluations nonzero, $W=0$, and norm at most $PL$. In each block choose the prime $\ell=e$ if $e\mid V$, and any prime $\ell\mid V$ otherwise. Assign $\psi_\ell=L\ell/e$ there and zero at the other primes. These integers give the same relative derivative $L$ in all three blocks. A derivative with $W\ne0$ forces the larger norm above. The known small-derivative estimate is already met by the explicit $W=0$ assignment, so it gives no upper bound for $M$. A bound $M\le K H^\eta$ with an explicit $K$ and $\eta<218/385$ would give an effective finite height range for these exponents. Establishing such a bound and discharging that range remain open. [Pastén, Theorems 2.8 and 3.3](https://arxiv.org/pdf/2106.16165#page=5) · [Laniewski–Müller, Corollary 4.3](https://arxiv.org/html/2610.26490v1#S4)
