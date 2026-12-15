# What we contributed

We did not prove Beal’s conjecture. The archive preserves several kinds of work. We adapted a vanishing argument to sums containing large powers, classified solutions of some related equations and tested proposed shortcuts. The examples below identify what we used from others, what we derived and which steps still need independent review. We make no claim of priority.

This is xangma’s research archive. Astra and ChatGPT/Codex were used in the research, computations, Lean development and editing. The historical notes include exploratory arguments. For the scope of a claim, start with its [record](CLAIMS.md), check the hypotheses and read the evidence marked as covering the claim. An entry labelled “proved” may rely on reported inputs or on a written argument. Source comparison and priority are separate questions.

## Sums with large power factors

A number can contain a large power even when it is not a power itself. In [Reyssat’s example](../proofs/OrdinaryTest.md#the-application),

$$
2+109\cdot 3^{10}=23^5,
$$

the second term contains a tenth power but also a single factor of 109. Beal’s theorem does not decide how large sums of this kind can get. They fit a broader question in the study of rational $abc$. How does the size of a sum relate to the distinct primes dividing its terms?

**During the Beal search**, we adapted [Alpöge, Anonymous and Claude’s project 11](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html). A [shared Bézout relation](../proofs/AbcVanishing.md) lets five tests use one equation to control denominators. The [resulting bound](../proofs/OrdinaryTest.md#the-application) applies under a restriction on the combined size of the factors. It is still extremely large. The [standalone manuscript](https://github.com/xangma/power-sum-vanishing) gives the argument.

**After OpenAI’s proof**, we used its estimates to study a different restriction. Suppose each of the three terms in a coprime positive sum is a power of exponent at least four times a leftover factor. Let $H$ be the largest term and $R$ the product of the distinct primes in the three leftover factors. Under $R^{33}\le H$, the [written argument](../proofs/SpectralFactors.md) gives $\log H<110$. The earlier change of denominators preserves the prime orders that enter this calculation. Combining the arguments gave no further saving.

**What Lean checks.** The [Witt transport lemma](../proofs/WittTransport.md) handles polynomial denominators. The [spectral arithmetic](../lean/SpectralFactors.lean) and [constants at 2 and 3](../lean/SpectralSmallPrimes.lean) check implications of the local estimates. The full arguments still rely on written steps and external theorems.

## What the descent classified

At $W=71$, checking $(V,Y,Z)=(44059,1107503003,9810)$ in $V^4+WY^2=Z^5$ takes one substitution. The harder question is whether there is another triple. We applied the established method of elliptic Chabauty to restrict a rational slope. The [rank and local calculations](../proofs/QuarticRankThree.md) leave just one slope for each of $W=31$ and $W=71$. With positive variables, even $Z$ and $\gcd(V,WY)=1$, the first gives $(1,1,2)$ and the second gives the triple above.

The middle term in each row has a prime divisor of multiplicity one. Both rows fall outside Beal’s theorem. The [descent sources](DESCENT-SOURCES.md) separate this classification from earlier work on the same family of equations. The [evidence for the list](results/descent.md#primitive-quintic-sums-at-31-and-71) distinguishes the finite checks from the written argument that they exhaust the possibilities.

## What the modular calculations excluded

For $a^{11}+b^{11}=c^p$, start with a nontrivial primitive integer solution and a prime exponent. Could $p$ divide $c$? We used Kraus’s curve and earlier level lowering by Billerey, Chen, Dieulefait and Freitas. The [local calculations and comparison](../proofs/ElevenElevenPCMAndSecondCase.md) lead to an exclusion of that divisibility for every prime, treating the small cases separately. A solution with $p\nmid c$ would escape this exclusion.

The [corresponding argument for exponent 13](../proofs/ThirteenThirteenP.md) gives a weaker answer to that question. It excludes $p\mid c$ for a set of prime exponents of density one. Such a statement can leave infinitely many exceptions. These are examples of how far each method reached before the general proof.

## Candidates worth independent review

| Question | What to check here | Precedent and boundary |
|---|---|---|
| Can all the active vanishing tests share one relation? | [Five tests and one Bézout identity](results/abc.md#shared-bezout-for-rational-vanishing), the order of the prime and coordinate choices, and the [three-factor application](results/abc.md#height-for-three-power-factors). | [Alpöge, Anonymous and Claude, project 11](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) supplies the certificate and vanishing theorem. The local modification starts [at a specified intermediate result](../proofs/AbcVanishing.md#the-point-at-which-to-change-the-proof). Compare [Yao](https://hexagonmath.org/2612.01748v1) and [Pineda Montoya](https://hexagonmath.org/2612.02109v1). |
| What obstructs an ordinary polynomial substitute? | [Exact weighted minimum](results/abc.md#ordinary-test-minimum) and the [mixed orders](results/polynomials.md#mixed-weights-and-transverse-orders). | The normal-form tool is classical. The weighted formula and its application to these particular tests are the parts to compare. This excludes specific tests at specified parameters. |
| Can one numerator survive every base change? | [Witt polynomial transport](results/abc.md#witt-ratio-polynomial-clearance) and its [Lean proof](../lean/WittTransport.lean). | Uses [mathlib’s Witt identities](../proofs/WittTransport.md#scope-and-sources). The general arithmetic of the Witt ring predates this work. The polynomial support check in the application is still written. |
| Which primitive twists admit arbitrary auxiliary variables? | [Quintic list and septic restrictions](DESCENT-SOURCES.md), especially $W=31,71$ at exponent five. | Standard descent, rank and logarithm methods. Check the exact classifications and all computational assumptions. OpenAI’s Beal result only disposes of the three-power subcase. |
| Can one calculation handle both paired descents? | [Common conic and pairing product](results/descent.md#paired-cassels-test-for-septic-traces) and [common local images](results/descent.md#common-local-images-for-the-paired-descent). | The pairing is Cassels’s. The scope of the joint test depends on companion classes. See [descent sources](DESCENT-SOURCES.md). |
| What remains of the spectral estimate outside perfect powers? | [Low orders on the degree-twelve cover](results/abc.md#spectral-loss-for-three-power-factors), the constants at 2 and 3 and the radical of the remaining factors. | **After the Beal proof.** The global estimate, covers, flags and local tests come from [OpenAI](../proofs/SpectralFactors.md#source-and-extension). The extension and comparison here do not establish an independent route to Beal. |

This shortlist is editorial. Every recorded result, refutation and unresolved question has an entry in [the full index](CLAIMS.md). A condition on hypothetical Beal counterexamples is now vacuous. To evaluate it as a separate result one needs a broader domain or an argument of independent interest. For the most direct overlaps see [prior work by route](PRIOR-ART.md) and the [method review](METHODS.md).

## How to trace attribution

* [Sources](SOURCES.md) maps published URLs back to records and files. The record’s evidence field distinguishes inputs, computations and local proofs. The bibliographic links themselves do not certify those proofs.
* [Reading list](READING.md) and the supplementary references below recover additional public mathematical leads from project sessions. A request for a paper is evidence of interest. It cannot establish that the paper was read, used, or the first source of an idea. Search results alone are excluded from the recovered reading list.
* We checked project sessions from both available machines and compared methods with the literature. Text-only mentions, deleted or unindexed sessions, inaccessible papers and unrecorded influences can escape this process. We cannot inspect Astra’s training corpus or infer provenance from a resemblance. A missing citation is a question for review. No claim of priority follows from an unsuccessful search.
* This archive links the external proof projects. Their authors and maintainers retain credit for their results and code. The [MIT checks of Beal](https://math.mit.edu/~drew/beal/index.html) and [rational abc](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html) apply to the identified releases. They do not verify this repository.

## Supplementary reading recovered from the project

These are leads for comparing methods. In particular an earlier reference to a bound should be checked against its errata.

* **Class fields and residues.** [MIT 18.785, Lecture 22 on global class field theory](https://math.mit.edu/classes/18.785/2021fa/LectureNotes22.pdf) and a [cubic residue reference](https://cs.au.dk/~gudmund/Documents/cubicres.pdf) whose original download could not be confirmed in this review.
* **Descent.** [Siksek, explicit Chabauty over number fields](https://arxiv.org/abs/1010.2603), [Fisher, higher descents with rational 2-torsion](https://www.dpmms.cam.ac.uk/~taf1000/papers/higherdesc.pdf), [Swinnerton-Dyer, a method for certain Diophantine equations](https://swc-math.github.io/notes/files/DLSSw-Dyer2.pdf) and [Barrera Salazar, Pacetti and Tornaría on 2-Selmer groups and twists](https://doi.org/10.4310/MRL.2021.v28.n6.a1).
* **Effective bounds.** [Bugeaud on a prime-power difference](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8032.pdf), [Győry’s corrigendum on unit and decomposable form equations](https://doi.org/10.5486/PMD.2020.9043), [Dasgupta on matrices of logarithms](https://msp.org/ent/2023/2-1/ent-v2-n1-p05-p.pdf) and [Calegari, Dimitrov and Tang on arithmetic holonomy](https://arxiv.org/abs/2510.04156).
* **Computational tools.** [Simon’s elliptic curve routines in Sage](https://raw.githubusercontent.com/sagemath/sage/develop/src/sage/ext_data/pari/simon/ell.gp), [Billerey’s xhyper](https://github.com/NicolasBillerey/xhyper), [PARI/GP](https://pari.math.u-bordeaux.fr/), [SageMath](https://www.sagemath.org/), [LMFDB](https://www.lmfdb.org/) and [mathlib](https://github.com/leanprover-community/mathlib4). For versions and specific inputs use each record’s replay command and the [Lean dependency lock](../lake-manifest.json).
