"""Reader's editions of the research records. Topics are editorial, not priority judgments."""

from pathlib import Path
import json
from collections import defaultdict
from urllib.parse import urlsplit
from functools import lru_cache
from html import unescape
import re

ROOT = Path(__file__).resolve().parent.parent


DIR_BUCKETS = ("proofs", "lean", "scripts", "data")


def _clean_local_path(src: str) -> str | None:
    if not src or src.startswith(("http://", "https://")):
        return None
    path_part = src.split("#", 1)[0].lstrip("./")
    return path_part or None


def files_for(record: dict) -> dict[str, list[str]]:
    buckets: dict[str, set[str]] = {b: set() for b in DIR_BUCKETS}
    candidates = [record.get("source", "")]
    for h in record.get("hypotheses", []):
        if "source" in h:
            candidates.append(h["source"])
    for ev in record.get("evidence", []):
        if "source" in ev:
            candidates.append(ev["source"])
    for raw in candidates:
        path = _clean_local_path(raw)
        if not path:
            continue
        top = path.split("/", 1)[0]
        if top in buckets:
            buckets[top].add(path)
    return {k: sorted(v) for k, v in buckets.items()}


# Stable paths and an explicit reading order for the proof families.
TOPICS = {
    "strategy": ("The search for a global bound",
        "A primitive counterexample would give coprime positive X + Y = H. The aim was to force H into an existing verified range. The search and unit tables are external inputs. The archive applies filters and compares the resulting thresholds.",
        "BealComparison FullConjecture PowerRadicals BoundedRadicalQuality PrimitiveEqualityCount PrimitivePowerAmplification LeastHeightDescent RadicalOrientations RadicalInertia"),
    "abc": ("Rational abc and power factors",
        "For the bounds based on Alpöge, Anonymous and Claude’s project 11, compare a direct substitution with two changes to the proof. We first reduce the number of variables and then share a denominator relation across five tests. The probe calculation separately studies OpenAI’s method. The spectral estimate was developed after the Beal proof. Its local weights and the Witt transport have different hypotheses.",
        "AbcExplicit AbcProbeBudget AbcPowerSlots AbcVanishing OrdinaryTest WittTransport SpectralFactors CoupledSiegel JointSiegel MordellUnits"),
    "polynomials": ("Polynomial tests and divisibility",
        "A divisibility condition can force large coefficients in an auxiliary polynomial. These calculations ask what the specified tests cost. A lower bound for one class of tests leaves other auxiliary spaces available.",
        "ThreeContact MixedContact AuxiliaryDivisibility WronskianLifts CubeWronskian PowerWronskian"),
    "quartic": ("Fourth powers and trace fields",
        "In V⁴ + WY² = Zᵐ, W records a squarefree part. Put back the requirement that WY² is itself a higher power only when a result calls for it. The trace and local tests below explain the choice of fields for the subsequent descents.",
        "QuarticTraceField QuarticTraceSquares QuarticTraceUnits QuarticTraceSupport QuarticTracePower QuarticProjectionBounds QuarticRay QuarticSupport QuarticInertia QuarticExponentPlace QuarticUniform QuarticPairs"),
    "descent": ("Small twists and paired descents",
        "Follow the restrictions on W, the parity of Z and the distinction between a rank bound and an exact classification. The calculations at 31 and 71 treat arbitrary positive Y. The paired tests ask whether both elliptic curves can accommodate the same trace.",
        "QuarticDescent QuarticChabauty QuarticRankThree QuarticSeptic QuarticSecond QuarticDyadic QuarticKummer QuarticJointLift QuarticLocalPair QuarticCompanions"),
    "signatures": ("Fixed exponent patterns",
        "A signature lists the three exponents in the order used in that equation. Several notes allow signs or a coefficient. A second-case result concerns divisibility by the exponent prime and need not exclude every solution. Keep the exceptional primes and density statements separate.",
        "ThreeFivePSecondCase ThreeFivePExtended ThreeFourPSymplecticSecondCase FiveFivePTwist SevenSevenPSecondCase SevenSevenPUpgrade SevenSevenPAllPrimes ElevenElevenPTwist ElevenElevenPCMAndSecondCase ThirteenThirteenP NineteenNineteenNTwoAdic SecondCase23pDensity SecondCase33pDensity SecondCaseCDensity"),
    "curves": ("Curves for the (3, 5, p) equation",
        "A modular restriction can leave a curve whose rational points still have to be determined. At 11, 19 and 31 the roles of the curve, the rank calculation and the local exclusion differ. The proof directory also lists intermediate constructions.",
        "CuspExclusion CuspLog19 CuspLog31 TorusClass19 VaryingPrime JointCuspRunge WitnessThrough3510"),
    "modular": ("Frey curves and modular comparisons",
        "The idea is to attach an elliptic curve to a hypothetical equality and compare its reductions with those of reference curves. Check where modularity, a fixed exponent or a local hypothesis enters the argument.",
        "AdaptedFrey DiagonalFreyPrime DirectCompanionIsogeny FixedFreyTargets FreyConductorCoverage FreyIsogenyUnitPairs FreyQuotientSize FullLevelFreyCongruences HilbertSources JointFreyComparisons Level135 ModularDegree ModularityBridge SingleFreyPrime ToricIsogenyHeight TwoFreyTargetPrimes WholeFreySpaces"),
    "division": ("Division fields and marked points",
        "These arguments use field extensions obtained by taking torsion points or dividing a distinguished point. The arithmetic of a particular point can impose stronger restrictions than the existence of the field alone.",
        "FreyDivisionFields YaoDivision HigherYaoQuotients SplitYaoSupport LiftedPointHeight MarkedComponentHeight MarkedPrimitiveDivisors MarkedVectorQuotients MixedTwoDivision SmallTraceGroups TwistedPicardPeriod"),
    "witness": ("Witness primes and failures of detection",
        "A witness is a prime satisfying the detection condition in a particular test. Distinguish what follows if one exists from an argument forcing one. Failure of a test can be informative even when no Beal equality realizes that failure.",
        "ReciprocalWitnesses ReciprocalWitnessesV2 ReciprocalRadical AllThreeTotalFailure DisjointWitnessFailure TotalWitnessFailure WieferichTotalFailure WitnessedBaseOrders WitnessedNormIdeals TwoWitnessExponents FreyWitnessFrobenius ForcedFreyDivisor BaseDivisorOrders OddCompanionWitness HeightBaseFrobenius"),
    "support": ("Radicals and prime support",
        "The radical is the product of the distinct primes dividing a positive integer. The bounds vary according to which primes, multiplicities or squarefree parts are held fixed. A finite bound depending on that information is different from a uniform cutoff.",
        "BalancedOutsidePrimes CommonEvenOrderPrimes CommonPowerFreePrimes ExponentDepths FixedSquarefreeExponentProduct HalfRadical LeastBasePrime MedianBasePrime MiddleBaseLocalization OddMultiplicityHeight OnePrimeOnASummand OutsidePowerPrimes PowerSUnitHeight RetainedPrimeAllocations RetainedPrimeHeight SharedPowerCofactor SharedWholeTerms WholeBaseLogarithms"),
    "remainders": ("Remainders and companion powers",
        "After one large power is removed from a term, what can the remainder tell us about the other two terms? The results distinguish restrictions on both companions from bounds on just one. Read the role of each denominator carefully.",
        "CharacteristicCompanion CompanionCarrierControls CompanionExponentDivisors CompanionGapDenominators ConcentratedMiddlePrime JointRemainderTraces MedianPowerRemainders MedianTarget OneRemainder PairedMultiplicities RemainderMedian SmallerSummandRoots"),
    "gaps": ("Gaps between powers",
        "An unusually small difference can force information about valuations or an exponent. The comparison may need a second candidate or a height assumption, both of which limit its use on a single equality.",
        "BinomialPowerGap CohnHeight ExponentGap ExtractedHeightGap GapPrimeTraces PerfectPowerGap SummandGapDoubling SummandGapValuation ThreePowers"),
    "squares": ("Squares and fourth powers",
        "Here a square condition can be an intermediate relaxation. Check exactly when a square root must itself be a power and which squarefree part is bounded.",
        "FourthPowerAndSquare FourthPowerCovers FourthPowerSquareBranch MarkedTenSquare OddQuarticExponents OddSquareNeighbors OddSquareWitnesses OrderedSquareRoots PairedSquareTargetCurves QuadraticPowerDescent ShallowSquarePairs SquareBranchCubeRadical SquareNormHalves SquarePairDetection SquareProductDescent SquareSummandThree SquareTargetLevels TwiceSquareHalfPowers"),
    "cubes": ("Cubes, partitions and halving",
        "Several tests start from a rational point associated to the sum. The existence of a rational half or a prescribed cube class is an additional restriction unless the note derives it. Keep signed sums separate from positive ones.",
        "ComplementaryCubicPowers ConjugateHalfNorms CubePartitionDepths CubicClassSieve CubicNormExclusion CubicNormFactor CubicPairDetection CubicSupport CubicTargetAtThree EvenCubicPairing FermatCubicDenominator FixedCompanionCubes FixedCubeHeight PrimitiveCubicPoint RationalCubePartitions SignedHalfCurves"),
    "binomial": ("Binomial factors and missing roots",
        "Factoring a difference of powers leads to ratios in a number field. When a ratio has a power root one can exploit it directly. When it does not, trace or approximation arguments replace that step. The root hypothesis is essential.",
        "BinomialDifferenceUnits BinomialFactorGrid BinomialFactorOrders BinomialGridHeight BinomialHeightGap BinomialPadeSeparation BinomialRatioInertia BinomialUnitHeight FullPhaseFibres GlobalRootHeight PrimeDegreeLattice RamifiedBinomialClasses RequiredBinomialReductions SimultaneousBinomial SingleBinomialApproximation SplitBinomialChords TwoBinomialDiscriminants"),
    "traces": ("Trace units and conjugates",
        "A bound on the number of possible units need not bound the size of even one. These notes compare conjugates, norms and inverse images to see which kind of bound survives as the degree varies.",
        "TraceUnitHeight TraceOrbit CommonTraceNorm EqualExponentPhases ExactTracePrimes InverseTraceCount InverseTraceLine JointTracePrime QuadraticPhases RealQuadraticTraces RestrictedTraceSupport RootUnitPairs"),
    "cubic-units": ("Cubic units and ramification",
        "Here the degree-three field comes from a cubic factor of the equation. The restrictions on the primes that ramify, the unit rank and the allowed local classes determine which height arguments apply.",
        "CubicRadicalCutoff CubicRamifiedExclusion CubicRamifiedPrimeBound CubicTraceUnit CubicUnitFamily CubicUnitHeights CubicUnitLattice RankOneCubicRatio"),
    "cubic-residues": ("Ratios modulo the cubic denominator",
        "For coprime positive X and Y, the ratio X/Y is a cube root of unity modulo G = X² + XY + Y². How much of the original pair can we recover from short representatives of residue classes? These tests also show what is lost when a third base varies independently.",
        "CubicCollisions CubicProfiles CubicSigned CubicJacobi CubicReciprocity"),
    "phase": ("The exponent 23 calculation",
        "The central branch has P = 2²³ − 1 and exponent a = 1 + 69j. The calculations separate residue classes called phases. Showing that two candidates cannot be close in height does not rule out a single candidate.",
        "CubicOrbitArithmetic CubicRayCompensation CubicSplitMass CubicReferenceDifference CubicTraceRecovery CubicTraceDenominator CubicDenominatorCutoff CubicPade23Sharp CubicPadeInfinity CubicPhaseContact CubicPhaseUniqueness CubicCrossPhase CubicMixedContact CubicPairTrace CubicTriple CubicPhaseSets"),
    "covers": ("Covers, conics and rational points",
        "Passing to a covering curve preserves specified data from the equality. A point on a quotient may lose some of those conditions. These records spell out the difference between constructing a map, bounding its image and excluding a lift.",
        "BoundaryImages ConicClusterInertia ConicPowerFactors CyclicCoverReduction DeckOrbitHeights DiagonalSextic FiniteBrauerTests FourConicFactorQuotients IntrinsicFactorMultipliers JointFactorSelmer MixedPowerAssignments MixedPrimitiveLists MovingPrimePlus MovingPrimeRunge MovingSupportRunge SexticPointProjections"),
    "congruences": ("Congruences and reciprocity",
        "The local calculations use residue, order and character tests. Many controls deliberately preserve only part of the original equation. A counterexample to such a test need not satisfy the whole equation.",
        "BalancedCharacters CofactorReciprocity ConjugateFrobenius DyadicCoordinateIndex DyadicQuadraticMoves EvenRightBase EulerPeriodTest JointOrientations JointPureKernels MiddleRayRanks MixedOddTarget OddOrderDescent OddTargetDepth OutsideHeisenberg OutsideRayCompatibility SharedPrimeGauss UnmatchedDyadicPowers"),
    "lehmer": ("Lehmer sequences and primitive divisors",
        "A prime divisor occurring for the first time in a sequence may constrain an exponent. The notes examine when that prime has the required local behaviour, and how exceptional indices affect the conclusion.",
        "ComplementaryLehmerPowers DescendedLehmerObstructions EisensteinSupport LehmerBaseResidues"),
    "lattices": ("Lattices, inverses and carries",
        "The goal is to turn simultaneous divisibility conditions into a bound or a smaller candidate. Examples in relaxed lattices test which information would have to come from the original equality.",
        "BaseRatioDescent BoundedCovers EuclideanSplits IncomingCarries InverseHeight JointCarryClasses LatticeNeighbors MinimumCovers NeighborCarries NeighborDispersion ShallowTransfer SixShifts TangentBox TangentDepths TangentNormalization TangentRows TangentSpread"),
}


