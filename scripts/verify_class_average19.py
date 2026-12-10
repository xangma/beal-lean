# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Apply the explicit formula to spaces of strict quadratic characters of E."""

import json
from collections import Counter
from functools import lru_cache, reduce
from math import lcm
from operator import xor

from flint import arb, ctx, fmpq, fmpz, nmod_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_class_generators19 import DISCRIMINANT, EXCEPTIONAL, absolute_patterns, possible_shapes
from verify_middle19_valuations import IDENTITY, POINTS, orbits, spread_group


RATIONAL_PRIME_BOUND = 1000
SCALE = 10**8
# Values of the even step function on the shells [(j-1)*3/2, j*3/2).
SHELLS = (100, 97, 91, 81, 69, 54, 37, 17)


def forced_patterns():
    """Count the Frobenius orbits whose vector sum is zero, grouped by residue degree."""
    relative = set()
    for g in spread_group():
        cycles = orbits(POINTS, IDENTITY, g)
        count = Counter(map(len, cycles))
        forced = Counter(len(orbit) for orbit in cycles if reduce(xor, orbit) == 0)
        relative.add(tuple((d, n, forced[d]) for d, n in sorted(count.items())))
    absolute = absolute_patterns(relative)
    check(len(absolute) == 65 and sum(map(len, absolute.values())) == 90, "Wrong orbit-sum patterns")
    return absolute


def triangles():
    """Write the convolution of the even step function with itself in the basis (L-|x|)_+."""
    rectangles = [(i + 1, v - w) for i, (v, w) in enumerate(zip(SHELLS, SHELLS[1:] + (0,), strict=True))]
    terms = Counter()
    for i, a in rectangles:
        for j, b in rectangles:
            terms[i + j] += a * b
            terms[abs(i - j)] -= a * b
    return [(fmpq(3 * j, 2), c) for j, c in sorted(terms.items()) if j and c]


def analytic_terms(terms):
    # Integral of min(x,L)[54/(2sinh(x/2))+6/(2cosh(x/2))] dx, using a geometric tail.
    pi = arb.pi()
    constant = arb(DISCRIMINANT).log() - 54 * (arb.const_euler() + (8 * pi).log()) - 3 * pi
    arch = pole = 0
    for width, factor in terms:
        width = arb(width)
        integral = 54 * pi**2 / 2 + 24 * arb.const_catalan()
        for k in range(64):
            r = fmpq(2 * k + 1, 2)
            integral -= (54 + 6 * (-1) ** k) * (-r * width).exp() / r**2
        r = fmpq(129, 2)
        tail = 60 * (-r * width).exp() / (r**2 * (1 - (-width).exp()))
        integral -= arb(0).union(tail)
        arch += factor * (width * constant + integral)
        pole += 16 * factor * ((width / 2).cosh() - 1)
    return arch, pole


def prime_sum(terms):
    patterns = forced_patterns()
    polynomial = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    norm_bound = int(arb(terms[-1][0]).exp().floor().unique_fmpz())

    @lru_cache(maxsize=None)
    def weights(norm):
        odd = even = 0
        power, j = norm, 1
        while power <= norm_bound:
            x = j * arb(norm).log()
            value = arb(0)
            for width, factor in terms:
                if x < width:
                    value += factor * (width - x)
                else:
                    check(x >= width, "Cannot separate a breakpoint")
            check(value >= 0, "The convolution must be nonnegative")
            weight = SCALE * arb(norm).log() * value / arb(power).sqrt()
            lower = int(weight.lower().floor().unique_fmpz())
            if j % 2:
                odd += lower
            else:
                even += lower
            power *= norm
            j += 1
        return odd, even

    score = 0
    for p in range(2, RATIONAL_PRIME_BOUND + 1):
        if not fmpz(p).is_prime():
            continue
        if p in EXCEPTIONAL:
            candidates = [tuple((d, n, n) for d, n in EXCEPTIONAL[p].items())]
        else:
            factors = nmod_poly(polynomial, p).factor()[1]
            degree = 1 if p % 5 in (1, 4) else 2
            candidates = [
                pattern for shape in possible_shapes(factors) for pattern in patterns.get((degree, shape), ())
            ]
        check(candidates, f"No compatible Frobenius pattern at {p}")
        local = []
        for pattern in candidates:
            contribution = 0
            for d, n, forced in pattern:
                odd, even = weights(p**d)
                contribution += forced * odd + n * even
            local.append(contribution)
        score += min(local)
    return fmpq(score, SCALE)


def verify():
    terms = triangles()
    arch, pole = analytic_terms(terms)
    fixed = prime_sum(terms)
    difference = 2 * fixed - arch
    check(difference > 0, "The forced prime terms do not exceed the archimedean terms")
    bound = pole / difference
    check(bound < 2**12, "The complete explicit formula did not rule out rank twelve")

    # Elementary Chebyshev estimate psi_Q(x) <= 7x/5. Induct on n via the
    # middle binomial coefficient, after directly checking the small integers.
    for n in range(1, 130):
        check(arb(lcm(*range(1, n + 1))).log() <= fmpq(7 * n, 5), "Small Chebyshev inequality failed")
    check(arb(2).log() < fmpq(7 * 64, 5 * 129), "Odd inductive step in the Chebyshev bound failed")
    value_zero = sum(c * width for width, c in terms)
    # The coefficient at every rational prime power is bounded by 54 times Lambda_Q.
    # Partial summation and exp(t/2) <= 2*cosh(t/2) give the upper bound below.
    twice_trivial = 2 * 54 * fmpq(7, 5) * (value_zero + pole / 2)
    without_zeta = (twice_trivial - arch) / difference
    check(without_zeta < 2**18, "The character-only bound did not rule out rank eighteen")
    print(f"Guaranteed prime contributions >= {fixed}.")
    print(f"Twice that sum minus the archimedean term: {difference.str(15)}.")
    print(f"With GRH for zeta_E and the nontrivial quadratic characters: |Q| <= {bound.str(15)}, q <= 11.")
    print(f"With GRH only for the nontrivial quadratic characters: |Q| <= {without_zeta.str(15)}, q <= 17.")
    return bound, without_zeta


if __name__ == "__main__":
    with ctx.workprec(160):
        verify()
