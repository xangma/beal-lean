# Fixed exponent patterns

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A signature lists the three exponents in the order used in that equation. Several notes allow signs or a coefficient. A second-case result concerns divisibility by the exponent prime and need not exclude every solution. Keep the exceptional primes and density statements separate.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [For X⁵+Y³=Z^p with 30∤Z and p∉P, do p∤Z (all-prime in Class (Z) and density 3/8 overall; density 1 across all primes), density-1 exclusion of p|XYZ for both non-CM ghosts, and all-prime p∤Y on density 7/8 in Class (Z) hold?](#second-case-exclusions-for-3-5-p) · proved
- [For X⁵+Y³=Z^p, what does 30 ∣ Z force, and when do the restrictions in classes (S) and (Z) apply?](#three-five-p-class-e-s-z-exclusions) · proved
- [For Beal signature (3,4,p) (A⁴+b³=c^p, p≥11), do refined symplectic constraints eliminate X⁻&#95;{96a1}(p) and X⁻&#95;{864c1}(p), and do nodal/good-reduction sign-pinning, mod-2/Sturm B=288 congruences, and Open-Image Chebotarev yield all-prime second-case exclusions (density 3/8 for p|c, p=13, 1093, and density 1 on the 25 non-CM cells)?](#three-four-p-symplectic-and-second-case-exclusions) · proved
- [Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4|ab and eliminate level 400 (including 400d) for all primes p≥7?](#four-divides-ab-for-five-five-p) · proved
- [For a⁷+b⁷=c^p, does 7∤c ⇔ 4|ab hold for all exponents, does p∤H&#95;7(a,b) hold for all primes, and do the cross-branch second cases fail on density 1?](#local-dichotomy-and-second-case-for-seven-seven-p) · proved
- [Combining BCDF Vol. II Theorem 1.2 with our (7,7,p) local dichotomy, do 4|ab and density-1 exclusion of p|c hold unconditionally for a⁷+b⁷=c^n?](#unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p) · proved
- [Using Kraus's hyperelliptic Jacobian J&#95;7(a,b), does p∤c hold unconditionally for every prime p≥2 in a⁷+b⁷=c^p?](#all-prime-p-nmid-c-for-7-7-p) · proved
- [For a¹¹+b¹¹=c^n, does twisting the Type-2 Freitas curve E&#95;{(a,b)}^{(1,2,4)} by -11ε₄ over ℚ(ζ₁₁)^+ prove 4|ab unconditionally for all exponents n≥2?](#four-divides-ab-for-11-11-n) · proved
- [For a¹¹+b¹¹=c^p, when does the representation reduce to a CM twist, and can the prime p divide c?](#eleven-eleven-p-cm-reduction-and-all-prime-second-case) · proved
- [For a¹³+b¹³=cⁿ, what follows for every n, for a prime divisor p of n, and for the second case when n=p?](#four-divides-ab-and-second-case-for-13-13-p) · proved
- [For a^{19}+b^{19}=dc^p (p≥5, p≠19, no prime ℓ≡1 mod 19 dividing d) and Beal signature (19,19,n) (n≥2), does v₂(ab)≠1 hold unconditionally?](#nineteen-nineteen-n-two-adic-exclusion) · proved
- [For what prime densities is the second case p|ab of a²+b³=c^p excluded?](#second-case-density-for-2-3-p-and-3-4-p) · proved
- [Does the second case p|ab of a³+b³=c^p fail on a density-one set of primes?](#second-case-density-one-for-two-cubes) · proved
- [Does the full second case p|abc fail on density 1 for a³+b³=c^p and density 1 (for p|c) for a²+b³=c^p?](#full-second-case-density-for-two-cubes-and-2-3-p) · proved
- [What prime divisor congruence is forced when an odd prime divides both left exponents?](#two-right-base-primes-at-a-shared-odd-exponent) · proved

## Statements and arguments

<a name="second-case-exclusions-for-3-5-p"></a>

### For X⁵+Y³=Z^p with 30∤Z and p∉P, do p∤Z (all-prime in Class (Z) and density 3/8 overall; density 1 across all primes), density-1 exclusion of p|XYZ for both non-CM ghosts, and all-prime p∤Y on density 7/8 in Class (Z) hold?

- **Setting** · Consider nontrivial primitive integer solutions (X,Y,Z) (XYZ≠0, gcd(X,Y,Z)=1) to X⁵+Y³=Z^p (covering all positive orderings of Beal signature (3,5,p) since 3,5,p are odd) with 30∤Z (equivalently 2∤Z, 3∤Z, or 5∤Z) and prime p outside P={2,3,5,7,11,13,19,29,31,41,61,71,79,89,101,109}, at unrestricted height and prime support away from p.
- **Input** · Golfieri Madriaga–Pacetti (arXiv:2412.08804v2, Theorem 6.3) prove unconditional modularity over K=ℚ(√5) of the rank-2 hypergeometric motive attached to t=-X⁵/Y³. Pacetti–Villagra Torcomian (arXiv:2512.17845v1, Theorems 2.1, 7.4, 7.8, A, and Lemma 7.2) realize it via the genus-2 Frey curve C&#95;{X,Y}: V²=U⁶+10XU³+12YU+5X², establish toric reduction above primes ℓ|Z (ℓ∤15) and level lowering to S₂(Γ₀(3^{ε₃}(√5)^{ε₅})) (ε₃,ε₅∈{2,3}), and eliminate all non-CM, non-ghost Hilbert newforms for p∉P, leaving only CM forms (by ℚ(ζ₅) or K(√-3)) and the two non-CM ghost curves C&#95;{1,2} (s=-1/8) and C&#95;{-3,6} (s=9/8). [arxiv.org](<https://arxiv.org/abs/2512.17845>)
- **Input** · Jaswal (doi:10.5281/zenodo.23149237, Propositions 2.2, 6.4, 6.6; Lemmas 2.5, 5.17, 5.19, 6.11, 6.12, 6.19; Theorems 2(b), 3(a), 6.20, 6.23) proves unconditional irreducibility of J&#95;t&#91;p&#93; for every p≥7 whenever 30∤Z, eliminates 3∤XYZ for p∉P, reduces the surviving irreducible classes for p∉P to Class (T) (30|Y, g∈{g&#95;∞,g&#95;∞^σ}), Class (Z) (6|X, J&#95;{0,1} or J&#95;{0,27} where C&#95;{0,c}: V²=U⁶+12cU), and Class (S) (6|Y, 5∤XYZ, J&#95;t&#91;p&#93;≃J&#95;s&#91;p&#93; for s∈{-1/8,9/8}, excluded for p≡19,29,31,41 mod 60), and identifies J&#95;t&#91;√5&#93;≃E&#95;3^+(t)&#91;5&#93;⊗χ₀ over ℚ with E&#95;3^+(-1/8), E&#95;3^+(9/8) in CM isogeny class 27a. [doi.org](<https://doi.org/10.5281/zenodo.23149237>)
- **Input** · Lombardo (J. Algebra 460, 2016, Theorem 1.4; extending Ribet 1975/1985 and Momose 1981) gives mod-ℓ surjectivity onto Δ&#95;ℓ={(g₁,g₂)∈GL₂(𝔽&#95;ℓ)² : det g₁=det g₂} for all sufficiently large split primes ℓ on an abelian surface A/K with End&#95;{K̄}(A)⊗ℚ=End&#95;K(A)⊗ℚ=K. Raynaud (Bull. SMF 102, 1974, Corollary 3.3.6) extends generic p-torsion isomorphisms to finite flat group schemes over unramified DVRs (e=1&lt;p-1), and Tate (Invent. Math. 2, 1966, Theorem 1(c)) classifies isogeny over 𝔽&#95;p by Weil polynomials. [arxiv.org](<https://arxiv.org/abs/1505.05288>)

**Conclusion under these assumptions**

For X⁵+Y³=Z^p with 30∤Z and p∉P (unconditional on Darmon's Large Image Conjecture, GRH, and abc): (A1) in Class (Z) (6|X) and Class (T) (30|Y), p∤Z for every prime p∉P (zero exceptions); (A2) in Class (S) (non-CM ghosts J&#95;{-1/8}, J&#95;{9/8}), p∤Z for every prime p∉P with p≡11,19,29,31,41,59 mod 60 (natural density 3/8, zero exceptions) and on a set of natural density 1 across all split and inert primes (so p∤Z holds on natural density 1 overall whenever 30∤Z, and unconditionally for all p∉P in those 6 classes mod 60); (B1) both non-CM ghosts J&#95;{-1/8}, J&#95;{9/8} are excluded on natural density 1 of all primes across the entire second case p|XYZ (with all-prime exclusion of p|X on p≡11,19,29,31,41 mod 60); and (B2) in Class (Z), p∤Y for every prime p∉P with p≢-1 mod 15 (natural density 7/8, zero exceptions). Consequently, on natural density 7/8 of primes (and density 1 for p|Z), every second-case solution with 30∤Z satisfies p∤Z, p|X ⇒ 6|X (Class (Z)), and p|Y ⇒ 30|Y (Class (T)).

**Argument**

At p|Z, scaling by h=-X²/Y reduces C&#95;{X,Y} mod p to V²=(U²+U-1)²(U²-2U+5) with conjugate branch squareclasses 3(2-u), 3(2-u') of product 45=3²·5. For split p≡1,4 mod 5, 45∈𝔽&#95;p^{×2} gives a common toric eigenvalue ε∈{±1} on both RM factors; conjugating the G&#95;K-isomorphism by τ∈G&#95;ℚ&#92;G&#95;K matches both factors over G&#95;{ℚ&#95;p}, so Raynaud (e=1&lt;p-1) and the Weil bound force exact equality a&#95;{q₁}(J&#95;&#42;)=ε∈{±1}. For inert p≡2,3 mod 5, N(3(2-u))=45 is a nonsquare in 𝔽&#95;p^×, forcing both nodes nonsplit and a&#95;{(p)}(J&#95;&#42;)∈{-1,p-1,-p-1,2p-1}. In Class (Z), p≢1 mod 5 is supersingular (Raynaud contradiction), while p≡1 mod 5 is excluded universally by the ℚ-rational order-5 point P=&#91;∞&#95;+-∞&#95;-&#93;∈J&#95;{0,c}(ℚ)&#91;1-ζ₅&#93; (div((V-U³)²/U)=5(∞&#95;+-∞&#95;-)) forcing a&#95;{q₁}(J&#95;{0,c})≡1+p≡2≢±1 mod √5. In Class (S), mod-√5 congruence J&#95;s&#91;√5&#93;≃E&#95;3^+(s)&#91;5&#93;⊗χ₀ to CM 27a curves (j=-12288000 and j=0) forces a&#95;{q₁}(J&#95;s)≡0 mod √5 for all split p≡2 mod 3, ruling out p|Z for all p≡11,59 mod 60 and p|X for all p≡11,41 mod 60 (0≢2 mod √5). Two-prime Frobenius norms at p∈{19,31} (J&#95;{-1/8}: N(Δ)=4409, 4²·869) and p∈{19,61} (J&#95;{9/8}: N(Δ)=4²·229, 53069) with α₁₉²∉ℤ certify End&#95;{ℚ̄}(J&#95;s)⊗ℚ=K with no inner twists; Lombardo's Theorem 1.4 and coset-conditioned wreath-product Chebotarev (bounds 2/(ℓ-1)² split and 5/(ℓ-1) inert for p|Z; 10/(ℓ-1)² split and 27/(ℓ-1) inert for p|XY against solvable CM fields) give density-1 exclusion across p|XYZ. Finally, for Class (Z) with p|Y, universal Cartier–Manin (p-rank, a-number) matching over 𝔽&#95;p eliminates p≡2,4,7,8,11,13 mod 15 and split-RM exact trace equality plus Tate's isogeny theorem (ℚ(ζ₅)⊄M₂(ℚ(√-15))) eliminates p≡1 mod 15.

**Why it mattered in the search**

Extends the repo's multiplicative-at-p torsion splitting, good-reduction trace matching, Cartier–Manin / Tate isogeny comparison, and wreath-product Chebotarev methods from equal-exponent signatures and the 15|Y subcase of (3,5,p) to the entire irreducible (30∤Z) second case of the three-distinct-exponent Beal signature (3,5,p), advancing both Pacetti–Villagra Torcomian (2025) and Jaswal (2026) without Darmon's Large Image Conjecture.

**What this argument left unresolved**

The reducible branch 30|Z (Class (E)), the 16 exceptional primes in P, the first case p∤XYZ, the trivial-axis second cases (p|X in Class (Z) and p|Y in Class (T)), the cross-axis class p≡-1 mod 15 (p|Y in Class (Z) and p|X in Class (T)), and the natural-density-0 set of ghost collision primes remain open.

**Sources cited in the record** · [S034](../sources/s001.md#s034) [S070](../sources/s001.md#s070) [S078](../sources/s076.md#s078) [S251](../sources/s226.md#s251) [S324](../sources/s301.md#s324) [S337](../sources/s301.md#s337)

[Catalogue entry](../../research/catalogue/part-05.md#second-case-exclusions-for-3-5-p-away-from-30-dividing-z) · [Related note](../../proofs/ThreeFivePSecondCase.md) · [Lean (supporting steps)](../../lean/ThreeFivePSecondCase.lean) · [Computation (supporting steps)](../../scripts/verify_three_five_p_second_case.py) · [Source record (JSON)](../records/second-case-exclusions-for-3-5-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreeFivePSecondCase.md](../../proofs/ThreeFivePSecondCase.md) — Complete proof of Theorems A and B for X⁵+Y³=Z^p with 30∤Z and p∉P: split-RM trace pinning and forced inert toric sign, all-prime Class (Z) exclusion of p|Z, all-prime 27a mod-√5 exclusion on p≡11,59 mod 60 (and p|X on 11,41 mod 60), 2-prime endomorphism certification and Lombardo–Chebotarev density-1 exclusion of Class (S) across p|XYZ, and Cartier–Manin + Tate isogeny exclusion of p|Y in Class (Z) for all p≢-1 mod 15.
- **Computation · support** · [verify_three_five_p_second_case.py](../../scripts/verify_three_five_p_second_case.py) — Verifies nodal factorization, branch norm 45, j=-12288000 and j=0, 10/10 order-5 divisibility and trace ≡2 mod √5, 0/78 mod-√5 mismatches (42/42 zeros at p≡11,29,41,59 mod 60), 2-prime End=ℚ(√5) norms, 0/325 split collisions (all 7 |s₁|=2 candidates fail Hasse–Witt det≡1), 0/24 inert collisions (a&#95;{(p)}≢-1,0,+1 mod p), exact Cartier–Manin (p-rank, a) table across all 8 classes mod 15, and exact GL₂ fiber max ℓ²+ℓ.
  - Exact nodal polynomial and E&#95;3^+(s) invariants; all 10 primes p≡1 mod 5 in &#91;11,200&#93; for J&#95;{0,1}, J&#95;{0,27}; all 78 split primes in &#91;7,1000&#93; for mod-√5 congruence with 27a1; exact traces at p∈{19,31,61}; all 325 split primes in &#91;17,5000&#93; and all 24 inert primes in &#91;17,250&#93; for J&#95;{-1/8}, J&#95;{9/8}; all 22 primes in &#91;7,100&#93; (all 8 classes mod 15) for Cartier–Manin invariants; and GL₂(𝔽&#95;ℓ) fiber counts for ℓ∈{7,11}.
- **Lean · support** · [ThreeFivePSecondCase.lean](../../lean/ThreeFivePSecondCase.lean) `Beal.ThreeFivePSecondCase.nodal_factorization_and_branch_norm` — Formally proves nodal&#95;factorization&#95;and&#95;branch&#95;norm, order&#95;five&#95;divisor&#95;identity, order&#95;five&#95;trace&#95;ne&#95;pm&#95;one, ghost&#95;mod5&#95;cm&#95;j&#95;invariants, ghost&#95;endomorphism&#95;discriminants, j0&#95;cartier&#95;manin&#95;pattern, and wreath&#95;chebotarev&#95;density&#95;bounds with standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2412.08804>) — Golfieri Madriaga–Pacetti (arXiv:2412.08804v2), Theorem 6.3 (unconditional modularity of the (3,5,p) hypergeometric motive over ℚ(√5)).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2512.17845>) — Pacetti–Villagra Torcomian (arXiv:2512.17845v1), §7.1 Frey curve, Lemma 7.2, Theorems 2.1, 7.4, 7.8, and A (level lowering and Magma elimination outside P).
- **Reference** · [doi.org](<https://doi.org/10.5281/zenodo.23149237>) — Jaswal (2026), Propositions 2.2, 6.4, 6.6, Lemmas 2.5, 5.17, 5.19, 6.11, 6.12, 6.19, Theorems 2(b), 3(a), 6.20, 6.23 (irreducibility away from 30|Z, exact CM/ghost survivor classification, and mod-√5 congruence to 27a).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1505.05288>) — Lombardo (J. Algebra 460, 2016), Theorem 1.4 (mod-ℓ open image surjectivity onto Δ&#95;ℓ for Type I RM abelian surfaces with all endomorphisms defined over K).
- **Reference** · [doi.org](<https://doi.org/10.24033/bsmf.1779>) — Raynaud (Bull. Soc. Math. France 102, 1974), Corollary 3.3.6 (uniqueness of finite flat group scheme extensions over unramified DVRs with e&lt;p-1).
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01404549>) — Tate (Invent. Math. 2, 1966), Theorem 1(c) (isogeny over finite fields determined by Weil polynomials).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_three_five_p_second_case.py
lake env lean lean/ThreeFivePSecondCase.lean
```

</details>

**Extends**

- [What does the level-135 branch force on the quintic base?](modular.md#level-135-quintic-base-restrictions)

**See also**

- [For a¹³+b¹³=cⁿ, what follows for every n, for a prime divisor p of n, and for the second case when n=p?](signatures.md#four-divides-ab-and-second-case-for-13-13-p)

<a name="three-five-p-class-e-s-z-exclusions"></a>

### For X⁵+Y³=Z^p, what does 30 ∣ Z force, and when do the restrictions in classes (S) and (Z) apply?

- **Setting** · Consider nontrivial primitive integer solutions (X,Y,Z) (XYZ≠0, gcd(X,Y,Z)=1) to X⁵+Y³=Z^p (arbitrary sign, covering all orderings of Beal signature (3,5,p) since 3,5,p are odd), with p≥11 prime for Theorem 1 (30|Z) and p∉P={2,3,5,7,11,13,19,29,31,41,61,71,79,89,101,109} for Theorems 2, 3, and Corollary 1 (without assuming 30∤Z in Corollary 1).
- **Input** · Golfieri Madriaga–Pacetti (arXiv:2412.08804v2, Theorem 6.3) and Pacetti–Villagra Torcomian (arXiv:2512.17845v1, §7 eq. (40), Prop. 3.2, §7.1, Prop. 7.4, Thms. 2.1, 7.8, A) supply unconditional modularity of the Frey Jacobian J&#95;t over K=ℚ(√5) and level lowering to (45) outside P (with LMFDB completeness on level |(45) giving |a&#95;{(2)}(g)|≤4). Jaswal (doi:10.5281/zenodo.23149237, Prop. 6.4, Lemmas 5.17, 5.19, Thm. 3(a)) and DDMM (Math. Ann. 2021, Thms. 5.1 &amp; 9.3, via EvenRightBase.md) supply the four-class decomposition {(E), (T), (Z), (S)} outside P, the quadratic character θ₁₅ cutting out ℚ(ζ₁₅)^+/K on Class (E), and J&#95;s&#91;√5&#93;≃E&#95;3^+(s)&#91;5&#93;⊗χ₀ with E&#95;3^+(s) in 27a. Raynaud (1974, Cor. 3.3.6, Thm. 3.4.3, Cor. 3.4.4), Tate (1966, Thms. 1(c), 2(a)), and BCDF Lemma 6.9 supply group-scheme prolongations and finite-field isogeny classification. [arxiv.org](<https://arxiv.org/abs/2512.17845>)

**Conclusion under these assumptions**

The argument does not assume GRH, abc or Darmon’s large image conjecture. (Thm 1, Class (E)) If 30|Z and p≥11 is prime (zero exceptions, including P&#95;{≥11}), then p∤XY. (Thm 2, Class (S)) For p∉P in the 10 classes {11,17,19,23,29,31,41,47,49,53} mod 60 (density 5/8) and on the Chebotarev subset 5|a&#95;p(27a1) inside {7,13,37,43} mod 60 (relative density 1/3, additional 1/12; total density 17/24), p∤X in Class (S). (Thm 3, Class (Z)) For p∉P in Class (Z): (1) no prime ℓ≡7,13 mod 15 divides Y; if (15/p)=-1 then every ℓ|Y splits mod 5 (Y≡±1 mod 5); if p≡2,3 mod 5 then no ℓ≡11 mod 15 divides Y; if p≡4 mod 5 then every ℓ|Y with ℓ≡11 mod 15 satisfies (-ℓ/p)=-1; (2) every prime ℓ|Z with ℓ≡4 mod 5 satisfies ℓ≡-1 mod 10p, and ℓ≡2,3 mod 5 satisfies ℓ²≡-1 mod p (excluded when p≡3 mod 4, giving Z≡±1 mod 5); for p≢1 mod 5, every ℓ|Z satisfies ℓ⁴≡1 mod 10p (and Z≡±1 mod 10p with Z^p≡±1 mod 10p² when additionally p≡3 mod 4). (Corollary 1) Without any 30-divisibility hypothesis, p|X forces Class (Z) (6|X, gcd(Z,30)=1, 5∤Y) on the 9 full classes {11,17,19,23,31,41,47,49,53} mod 60 plus 5|a&#95;p(27a1) on {7,13,37,43} mod 60 (density 31/48); p|Z forces Class (E) on density 1 (all p∉P in {11,19,29,31,41,59} mod 60); and on natural density 7/8, p|XYZ forces p|X⇒6|X, p|Y⇒30|Y, p|Z⇒30|Z.

**Argument**

For Class (E) (30|Z, p|XY, p≥11): multiplicative reduction at (2) forces a&#95;{(2)}(g)≡±5 mod p on any irreducible level-|(45) newform g, contradicting |a&#95;{(2)}(g)|≤4 across all 22 LMFDB orbits and proving reducibility ρ̄&#95;{t,p}^{ss}≃θ₁₅⊕θ₁₅χ̄&#95;p via Raynaud (1974, Thm. 3.4.3 / Cor. 3.4.4) and artin reciprocity on φ²; Raynaud ordinarity + Weil bound/order-5 divisor exclude p|X, while ℚ(√-15)-CM decomposition of C&#95;{∞,X}, Tate/Dieudonné invariants, order-3 point &#91;∞&#95;+-∞&#95;-&#93;, and parity mod 8 of a&#95;p²+15b²=4p/4p² exclude p|Y for all p≥11. For Class (S) (p|X, p∉P): J&#95;s inherits p-rank 0 from J&#95;{0,Y}; at p≡49 mod 60, Weil bound forces α=0⇒5|a&#95;p(27a1) contradicting a&#95;p²+3b²=4p mod 5; at p≡2,3 mod 5 inert, a(J&#95;s)=1 + Tate Thm. 2(a) forces a&#95;{(p)}∈{0,±p} whereas 5|a&#95;p(27a1) gives a&#95;{(p)}≡±2p mod 5. For Class (Z), Frobenius comparison against J&#95;{0,c} at ℓ≠p (where J&#95;t mod ℓ≅J&#95;{∞,X} when ℓ|Y splits into supersingular/ordinary ℚ(√-15)-CM components, while ℓ|Z is toric of eigenvalues {ε,εq}) yields the congruence and Legendre laws on Y and Z.

**Attribution and scope**

The Frey family and modularity inputs are external. The new calculations within this project concern the exceptional branch at 30 and refinements of Jaswal’s classes. The total count of ten classes includes earlier cases. The [proof introduction](../../proofs/ThreeFivePExtended.md) separates them.

**Why it mattered in the search**

Closes the reducible Class (E) branch away from p|Z for all p≥11, expands Class (S) p∤X from 5/16 to 17/24 (and removes the 30∤Z hypothesis for p|X⇒Class (Z) on density 31/48), and sharpens prime-divisor structure on Y and Z in Class (Z), directly extending second-case-exclusions-for-3-5-p.

**What this argument left unresolved**

p|Z in Class (E) (e.g. matching trivial (1,-1,0) via θ₁₅), trivial-axis second cases (p|X in Class (Z) and p|Y in Class (T)), p≡-1 mod 15 in Class (Z) (p|Y) and Class (T) (p|X), p|X in Class (S) when p≡1,7,13,37,43,59 mod 60 without 5|a&#95;p(27a1), the 16 exceptional primes P, and the first case p∤XYZ remain open.

**Sources cited in the record** · [S078](../sources/s076.md#s078) [S337](../sources/s301.md#s337)

[Catalogue entry](../../research/catalogue/part-01.md#class-e-class-s-and-class-z-exclusions-for-3-5-p) · [Related note](../../proofs/ThreeFivePExtended.md) · [Lean (supporting steps)](../../lean/ThreeFivePExtended.lean) · [Computation (supporting steps)](../../scripts/verify_three_five_p_extended.py) · [Source record (JSON)](../records/three-five-p-class-e-s-z-exclusions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreeFivePExtended.md](../../proofs/ThreeFivePExtended.md) — Complete proof of Theorems 1–3 and Corollary 1 for Beal signature (3,5,p).
- **Computation · support** · [verify_three_five_p_extended.py](../../scripts/verify_three_five_p_extended.py) — Zero anomalies or violations across all tested primes and residue classes (elapsed 4615 ms).
  - Pure-stdlib zero-float verification across all 13 primes ℓ≡11 mod 15 in &#91;11,500&#93;, 92 primes 7≤ℓ≤500 (including (19,379), (23,229), (19,4751)), all 9588 primes in &#91;11,100000&#93; for 31/48 and 17/24 densities, all 73 primes p≡49 mod 60 in &#91;11,10000&#93;, J&#95;s point counts on &#91;11,300&#93;, and Cartier–Manin / Dieudonné / order-5 checks across residue classes mod 15.
- **Lean · support** · [ThreeFivePExtended.lean](../../lean/ThreeFivePExtended.lean) `Beal.ThreeFivePExtended.lmfdb_45_cutoff_for_class_E` — Formally certifies count&#95;units60 (16), lmfdb&#95;45&#95;cutoff&#95;for&#95;class&#95;E, class&#95;E&#95;order5&#95;nonzero, class&#95;S&#95;49mod60&#95;contradiction, mod60&#95;density&#95;partitions, sign&#95;lift&#95;mod10&#95;and&#95;p2, and supersingular&#95;sextic&#95;counts&#95;11mod15 with zero sorry and standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2512.17845>) — Pacetti–Villagra Torcomian (arXiv:2512.17845v1), §7 eq. (40), Prop. 3.2, Prop. 7.4, Thms. 2.1, 7.8, A.
- **Reference** · [doi.org](<https://doi.org/10.5281/zenodo.23149237>) — Jaswal (2026), Prop. 6.4, Lemmas 5.17, 5.19, Thm. 3(a).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_three_five_p_extended.py
lake env lean lean/ThreeFivePExtended.lean
```

</details>

**Extends**

- [For X⁵+Y³=Z^p with 30∤Z and p∉P, do p∤Z (all-prime in Class (Z) and density 3/8 overall; density 1 across all primes), density-1 exclusion of p|XYZ for both non-CM ghosts, and all-prime p∤Y on density 7/8 in Class (Z) hold?](signatures.md#second-case-exclusions-for-3-5-p)

<a name="three-four-p-symplectic-and-second-case-exclusions"></a>

### For Beal signature (3,4,p) (A⁴+b³=c^p, p≥11), do refined symplectic constraints eliminate X⁻&#95;{96a1}(p) and X⁻&#95;{864c1}(p), and do nodal/good-reduction sign-pinning, mod-2/Sturm B=288 congruences, and Open-Image Chebotarev yield all-prime second-case exclusions (density 3/8 for p|c, p=13, 1093, and density 1 on the 25 non-CM cells)?

- **Setting** · Consider any rational prime p≥11 (p≥13 for CM bounds and 2|c, p|A; p≥17 for good-reduction trace equality at p|ab) and any nontrivial primitive integer solution (A,b,c)∈ℤ³ (Abc≠0, gcd(A,b,c)=1) to A⁴+b³=c^p, setting a:=A² (covering every positive placement of Beal signature (3,4,p)).
- **Input** · Freitas–Naskręcki–Stoll (Compos. Math. 156, 2020; arXiv:1703.05058, Lemma 2.3, Prop. 2.4, Thm. 3.1, Tables 1–3, Cor. 3.2, Thm. 4.1, Thms. 4.6–4.7, Thm. 5.1, Lems. 5.2–5.3, Table 4, Lem. 6.1, Lems. 8.1–8.2) establish irreducibility and level lowering of E&#95;{(a,b,c)}^{(d)}&#91;p&#93; to E'&#91;p&#93; for E'∈{27a1, 54a1, 96a1, 288a1, 864a1, 864b1, 864c1}, 2-adic and 3-adic classification, and CM bounds away from GRH. Freitas–Kraus (Mem. AMS 1361, 2022; arXiv:1607.01218, Thms. 9 &amp; 11, Tables 3–4), Freitas–Mocanu–Sánchez-Rodríguez (arXiv:2512.10781v1, Thms. 1.1–1.2, for the 12+12 finite primes of Thm A(4) only), Serre (1972, Props. 11–13, §1.12, Open Image Theorem), and Sturm (LNM 1240, 1987, Thm. 1) supply H₈/Dic₁₂ symplectic criteria, local point exclusions, Tate/ordinary reduction matching, GL₂(𝔽&#95;ℓ) surjectivity, and weight-2 Sturm congruence. [arxiv.org](<https://arxiv.org/abs/1703.05058>)

**Conclusion under these assumptions**

Unconditionally on GRH, abc, and Darmon's Large Image Conjecture: (Thm A) for A⁴+b³=c^p (p≥11 prime, Abc≠0, gcd(A,b,c)=1), E&#95;{(A²,b,c)}^{(d)} never gives a rational point on X⁻&#95;{96a1}(p) or X⁻&#95;{864c1}(p) (eliminating 3|c on p≡13,17,19,23 mod 24, forcing d=+6, b≡2 mod 24, A≡±1 mod 9 when 3|c, and forcing gcd(c,6)=1 for p≥13, p≡13 mod 24); explicit 288a1 classes fail on p≥13, p≡1 mod 4 and never satisfy 2|c or p|c; b≡-1 mod 3 fails on p≡13,17 mod 24 (1 mod 4 if 2|A); 2|c implies 54a1 (b≡7 mod 24) and 4|b implies 27a1 (24|b); and forced anti-symplectic pairs exclude explicit 864a1, 864b1 cells on p≡11,13 mod 24 and 12+12 primes mod 24. (Thm B) For p|c, a&#95;p(E')=(-3d/p)∈{±1}, unconditionally excluding 2p|c and 3p|c for all p≥11, excluding p|c across all p≥11 with p≡11,17,23 mod 24 (density 3/8, using parity sf(Δ) and Sturm B=288 a&#95;p(864a1)≡a&#95;p(288a1)=0 mod 3 on 3 mod 4), and excluding 1208/1225 primes in &#91;11,10000&#93;; for p|b (p≥17, p≡1 mod 3), a&#95;p(E')≡-(-2d/p) mod 3 + Sturm B=288 on 864a1, 864b1 exclude p|b with 2|A or b≡-2 mod 8 on all p≡7 mod 12 (density 1/4) and 292/328 primes in &#91;17,5000&#93;; for 2|c, 54a1's 3-torsion (1,4) + j=1728 Z&#91;i&#93; Frobenius exclude p|A on all p≥13 in {5,7,13,17,19} mod 24 (density 5/8) and p|Abc on 7,13 mod 24; p=13 and p=1093 have no second-case solutions; and among the 72 locally consistent cells mod (36,24) (11×11=121→99→72=25+2+20+25), p|Abc fails on density 1 in all 25 strictly non-CM cells (6 explicit regimes) and p|bc (away from 24|b) / p|Ac (away from 20 288a1 cells) fail on density 3/4.

**Argument**

Prune a=A² mod 4, 8, 9, 24 (121→99→72 cells) and classify twist-conductor preservation on {54a1, 96a1, 864a1, 864b1, 864c1} via Tate's algorithm and Freitas–Kraus H₈/Dic₁₂ tables (proving i₂=5 belongs to Case (a) for both E^{(d)} and 96a1/864c1, with d=+6 unique at (5,1)). At p|c, nodal slope 3x₀≡(-3d)(b/A)² mod p + Serre §1.12/Prop. 13 pin a&#95;p(E')=(-3d/p)∈{±1}, eliminating 54a1 via (1,4)∈54a1&#91;3&#93;, 864b1/864c1 via sf(Δ)=-3 on 5,11,17,23 mod 24, and 864a1 via sf(Δ)=-6 (17,23 mod 24) and Sturm B=288 mod-3 congruence with 288a1 (11 mod 24). At p|b (p≥17, p≡1 mod 3), y²=x³-2A²d³ gives a&#95;p≡-(-2d/p) mod 3 while Sturm B=288 forces a&#95;p(864a1)≡a&#95;p(864b1)≡0 mod 3 on p≡3 mod 4. At 2|c, p|A, j=1728 and p=u²+v²≡2 mod 3⇒3∤uv contradict a&#95;p(54a1)≡0 mod 3. Exact trace comparisons at p=13, 1093 eliminate all three 864&#42; curves across Abc. Finally, Serre's Open Image Theorem at infinitely many primes ℓ&#95;i≡±1 mod 12 (≥23) bounds |S&#95;{ℓ&#95;i}|/|GL₂(𝔽&#95;{ℓ&#95;i})|≤5/8&lt;1, driving exceptional non-CM primes to natural density 0.

**Attribution and scope**

The starting equation with exponents 2, 3 and p and the symplectic criteria come from earlier work. The specialization in this archive uses the extra square condition on the first base. See the [modular comparisons](../PRIOR-ART.md#modular-routes).

**Why it mattered in the search**

Specializes FNS (2020) and FMS (2025) from general (2,3,p) to Beal signature (3,4,p) via a=A² pruning (i₂≠3, i₃∉{3,4}, 72 cells = 25 impossible + 2 CM-27a1 + 20 CM-288a1 + 25 non-CM), upgrades symplectic/sign-pinning to all-prime exclusions (density 3/8 for p|c, 2p|c, 3p|c, 2|c∧p|A, 7 mod 12 for p|b), closes p=13 and p=1093 completely in the second case, and obtains natural density 1 across all 25 non-CM cells via Open Image + Chebotarev.

**What this argument left unresolved**

The first case p∤Abc away from the symplectic exclusions of Theorem A (notably the 25 non-CM cells on p≡1,5,7,11,19,23 mod 24 where X⁺&#95;{864&#42;}(p)(ℚ) may have rational points), the 17 surviving primes ≤10000 for p|c (and 36 primes ≤5000 for p|b), the density-0 Open-Image collision set ℰ, and p=11 CM bounds for 27a1/288a1 (without GRH) remain open.

**Sources cited in the record** · [S040](../sources/s001.md#s040) [S041](../sources/s001.md#s041) [S077](../sources/s076.md#s077)

[Catalogue entry](../../research/catalogue/part-01.md#symplectic-sturm-and-second-case-exclusions-for-3-4-p) · [Related note](../../proofs/ThreeFourPSymplecticSecondCase.md) · [Lean (supporting steps)](../../lean/ThreeFourPSymplecticSecondCase.lean) · [Computation (supporting steps)](../../scripts/verify_three_four_p_symplectic_second_case.py) · [Source record (JSON)](../records/three-four-p-symplectic-and-second-case-exclusions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreeFourPSymplecticSecondCase.md](../../proofs/ThreeFourPSymplecticSecondCase.md) — Complete unconditional proof of Theorems A(1–4) and B(1–5) for A⁴+b³=c^p (p≥11).
- **Computation · support** · [verify_three_four_p_symplectic_second_case.py](../../scripts/verify_three_four_p_symplectic_second_case.py) — All 7 suites pass with zero anomalies and zero floating-point operations.
  - Pure-stdlib zero-float (and zero AST Div) verification: all (A mod 36, b mod 24) cells via Tate (121→99→72=25+2+20+25); twist conductors for all 7 FNS curves; 5952 nodal (p,A,b,d) cases + 1208/1225 primes in &#91;11,10000&#93;; all 288 Sturm coefficients for 288a1, 864a1 (y²=x³-3x+6), 864b1 + all 618 primes p≡3 mod 4 in &#91;5,10000&#93;; 8784 p|b cases across 328 primes in &#91;17,5000&#93; (292/328 excluded, p=157 preserved); j=1728 on &#91;5,5000&#93;; p=13, 1093 traces; GL₂(𝔽&#95;ℓ) brute force up to ℓ=13 (41,904 matrices) and (t,δ) fibers up to 97; and all Section 4 controls.
- **Lean · support** · [ThreeFourPSymplecticSecondCase.lean](../../lean/ThreeFourPSymplecticSecondCase.lean) `Beal.ThreeFourPSymplecticSecondCase.cell_partition_121_to_72` — Formally certifies mod4&#95;mod8&#95;mod9&#95;pruning, cell&#95;partition&#95;121&#95;to&#95;72, nodal&#95;factorization&#95;and&#95;slope, torsion&#95;54a1&#95;and&#95;j1728&#95;mod3, sturm&#95;288&#95;mod3&#95;congruence, primes&#95;13&#95;and&#95;1093&#95;excluded, and gl2&#95;five&#95;eighths&#95;bound with zero sorry and standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1703.05058>) — Freitas–Naskręcki–Stoll (2020), Thm 3.1, Tables 1–3, Thm 4.1, Lems 5.2–5.3, Lem 6.1, Lems 8.1–8.2.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1607.01218>) — Freitas–Kraus (Mem. AMS 1361, 2022), Thms 9 &amp; 11, Tables 3–4.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2512.10781>) — Freitas–Mocanu–Sánchez-Rodríguez (2025), Thms 1.1–1.2 (24 primes of Thm A(4)).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_three_four_p_symplectic_second_case.py
lake env lean lean/ThreeFourPSymplecticSecondCase.lean
```

</details>

<a name="four-divides-ab-for-five-five-p"></a>

### Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4|ab and eliminate level 400 (including 400d) for all primes p≥7?

- **Setting** · Consider any integer n≥2 and any nontrivial primitive integer solution (a,b,c) (abc≠0, gcd(a,b,c)=1) to a⁵+b⁵=c^n, covering every placement of Beal's signature (5,5,n) at unrestricted height and prime support (both first and second cases).
- **Input** · No nontrivial primitive solutions exist for n∈{2,3,5} (Bennett–Skinner 2004 Theorem 1.1; Bennett–Vatsal–Yazdani 2004 Theorem 1.5; Wiles 1995), and for every prime p≥7 every solution satisfies 5∤c (equivalently 5∤a+b) and 2∤c (equivalently 2|ab) by Billerey (2007, Théorème 1.1), Dahmen–Siksek (2014, Proposition 3.3), and Billerey–Chen–Dieulefait–Freitas (2019, Theorem 1.4). [arxiv.org](<https://arxiv.org/pdf/1703.06530#page=4>)
- **Input** · For every prime p≥7, Billerey's rational Frey curve W&#95;{a,b} is modular, has irreducible mod-p Galois representation (Billerey 2007, Proposition 3.1), and has minimal multiplicative reduction with p|v&#95;ℓ(Δ&#95;min) at every prime ℓ∤10 dividing c. [arxiv.org](<https://arxiv.org/pdf/1703.06530#page=10>)

**Conclusion under these assumptions**

For every integer n≥2 (without any density caveat or second-case hypothesis), every nontrivial primitive solution (a,b,c) to a⁵+b⁵=c^n satisfies 4|ab (together with 2∤c, 5∤c, and p∤c for prime p|n). Consequently, for every prime p≥7 dividing n, the mod-p Galois representation of Billerey's rational Frey curve W&#95;{a,b} has exact Artin conductor 200 and never arises at level 400 (including 400d) or level 50, extending Dahmen–Siksek (2014, Lemma 5.2, previously proved for p&lt;100) unconditionally to all primes p≥7.

**Argument**

Under v&#95;2(ab)=1 and 5∤a+b, take the -1 quadratic twist E=W&#95;{a,b}^{(-1)}: y²=x³+5(a²+b²)x²+5φ&#95;5(a,b)x. Shifting (x,y)=(X+1,Y+1) yields a minimal model at 2 with v&#95;2(Δ)=4, v&#95;2(c&#95;4)≥6 (potentially good at 2), 4|a&#95;2',a&#95;4',a&#95;6', 16|b&#95;2',b&#95;8', and b&#95;6'≡4 (mod 16), giving Kodaira type IV and exact conductor 2²=4 by Tate's algorithm and Ogg–Saito. At 5, v&#95;5(Δ)=3 and v&#95;5(c&#95;4)=1 give Kodaira type III, conductor 5², and inertia order e&#95;5=4. Modularity, Billerey's irreducibility (p≥7), and Ribet level lowering land in S&#95;2^{new}(Γ&#95;0(100)) (dimension 7−2·1−2·2=1), spanned uniquely by 100a1 (j=16384/5, v&#95;5(j)=−1, potentially multiplicative at 5), whose I&#95;5 inertia order divides 2p≠4 for every p≥7.

**Why it mattered in the search**

Closes the entire 2‖ab (level-400) branch of Beal's signature (5,5,n) unconditionally across all exponents n≥2 in both first and second cases, leaving only the 4|ab (level-200) branch occupied by the trivial solutions ±(1,0,1), ±(0,1,1).

**What this argument left unresolved**

The 4|ab branch of a⁵+b⁵=c^p (with 2,5,p∤c, matching W&#95;{1,0}=200b1 at level 200) remains open for general primes p≥11 because the trivial solutions ±(1,0,1), ±(0,1,1) satisfy all local conditions of that branch.

**Sources cited in the record** · [S139](../sources/s076.md#s139) [S162](../sources/s151.md#s162)

[Catalogue entry](../../research/catalogue/part-05.md#unconditional-4-divides-ab-and-level-400-elimination-for-5-5-p) · [Related note](../../proofs/FiveFivePTwist.md) · [Lean (supporting steps)](../../lean/FiveFivePTwist.lean) · [Computation (supporting steps)](../../scripts/verify_five_five_p_twist.py) · [Source record (JSON)](../records/four-divides-ab-for-five-five-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FiveFivePTwist.md](../../proofs/FiveFivePTwist.md) — Complete proof of 4|ab for all n≥2 and all-prime elimination of levels 400 and 50 for p≥7 via W&#95;{a,b}^{(-1)} at level 100.
- **Computation · support** · [verify_five_five_p_twist.py](../../scripts/verify_five_five_p_twist.py) — Verifies Tate Step 5 Type IV at 2, Type III at 5, dim S&#95;2^{new}(Γ&#95;0(100))=1, 100a1 invariants (j=16384/5, v&#95;5(j)=-1), proper-divisor exclusions, and exact Cremona matches W&#95;{2,-1}^{(-1)}=3100g1 and W&#95;{1,2}^{(-1)}=3300r1.
  - All 64 residue pairs (a,b) mod 16 with v&#95;2(ab)=1, all 500 pairs mod 25 with 5∤a+b, all divisors of 100, and Cremona curves 20a1, 50a1, 50b1, 100a1, 3100g1, 3300r1.
- **Lean · support** · [FiveFivePTwist.lean](../../lean/FiveFivePTwist.lean) `Beal.FiveFivePTwist.tate_type_IV_at_two` — Formally certifies twisted&#95;frey&#95;invariants, tate&#95;type&#95;IV&#95;at&#95;two (for all k,m∈ℤ), five&#95;adic&#95;type&#95;III (for all a,b with 5∤a+b), curve&#95;100a1&#95;and&#95;inertia&#95;exclusion (p≥7), and level&#95;100&#95;newform&#95;dimension with standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1703.06530>) — Billerey–Chen–Dieulefait–Freitas (Trans. Amer. Math. Soc. 371, 2019), Lemma 3.1, Theorem 1.3 (p∤c), Theorem 1.4 (5∤c, 2∤c), and Billerey's irreducibility citation.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1309.4030>) — Dahmen–Siksek (Acta Arith. 164, 2014), Proposition 3.3 and Section 5.1.1 (Lemma 5.2, previously leaving 400d open for p≥100).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_five_five_p_twist.py
lake env lean lean/FiveFivePTwist.lean
```

</details>

**See also**

- [Does the full second case p|abc fail on density 1 for a³+b³=c^p and density 1 (for p|c) for a²+b³=c^p?](signatures.md#full-second-case-density-for-two-cubes-and-2-3-p)

<a name="local-dichotomy-and-second-case-for-seven-seven-p"></a>

### For a⁷+b⁷=c^p, does 7∤c ⇔ 4|ab hold for all exponents, does p∤H&#95;7(a,b) hold for all primes, and do the cross-branch second cases fail on density 1?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) (abc≠0, gcd(a,b,c)=1) to a⁷+b⁷=c^n (n≥2) or a⁷+b⁷=c^p (prime p), covering every placement of Beal's signature (7,7,p) at unrestricted height and prime support away from p.
- **Input** · No nontrivial primitive solutions exist for n∈{2,3,5,7} (Darmon–Merel 1997 Main Theorem; Dahmen–Siksek 2014 Theorem 1.2; Wiles 1995), and for every prime p≥11 Kraus's Frey curve E&#95;{a,b} has v&#95;2(j)=8&gt;0, v&#95;2(N)=2 iff 4|ab (else 3), multiplicative reduction at primes dividing H&#95;7(a,b), and satisfies E&#95;{a,b}&#91;p&#93;≅196a1&#91;p&#93; when 7∤c and E&#95;{a,b}&#91;p&#93;≅392c1&#91;p&#93; when 7|c. [arxiv.org](<https://arxiv.org/pdf/1309.4030#page=15>)
- **Input** · Multiplicative-vs-good p-torsion matching forces a&#95;p(E')=±1 for p≥7, good-vs-good matching forces exact trace equality a&#95;p(E)=a&#95;p(E') for p≥17, and Serre's Open Image Theorem (1972, Theorem 2) gives mod-ℓ surjectivity for non-CM elliptic curves over ℚ. [SecondCaseCDensity.md](../../proofs/SecondCaseCDensity.md)

**Conclusion under these assumptions**

Unconditionally at every height and every prime support away from p: (1) for every integer n≥2 (first and second cases), every nontrivial primitive solution to a⁷+b⁷=c^n satisfies 7∤c ⇔ 4|ab; (2) for every prime p, a⁷+b⁷=c^p has no nontrivial primitive solution with p|H&#95;7(a,b)=(a⁷+b⁷)/(a+b), so p|c forces p|a+b; and (3) on a set of primes p≥17 of natural density 1 (verified on 1195/1223 = 97.71% of primes in &#91;17,10000&#93;), a⁷+b⁷=c^p has no nontrivial primitive solution with (7∤c ∧ p|c) or with (7|c ∧ p|ab).

**Argument**

Part (1): exactness of the 2-adic Artin conductor for potentially good reduction at 2 (p≥11∤24) equates v&#95;2(N(E&#95;{a,b})) with v&#95;2(N(196a1))=2 (7∤c) or v&#95;2(N(392c1))=3 (7|c). Part (2): p|H&#95;7(a,b) forces p≡1 mod 7 and a&#95;p(E')=±1, but r=-(ζ&#95;7+ζ&#95;7^{-1})∈𝔽&#95;p gives full 𝔽&#95;p-rational 2-torsion on both 196a1 and 392c1 (via the explicit splitting y³-y²-16y+29=(y-(3r²-2r-4))(y-(-r²+3r+1))(y-(-2r²-r+4))), making a&#95;p(E') even. Part (3): both cross-branch cases give good reduction at p and force a&#95;p(196a1)=a&#95;p(392c1); since both curves are non-CM (j=1792, 12544) and a&#95;5(196a1)²−a&#95;5(392c1)²=9−1=8 prevents projective PSL&#95;2(𝔽&#95;ℓ) Goursat entanglement for every ℓ≥5, Serre–Goursat–Chebotarev with determinant-fiber-product trace-equality fraction ≤1/(ℓ−1) proves natural density 0.

**Why it mattered in the search**

Extends the repo's exact local/second-case modular-curve elimination machinery from (2,3,p), (3,3,p), and (5,5,p) to Beal's signature (7,7,p), locking its 2-adic and 7-adic parity unconditionally across all exponents and excluding every second-case configuration not occupied by the trivial solutions (1,0,1) and (1,-1,0).

**What this argument left unresolved**

The trivial-solution-aligned branches (7∤c ∧ 4|ab with p∤c, matching (1,0,1)→196a1; and 7|c ∧ 4∤ab with p∤ab, matching (1,-1,0)→392c1) and the density-0 trace-collision primes remain open for general primes p≥11.

**Sources cited in the record** · [S139](../sources/s076.md#s139) [S252](../sources/s226.md#s252)

[Catalogue entry](../../research/catalogue/part-05.md#local-dichotomy-and-second-case-exclusions-for-7-7-p) · [Related note](../../proofs/SevenSevenPSecondCase.md) · [Lean (supporting steps)](../../lean/SevenSevenPSecondCase.lean) · [Computation (supporting steps)](../../scripts/verify_seven_seven_p.py) · [Source record (JSON)](../records/local-dichotomy-and-second-case-for-seven-seven-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SevenSevenPSecondCase.md](../../proofs/SevenSevenPSecondCase.md) — Complete proof of the all-exponent dichotomy 7∤c ⇔ 4|ab, the all-prime p∤H&#95;7(a,b) theorem, and the Serre–Goursat–Chebotarev density-1 exclusions for (7∤c ∧ p|c) and (7|c ∧ p|ab).
- **Computation · support** · [verify_seven_seven_p.py](../../scripts/verify_seven_seven_p.py) — Confirms j=1792 vs 12544, a&#95;5=-3 vs -1, fiber-product bounds ≤1/(ℓ-1), 4|#(E'(𝔽&#95;p)) on all 203/203 primes p≡1 mod 7 in &#91;11,10000&#93;, and a&#95;p(196a1)≠a&#95;p(392c1) on 1195/1223 (97.71%) primes in &#91;17,10000&#93; (28 collisions).
  - Invariants of 196a1 and 392c1, a&#95;5 values, exhaustive GL&#95;2(𝔽&#95;ℓ)×&#95;det GL&#95;2(𝔽&#95;ℓ) trace-equality counts for ℓ∈{3,5,7}, and Frobenius traces across all primes 11≤p≤10000.
- **Lean · support** · [SevenSevenPSecondCase.lean](../../lean/SevenSevenPSecondCase.lean) `Beal.SevenSevenPSecondCase.root_196a1_splits_392c1` — Formally proves curves&#95;196a1&#95;392c1&#95;invariants, zeta7&#95;gives&#95;root&#95;196a1, root&#95;196a1&#95;splits&#95;392c1, kraus&#95;77&#95;specializations, no&#95;projective&#95;entanglement&#95;at&#95;5, and fiber&#95;product&#95;trace&#95;bound with standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1309.4030>) — Dahmen–Siksek (Acta Arith. 164, 2014), Theorem 1.2 (p=5), Lemma 4.4 (conductor of E&#95;{a,b}), and Lemma 4.8 (196a1 vs 392c1).
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01405086>) — Serre (Invent. Math. 15, 1972), Theorem 2 (Open Image) and Propositions 11–12.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_seven_seven_p.py
lake env lean lean/SevenSevenPSecondCase.lean
```

</details>

**Extends**

- [Does the full second case p|abc fail on density 1 for a³+b³=c^p and density 1 (for p|c) for a²+b³=c^p?](signatures.md#full-second-case-density-for-two-cubes-and-2-3-p)

**See also**

- [Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4|ab and eliminate level 400 (including 400d) for all primes p≥7?](signatures.md#four-divides-ab-for-five-five-p)

<a name="unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p"></a>

### Combining BCDF Vol. II Theorem 1.2 with our (7,7,p) local dichotomy, do 4|ab and density-1 exclusion of p|c hold unconditionally for a⁷+b⁷=c^n?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) (abc≠0, gcd(a,b,c)=1) to a⁷+b⁷=c^n (n≥2) or a⁷+b⁷=c^p (prime p), at unrestricted height and prime support away from p.
- **Input** · For all integers n≥2, a⁷+b⁷=c^n has no nontrivial primitive solution with 2∤ab or 7|a+b (equivalently 7|c) (Billerey–Chen–Dieulefait–Freitas, On Darmon's program for the Generalized Fermat equation, II, arXiv:2308.07062v2, Theorem 1.2(1)). [arxiv.org](<https://arxiv.org/abs/2308.07062>)
- **Input** · Our proved (7,7,p) local dichotomy and second-case theorems: 7∤c ⇔ 4|ab for all n≥2, p∤H&#95;7(a,b) for every prime p, and good-reduction matching E&#95;{a,b}&#91;p&#93;≅196a1&#91;p&#93; excludes (7∤c ∧ p|c) on natural density 1 for p≥17 (1195/1223 in &#91;17,10000&#93;). [SevenSevenPSecondCase.md](../../proofs/SevenSevenPSecondCase.md)

**Conclusion under these assumptions**

Unconditionally at every height and every prime support away from the exponent: (1) for every integer n≥2, every nontrivial primitive solution to a⁷+b⁷=c^n satisfies 4|ab, 2∤c, and 7∤c (sharpening BCDF Vol. II's 2|ab to 4|ab); and (2) on a set of primes p of natural density 1 — including every prime p∈{2,3,5,7,11,13} and 1195/1223 (97.71%) primes in &#91;17,10000&#93; (1201/1229 in &#91;2,10000&#93;, first remaining prime p=19) — a⁷+b⁷=c^p has no nontrivial primitive solution with p|c, with no 7∤c hypothesis.

**Argument**

Part (1) combines BCDF Vol. II Theorem 1.2(1) (7∤c for all n≥2) directly with our proved equivalence 7∤c ⇔ 4|ab for all n≥2. Part (2) drops the 7∤c side condition from our density-1 exclusion of (7∤c ∧ p|c) for p≥17 and additionally eliminates p=11 and p=13 unconditionally via the mod-p good-reduction trace congruence a&#95;p(392c1) ≡ a&#95;p(196a1) (mod p) (a&#95;11=-3 vs 3, diff -6≢0 mod 11; a&#95;13=-2 vs -6, diff 4≢0 mod 13).

**Why it mattered in the search**

Removes the 7∤c case split from our (7,7,p) theorems and sharpens BCDF Vol. II's 2-adic parity condition unconditionally across all exponents, confining every hypothetical counterexample to the single trivial-solution-aligned branch 4|ab, 2∤c, 7∤c matching (1,0,1)→196a1.

**What this argument left unresolved**

The single trivial-solution-aligned branch (4|ab, 2∤c, 7∤c matching 196a1 and the CM Jacobian J&#95;7(0,1) up to quadratic twist) with p∤c, together with the density-0 set of trace-collision primes (first p=19) in the second case, remains open for general primes p≥11.

**Sources cited in the record** · [S067](../sources/s001.md#s067)

[Catalogue entry](../../research/catalogue/part-05.md#unconditional-4-divides-ab-and-full-second-case-exclusion-for-7-7-n) · [Related note](../../proofs/SevenSevenPUpgrade.md) · [Computation (supporting steps)](../../scripts/verify_seven_seven_p.py) · [Source record (JSON)](../records/unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SevenSevenPUpgrade.md](../../proofs/SevenSevenPUpgrade.md) — Complete unconditional deduction of 4|ab for all n≥2 and full second-case p|c exclusion for p∈{2,3,5,7,11,13} and natural density 1 of primes p≥17.
- **Computation · support** · [verify_seven_seven_p.py](../../scripts/verify_seven_seven_p.py) — Confirms a&#95;11(196a1)=-3 vs a&#95;11(392c1)=3 (-6≢0 mod 11), a&#95;13(196a1)=-2 vs a&#95;13(392c1)=-6 (4≢0 mod 13), and 1195/1223 exclusions in &#91;17,10000&#93;.
  - Frobenius traces of 196a1 and 392c1 at p=11, 13 and all primes 17≤p≤10000.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2308.07062>) — Billerey–Chen–Dieulefait–Freitas (BCDF Vol. II, arXiv:2308.07062v2), Theorem 1.2(1) proving 2|ab and 7∤a+b for all n≥2 on x⁷+y⁷=z^n.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_seven_seven_p.py
```

</details>

**Extends**

- [For a⁷+b⁷=c^p, does 7∤c ⇔ 4|ab hold for all exponents, does p∤H&#95;7(a,b) hold for all primes, and do the cross-branch second cases fail on density 1?](signatures.md#local-dichotomy-and-second-case-for-seven-seven-p)

<a name="all-prime-p-nmid-c-for-7-7-p"></a>

### Using Kraus's hyperelliptic Jacobian J&#95;7(a,b), does p∤c hold unconditionally for every prime p≥2 in a⁷+b⁷=c^p?

- **Setting** · Consider any prime p≥2 and any nontrivial primitive integer solution (a,b,c) (abc≠0, gcd(a,b,c)=1) to a⁷+b⁷=c^p at unrestricted height and prime support away from p.
- **Input** · No nontrivial primitive solutions to x⁷+y⁷=z^p exist for p∈{2,3,7} (Darmon–Merel 1997; Lamé 1839 / Wiles 1995), and for every prime p∉{2,3,7}, every nontrivial primitive solution satisfies 2|ab and 7∤a+b, and under the normalization a≡0 (mod 2), b≡1 (mod 4) yields an absolutely irreducible residual representation bar(ρ)&#95;{J&#95;7(a,b),𝔭} ≃ bar(ρ)&#95;{g,𝔓} where g corresponds to the CM Jacobian J&#95;7(0,1) over K=ℚ(ζ&#95;7)^+ (Billerey–Chen–Dieulefait–Freitas, On Darmon's program for the generalized Fermat equation, II, arXiv:2308.07062v2, Theorem 1.2 and §8.1). [arxiv.org](<https://arxiv.org/abs/2308.07062>)
- **Input** · For any prime p∉{2,7} dividing a⁷+b⁷, Kraus's hyperelliptic Jacobian J&#95;7(a,b)/K has purely toric multiplicative reduction at every prime 𝔮|p with bar(ρ)&#95;{J&#95;7(a,b),𝔭}|&#95;{I&#95;𝔮}^{ss} ≃ bar(χ)&#95;p ⊕ 1, det(ρ&#95;{J&#95;7(a,b),𝔭})=χ&#95;p, Galois-equivariant traces a&#95;{σ(𝔮)}(J)=σ(a&#95;𝔮(J)), and conjugate-ideal alignment bar(ρ)&#95;{g,𝔓} ≃ bar(ρ)&#95;{{}^τ g,𝔭} (Billerey–Chen–Dieulefait–Freitas, On Darmon's program for the generalized Fermat equation, I, arXiv:2205.15861v5, Theorems 2.3, 5.9, 7.4, Lemma 3.14, Propositions 5.7, 6.5, 9.2). [arxiv.org](<https://arxiv.org/abs/2205.15861>)

**Conclusion under these assumptions**

Unconditionally at every height and prime support away from p, for every prime p≥2 (zero exceptions), the equation a⁷+b⁷=c^p has no nontrivial primitive integer solution with p|c. Combined with unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p, every nontrivial primitive solution to a⁷+b⁷=c^p satisfies 4|ab, 2∤c, 7∤c, and p∤c, completely eliminating the density-0 set of elliptic trace-collision primes (beginning at p=19). As a corollary, the identical method on J&#95;5(a,b) over ℚ(√5) via BCDF Vol. I Theorem 1.8 gives an independent all-prime proof of p∤c for a⁵+b⁵=c^p.

**Argument**

Reduce to prime p∉{2,3,7} and normalize a≡0 (mod 2), b≡1 (mod 4) so BCDF Vol. II §8.1 gives bar(ρ)&#95;{J&#95;7(a,b),𝔭} ≃ bar(ρ)&#95;{{}^τ g,𝔭} (no twist χ) for g matching J&#95;0=J&#95;7(0,1). At p|a⁷+b⁷, C&#95;7(a,b) mod p factors as (x-2z&#95;1)∏&#95;{j=1}^3(x-ω&#95;j z&#95;1)^2 with z&#95;1=-a^4/b^3, giving purely toric reduction of rank 3 and inertia bar(χ)&#95;p ⊕ 1 at every 𝔮|p. Case I (p≡2,3,4,5,6 mod 7): the 3×3 Hasse–Witt matrix M of y²=x⁷+1 satisfies M³=0, so p-rank(J&#95;{0,𝔽&#95;p})=0 and 𝒥&#95;0&#91;p&#93; is connected over 𝒪&#95;{K&#95;𝔮}, contradicting the unramified toric subquotient via Raynaud's theorem (1974, Théorème 3.3.3, valid since e=1&lt;p-1 for p≥5). Case II (p≡1 mod 7, p≥29): ω&#95;j-2=(ζ&#95;7^{4j}-ζ&#95;7^{-4j})² forces identical tangent Legendre symbol ε=(-b/p) at all 3 nodes and all 3 primes 𝔮|p; Stickelberger's factorization (J(χ&#95;2,χ&#95;𝔔))=𝔔^{Φ&#42;} shows J&#95;0 is good ordinary at all 3 primes 𝔮|p; comparing unramified quotients at all 3 primes gives α-ε∈𝔭&#95;1𝔭&#95;2𝔭&#95;3=p𝒪&#95;K for α=a&#95;{𝔮&#95;1}(J&#95;0)=-(J+bar(J)); Weil's bound (2√p+1)/p&lt;1 (p≥29) forces α=±1, contradicting the Jacobi-sum parity α∈2𝒪&#95;K (and α≡2 mod 𝔮&#95;7).

**Attribution and scope**

Billerey, Chen, Dieulefait and Freitas supply the comparison of Galois representations. The archive tests reduction at the exponent prime to address divisibility of c. The earlier density calculation and this all-prime claim have different scopes.

**Why it mattered in the search**

Closes the entire second case p|c of Beal's signature (7,7,p) for 100% of primes p≥2 unconditionally, removing the last density-0 trace-collision gap left by the elliptic Frey-curve comparison 196a1 vs 392c1.

**What this argument left unresolved**

Only the single trivial-solution-aligned branch 4|ab, 2∤c, 7∤c, p∤c (matching (1,0,1)→196a1 on E&#95;{a,b} and J&#95;7(0,1) on J&#95;7(a,b)) remains open for general primes p≥11, blocked by the Cartan case of Darmon's big-image conjecture (BCDF Vol. I Conjecture 1.3) and the Frey–Mazur conjecture.

**Sources cited in the record** · [S060](../sources/s001.md#s060) [S067](../sources/s001.md#s067) [S324](../sources/s301.md#s324)

[Catalogue entry](../../research/catalogue/part-05.md#all-prime-exclusion-of-p-dividing-c-for-7-7-p) · [Related note](../../proofs/SevenSevenPAllPrimes.md) · [Lean (supporting steps)](../../lean/SevenSevenPAllPrimes.lean) · [Computation (supporting steps)](../../scripts/verify_seven_seven_p_all_primes.py) · [Source record (JSON)](../records/all-prime-p-nmid-c-for-7-7-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SevenSevenPAllPrimes.md](../../proofs/SevenSevenPAllPrimes.md) — Complete unconditional all-prime proof of p∤c for a⁷+b⁷=c^p (all primes p≥2, both Case I p≢1 mod 7 and Case II p≡1 mod 7), plus corollary sketch for a⁵+b⁵=c^p.
- **Lean · support** · [SevenSevenPAllPrimes.lean](../../lean/SevenSevenPAllPrimes.lean) `Beal.SevenSevenPAllPrimes.nodal_factorization_C7` — Formally certifies hasse&#95;witt&#95;nilpotent&#95;non&#95;ordinary, hasse&#95;witt&#95;matrix&#95;cube&#95;zero, nodal&#95;factorization&#95;C7, tangent&#95;slope&#95;square&#95;identity, weil&#95;bound&#95;forces&#95;exact&#95;equality, and even&#95;trace&#95;contradicts&#95;pm&#95;one with standard axioms only.
- **Computation · support** · [verify_seven_seven_p_all_primes.py](../../scripts/verify_seven_seven_p_all_primes.py) — Confirms M³=0 for p≢1 (mod 7), Newton slopes ({1/2}^6, {1/3}^3∪{2/3}^3, {0}^3∪{1}^3), exact nodal factorizations with uniform Legendre symbol (-b/p), α∈2𝒪&#95;K and α≡2 (mod 𝔮&#95;7) with exact Stickelberger zeros across all tested primes, and explicit elimination of all 28 collision primes (9 via Case I, 19 via Case II).
  - Hasse–Witt support matrices mod 7 and mod 5; exact L-polynomials and Newton slopes of C&#95;7(0,1) at p∈{5,11,13,17,19,29}; nodal factorizations and node Legendre symbols at p∈{29,43,71,127}; Jacobi-sum traces for all 28 primes p≡1 (mod 7) up to 1000 and all 40 primes p≡1 (mod 5) up to 1000; all 28 former trace-collision primes in &#91;17,10000&#93;.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2308.07062>) — Billerey–Chen–Dieulefait–Freitas (BCDF Vol. II, Math. Comp. 94, 2025), Theorem 1.2 and §8.1 reducing a⁷+b⁷=c^p (p∉{2,3,7}) to bar(ρ)&#95;{J&#95;7(a,b),𝔭} ≃ bar(ρ)&#95;{J&#95;7(0,1),𝔭} ⊗ χ.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2205.15861>) — Billerey–Chen–Dieulefait–Freitas (BCDF Vol. I, Crelle 2025), Theorem 1.8, Theorem 2.3, Lemma 3.14, Proposition 5.7, Theorem 5.9, Proposition 6.5, Theorem 7.4, and Proposition 9.2.
- **Reference** · [doi.org](<https://doi.org/10.24033/bsmf.1779>) — Michel Raynaud, Schémas en groupes de type (p,...,p), Bull. Soc. Math. France 102 (1974), Théorème 3.3.3 (uniqueness and exactness of finite flat models for e &lt; p - 1).

Recorded checks from the repository root

```sh
lake env lean lean/SevenSevenPAllPrimes.lean
python3 -I -B scripts/verify_seven_seven_p_all_primes.py
```

</details>

**Extends**

- [Combining BCDF Vol. II Theorem 1.2 with our (7,7,p) local dichotomy, do 4|ab and density-1 exclusion of p|c hold unconditionally for a⁷+b⁷=c^n?](signatures.md#unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p)

<a name="four-divides-ab-for-11-11-n"></a>

### For a¹¹+b¹¹=c^n, does twisting the Type-2 Freitas curve E&#95;{(a,b)}^{(1,2,4)} by -11ε₄ over ℚ(ζ₁₁)^+ prove 4|ab unconditionally for all exponents n≥2?

- **Setting** · Consider any integer n≥2 and any nontrivial primitive integer solution (a,b,c) (abc≠0, gcd(a,b,c)=1) to a¹¹+b¹¹=c^n, covering every placement of Beal's signature (11,11,n) at unrestricted height and prime support (both first and second cases).
- **Input** · No nontrivial primitive solutions exist for n∈{2,3,11} (Darmon–Merel 1997; Wiles 1995), and for every integer n≥2 every nontrivial primitive solution satisfies 2∤a+b (hence 2|ab and 2∤c) and 11∤a+b (hence 11∤c) by Billerey–Chen–Dieulefait–Freitas (J. Reine Angew. Math. 2025; arXiv:2205.15861v5, Theorem 1.1 / T:main11). [arxiv.org](<https://arxiv.org/abs/2205.15861>)
- **Input** · Over a totally real field K with 5∉(K×)², any elliptic curve E/K with no K-rational 5-isogeny is modular (Thorne, Math. Ann. 364, 2016, Theorem 1.1; independently Freitas–Le Hung–Siksek, Invent. Math. 201, 2015, Theorem 3 when ρ̄&#95;{E,5}|&#95;{G&#95;{K(ζ₅)}} is absolutely irreducible). For a modular elliptic curve E/K of conductor 𝒩 and any prime p≥5 with e(q/p)&lt;p-1 for all q|p, ℚ(ζ&#95;p)^+⊈K, ρ̄&#95;{E,p} irreducible, and E semistable with p|v&#95;q(Δ&#95;q) at all q|p, Hilbert level lowering yields a parallel weight-2 trivial-character Hilbert newform g of level dividing 𝒩&#95;p=𝒩/∏&#95;{q‖𝒩, p|v&#95;q(Δ&#95;q)} q with ρ̄&#95;{E,p}≃ρ̄&#95;{g,𝔓} (Freitas–Siksek, Compos. Math. 151, 2015, Theorem 7, assembling Fujiwara 2006, Jarvis 1999 &amp; 2004, and Rajaei 2001; for p≥7 also Breuil–Diamond, Ann. Sci. ÉNS 47, 2014, Theorem 3.2.2). [arxiv.org](<https://arxiv.org/abs/1307.3162>)

**Conclusion under these assumptions**

For every integer n≥2 (without any density caveat or second-case hypothesis, including p=5), every nontrivial primitive integer solution (a,b,c) to a¹¹+b¹¹=c^n satisfies 4|ab (together with 2∤c and 11∤c), unconditionally eliminating the 2‖ab branch of Beal's signature (11,11,n).

**Argument**

Reduce to a prime divisor p≥5, p≠11 of n with 2‖ab and 11∤a+b (via Darmon–Merel, Wiles, and BCDF T:main11). Over K=ℚ(ζ₁₁)^+ (h^+(K)=1, q₂=(2) inert with #𝔽&#95;{q₂}^×=31, q₁₁=(ω₁-2) totally ramified), take the Type-2 Freitas elliptic curve E&#95;{(a,b)}^{(1,2,4)}: Y²=X(X-A)(X+B) twisted by δ=-11ε₄ (ε₄=-ω₁⁴-ω₁³+3ω₁²+3ω₁∈𝒪&#95;K^×, ε₄⁻¹=-ω₄). Away from q₂,q₁₁, E^{(δ)} is semistable with p|v&#95;q(Δ&#95;min). At q₁₁, scaling by π₁₁⁶ yields good reduction isomorphic over 𝔽₁₁ to Y²=X(X-5)(X+2) with constant trace a&#95;{q₁₁}(E^{(δ)})=-4 for all 11∤a+b. Under 2‖ab (a²+b²≡1 mod 4, ab≡2 mod 4), the uniform shift (r,s,t)=(ω₁³+ω₁⁴, 1+ω₁, 1+ω₁+ω₁³+ω₁⁴) puts E^{(δ)} into Tate Step 5 (v&#95;{q₂}(Δ)=4, v&#95;{q₂}(a₁',a₂',a₃')=(1,1,1), 4|a₄',a₆',b₂',b₆', 8∤b₆', 8|b₈'), giving Kodaira type IV (v&#95;{q₂}(N)=2), good reduction over K&#95;{q₂}(2^{1/3}), and tame order-3 supercuspidal inertial type at q₂ (since 3∤31). This gives absolute irreducibility of ρ̄&#95;{E^{(δ)},p} for all p≥5, modularity via Thorne (2016, Theorem 1.1), and level lowering via Freitas–Siksek (2015, Theorem 7) to a newform g∈S&#95;2^{new}(q₂²) with tame order-3 supercuspidal type at q₂ (forced by p∉{2,3,11}). By Jacquet–Langlands to the definite quaternion algebra B=(-1,-1)&#95;K (ramified at ∞₁..∞₅,q₂; exact mass 2⁻⁴|ζ&#95;K(-1)|(32-1)=155/132=1/1+1/11+1/12; class number 3 with unit indices w₁=1, w₂=11, w₃=12), the target space M&#95;2^B(χ₃) has dimension #{i:3∤w&#95;i}=2, and exact Brandt matrix computation gives T&#95;{q₁₁}(χ₃)=&#91;&#91;-5,1&#93;,&#91;11,1&#93;&#93; (commuting with T&#95;{q₂₃}(χ₃)=-T&#95;{q₁₁}(χ₃)) with characteristic polynomial P₁₁(X)=X²+4X-16. Trace comparison at q₁₁ yields p|P₁₁(-4)=-16=-2⁴, contradicting p≥5.

**Why it mattered in the search**

Upgrades the BCDF Vol. I (2025) parity condition 2|ab for Beal's signature (11,11,n) to 4|ab across all exponents n≥2, extending the repo's exact 2-adic Kodaira Type-IV twisting method from (5,5,n) and (13,13,n) to a degree-5 totally real field ℚ(ζ₁₁)^+ via a Type-2 Freitas curve and an exact 2-dimensional definite-quaternionic Brandt matrix computation.

**What this argument left unresolved**

The 4|ab, 11∤c branch of a¹¹+b¹¹=c^p (p≥5, p≠11) remains open: all 20 Freitas elliptic curves over ℚ(ζ₁₁)^+ have minimum conductor q₂³ (Type III) for 4|ab (matching the trivial solution (0,1,1)), while Kraus's genus-5 Jacobian J₁₁(a,b) lands at level q₂²q₁₁² obstructed by the CM form J₁₁(0,1) (CM by ℚ(ζ₁₁)).

**Sources cited in the record** · [S030](../sources/s001.md#s030) [S031](../sources/s001.md#s031) [S060](../sources/s001.md#s060)

[Catalogue entry](../../research/catalogue/part-05.md#unconditional-4-divides-ab-for-11-11-n) · [Related note](../../proofs/ElevenElevenPTwist.md) · [Lean (supporting steps)](../../lean/ElevenElevenPTwist.lean) · [Computation (supporting steps)](../../scripts/verify_eleven_eleven_p_twist.py) · [Source record (JSON)](../records/four-divides-ab-for-11-11-n.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ElevenElevenPTwist.md](../../proofs/ElevenElevenPTwist.md) — Complete self-contained proof of unconditional 4|ab for all nontrivial primitive solutions to a¹¹+b¹¹=c^n (n≥2), including p=5.
- **Computation · support** · [verify_eleven_eleven_p_twist.py](../../scripts/verify_eleven_eleven_p_twist.py) — Pure-stdlib verification of ε₄ε₄⁻¹=1, A+B+C=0, Kodaira Type IV (v&#95;{q₂}(N)=2) across all 16 mod-8 classes with 2‖ab, exhaustive 20-curve comparison (min f=3 for 4|ab), constant a&#95;{q₁₁}=-4 across all 110 pairs, maximality (|det Tr(trd)|=11¹⁶·2¹⁰) and mass saturation 1+1/11+1/12=155/132 for 𝒪₁,𝒪₂,𝒪₃, T&#95;{q₁₁}(χ₃)=&#91;&#91;-5,1&#93;,&#91;11,1&#93;&#93;, &#91;T&#95;{q₁₁}(χ₃),T&#95;{q₂₃}(χ₃)&#93;=0, and P₁₁(-4)=-16.
  - Exact arithmetic in 𝒪&#95;K (disc 11⁴), all 16 coprime mod-8 classes with 2‖ab, all 20 Freitas curves × 64 local unit twists, all 110 pairs (a,b) mod 11 with 11∤a+b, exact ζ&#95;K(-1)=-20/33, all 3 maximal orders 𝒪₁,𝒪₂,𝒪₃ of B=(-1,-1)&#95;K, and Brandt matrices T&#95;{q₁₁}(1), T&#95;{q₁₁}(χ₃), T&#95;{q₂₃}(χ₃).
- **Lean · support** · [ElevenElevenPTwist.lean](../../lean/ElevenElevenPTwist.lean) `Beal.ElevenElevenPTwist.tate_2ab_type_IV` — Formally certifies eps4&#95;is&#95;unit, freitas&#95;ABC&#95;sum&#95;zero, twisted&#95;disc&#95;identity, tate&#95;2ab&#95;type&#95;IV (universal for all k,m∈ℤ), good&#95;reduction&#95;trace&#95;at&#95;11, and brandt&#95;charpoly&#95;eliminates&#95;all&#95;odd&#95;primes with standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2205.15861>) — Billerey–Chen–Dieulefait–Freitas (J. Reine Angew. Math. 2025; arXiv:2205.15861v5), Theorem T:main11 (2|ab and 11∤c for x¹¹+y¹¹=z^n), Prop. P:irredSupercuspidal, Lemma L:badDihedral, and §10.1 (h^+(K)=1, ε₄, m(𝒪)=155/132).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1401.1204>) — Thorne (Math. Ann. 364, 2016), Theorem 1.1 (modularity of elliptic curves over totally real fields with 5∉(K×)² and no K-rational 5-isogeny).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1307.3162>) — Freitas–Siksek (Compos. Math. 151, 2015), Theorem 7 (Hilbert level lowering for p≥5 over totally real fields via Fujiwara 2006, Jarvis 1999 &amp; 2004, and Rajaei 2001).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_eleven_eleven_p_twist.py
lake env lean lean/ElevenElevenPTwist.lean
```

</details>

**See also**

- [Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4|ab and eliminate level 400 (including 400d) for all primes p≥7?](signatures.md#four-divides-ab-for-five-five-p)
- [For a¹³+b¹³=cⁿ, what follows for every n, for a prime divisor p of n, and for the second case when n=p?](signatures.md#four-divides-ab-and-second-case-for-13-13-p)

<a name="eleven-eleven-p-cm-reduction-and-all-prime-second-case"></a>

### For a¹¹+b¹¹=c^p, when does the representation reduce to a CM twist, and can the prime p divide c?

- **Setting** · Consider any prime p≥2 (p∉{2,3,11} in Theorem 1) and any nontrivial primitive integer solution (a,b,c) (abc≠0, gcd(a,b,c)=1) to a¹¹+b¹¹=c^p (covering all positive placements of Beal signature (11,11,p)), together with Kraus's genus-5 hyperelliptic Frey Jacobian J₁₁(a,b) over K=ℚ(ζ₁₁)^+ and CM base Jacobian J₀=Jac(y²=x¹¹+1)/K.
- **Input** · Darmon–Merel (1997, Main Theorem) with Breuil–Conrad–Diamond–Taylor (2001) excludes p∈{2,3}, and Wiles (1995) excludes p=11. Billerey–Chen–Dieulefait–Freitas Vol. I (J. Reine Angew. Math. 822, 2025; arXiv:2205.15861v5, Thm 1.5/T:main11, Thm 2.8, Prop 3.3, Thm 3.11, Lem 3.14, Thm 4.8, Props 5.3/5.7/5.14/5.15, Cors 5.4/5.8, Thm 5.16, Props 6.1/6.5, Lem 6.9, Thm 7.6, Thm 8.3, Prop 9.2) proves 2∤a+b, 11∤a+b, modularity and irreducibility of J₁₁(a,b)/K, and level lowering to S₂^new(q₂²q₁₁²) for all p≥5, p≠11. Jacquet–Langlands (1970, Thm 16.1), Bushnell–Henniart (2006, §15.5, §56.1–56.2), Raynaud (1974, Thm 3.3.3 &amp; Cor 3.3.6), Bosch–Lütkebohmert–Raynaud (1990, §9.2 Ex. 8), Stickelberger's theorem, and the Weil bound supply definite-quaternion transfer, finite-flat prolongation (e=1&lt;p-1), toric Frobenius signs, and Jacobi-sum factorizations. [arxiv.org](<https://arxiv.org/abs/2205.15861>)

**Conclusion under these assumptions**

The argument does not assume Darmon’s Cartan conjecture, GRH or abc. (Theorem 1) For every prime p∉{2,3,11}, any nontrivial primitive integer solution (a,b,c) to a¹¹+b¹¹=c^p satisfies ρ̄&#95;{J₁₁(a,b),𝔭} ≃ ρ̄&#95;{J₀,𝔓} ⊗ χ over 𝔽̄&#95;p for some prime 𝔓|p of K=ℚ(ζ₁₁)^+ and χ∈{1, χ&#95;{-1}|&#95;{G&#95;K}} (with χ=1 when normalized to a≡0 mod 2, b≡1 mod 4); (Theorem 2) for every prime p≥2 (zero exceptions), a¹¹+b¹¹=c^p has no nontrivial primitive integer solution satisfying p|c (hence for composite n≥2, gcd(n,c)=1, and combined with four-divides-ab-for-11-11-n, every remaining primitive solution to a¹¹+b¹¹=c^n satisfies 4|ab and gcd(22n,c)=1).

**Argument**

Theorem 1 normalizes 2|a, b≡1 mod 4, 11∤a+b, level lowers J₁₁(a,b) via BCDF Thm 8.3 to S₂^new(q₂²q₁₁²), pins depth-zero supercuspidal types χ₁₁ at q₂ (11∤31) and σ(χ₄) at q₁₁ (Res(Φ₄, Φ&#95;{3,6,12})=3 excludes d∈{3,6,12} for p≠2,3), and transfers via Jacquet–Langlands to B=(-1,-1)&#95;K (3 ideal classes of unit indices &#91;1,11,12&#93;, mass 155/132), obtaining an 11-dimensional Brandt module decomposing into CM V₆=J₀ (dim 1), CM V₈, V₉ (dim 1 each), non-CM V₄, V₇ (dim 1 each), and V₃₀ (dim 6, deg-3 charpoly f₃=X³-6X²-21X+36). Exact Brandt matrices at q∈{3,23,43,67,89,109} eliminate all non-J₀ forms across all p≥5, p≠11 (with p=5 resolved on V₃₀ via exact mod-5 3×3 nilpotent Jordan block / unique rank-10 maximal ideal m&#95;{J₀}, V₈ at p=5 via Φ₂₃ mod 5, and p=23 via q=43 full-splitting roots, q=89, and q=5/3/67/23 all-5-conjugate checks). Theorem 2 combines Darmon–Merel/BCDT (p=2,3) and Wiles (p=11) with purely toric reduction of C₁₁(a,b) at p|c (p≥5, p≠11): for non-ordinary p≢1 mod 11, Cartier–Manin M⁴=0 gives p-rank(J₀)=0 contradicting Raynaud (e=1&lt;p-1) with BCDF Prop 6.5; for ordinary p≡1 mod 11 (p≥23), all 5 nodes give λ(ε)χ̄&#95;p⊕λ(ε) across all 5 primes p&#95;1..p&#95;5|p, Stickelberger forces J₀ ordinary, Raynaud pins a&#95;{q₁}(J₀)≡ε mod p𝒪&#95;K, and the Weil bound |σ(α)|≤2√p&lt;p forces α=ε=±1, contradicting Jacobi-sum parity α∈2𝒪&#95;K.

**Attribution and scope**

The argument uses earlier level lowering. Its two claims are a restriction to a representation with complex multiplication and the exclusion of divisibility p ∣ c. The latter includes small primes treated separately. The first case p ∤ c remains outside that exclusion.

**Why it mattered in the search**

Complements four-divides-ab-for-11-11-n by reducing the entire 4|ab branch of a¹¹+b¹¹=c^p to the CM representation of J₀ for every prime p∉{2,3,11}, and unconditionally eliminates the second case p|c across all primes p≥2 (mirroring the all-prime p∤c upgrade on (7,7,p) and closing p|c while leaving the first case under Cartan/multi-Frey open).

**What this argument left unresolved**

This argument leaves the first case p ∤ c. Even the additional restrictions 4 ∣ ab and gcd(22n,c)=1 do not eliminate that case by this method.

**Sources cited in the record** · [S060](../sources/s001.md#s060) [S324](../sources/s301.md#s324)

[Catalogue entry](../../research/catalogue/part-01.md#unconditional-cm-reduction-and-all-prime-second-case-exclusion-for-11-11-p) · [Related note](../../proofs/ElevenElevenPCMAndSecondCase.md) · [Lean (supporting steps)](../../lean/ElevenElevenPCMAndSecondCase.lean) · [Computation (supporting steps)](../../scripts/verify_eleven_eleven_p_cm_second_case.py) · [Source record (JSON)](../records/eleven-eleven-p-cm-reduction-and-all-prime-second-case.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ElevenElevenPCMAndSecondCase.md](../../proofs/ElevenElevenPCMAndSecondCase.md) — Written proof of Theorem 1 (CM reduction for p∉{2,3,11}) and Theorem 2 (exclusion of p ∣ c for every prime p≥2, with the consequence gcd(n,c)=1 for exponent n).
- **Computation · support** · [verify_eleven_eleven_p_cm_second_case.py](../../scripts/verify_eleven_eleven_p_cm_second_case.py) — Zero mathematical anomalies and zero floats across all suites.
  - Pure-stdlib zero-float (and zero AST Div) verification of C₁₁ discriminants, twists, 58 nodal slopes, class group of B=(-1,-1)&#95;K (mass 155/132), 11×11 Brandt matrices using non-split D₂₄ model at q∈{3,23,43,67,89,109}, all-conjugate elimination across &#91;5,10000&#93;&#92;{11}, p=5 nilpotent block &amp; mod-5 m&#95;{J₀} uniqueness, 274 non-ordinary primes (M⁴=0) and 26 ordinary primes (Stickelberger + Weil bound + Jacobi parity) in &#91;5,2000&#93;, and control/boundary cases.
- **Lean · support** · [ElevenElevenPCMAndSecondCase.lean](../../lean/ElevenElevenPCMAndSecondCase.lean) `Beal.ElevenElevenPCMAndSecondCase.ordinary_b1_b3_contradiction` — Formally certifies kraus&#95;coefficients&#95;check, nodal&#95;identity&#95;C11, field&#95;K11&#95;eichler&#95;and&#95;inertias, f3&#95;charpoly&#95;and&#95;eliminations, cartier&#95;manin&#95;acyclic&#95;9&#95;classes, cm&#95;step&#95;mod&#95;11, weil&#95;bound&#95;ordinary&#95;case, and ordinary&#95;b1&#95;b3&#95;contradiction with zero sorry and standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2205.15861>) — Billerey–Chen–Dieulefait–Freitas Vol. I (arXiv:2205.15861v5), Thms 1.5, 4.8, 5.16, 7.6, 8.3, Props 6.1, 6.5, 9.2.
- **Reference** · [doi.org](<https://doi.org/10.24033/bsmf.1779>) — Raynaud (1974), Théorème 3.3.3 and Corollaire 3.3.6 (finite flat group schemes over e&lt;p-1 DVRs).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_eleven_eleven_p_cm_second_case.py
lake env lean lean/ElevenElevenPCMAndSecondCase.lean
```

</details>

**Extends**

- [For a¹¹+b¹¹=c^n, does twisting the Type-2 Freitas curve E&#95;{(a,b)}^{(1,2,4)} by -11ε₄ over ℚ(ζ₁₁)^+ prove 4|ab unconditionally for all exponents n≥2?](signatures.md#four-divides-ab-for-11-11-n)

<a name="four-divides-ab-and-second-case-for-13-13-p"></a>

### For a¹³+b¹³=cⁿ, what follows for every n, for a prime divisor p of n, and for the second case when n=p?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) (abc≠0, gcd(a,b,c)=1) to a¹³+b¹³=c^n (n≥2) or a¹³+b¹³=c^p (prime p), at unrestricted height and prime support away from the exponent.
- **Input** · No nontrivial primitive solutions exist for n∈{2,3,5,13} (Bennett–Skinner 2004; Bennett–Vatsal–Yazdani 2004; Best–Dahmen–Freitas 2025 Theorem 1.1; Wiles 1995). For every prime p≥5, p≠13, Best–Dahmen–Freitas (arXiv:2510.12092v2, Theorem 1.2, Propositions 4.1–4.2, eq. (5.13)) prove 13∤c and that the BCDF Frey curve E&#95;{a,b}/ℚ(√13) has potentially good reduction at 2 with v&#95;2(Δ&#95;min)=4, irreducible mod-p representation, and satisfies ρ̄&#95;{E&#95;{a,b},p} ≃ ρ̄&#95;{E&#95;{1,0},p} or ρ̄&#95;{E&#95;{1,1},p}. [arxiv.org](<https://arxiv.org/abs/2510.12092>)
- **Input** · BCDF (Trans. Amer. Math. Soc. 371, 2019, §7.1, Lemma 5) establish the exact Weierstrass model of E&#95;{a,b} over ℤ&#91;(1+√13)/2&#93;, Δ(E&#95;{a,b})=2⁴·3¹²·13·ψ₁₃(a,b)², and multiplicative bad reduction outside 2,13 precisely at primes dividing ψ₁₃(a,b) (with residual characteristic ≡ 1 mod 13). Serre's Open Image Theorem over number fields (Invent. Math. 15, 1972, Theorem 2) and Raynaud's classification of finite flat group schemes over unramified DVRs (Bull. SMF 102, 1974, Corollary 3.4.4) supply mod-ℓ surjectivity and unramified local p-torsion matching. [arxiv.org](<https://arxiv.org/abs/1703.06530>)

**Conclusion under these assumptions**

(1) For every integer n≥2, every nontrivial primitive solution to a¹³+b¹³=c^n satisfies 4|ab and 2∤c (alongside 13∤c); (2) for every prime p≥5 dividing n with p≠13, after writing cⁿ=(c^(n/p))^p, ρ̄&#95;{E&#95;{a,b},p} ≃ ρ̄&#95;{E&#95;{1,0},p} exclusively (eliminating E&#95;{1,1} unconditionally); (3) for every prime p, a¹³+b¹³=c^p has no nontrivial primitive solution with p|φ₁₃(a,b)=(a¹³+b¹³)/(a+b), so p|c forces p|a+b; and (4) on a set of primes p of natural density 1 (including p∈{2,3,5,7,11,13} unconditionally without GRH, all 609/609 split primes in &#91;17,10000&#93;, and all 20/20 inert primes in &#91;17,200&#93;), a¹³+b¹³=c^p has no nontrivial primitive solution with p|c.

**Argument**

Parts (1)–(2): exactness of the 2-adic Artin conductor for potentially good reduction (|I&#95;2^img| | 24, coprime to p≥5) rules out 2‖ab by twisting by χ&#95;{-1} (uniform shift (α,1+α,1) puts E&#95;{a,b}^{(-1)} in Kodaira type IV with v&#95;2(N)=2 vs E&#95;{1,1}^{(-1)} type III with v&#95;2(N)=3) and rules out 2|c (32|a+b, in fact any 4|a+b) by base change to the degree-8 3-torsion field M=K(P) of E&#95;{1,-1} (uniformizer π=2/(y-1-α), E&#95;{a,b}/M&#95;{q'} has type IV&#42; with v&#95;{q'}(N)=2 vs E&#95;{1,0}/M&#95;{q'} type I&#95;0&#42; with v&#95;{q'}(N)=4), leaving 4|ab and v&#95;2(N(E&#95;{a,b}))=3≠4=v&#95;2(N(E&#95;{1,1})). Part (3): p|φ₁₃(a,b)=ψ₁₃ψ₁₃^σ forces p≡1 mod 13 (p≥53) and multiplicative-vs-good matching a&#95;p(E&#95;{1,0})=±1 at a split prime p|ψ₁₃, contradicted by full 𝔽&#95;p-rational 2-torsion splitting (x-3(B-A))(x-3(2A+B))(x+3(A+2B)) forcing a&#95;p(E&#95;{1,0}) even. Part (4): p|a+b gives E&#95;{a,b}≡E&#95;{1,-1} mod p; unramified connected–étale + Raynaud matching over K&#95;p forces a&#95;p(E&#95;{1,-1})≡a&#95;p(E&#95;{1,0}) mod p for all split and inert p≥5, p≠13 (eliminating p=5,7,11 immediately), while q∈{17,23,29} certifies non-CM (discriminants -67,-59,-43) and pairwise Goursat non-entanglement (all 6 pairwise gcds = 8) across all 4 conjugates {E&#95;{1,-1},E&#95;{1,-1}^σ,E&#95;{1,0},E&#95;{1,0}^σ}, giving wreath-product Chebotarev upper density ≤ Π&#95;{i=1}^r 9/(ℓ&#95;i-1) → 0.

**Attribution and scope**

Best, Dahmen and Freitas supply the two comparison curves and the restriction at 13. The local calculations distinguish the curves. The density statement about p ∣ c is weaker than an exclusion for every prime.

**Why it mattered in the search**

Extends the repo's exact 2-adic twisting, 3-torsion base-change, cyclotomic 2-torsion splitting, and Serre–Goursat–Chebotarev second-case elimination from rational Frey curves over ℚ ((2,3,p), (3,3,p), (5,5,p), (7,7,p)) to Hilbert-modular Frey curves over real quadratic fields, advancing the Oct 2025 Best–Dahmen–Freitas frontier for (13,13,n).

**What this argument left unresolved**

The first-case branch matching the trivial solution (1,0,1)→E&#95;{1,0} (4|ab, 2∤c, 13∤c, p∤c, ρ̄&#95;{E&#95;{a,b},p} ≃ ρ̄&#95;{E&#95;{1,0},p}) and the natural-density-0 set of trace-collision primes in the second case remain open for general primes p≥7 (p=7 solved under GRH by Best–Dahmen–Freitas 2025).

**Sources cited in the record** · [S042](../sources/s001.md#s042) [S075](../sources/s001.md#s075) [S252](../sources/s226.md#s252) [S324](../sources/s301.md#s324)

[Catalogue entry](../../research/catalogue/part-05.md#unconditional-4-divides-ab-2-nmid-c-and-second-case-exclusion-for-13-13-n) · [Related note](../../proofs/ThirteenThirteenP.md) · [Lean (supporting steps)](../../lean/ThirteenThirteenP.lean) · [Computation (supporting steps)](../../scripts/verify_thirteen_thirteen_p.py) · [Source record (JSON)](../records/four-divides-ab-and-second-case-for-13-13-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThirteenThirteenP.md](../../proofs/ThirteenThirteenP.md) — Complete proof of unconditional 4|ab and 2∤c for all n≥2, elimination of E&#95;{1,1} for all prime divisors p≥5 of n (p≠13), all-prime p∤φ₁₃(a,b), unconditional exclusion of p|c at p∈{5,7,11}, and wreath-product Serre–Goursat–Chebotarev natural-density-1 exclusion of p|c across all split and inert primes.
- **Computation · support** · [verify_thirteen_thirteen_p.py](../../scripts/verify_thirteen_thirteen_p.py) — Independently derives a&#95;4, a&#95;6, Δ; verifies all 48 mod-8 classes, E&#95;{1,-1}/M&#95;{q'} type IV&#42; (v(N)=2) vs E&#95;{1,0}/M&#95;{q'} type I&#95;0&#42; (v(N)=4), all 6 pairwise Goursat gcds = 8 at q∈{17,23,29}, 99/99 full 2-torsion splitting at both split primes, 0/3 inert collisions at {5,7,11}, 0/609 split full collisions in &#91;17,10000&#93;, and 0/20 inert collisions in &#91;17,200&#93;.
  - Cyclotomic derivation in ℤ&#91;ζ₁₃&#93;, all 48 coprime mod-8 classes for E&#95;{a,b} and E&#95;{a,b}^{(-1)}, exact local Tate algorithm in degree-8 field M&#95;{q'}, GL&#95;2(𝔽&#95;ℓ) fiber bounds for ℓ∈{3,5,7}, all 99 primes p≡1 mod 13 and all 609 split primes in &#91;17,10000&#93;, and all 23 inert primes in {5,7,11}∪&#91;17,200&#93;.
- **Lean · support** · [ThirteenThirteenP.lean](../../lean/ThirteenThirteenP.lean) `Beal.ThirteenThirteenP.tate_2ab_and_twist_type_IV` — Formally proves specializations&#95;invariants, tate&#95;2ab&#95;and&#95;twist&#95;type&#95;IV, tate&#95;4ab&#95;type&#95;III, tate&#95;4apb&#95;type&#95;III, tate&#95;E11&#95;and&#95;twist, two&#95;torsion&#95;splits&#95;over&#95;ring, non&#95;cm&#95;and&#95;goursat&#95;non&#95;entanglement, and inert&#95;coset&#95;density&#95;bound with standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2510.12092>) — Best–Dahmen–Freitas (Oct 2025, arXiv:2510.12092v2), Theorem 1.1 (n=5), Theorem 1.2 (13∤c), Propositions 4.1–4.2 and eq. (5.13).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1703.06530>) — Billerey–Chen–Dieulefait–Freitas (Trans. Amer. Math. Soc. 371, 2019), §7.1 Frey curve E&#95;{a,b}/ℚ(√13), Lemma 5, and Proof of Theorem 7(B).
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01405086>) — Serre (Invent. Math. 15, 1972), Theorem 2 (Open Image over number fields) and Propositions 11–12.
- **Reference** · [doi.org](<https://doi.org/10.24033/bsmf.1779>) — Raynaud (Bull. Soc. Math. France 102, 1974), Corollary 3.4.4 (tame inertia weights of simple finite flat group schemes of rank p² over unramified DVRs with e &lt; p-1).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_thirteen_thirteen_p.py
lake env lean lean/ThirteenThirteenP.lean
```

</details>

**Extends**

- [Combining BCDF Vol. II Theorem 1.2 with our (7,7,p) local dichotomy, do 4|ab and density-1 exclusion of p|c hold unconditionally for a⁷+b⁷=c^n?](signatures.md#unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p)

**See also**

- [Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4|ab and eliminate level 400 (including 400d) for all primes p≥7?](signatures.md#four-divides-ab-for-five-five-p)

<a name="nineteen-nineteen-n-two-adic-exclusion"></a>

### For a^{19}+b^{19}=dc^p (p≥5, p≠19, no prime ℓ≡1 mod 19 dividing d) and Beal signature (19,19,n) (n≥2), does v₂(ab)≠1 hold unconditionally?

- **Setting** · Part (1): p≥5 is a rational prime with p≠19, d∈ℤ&#92;{0} is divisible by no prime ℓ≡1 mod 19, and (a,b,c)∈ℤ³ satisfies a^{19}+b^{19}=dc^p with gcd(a,b)=1. Part (2): n≥2 is any integer and (a,b,c)∈ℤ³ satisfies a^{19}+b^{19}=c^n with abc≠0 and gcd(a,b,c)=1 (covering all three positive Beal placements of (19,19,n)).
- **Input** · Derickx–Najman–Siksek (Algebra &amp; Number Theory 14, 2020; arXiv:1901.03436, Thm. 4) prove modularity of every elliptic curve over a totally real cubic field. Freitas–Siksek (Compos. Math. 151, 2015; arXiv:1307.3162, Thm. 7, assembling Fujiwara 2006, Jarvis 1999/2004, Rajaei 2001) give Hilbert level lowering for modular elliptic curves when p≥5 and e(q/p)&lt;p-1. Carayol (Ann. Sci. ÉNS 19, 1986, Thm. (A)), Jacquet–Langlands (1970, Thm. 16.1), Bushnell–Henniart (2006, §56), Tate/Ogg–Saito/Kraus (1990), Darmon–Merel (1997, Main Theorem), and Wiles (1995) supply local-global compatibility, definite quaternionic transfer, Kodaira/inertia identification, and small-exponent/19-th-power exclusions. [arxiv.org](<https://arxiv.org/abs/1901.03436>)

**Conclusion under these assumptions**

Unconditionally: (1) for every prime p≥5 with p≠19 and every d∈ℤ&#92;{0} divisible by no prime ℓ≡1 mod 19, a^{19}+b^{19}=dc^p has no integer solution with gcd(a,b)=1 and v₂(ab)=1; (2) for every integer n≥2, every nontrivial primitive integer solution (a,b,c) to a^{19}+b^{19}=c^n satisfies v₂(ab)≠1 (i.e., either 4|ab or 2|c).

**Argument**

Reduce Part (2) to Part (1) (d=1, prime p≥5, p≠19) via Darmon–Merel (2|n, 3|n) and Wiles (19|n). Over the unique totally real cubic subfield K₀=ℚ(t)⊂ℚ(ζ₁₉)^+ (t³+t²-6t-7=0, disc=19², h^+(K₀)=1, ζ&#95;{K₀}(-1)=-1, 𝔮₂=(2) inert of norm 8, (19)=𝔮₁₉³), twist Freitas's Type-I {1,7,8}-orbit curve E&#95;{a,b} by the unit u₁=1+t of norm +1. Away from 2·3·19 (and away from ℓ≡1 mod 19 which cannot divide d), E:=E&#95;{a,b}^{(u₁)} is semistable with p|v&#95;𝔮(Δ&#95;min) (good reduction at (3) and primes above 7,11). At 𝔮₂, 2‖ab universally yields Kodaira type IV (f=2, tame inertia order 3); at 𝔮₁₉, reduction is Type II or IV (f=2, tame inertia order 6 or 3). Irreducibility at 𝔮₂ (N(𝔮₂)=8≡-1 mod 3), modularity (Derickx–Najman–Siksek), level lowering (Freitas–Siksek), Carayol, and Jacquet–Langlands to B=(-1,-1)&#95;{K₀} (4 ideal classes of unit indices &#91;12,3,3,1&#93;, Eichler mass 7/4) transfer ρ̄&#95;{E,p} to M&#95;2^B(χ₃,ψ) (ψ∈{ψ₃,ψ₆}) of exact dimension 39. Exhaustive Frobenius trace sets T₇ (5 triples) and T₁₁ (7 triples) matched against the 39×39 Brandt matrices over ℤ&#91;ζ₃&#93; yield determinant GCDs dividing 2^{13}·3 at q=7 (ruling out p≥5, p≠7,19) and dividing 2^{15} at q=11 (ruling out p=7).

**Attribution and scope**

The Frey curve construction is due to Freitas. Here the twist and local calculation address valuation exactly one at 2. The coefficient d in the first statement makes that equation more general than Beal.

**Why it mattered in the search**

Extends unconditional 2-adic 2‖ab elimination beyond the 4|ab results for (5,5,n), (7,7,n), (11,11,n), and (13,13,n) to the degree-3 totally real subfield K₀⊂ℚ(ζ₁₉)^+, handling a non-empty 39-dimensional quaternionic Brandt space with level 𝔮₂²𝔮₁₉² via exact determinants at two split primes (q=7 and q=11).

**What this argument left unresolved**

Excluding the remaining 4|ab, 2|c, and 19|c branches of a^{19}+b^{19}=c^n (where every local twist of E&#95;{a,b} over K&#95;{0,𝔮₂} has conductor exponent ≥3 rather than 2, matching the Type II/III trivial solutions (1,0,1) and (1,-1,0)) remains open.

**Sources cited in the record** · [S030](../sources/s001.md#s030) [S050](../sources/s001.md#s050)

[Catalogue entry](../../research/catalogue/part-01.md#unconditional-two-adic-exclusion-for-19-19-n) · [Related note](../../proofs/NineteenNineteenNTwoAdic.md) · [Lean (supporting steps)](../../lean/NineteenNineteenNTwoAdic.lean) · [Computation (supporting steps)](../../scripts/verify_nineteen_nineteen_n_two_adic.py) · [Source record (JSON)](../records/nineteen-nineteen-n-two-adic-exclusion.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [NineteenNineteenNTwoAdic.md](../../proofs/NineteenNineteenNTwoAdic.md) — Complete unconditional proof of Part (1) (a^{19}+b^{19}=dc^p, v₂(ab)≠1) and Part (2) (a^{19}+b^{19}=c^n, v₂(ab)≠1).
- **Computation · support** · [verify_nineteen_nineteen_n_two_adic.py](../../scripts/verify_nineteen_nineteen_n_two_adic.py) — Zero anomalies across all checks; all q=7 determinant GCDs divide 2^{13}·3 and all q=11 determinant GCDs divide 2^{15} (elapsed 31.35s).
  - Pure-stdlib zero-float verification: K₀ unit group &amp; h^+(K₀)=1; all 256 (a,b) mod 16 + boundary controls under 2-adic Tate; all 72 nonzero (a,b) mod 9; 259 19-adic Type II/IV tests; 4 maximal orders of B=(-1,-1)&#95;{K₀} (disc 19⁸·2⁶, mass 7/4); 39×39 Brandt matrices for ψ₁, ψ₃, ψ₆ at q=7,11,31 with Cremona controls 38a1/38b1/76a1 and all 36 commutativity pairs; exact determinant GCDs over ℤ&#91;ζ₃&#93; across all 5 triples in T₇ and 7 triples in T₁₁; and Diophantine sweep across 82 full-factored pairs + 2028 pairs + 1000 large pairs.
- **Lean · support** · [NineteenNineteenNTwoAdic.lean](../../lean/NineteenNineteenNTwoAdic.lean) `Beal.NineteenNineteenNTwoAdic.universal_q2_type_IV` — Formally certifies cubic&#95;field&#95;invariants, eichler&#95;mass&#95;and&#95;brandts&#95;dim, universal&#95;q2&#95;type&#95;IV, controls&#95;delta&#95;v2, and trace&#95;sets&#95;q7&#95;and&#95;q11 with zero sorry and standard axioms only.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1901.03436>) — Derickx–Najman–Siksek (2020), Theorem 4 (modularity of elliptic curves over totally real cubic fields).
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1307.3162>) — Freitas–Siksek (2015), Theorem 7 (Hilbert level lowering for p≥5).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_nineteen_nineteen_n_two_adic.py
lake env lean lean/NineteenNineteenNTwoAdic.lean
```

</details>

**See also**

- [For a¹¹+b¹¹=c^n, does twisting the Type-2 Freitas curve E&#95;{(a,b)}^{(1,2,4)} by -11ε₄ over ℚ(ζ₁₁)^+ prove 4|ab unconditionally for all exponents n≥2?](signatures.md#four-divides-ab-for-11-11-n)

<a name="second-case-density-for-2-3-p-and-3-4-p"></a>

### For what prime densities is the second case p|ab of a²+b³=c^p excluded?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) (|a|,|b|,|c|&gt;1, gcd(a,b,c)=1) to a²+b³=c^p for prime p≥17, and Beal signature (3,4,p) equalities via (a,b,c)=(A²,±B,±C).
- **Input** · Whenever p|ab (so p∤c), Freitas–Naskręcki–Stoll's twisted Frey curve E&#95;{(a,b,c)}^{(d)} matches one of seven elliptic curves E' of conductor supported on {2,3} and satisfies exact Frobenius trace equality a&#95;p(E&#95;{(a,b,c)}^{(d)})=a&#95;p(E'); moreover Bilu–Parent–Rebolledo eliminates CM curve 27a1 for p≡1 (mod 3) and 288a1 for p≡1 (mod 4), while 4|a excludes 27a1 at every p (FNS Table 1, row i&#95;2=2). [WitnessThrough3510.md](../../proofs/WitnessThrough3510.md)
- **Input** · For any non-CM elliptic curve E'/ℚ, the mod-m Galois representation is surjective onto ∏ GL&#95;2(𝔽&#95;{ℓ&#95;i}) for all m composed of distinct primes ℓ&#95;i exceeding an explicit bound M(E') (Serre 1972 Open Image Theorem). [doi.org](<https://doi.org/10.1007/BF01405086>)

**Conclusion under these assumptions**

Independently of total witness failure (at every height and every prime support away from p): (1) p|a is excluded on density 1 of primes p≡1 mod 4 (natural density 1/2), including Beal even-cube (3,4,p) with p|A; (2) p|b is excluded on density 1 of primes p≡1 mod 3 (natural density 1/2); (3) 4|a ∧ p|b is excluded on density 1 of primes p≡1,5,7 mod 12 (natural density 3/4), including Beal even-fourth-power (4,3,p) with p|B; (4) the entire second case p|ab is excluded simultaneously on density 1 of primes p≡1 mod 12 (natural density 1/4), excluding (3,4,p) with even label 3 or 4 on density 1 of p≡1 mod 12 under total witness failure; and (5) on density 1 of primes p≡11 mod 12 with p|ab, all five non-CM comparison curves fail, leaving only CM non-split Cartan curves 27a1 and 288a1. Finite scans across 17≤p≤5000 verify exclusions for 279/327 (1 mod 4), 271/328 (1 mod 3), 112/158 (1 mod 12), 488/497 (p≢11 mod 12, 4|a ∧ p|b), and 155/166 (11 mod 12 non-CM).

**Argument**

When p|ab, j(E&#95;{(a,b,c)}^{(d)})≡1728 or 0 (mod p) places a&#95;p(E') either at 0 (supersingular residues) or inside 4p−a&#95;p²=d&#95;0 y² with d&#95;0∈{1,3} and a&#95;p≠0 (ordinary residues). Using Bilu–Parent–Rebolledo and ordinary-vs-supersingular mismatches eliminates the two CM curves 27a1 and 288a1 in the stated mod-12 classes. For the five non-CM curves (all j-invariants outside the 13 rational CM values), Serre's Open Image Theorem, exact conjugacy-class counts in GL&#95;2(𝔽&#95;ℓ) (uniformly ≤5/8 for trace-norm sets and ≤5/24 for trace-zero sets at ℓ≥5), and Chebotarev's Density Theorem show that collision primes have natural density 0.

**Why it mattered in the search**

Extends the trace exclusions proved for 1093 and 3511 to positive-density sets of all primes p≥17 without requiring total witness failure, proving that the second case p|ab (and total-failure (3,4,p)) fails for density 1 of primes p≡1 mod 12 (and 4|a ∧ p|b for density 3/4 of all primes).

**What this argument left unresolved**

The first case p∤ab (p|c), the density-0 collision primes where a non-CM comparison trace hits the CM Frobenius norm or 0, and non-split Cartan CM curves (27a1 at p≡2 mod 3 and 288a1 at p≡3 mod 4) remain open.

**Sources cited in the record** · [S252](../sources/s226.md#s252) [S789](../sources/s751.md#s789)

[Catalogue entry](../../research/catalogue/part-05.md#prime-density-exclusions-for-the-second-case-of-2-3-p-and-3-4-p) · [Related note](../../proofs/SecondCase23pDensity.md) · [Lean (supporting steps)](../../lean/SecondCase23pDensity.lean) · [Computation (supporting steps)](../../scripts/verify_second_case_23p_density.py) · [Source record (JSON)](../records/second-case-density-for-2-3-p-and-3-4-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SecondCase23pDensity.md](../../proofs/SecondCase23pDensity.md) — Proves the CM trace-norm and supersingular separation, the Serre–Chebotarev density-zero lemma for the five non-CM FNS curves via GL&#95;2(𝔽&#95;ℓ) conjugacy counts, all five density conclusions modulo 12, the Beal (3,4,p) applications, and the 17≤p≤5000 finite scan.
- **Computation · support** · [verify_second_case_23p_density.py](../../scripts/verify_second_case_23p_density.py) — Verifies all 5 non-CM j-invariants, exact GL&#95;2(𝔽&#95;ℓ) fractions (5/8, 3/4, 3/8 at 3; 7/12, 5/8, 5/24 at 5; 9/16, 7/12, 7/48 at 7), and exact exclusion counts 279/327, 271/328, 112/158, 488/497 (exceptions &#91;61,157,433,577,601,769,1741,3529,3889&#93;), and 155/166.
  - All 7 FNS j-invariants, exhaustive GL&#95;2(𝔽&#95;ℓ) conjugacy counts for ℓ∈{3,5,7}, and exact Frobenius traces a&#95;p across all primes 17≤p≤5000.
- **Lean · support** · [SecondCase23pDensity.lean](../../lean/SecondCase23pDensity.lean) `Beal.SecondCase23pDensity.j0_trace_disc_three_square` — Formally proves j1728&#95;trace&#95;disc&#95;square, j0&#95;trace&#95;disc&#95;three&#95;square, j0&#95;traces&#95;nonzero, gl2&#95;partition&#95;identity, gl2&#95;density&#95;uniform&#95;bounds, and non&#95;cm&#95;j&#95;invariants&#95;outside&#95;cm with standard axioms only.
- **Written argument · support** · [WitnessThrough3510.md](../../proofs/WitnessThrough3510.md) — Supplies exact good-reduction Frobenius trace equality a&#95;p(E&#95;{(a,b,c)}^{(d)})=a&#95;p(E') for all primes p≥17 with p|ab.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf>) — Freitas–Naskręcki–Stoll (Compositio Math. 156, 2020) Lemma 2.1, Proposition 2.2, Tables 1–4, and Lemma 6.1 (via Bilu–Parent–Rebolledo) for x²+y³=z^p.
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01405086>) — Serre (Invent. Math. 15, 1972) Theorem 2 (Open Image Theorem) and Propositions 11–12.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_second_case_23p_density.py
lake env lean lean/SecondCase23pDensity.lean
```

</details>

**Extends**

- [Does every primitive Beal equality with all prime exponents at most 3510 have a retained odd witness?](curves.md#retained-witness-through-exponent-3510)

<a name="second-case-density-one-for-two-cubes"></a>

### Does the second case p|ab of a³+b³=c^p fail on a density-one set of primes?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) (abc≠0, gcd(a,b,c)=1) to a³+b³=c^p for prime p≥17, including primitive Beal equalities with two cubes A³,B³ and a prime power C^p.
- **Input** · Freitas (2016, Theorem 3) excludes all primes p≥17 with p≡2 mod 3, and for p≡1 mod 3 Kraus (1998) and Freitas (2016, §2) prove E&#95;{a,b}^{(-3)}&#91;p&#93;≃W&#91;p&#93; where W=24a4 (Y²=X³−X²+X, Δ=−48, j=2048/3 non-CM). [arxiv.org](<https://arxiv.org/pdf/1601.06361>)
- **Input** · Good reduction at p≥17 with p∤c forces exact integer trace equality a&#95;p(E)=a&#95;p(24a4) by Serre (1972, Propositions 11–12) and Hasse's bound, and the Serre–Chebotarev lemma on non-CM curves makes 4p−a&#95;p(24a4)²=3y² have natural density 0. [SecondCase23pDensity.md](../../proofs/SecondCase23pDensity.md)

**Conclusion under these assumptions**

Independently of total witness failure (at every height and prime support away from p): (1) whenever p≥17, p≡1 mod 3, and p|ab, exact equality a&#95;p(E&#95;{a,b}^{(-3)})=a&#95;p(24a4) holds, a&#95;p(24a4) is even, and p=(a&#95;p(24a4)/2)²+3y² for some nonzero integer y; (2) the second case p|ab of a³+b³=c^p has no nontrivial primitive solutions on a set of primes of natural density 1; (3) in the surviving two-cube subcase A³+(±B)³=(C₀²)^q of WieferichTotalFailure.md, any surviving q&gt;6.7×10^{15} must satisfy both 2^{q−1}≡1 mod q² and q=(a&#95;q(24a4)/2)²+3y²; and (4) across all 1223 primes 17≤p≤10000, 1202 (98.28%, including 588/609 in p≡1 mod 3) are excluded directly via Freitas and 24a4 without Chen–Siksek Theorem 2.

**Argument**

When p|ab (so p∤c), E&#95;{a,b}^{(-3)} and 24a4 both have good reduction at p, equating a&#95;p(E)=a&#95;p(24a4). Modulo p, the Frey twist reduces to Y²=X³+u³ (u∈{-3b,3a}⊂𝔽&#95;p×), an ordinary j=0 quadratic twist of Y²=X³+1; full 2-torsion of 24a4 over 𝔽&#95;p for p≡1 mod 3 makes a&#95;p(24a4) even and yields p=(a&#95;p(24a4)/2)²+3y². Since j(24a4)=2048/3 is non-CM, SecondCase23pDensity.md gives density 0 for collisions in 1 mod 3, and Freitas gives 2 mod 3.

**Why it mattered in the search**

Applies the good-reduction trace + Serre–Chebotarev machine to Kraus and Freitas's single non-CM curve 24a4, raising known second-case prime density for two cubes from 0.844 to natural density 1 and imposing the 24a4 Frobenius norm condition on the remaining Beal two-cube total-failure branch.

**What this argument left unresolved**

The first case p∤ab (p|c) of a³+b³=c^p and the density-0 set of collision primes above 10⁹ satisfying p=(a&#95;p(24a4)/2)²+3y² remain open.

**Sources cited in the record** · [S152](../sources/s151.md#s152)

[Catalogue entry](../../research/catalogue/part-05.md#density-one-exclusion-for-the-second-case-of-two-cubes) · [Related note](../../proofs/SecondCase33pDensity.md) · [Lean (supporting steps)](../../lean/SecondCase33pDensity.lean) · [Computation (supporting steps)](../../scripts/verify_second_case_33p_density.py) · [Source record (JSON)](../records/second-case-density-one-for-two-cubes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SecondCase33pDensity.md](../../proofs/SecondCase33pDensity.md) — Proves the 24a4 good-reduction trace equation, evenness of a&#95;p(24a4) for p≡1 mod 3, natural density 1 via Serre–Chebotarev and Freitas (2016), the Beal two-cube total-failure corollary, and the finite scan to 10000.
- **Computation · support** · [verify_second_case_33p_density.py](../../scripts/verify_second_case_33p_density.py) — Verifies c4=-32, Δ=-48, j=2048/3, cross-checks ap&#95;24a4&#95;fast vs ap&#95;24a4&#95;euler on 17..79, verifies 4|(p+1−a&#95;p) for all 609 primes p≡1 mod 3, confirms 588/609 exclusions (1202/1223 total) and the 21 collision primes.
  - Weierstrass invariants of 24a4 and Frobenius traces across all 1223 primes 17≤p≤10000.
- **Lean · support** · [SecondCase33pDensity.lean](../../lean/SecondCase33pDensity.lean) `Beal.SecondCase33pDensity.curve_24a4_invariants` — Formally proves curve&#95;24a4&#95;invariants (j=2048/3 non-integral), frey&#95;33p&#95;discriminant, even&#95;trace&#95;reduces&#95;four&#95;p&#95;to&#95;p, two&#95;torsion&#95;discriminant&#95;24a4, and two&#95;cube&#95;second&#95;case&#95;even&#95;rhs with standard axioms only.
- **Written argument · support** · [SecondCase23pDensity.md](../../proofs/SecondCase23pDensity.md) — Supplies the Serre–Chebotarev density-0 lemma for 4p−a&#95;p(E')²=3y² on any non-CM elliptic curve E'/ℚ.
- **Written argument · support** · [WitnessThrough3510.md](../../proofs/WitnessThrough3510.md) — Supplies good-reduction exact Frobenius trace equality a&#95;p(E)=a&#95;p(W) for primes p≥17.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1601.06361>) — Freitas (2016, Theorem 3 and §2) eliminates p≡2 mod 3 (p≥17) and establishes E&#95;{a,b}^{(-3)}&#91;p&#93;≃24a4&#91;p&#93; for p≡1 mod 3.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_second_case_33p_density.py
lake env lean lean/SecondCase33pDensity.lean
```

</details>

**Extends**

- [For what prime densities is the second case p|ab of a²+b³=c^p excluded?](signatures.md#second-case-density-for-2-3-p-and-3-4-p)
- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

<a name="full-second-case-density-for-two-cubes-and-2-3-p"></a>

### Does the full second case p|abc fail on density 1 for a³+b³=c^p and density 1 (for p|c) for a²+b³=c^p?

- **Setting** · Consider nontrivial primitive integer solutions (a,b,c) to a³+b³=c^p (abc≠0) and a²+b³=c^p (|a|,|b|,|c|&gt;1), gcd(a,b,c)=1, for prime p≥17, including Beal signatures (3,3,p) and (3,4,p).
- **Input** · When p|c, both E&#95;{a,b}^{(-3)} (for a³+b³=c^p at p≡1 mod 3) and E&#95;{(a,b,c)}^{(d)} (for a²+b³=c^p) have multiplicative reduction at p, while their matched comparison curves (24a4 and the seven FNS curves) have good reduction at p. [SecondCase33pDensity.md](../../proofs/SecondCase33pDensity.md)
- **Input** · Natural density 1 exclusions for p|ab in a³+b³=c^p and mod-12 densities for p|ab in a²+b³=c^p are established, together with the Serre–Chebotarev machine on non-CM elliptic curves. [SecondCase23pDensity.md](../../proofs/SecondCase23pDensity.md)
- **Input** · Tate uniformization and Serre's local p-torsion classification (1972, Propositions 11–12; equivalently Kraus–Oesterlé Proposition 3(iii) / Billerey–Chen–Dieulefait–Freitas Proposition 7.1) equate Frobenius traces modulo p at multiplicative-vs-good reduction. [arxiv.org](<https://arxiv.org/pdf/1703.06530#page=19>)

**Conclusion under these assumptions**

Independently of total witness failure (at every height and prime support away from p): (1) for every prime p≥17, a³+b³=c^p has no nontrivial primitive solution with p|c, so combining with SecondCase33pDensity.md excludes the full second case p|abc on natural density 1 of all primes; (2) for a²+b³=c^p, p|c is excluded on natural density 1 of all primes (verified on 1197/1223 = 97.87% of primes 17≤p≤10000, including 1093 and 3511), with all-prime elimination of 27a1, 288a1, 96a1 and p≡2 mod 3 elimination of 54a1 via rational 2- and 3-torsion; and (3) combining with SecondCase23pDensity.md excludes p|ac on density 1/2 (p≡1 mod 4), p|bc on density 1/2 (p≡1 mod 3), 4|a ∧ p|bc on density 3/4 (p≢11 mod 12), and the entire second case p|abc on density 1/4 (p≡1 mod 12).

**Argument**

Matching Tate uniformization (χ&#95;p η ⊕ η) at multiplicative p against Serre's local ordinary/supersingular classification at good p and Hasse's bound |a&#95;p|≤2√p &lt; p−1 for p≥7 forces a&#95;p(E')=±1. Rational 2-torsion (0,0) makes a&#95;p even for 24a4, 288a1, and 96a1 (ruling them out for every p≥17), rational 3-torsion (1,4) on 54a1 gives 3|(p+1−a&#95;p) (ruling it out for p≡2 mod 3 and ruling out +1 for p≡1 mod 3), Bilu–Parent–Rebolledo + supersingularity exclude 27a1, and Serre's Open Image Theorem + exact GL&#95;2(𝔽&#95;ℓ) trace-±1 counts 2ℓ(ℓ²−ℓ−1)/|GL&#95;2| ≤ 19/48 (ℓ≥5) + Chebotarev give density 0 for the four remaining non-CM curves.

**Why it mattered in the search**

Closes the remaining multiplicative-at-p factor p|c across all primes ≥17 for two cubes and on density 1 for (2,3,p), upgrading p|ab exclusions to full second-case p|abc exclusions and bypassing the non-split Cartan curve 288a1 when p|c via rational 2-torsion.

**What this argument left unresolved**

The true first case p∤abc remains open for both a³+b³=c^p and a²+b³=c^p, as do the density-0 collision primes for p|c on a²+b³=c^p and the non-split Cartan CM curves on p|ab of a²+b³=c^p.

**Sources cited in the record** · [S162](../sources/s151.md#s162) [S252](../sources/s226.md#s252)

[Catalogue entry](../../research/catalogue/part-05.md#full-second-case-exclusions-for-two-cubes-and-2-3-p) · [Related note](../../proofs/SecondCaseCDensity.md) · [Lean (supporting steps)](../../lean/SecondCaseCDensity.lean) · [Computation (supporting steps)](../../scripts/verify_second_case_c_density.py) · [Source record (JSON)](../records/full-second-case-density-for-two-cubes-and-2-3-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SecondCaseCDensity.md](../../proofs/SecondCaseCDensity.md) — Proves the multiplicative-at-p a&#95;p=±1 lemma for p≥7, the all-prime p|c exclusion on 24a4 for a³+b³=c^p, the torsion eliminations on 288a1, 96a1, 54a1, the GL&#95;2(𝔽&#95;ℓ) Serre–Chebotarev density-0 lemma for a&#95;p=±1, the combined p|abc densities, and the scan to 10000.
- **Computation · support** · [verify_second_case_c_density.py](../../scripts/verify_second_case_c_density.py) — Verifies (0,0)&#91;2&#93; on 24a4, 288a1, 96a1, (1,4)&#91;3&#93; on 54a1, GL&#95;2(𝔽&#95;ℓ) counts (10/16 at 3, 19/48 at 5, 41/144 at 7), 3|(p+1−a&#95;p(54a1)) across all 1223 primes, and 1197/1223 exclusions for p|c (26 collision primes, excluding 1093 and 3511).
  - Rational 2- and 3-torsion checks, exhaustive GL&#95;2(𝔽&#95;ℓ) trace-±1 counts for ℓ∈{3,5,7}, and Frobenius traces across all 1223 primes 17≤p≤10000.
- **Lean · support** · [SecondCaseCDensity.lean](../../lean/SecondCaseCDensity.lean) `Beal.SecondCaseCDensity.hasse_forces_pm_one` — Formally proves hasse&#95;forces&#95;pm&#95;one (p≥7), even&#95;trace&#95;ne&#95;pm&#95;one, three&#95;torsion&#95;54a1&#95;check, three&#95;torsion&#95;trace&#95;excludes&#95;2mod3, and gl2&#95;trace&#95;pm&#95;one&#95;count&#95;and&#95;bound (|T&#95;ℓ|/|GL&#95;2|≤19/48 for ℓ≥5) with standard axioms only.
- **Written argument · support** · [SecondCase33pDensity.md](../../proofs/SecondCase33pDensity.md) — Supplies the natural-density-1 exclusion of p|ab in a³+b³=c^p and reduction of p≡1 mod 3 to 24a4.
- **Written argument · support** · [SecondCase23pDensity.md](../../proofs/SecondCase23pDensity.md) — Supplies the mod-12 density exclusions for p|ab in a²+b³=c^p.
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01405086>) — Serre (Invent. Math. 15, 1972) Theorem 2 and Propositions 11–12.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1703.06530#page=19>) — Billerey–Chen–Dieulefait–Freitas (Trans. Amer. Math. Soc. 371, 2019), Proposition 7.1 (level raising at p modulo p forcing a&#95;p≡±1 mod p).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_second_case_c_density.py
lake env lean lean/SecondCaseCDensity.lean
```

</details>

**Extends**

- [Does the second case p|ab of a³+b³=c^p fail on a density-one set of primes?](signatures.md#second-case-density-one-for-two-cubes)
- [For what prime densities is the second case p|ab of a²+b³=c^p excluded?](signatures.md#second-case-density-for-2-3-p-and-3-4-p)

<a name="two-right-base-primes-at-a-shared-odd-exponent"></a>

### What prime divisor congruence is forced when an odd prime divides both left exponents?

- **Setting** · Let A,B be positive and coprime and let A^r+B^s=C^u, u&gt;2, with nonnegative integer exponents.
- **Additional condition** · An odd prime q divides both r and s.

**Conclusion under these assumptions**

Two distinct primes divide C. At least one is congruent to 1 modulo 2q.

**Argument**

Factor the odd power sum and compute the multiplicative order at a prime outside the linear factor.

**Attribution and scope**

Th0rgal’s earlier note states the same two-prime conclusion. The contribution here is a local proof in Lean. See [the earlier statement and its scope](../METHODS.md#existing-results-and-independent-checks).

[Precedents and comparison](../METHODS.md#existing-results-and-independent-checks)

**Why it mattered in the search**

This eliminates every prime-power right base in the branch with a shared odd prime, at arbitrary exponents and height.

**What this argument left unresolved**

Coprime left exponents carry no shared odd prime. Right bases with the required factors survive this test.

**Sources cited in the record** · [S357](../sources/s301.md#s357)

[Catalogue entry](../../research/catalogue/part-11.md#prime-factors-and-ideal-classes) · [Lean (claim)](../../lean/Beal.lean) · [Source record (JSON)](../records/two-right-base-primes-at-a-shared-odd-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · claim** · [Beal.lean](../../lean/Beal.lean) `Beal.two_prime_divisors_of_common_exponent` — Returns distinct primes of C and proves divisibility of one prime minus one by 2q.
- **Reference** · [github.com](<https://github.com/Th0rgal/beal-conjecture-lean/blob/main/Research/BEAL_FRONTIER_AUDIT_2026-07-24.md>) — Prior statement in Th0rgal’s frontier audit, sections 4–5, for the shared odd prime branch. The local argument is checked separately.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>

**See also**

- [How many distinct primes must the right base have when the left exponents share an odd divisor?](congruences.md#prime-factors-and-ideal-classes)