# A few entries are recorded directly in the catalogue without a separate proof note.
SPECIAL = {
    "a-fourth-power-and-a-square-as-summands": "squares",
    "all-exponents-through-base-six": "strategy",
    "all-noncuspidal-field-parameters": "congruences",
    "finite-search-through-base-256": "strategy",
    "shallow-congruence-for-an-integral-binomial-root": "binomial",
    "two-right-base-primes-at-a-shared-odd-exponent": "signatures",
}
FAMILIES = {name: key for key, (_, _, names) in TOPICS.items() for name in names.split()}


def family(row):
    paths = [row["source"]] + [e["source"] for e in row["evidence"]]
    notes = [p for p in paths if p.startswith("proofs/")] or files_for(row)["proofs"]
    return Path(notes[0].split("#")[0]).stem if notes else None


def chapter(row):
    if row["id"] in SPECIAL:
        return SPECIAL[row["id"]]
    name = family(row)
    if name not in FAMILIES:
        raise ValueError(f"Assign a topic in result_guide.py for {row['id']} ({name})")
    return FAMILIES[name]


def reading_path(row):
    return f"results/{chapter(row)}.md#{row['id']}"


def plain(value):
    """Records contain plain Unicode mathematics. Preserve literal products and inequalities."""
    text = " ".join(value.split())
    for old, new in [("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ("\\", "&#92;"),
                     ("*", "&#42;"), ("_", "&#95;"), ("`", "&#96;"), ("$", "&#36;"),
                     ("[", "&#91;"), ("]", "&#93;"), ("~", "&#126;")]:
        text = text.replace(old, new)
    return text


@lru_cache(maxsize=1)
def catalogue():
    """Preserve old Results.md anchors while linking directly to the complete discussion."""
    locations = {}
    index = ["# Results and verification", "",
             "The detailed catalogue follows the original order of the notes. "
             "Use [results by question](research/CLAIMS.md) to browse by topic, "
             "[the notation guide](research/NOTATION.md) for conventions or "
             "[verification commands](research/catalogue/reproduce.md) to replay a calculation. "
             "[OpenAI proved Beal’s conjecture](proofs/BealComparison.md).", ""]
    for page in sorted((ROOT / "research/catalogue").glob("*.md")):
        text = page.read_text()
        index += ["## " + text.splitlines()[0].removeprefix("# "), ""]
        for depth, title in re.findall(r"^(##+) (.+)$", text, re.M):
            anchor = re.sub(r"[^\w -]", "", unescape(title.strip()).lower()).replace(" ", "-")
            if anchor in locations:
                raise ValueError(f"Duplicate catalogue heading {title}")
            location = f"research/catalogue/{page.name}#{anchor}"
            locations[f"Results.md#{anchor}"] = location
            indent = "  " * (len(depth) - 2)
            index.append(f'{indent}- <a name="{anchor}"></a>[{title}]({location})')
        index.append("")
    return locations, index


def cite(path, title=None):
    path = catalogue()[0].get(path, path)
    url = urlsplit(path)
    if url.scheme:
        label = title or url.netloc.removeprefix("www.")
        return f"[{label}](<{path}>)"
    return f"[{title or Path(url.path).name}](../../{path})"


def detail(row, records, discussion, methods, citations):
    key = row["id"]
    outcome = row["outcome"]
    heading = {
        "proved": "Conclusion under these assumptions",
        "refuted": "Statement refuted",
        "open": "Unproved target",
        "bounded": "Finite result",
        "inconclusive": "Proposed statement left undecided",
    }[outcome]
    work = {
        "proved": "Argument", "refuted": "How the test fails", "open": "Route considered",
        "bounded": "Calculation", "inconclusive": "What was tried",
    }[outcome]
    items = row["evidence"]
    parts = [f'<a name="{key}"></a>', "", "### " + plain(row["question"]), ""]
    for role, name in [("setting", "Setting"), ("extra", "Additional condition"), ("reported", "Input")]:
        for h in row["hypotheses"]:
            if h["role"] == role:
                source = " " + cite(h["source"]) if h.get("source") else ""
                parts += [f"- **{name}** · {plain(h['statement'])}{source}"]
    parts += ["", f"**{heading}**", "", plain(row["claim"]), "", f"**{work}**", "", plain(row["method"]), ""]
    if key in discussion:
        parts += ["**Attribution and scope**", "", discussion[key], ""]
    if key in methods:
        parts += [f"[Precedents and comparison](../{methods[key]})", ""]
    parts += ["**Why it mattered in the search**", "", plain(row["connection"]), "",
              "**What this argument left unresolved**", "", plain(row["remaining"]), ""]
    if citations[key]:
        parts += [citations[key], ""]
    proof = files_for(row)["proofs"]
    main = row["source"]
    links = [cite(main, "Read the note" if main.startswith("proofs/") else "Catalogue entry")]
    if proof and main.startswith("Results"):
        links.append(cite("proofs/" + family(row) + ".md", "Related note"))
    for kind, label in (("lean_proof", "Lean"), ("computation", "Computation")):
        group = [e for e in items if e["kind"] == kind]
        if group:
            example = next((e for e in group if e["covers"] == "claim"), group[0])
            scope = "claim" if example["covers"] == "claim" else "supporting steps"
            links.append(cite(example["source"], f"{label} ({scope})"))
    links += [f"[Source record (JSON)](../records/{key}.json)", "[Index](../CLAIMS.md)"]
    parts += [" · ".join(links), ""]
    names = {"written_proof": "Written argument", "lean_proof": "Lean", "computation": "Computation",
             "counterexample": "Counterexample", "reference": "Reference"}
    if items:
        parts += ["<details>", "<summary>Evidence, sources and exact scope</summary>", ""]
        for e in items:
            kind = e["kind"]
            label = names[kind]
            if kind != "reference":
                label += " · " + ("claim" if e["covers"] == "claim" else "support")
            suffix = f" `{e['declaration']}`" if e.get("declaration") else ""
            parts.append(f"- **{label}** · {cite(e['source'])}{suffix} — {plain(e['scope'])}")
            for extra in ("domain", "witness"):
                if extra in e:
                    parts.append(f"  - {plain(e[extra])}")
        commands = dict.fromkeys(e["command"] for e in items if "command" in e)
        if commands:
            parts += ["", "Recorded checks from the repository root", "", "```sh", *commands, "```"]
        parts += ["", "</details>", ""]
    relations = {"depends_on": "Uses", "extends": "Extends", "consults": "See also",
                 "refutes": "Refutes", "supersedes": "Replaces"}
    for relation, label in relations.items():
        others = [records[x["id"]] for x in row.get("related", []) if x["relation"] == relation]
        if others:
            parts += [f"**{label}**", ""]
            for other in others:
                path = reading_path(other).removeprefix("results/")
                parts.append(f"- [{plain(other['question'])}]({path})")
            parts.append("")
    return parts


def build_guides(rows, methods, citations):
    records = {r["id"]: r for r in rows}
    discussion = json.loads((ROOT / "research/contributions.json").read_text())
    if unknown := set(discussion) - set(records):
        raise ValueError(f"Review entries with no record: {unknown}")
    groups = defaultdict(list)
    for row in rows:
        groups[chapter(row)].append(row)
    guides = {"../Results.md": catalogue()[1]}
    for slug, entries in groups.items():
        title, intro, stems = TOPICS[slug]
        order = stems.split() + [None]
        entries.sort(key=lambda r: (order.index(family(r)), r["id"]))
        doc = [f"# {title}", "", "[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · "
               "[Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)", "", intro, "",
               "These are historical results. An open question or a remaining gap describes that stage "
               "of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. "
               "A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. "
               "Priority is a separate question.", "", "## Questions", ""]
        for row in entries:
            doc.append(f"- [{plain(row['question'])}](#{row['id']}) · {row['outcome']}")
        doc += ["", "## Statements and arguments", ""]
        for row in entries:
            doc.extend(detail(row, records, discussion, methods, citations))
        guides[f"results/{slug}.md"] = doc
    guides["../proofs/README.md"] = proof_index(rows)
    formal = [r for r in rows if any(e["kind"] == "lean_proof" and e["covers"] == "claim" for e in r["evidence"])]
    lean = ["# Lean proofs in this archive", "", "[Verification guide](../research/REPRODUCE.md) · "
            "[All results](../research/CLAIMS.md) · [Proof notes](../proofs/README.md)", "",
            "The archive includes proofs of complete statements and lemmas used inside longer written arguments. "
            "For example, [WittTransport](WittTransport.lean) proves a polynomial lemma used in the "
            "[vanishing argument](../proofs/AbcVanishing.md). The application still needs bounds on the "
            "polynomials it constructs.", "", "## Statements with a full Lean proof recorded", "",
            "Each link gives the exact hypotheses. A proof of an implication can assume an external theorem. "
            "The list follows the scope assigned in the records. It does not count individual Lean declarations.", ""]
    for r in formal:
        sources = sorted({e["source"] for e in r["evidence"] if e["kind"] == "lean_proof" and e["covers"] == "claim"})
        links = " · ".join(f"[{Path(f).name}](../{f})" for f in sources)
        lean.append(f"- [{plain(r['question'])}](../research/{reading_path(r)}) · {links}")
    lean += ["", "## Supporting lemmas", "",
             "In [results by question](../research/CLAIMS.md), **Lean (part)** identifies partial verification. "
             "Expand the evidence under a statement to find the declaration, its role and the recorded command. "
             "[BealComparison](BealComparison.lean) compares theorem statements. OpenAI’s proof is in "
             "[the external project](../proofs/BealComparison.md)."]
    guides["../lean/README.md"] = lean
    return guides


def proof_index(rows):
    """Show a primary question where possible. A note can also be cited only as background."""
    by_file = defaultdict(list)
    for row in rows:
        for path in files_for(row)["proofs"]:
            by_file[path].append(row)
    sections = defaultdict(list)
    for path in sorted((ROOT / "proofs").glob("*.md")):
        if path.name == "README.md":
            continue
        title = path.read_text().splitlines()[0].removeprefix("# ")
        title = title.replace("[", "&#91;").replace("]", "&#93;")
        line = f"- [{title}]({path.name})"
        refs = by_file[f"proofs/{path.name}"]
        if refs:
            first = min(refs, key=lambda r: (family(r) != path.stem, r["id"]))
            topic = chapter(first)
            label = "Statement and scope" if family(first) == path.stem else "Used in an argument"
            line += f" · [{label}](../research/{reading_path(first)})"
        else:
            topic = "background"
        sections[topic].append(line)
    doc = ["# Proof notes by topic", "", "[Overview](../README.md) · [Notation](../research/NOTATION.md) · "
           "[Results by question](../research/CLAIMS.md) · [Credits](../research/CONTEXT.md)", "",
           "Each title opens a mathematical note. The second link gives one question the note addresses "
           "or an argument that cites it. Some notes cover several steps. A use as background does not "
           "establish every claim in a note.", "",
           "For a first example, try the [equation with coefficient 71](QuarticRankThree.md). "
           "For rational abc, start with [the five tests](AbcVanishing.md).", ""]
    for slug in [*TOPICS, "background"]:
        if slug in sections:
            title = TOPICS[slug][0] if slug in TOPICS else "Additional notes and historical reviews"
            doc.append(f"- [{title}](#notes-{slug})")
    for slug in [*TOPICS, "background"]:
        if slug not in sections:
            continue
        doc += ["", f'<a name="notes-{slug}"></a>', ""]
        if slug == "background":
            doc += ["## Additional notes and historical reviews", "",
                    "These files have no direct citation in the structured records. Most concern "
                    "auxiliary curves, including calculations at levels 19 and 31.", ""]
        else:
            title, intro, _ = TOPICS[slug]
            doc += ["## " + title, "", intro, "", f"[All questions in this topic](../research/results/{slug}.md)", ""]
        doc.extend(sections[slug])
    return doc
