# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify cusp residue fields and the threefold Frobenius data in JointPoints19.md."""

import argparse
import json
from itertools import product
from math import gcd, prod
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_poly, fq_default_ctx, fq_default_poly_ctx

from verify_cover19 import coefficient_rows, companion_archive_rows, quadratic_value
from verify_cover19 import product as quadratic_product
from verify_cover19_reduction import (
    absolute_simplicity, charts, check, count_points, horizontal_component,
)


def width_nineteen_edge(rows):
    terms = []
    for j, (real, irrational) in enumerate(rows):
        i = max(real.degree(), irrational.degree())
        if i >= 0:
            terms.append((19*i + 8*j, j, real[i], irrational[i]))
    weight = max(term[0] for term in terms)
    edge = {j: (a, b) for w, j, a, b in terms if w == weight}
    indices = sorted(edge)
    check(indices == list(range(0, indices[-1] + 1, 19)), "Unexpected edge support")
    return tuple(fmpq_poly([edge[j][i] for j in indices]) for i in (0, 1))


def edge_roots(rows, scale, exponent, degree):
    x, y = scale, 0
    phi = (fmpq(1, 2), fmpq(1, 2))
    for _ in range(exponent):
        x, y = quadratic_product((x, y), phi)
    real, irrational = width_nineteen_edge(rows)
    check(max(real.degree(), irrational.degree()) == degree, "Unexpected edge degree")
    roots = [v for v in [(x, y), (x, -y)] if quadratic_value(real, irrational, v) == (0, 0)]
    check(len(roots) == degree and y, "Unexpected cusp leading constants")


def determinant_correspondence():
    cubes = {pow(a, 3, 19) for a in range(1, 19)}

    def representative(x, y):
        return min((h*x % 19, h*y % 19) for h in cubes)

    flags = {representative(x, y) for x, y in product(range(19), repeat=2) if x or y}
    check(len(flags) == 60 and 2 not in cubes, "Unexpected cubic flags")
    neighbours = {
        (a, b): {(x, y) for x, y in flags if (a*y - b*x) % 19 in cubes}
        for a, b in flags
    }
    for x, z in product(flags, repeat=2):
        same_line = (x[0]*z[1] - x[1]*z[0]) % 19 == 0
        expected = 19 if x == z else 0 if same_line else 6
        check(len(neighbours[x] & neighbours[z]) == expected, "Wrong intersection number")
        dx = representative(2*x[0], 2*x[1])
        dz = representative(2*z[0], 2*z[1])
        check((z in neighbours[dx]) == (dz in neighbours[x]), "Deck relation failed")


def quintic_base_fibres():
    """Count both good sextics at an allowed divisor and at the excluded family's divisor."""
    primes = (2, 3, 5, 11, 19, 29, 31, 41, 59, 61)
    m, r = prod(primes), 881
    modulus = m**20
    b = 1 + modulus * ((r-1)*pow(modulus, -1, r*r) % (r*r))
    offset = m**19//3 - 1
    a0 = offset + modulus * ((1-offset)*pow(modulus, -1, b) % b)
    total = a0**3 + b**5
    check(gcd(a0, b) == 1 and b % (r*r) == r and a0 % 220 == 219 and b % 95 == 1,
          "Unexpected primitive CRT parameter")
    check(all(total % p**19 == 0 and total % p**20 != 0 for p in primes), "Incorrect cusp depth")
    for p, a, expected in [(379, 7, [380, 380]), (r, a0, [841, 773])]:
        w = next(i for i in range(p) if i*i % p == 5)
        phi_plus_two = (5+w)*pow(2, -1, p) % p
        d = a if a % 4 == 1 else -a
        squares = {i*i % p for i in range(1, p)}
        counts = []
        for c, h in [(12*a, 3*phi_plus_two), (-54*a**3, d*phi_plus_two)]:
            # Reciprocal odd-degree model z² = h(1 + c u⁵), with one point at infinity.
            c, h = c % p, h % p
            values = [(h*(1 + c*pow(u, 5, p))) % p for u in range(p)]
            counts.append(1 + sum(1 if y == 0 else 2*int(y in squares) for y in values))
        check(counts == expected, "Unexpected special-fibre counts at a divisor of B")
        print(f"Prime divisor {p} of B: plus and minus curve counts {counts}")


def nonsplit_cubic_parameters(rows, n):
    field = fq_default_ctx(11, n, "a")
    ring = fq_default_poly_ctx(field)
    finite, _ = charts(rows, ring)
    q, y = 11**n, ring.gen()
    count = 0
    for i in range(2, q):  # ordinary parameters s, omitting 0, 1 and infinity
        s = field([(i // 11**j) % 11 for j in range(n)])
        fibre = ring([row(s) for row in finite])
        in_nine = fibre.gcd(y.pow_mod(q**9, fibre) - y).degree()
        in_three = fibre.gcd(y.pow_mod(q**3, fibre) - y).degree()
        count += in_nine > in_three
    return count


def threefold_reduction(model, w, expected):
    rows = horizontal_component(model, w)
    counts, traces = [], []
    for n in range(1, 4):
        x = count_points(rows, n)
        bad = nonsplit_cubic_parameters(rows, n)
        t = 3*(x - 2*bad)
        counts.append((x, bad, t))
        check((x-t) % 2 == 0, "Nonintegral threefold trace")
        traces.append((x-t)//2)
    check(counts == expected, "Normalized curve counts changed")
    coeff = [1]
    for n in range(1, 4):
        value = -sum(coeff[i]*traces[n-1-i] for i in range(n))
        check(value % n == 0, "Nonintegral Weil coefficient")
        coeff.append(value//n)
    poly = fmpz_poly([11**3, 11**2*coeff[1], 11*coeff[2], *reversed(coeff)])
    absolute_simplicity(poly)
    print(f"sqrt(5) = {w} mod 11: (#X, bad parameters, #T) = {counts}")
    print(f"  Threefold Frobenius = {poly}, order = {poly(1)}")
    return int(poly(1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Milio's original level-19 archive for the companion edge")
    args = parser.parse_args()
    model = json.loads(Path(__file__).with_name("IsogenyCover19.json").read_text())["coefficients"]
    scale = 3**24 * 5**20
    edge_roots(coefficient_rows(model), scale, 8, 1)
    print("Verified the width-19 edge of the first cover.")
    if args.archive:
        norm_rows = [(row, fmpz_poly()) for row in companion_archive_rows(args.archive)]
        edge_roots(norm_rows, 2**32 * scale, 24, 2)
        print("Verified both companion cusp constants. The quotient has valuation 32 at 2.")
    quintic_base_fibres()
    determinant_correspondence()
    orders = [
        threefold_reduction(model, 4, [(17, 5, 21), (167, 49, 207), (1340, 459, 1266)]),
        threefold_reduction(model, 7, [(11, 2, 21), (119, 36, 141), (1304, 420, 1392)]),
    ]
    check(orders == [1729, 2221] and gcd(*orders) == 1, "Unexpected torsion bound")
