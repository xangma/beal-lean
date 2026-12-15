# Applying the rational abc statement to every reduced signature

[Record](../research/results/abc.md#rational-abc-cutoff-for-beal) · [Lean deduction](../lean/AbcExplicit.lean)

The [MIT project 11 report](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#AbcInequalityRationalsProved) identifies the proved declaration as `w072955.w765667`. The [published Lean statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/AbcInequalityRationals.lean) is the specification. Its final placeholder is separate from the proof checked by MIT. We use that statement as an explicit input here.

Write $T_0(v)=v$ and $T_{j+1}(v)=2^{T_j(v)}$. The statement gives, for all positive coprime $X,Y$, with $H=X+Y$, $R=\operatorname{rad}(XYH)$ and every natural $n$,
$$
H\le T_3(12n+90)\,R^{1+1/(n+1)}.
$$
For a hypothetical primitive Beal equality use the [existing radical restriction](FullConjecture.md#a-height-estimate-that-would-suffice) $R^{105}<H^{71}$. With $n=2$ and $K=T_3(114)$,
$$
H^{315}\le K^{315}R^{420}<K^{315}H^{284},\qquad H^{31}<K^{315}.
$$
No parameters depend on the bases or exponents. In particular $\log_2 H<(315/31)T_2(114)$, improving the [previous conditional bound](AbcProbeBudget.md#the-conditional-interval) of $T_3(5346615)$ on the natural logarithm. Each exponent on a nonunit base is at most $\log_2 H$. Unit bases are covered separately by the existing reductions.

Choosing $n=5$ gives the desired slope $7/6$ with multiplier $T_3(150)$. The [sufficient estimate](../research/results/strategy.md#height-bound-for-three-exact-powers) needs only $2^{16}$ as its multiplier. The new cutoff leaves an enormous finite interval above the published search.

The local theorem `Beal.AbcExplicit.cutoff` takes the rational statement and the radical restriction as hypotheses. It checks the specialization and elimination in Lean without evaluating any towers. We have not rebuilt the external project or linked its proof into this workspace.
