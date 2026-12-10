# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify generation of the strict ideal quotient under GRH for its quadratic characters."""

import argparse
import json
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import product
from operator import xor
from pathlib import Path

from flint import arb, ctx, fmpq, fmpz, nmod_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_middle19_valuations import IDENTITY, POINTS, binary_basis, orbits, spread_group


TEST_BOUND = 20000
SCALE = 10**10
DISCRIMINANT = 2**72 * 3**24 * 5**27 * 19**44
# Absolute residue degrees and multiplicities, using the local fields in CubicTower19.md.
EXCEPTIONAL = {2: {2: 6}, 3: {2: 3, 4: 6}, 5: {9: 3}, 19: {1: 8, 2: 1}}


def absolute_patterns(relative):
    """Combine relative degree and marked-orbit counts at inert and split rational primes."""
    absolute = defaultdict(set)
    for left in relative:
        cases = [(2, left)] + [(1, left + right) for right in relative]
        for base_degree, places in cases:
            counts, marked = Counter(), Counter()
            for degree, count, number_marked in places:
                counts[base_degree * degree] += count
                marked[base_degree * degree] += number_marked
            shape = tuple(sorted(counts.elements()))
            pattern = tuple((d, n, marked[d]) for d, n in sorted(counts.items()))
            absolute[base_degree, shape].add(pattern)
    return absolute


def sign_patterns():
    """For each splitting type, enumerate counts of negative local characters by residue degree."""
    relative = set()
    for g in spread_group():
        sums = [(len(orbit), reduce(xor, orbit)) for orbit in orbits(POINTS, IDENTITY, g)]
        degrees = Counter(d for d, _ in sums)
        for linear_form in range(64):
            negative = Counter(d for d, v in sums if (v & linear_form).bit_count() % 2)
            relative.add(tuple((d, n, negative[d]) for d, n in sorted(degrees.items())))

    absolute = absolute_patterns(relative)
    check(len(absolute) == 65 and sum(map(len, absolute.values())) == 274, "Unexpected Frobenius patterns")
    return absolute


def selected_primes(data, bound):
    """Read the actual factor-base columns and restrict their verified binary relations."""
    selected, count, rank = {}, 0, 0
    for row in data["places"]:
        p = row["p"]
        factors = [tuple(g) for g in row["factors"]]
        check(
            p not in selected and p not in EXCEPTIONAL and factors == sorted(set(factors), key=lambda g: (len(g), g)),
            "Invalid prime or column order in the relation export",
        )
        chosen = [g for g in factors if p ** (len(g) - 1) <= bound]
        selected[p] = set(chosen)
        count += len(chosen)
        check(all(0 < r < 1 << len(factors) for r in row["relations_mod_2"]), "Invalid relation mask")
        rank += sum(r.bit_length() <= len(chosen) for r in binary_basis(row["relations_mod_2"]))
    return selected, count, rank


def possible_shapes(factors):
    # The field is unramified here. Above a repeated degree-d residue factor of multiplicity
    # two, the prime degrees can be d,d or 2d. A simple factor gives precisely one prime.
    options = []
    for g, multiplicity in factors:
        d = g.degree()
        check(multiplicity in (1, 2), "Unexpected multiplicity in the compact field equation")
        options.append(((d,),) if multiplicity == 1 else ((d, d), (2 * d,)))
    return {tuple(sorted(d for part in choice for d in part)) for choice in product(*options)}


@lru_cache(maxsize=None)
def weights(norm):
    # Starting with the lower weight for each positive term, flipping an odd power
    # to a negative term costs its lower plus upper weight. All stored bounds are integers.
    if norm >= TEST_BOUND:
        return 0, 0
    positive = penalty = 0
    power, exponent = norm, 1
    log_norm, log_bound = arb(norm).log(), arb(TEST_BOUND).log()
    while power < TEST_BOUND:
        weight = SCALE * log_norm / arb(power).sqrt() * (1 - exponent * log_norm / log_bound)
        lower = int(weight.lower().floor().unique_fmpz())
        upper = int(weight.upper().ceil().unique_fmpz())
        check(0 <= lower <= upper, "Invalid outward-rounded prime weight")
        positive += lower
        if exponent % 2:
            penalty += lower + upper
        power *= norm
        exponent += 1
    return positive, penalty


def contribution(p, pattern):
    total = 0
    for d, count, negative in pattern:
        positive, penalty = weights(p**d)
        total += count * positive - negative * penalty
    return total


def verify(data, bound):
    check(1 < bound <= data["norm_bound"] < TEST_BOUND, "Invalid generator bound")
    selected, count, rank = selected_primes(data, bound)
    polynomial = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    patterns = sign_patterns()
    total = 0
    seen = set()
    for p in range(2, TEST_BOUND):
        if not fmpz(p).is_prime():
            continue
        if p in EXCEPTIONAL:
            total += contribution(p, [(d, n, 0) for d, n in EXCEPTIONAL[p].items()])
            continue
        h = nmod_poly(polynomial, p)
        if p * p >= TEST_BOUND and not h.roots():
            continue
        factors = h.factor()[1]
        chosen = selected.get(p, set())
        covered = set()
        if chosen:
            check(all(n == 1 for _, n in factors), "An indexed prime entered the factor base")
            by_degree = defaultdict(set)
            for g, _ in factors:
                by_degree[g.degree()].add(tuple(map(int, g)))
            check(chosen <= set.union(*by_degree.values()), "An exported column is not a prime factor")
            covered = {d for d, group in by_degree.items() if group <= chosen}
            seen.add(p)
        base_degree = 1 if p % 5 in (1, 4) else 2
        local = [
            contribution(p, pattern)
            for shape in possible_shapes(factors)
            for pattern in patterns.get((base_degree, shape), ())
            if all(negative == 0 for d, _, negative in pattern if d in covered)
        ]
        check(local, f"No compatible local sign pattern at {p}")
        total += min(local)

    check(seen == {p for p, factors in selected.items() if factors}, "Missed a generator prime")
    left = fmpq(total, SCALE)
    right = (
        arb(DISCRIMINANT).log() / 2
        - fmpq(19, 10) * 54
        - fmpq(785, 1000) * 6
        + (fmpq(2468, 1000) * 54 + fmpq(1832, 1000) * 6) / arb(TEST_BOUND).log()
    )
    check(arb(left) > right, f"The explicit-formula test is inconclusive: {left} <= {right}")
    print(f"Signed prime sum at least {left}; GRH upper bound {right.str(14)}.")
    print(f"Under GRH these {count} prime ideals of norm <= {bound} generate Q.")
    print(f"The supplied relations have rank {rank} on these columns, giving q <= {count - rank}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("relations", type=Path, help="JSON export of verify_class_relations19.py")
    parser.add_argument("--bound", type=int, default=3500, help="maximum norm of retained columns")
    args = parser.parse_args()
    with ctx.workprec(128):
        verify(json.loads(args.relations.read_text()), args.bound)
