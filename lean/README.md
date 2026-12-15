# Lean proofs in this archive

[Verification guide](../research/REPRODUCE.md) · [All results](../research/CLAIMS.md) · [Proof notes](../proofs/README.md)

The archive includes proofs of complete statements and lemmas used inside longer written arguments. For example, [WittTransport](WittTransport.lean) proves a polynomial lemma used in the [vanishing argument](../proofs/AbcVanishing.md). The application still needs bounds on the polynomials it constructs.

## Statements with a full Lean proof recorded

Each link gives the exact hypotheses. A proof of an implication can assume an external theorem. The list follows the scope assigned in the records. It does not count individual Lean declarations.

- [Can every exponent be covered when all three bases are at most six?](../research/results/strategy.md#all-exponents-through-base-six) · [Beal.lean](../lean/Beal.lean)
- [Does the bare power equation restrict the parameter over a field at coprime exponents?](../research/results/congruences.md#all-noncuspidal-field-parameters) · [Beal.lean](../lean/Beal.lean)
- [Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?](../research/results/descent.md#integration-of-ramified-logarithm-series) · [QuarticLogSeries.lean](../lean/QuarticLogSeries.lean)
- [What uniform cutoff follows from the rational abc statement checked at MIT?](../research/results/abc.md#rational-abc-cutoff-for-beal) · [AbcExplicit.lean](../lean/AbcExplicit.lean)
- [When m exactly divides V and the binomial root is integral, what must the signed equality force modulo m² independently of the ratio class?](../research/results/binomial.md#shallow-congruence-for-an-integral-binomial-root) · [ShallowRatio.lean](../lean/ShallowRatio.lean)
- [What prime divisor congruence is forced when an odd prime divides both left exponents?](../research/results/signatures.md#two-right-base-primes-at-a-shared-odd-exponent) · [Beal.lean](../lean/Beal.lean)
- [Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?](../research/results/abc.md#witt-ratio-polynomial-clearance) · [WittTransport.lean](../lean/WittTransport.lean)

## Supporting lemmas

In [results by question](../research/CLAIMS.md), **Lean (part)** identifies partial verification. Expand the evidence under a statement to find the declaration, its role and the recorded command. [BealComparison](BealComparison.lean) compares theorem statements. OpenAI’s proof is in [the external project](../proofs/BealComparison.md).
