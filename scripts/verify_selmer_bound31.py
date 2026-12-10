# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Bound the full group of admissible characters split at the marked prime over 19."""

import json
import lzma
from collections import Counter
from itertools import product
from math import factorial
from pathlib import Path

from flint import arb, ctx, fmpz, nmod_poly

from verify_cover19_reduction import check
from verify_descent_field31 import absolute_polynomial

# Absolute residue degrees, including repeated primes, in the certified local table.
BAD = {
    2: {2: 6, 4: 2, 6: 4, 12: 2},
    3: {2: 6, 4: 12, 8: 4},
    5: {1: 2, 2: 2, 4: 6, 8: 4},
    31: {1: 10, 3: 4},
}


def good_degrees(forms, p):
    for form in forms:
        f = nmod_poly([v % p for v in form], p)
        if f.degree() < 123 or f.gcd(f.derivative()).degree() != 0:
            continue
        degrees = Counter(h.degree() for h, _ in f.factor()[1])
        if f.degree() == 123:
            degrees[1] += 1  # Simple projective root at infinity.
        return degrees
    raise ArithmeticError(f"Both binary equations degenerate at {p}")


def verify():
    ctx.prec = 128
    with lzma.open(Path(__file__).resolve().parent.parent / "data" / "DescentField31.json.xz", "rt") as source:
        field = json.load(source)
    forms = [list(map(int, absolute_polynomial(field[k]))) for k in ("polynomial", "product_polynomial")]
    n = 124
    disc = arb(2**112 * 3**32 * 5**62 * 31**102)
    log_rd = disc.log() / n
    minkowski = (4 / arb.pi()) ** 62 * factorial(n) / n**n * disc.sqrt()
    sigma = arb(7) / 6
    log_count = sigma * minkowski.log() + n * sigma.zeta().log()
    c = 14
    prime_sum = arb(0)
    costs = {}
    for p in range(2, 5001):
        if not fmpz(p).is_prime():
            continue
        degrees = BAD.get(p) or good_degrees(forms, p)
        split = p in BAD
        if not split:
            g = 1 if all(pow(a % p, (p - 1) // 2, p) == 1 for a in (5, -31)) else 2
            fixed = degrees.get(g, 0)
            split = fixed == 0 or p in (11, 19, 109, 131)
            if split and fixed:
                costs[p] = max(
                    sum(ds)
                    for ds in product(range(6), repeat=4 // g)
                    if sum(2**d - 1 for d in ds) == fixed
                )
        lp = arb(p).log()
        log_count += n * (-(-sigma * lp).exp()).log1p()
        for f, number in degrees.items():
            lq = f * lp
            log_count -= number * (-(-sigma * lq).exp()).log1p()
            step = lq if split else 2 * lq
            for j in range(1, 6):
                x = j * step
                prime_sum += 2 * number * lq / n * (-x / 2 - (x / c) ** 2).exp()
    check(costs == {11: 4, 19: 2, 109: 6, 131: 6}, "Local conditions at auxiliary primes")
    log2_count = log_count / arb(2).log()
    check(log2_count < 321, "Unconditional ordinary class number bound")
    # In the Gaussian explicit formula, the integral loss is at most
    # 14*zeta(3)/c^2, and the pole term is evaluated at relative degree 2^24.
    grh_lower = (
        (8 * arb.pi()).log() + arb.const_euler() - 14 * arb(3).zeta() / c**2 + prime_sum
        - 2 * c * arb.pi().sqrt() * (arb(c**2) / 16).exp() / (n * 2**24)
    )
    check(grh_lower > log_rd, "GRH discriminant contradiction at dimension 24")
    print(f"log2 of the ideal-count upper bound {log2_count}.")
    print(f"GRH rank-24 lower bound for log root discriminant {grh_lower}, actual {log_rd}.")
    print("Dimension split at 19 at most 337 unconditionally and 61 under the stated GRH.")


if __name__ == "__main__":
    verify()
