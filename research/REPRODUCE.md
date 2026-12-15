# Checking the archive

[Archive overview](../README.md) · [Full verification instructions](../Results.md#reproduce) · [Record checks](README.md#validate-and-find-records)

For a list of [statements covered in Lean](../lean/README.md), start with the proof files and their hypotheses. For a particular result, expand the evidence below its statement to find the commands recorded for that result.

Run commands from the repository root. The [toolchain](../lean-toolchain) and [dependency lock](../lake-manifest.json) specify the Lean environment. With Lean and Lake installed, a small first check is

```sh
lake exe cache get
lake build BealComparison
```

[BealComparison](../lean/BealComparison.lean) checks that the statement of the external theorem matches the goal here. It does not replay OpenAI’s proof. To check the local formalizations of the later work, run

```sh
lake build WittTransport SpectralFactors SpectralSmallPrimes
```

[Witt transport](../proofs/WittTransport.md) covers the polynomial lemma. The [spectral argument](../proofs/SpectralFactors.md) identifies which parts of the argument are assumed by the Lean arithmetic. Use `lake build` for all default targets. Written arguments and separate computations need their own checks.

## Other examples

PARI/GP checks the incompatible local multipliers at 3 and 9157. Lean checks the supporting identities for the pairing, coefficients and division fields. The Galois arguments have written proofs. The other commands reproduce the height, radical and cubic calculations. [Pairing certificate and scope](../Results.md#prime-divisors-excluded-from-the-designated-base) · [Division-field certificates](../Results.md#the-intersection-of-the-frey-division-fields) · [Cohn verification](../proofs/CohnHeight.md#exact-checks-and-scope)

```sh
python3 -B scripts/verify_cohn_height.py
python3 -B scripts/verify_power_radicals.py
python3 -B scripts/verify_cubic_halving.py
python3 -B scripts/verify_fixed_cube_product.py
gp -q -f scripts/verify_marked_conductor.gp
gp -q -f scripts/verify_witness_frobenius.gp
lake env lean lean/Beal.lean
lake env lean lean/ThreePowers.lean
```

The verification guide gives all commands and records what each one checks. [Lean and PARI/GP](../Results.md#lean-and-parigp) · [Python certificates](../Results.md#integer-certificates) · [Fixed-exponent calculations](../Results.md#fixed-exponent-calculations) · [Bounded search](../Results.md#bounded-search)
