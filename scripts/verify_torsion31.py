# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the rational torsion bound at the width-one cusp W=45 over F_79."""

import argparse
from array import array
from math import comb
from pathlib import Path

from flint import fq_default_ctx, fq_default_poly_ctx, nmod_mat, nmod_mpoly_ctx, nmod_poly
from verify_cover19 import primitive_norm
from verify_cover19_reduction import (
    branch_indices,
    charts,
    check,
    check_off_branch_nodes,
    frobenius,
    ramification,
    translate,
)
from verify_cusp31 import PARTITIONS

P = 79
COUNTS = [74, 6384, 495092, 38956372, 3077112614, 243087232542]
# Coefficients indexed first by the exponent of v, then by the exponent of u.
DECIC = [
    [23, 31, 34, 53, 25, 63, 76, 22, 70],
    [49, 40, 19, 27, 33, 9, 74, 10, 17, 20],
    [58, 73, 0, 56, 10, 1, 78, 65, 67],
    [11, 15, 17, 25, 31, 28, 35, 43],
    [62, 6, 46, 35, 46, 61, 8],
    [5, 69, 47, 26, 65, 26],
    [43, 62, 60, 0, 59],
    [74, 42, 28, 67],
    [70, 52, 65],
    [71, 67],
    [1],
]


def horizontal(archive):
    ctx = nmod_mpoly_ctx.get(["Y", "s"], P, "lex")
    raw = primitive_norm(archive, level=31)
    plane = ctx.from_dict(
        {(j, i): int(a) % P for j, row in enumerate(raw) for i, a in enumerate(row) if a % P}
    )
    factors = plane.factor()[1]
    check(
        len(factors) == 2 and all(m == 1 and h.degrees() == (32, 64) for h, m in factors),
        "Level-31 factors",
    )
    matches = []
    for h, _ in factors:
        chart = {(i, j): int(a) for (j, i), a in h.to_dict().items() if i + 10 * j >= 364}
        wanted = {(54, 31): int(h[31, 54]), (44, 32): int(h[32, 44])}
        check(chart == wanted and all(wanted.values()), "Cusp chart")
        if (wanted[54, 31] + 45 * wanted[44, 32]) % P == 0:
            matches.append(h)
    check(len(matches) == 1, "Marked cusp W=45")
    f = matches[0]
    rows = [nmod_poly([int(f[j, i]) for i in range(65)], P) for j in range(33)]
    check_off_branch_nodes(f, rows, P)
    ramification(rows, P, PARTITIONS, splitting_degree=60)
    return ctx, f, rows


def map_sections(f, prime=P, seeds=(([61, 1], 1), ([22, 15, 24, 68, 12, 1], 5))):
    # Produce three small-pole functions deterministically from the Cartier matrix.
    # The generic degrees and the rational-map identity are checked independently below.
    d, e = 64, 32
    stride = d * (prime - 1) + 1
    packed = nmod_poly([], prime)
    for (j, i), c in f.to_dict().items():
        packed[j * stride + i] = int(c)
    power = array("B", (int(c) for c in packed ** (prime - 1)))
    basis = [(i, j) for i in range(1, d) for j in range(1, e)]
    rows = []
    for a, b in basis:
        row = []
        for i, j in basis:
            s, y = prime * i - a, prime * j - b
            k = s + stride * y
            row.append(power[k] if 0 <= s < stride and y >= 0 and k < len(power) else 0)
        rows.append(row)
    op = nmod_mat(rows, prime).transpose()
    n = len(basis)
    identity = nmod_mat(n, n, prime)
    for i in range(n):
        identity[i, i] = 1
    sections = []
    for seed, expected in seeds:
        h = nmod_mat(n, n, prime)
        for c in seed[::-1]:
            h = h * op + c * identity
        null, dim = h.nullspace()
        check(dim == expected, "Map seed dimension")
        for j in range(dim):
            sections.append([int(null[i, j]) for i in range(n)])
            if len(sections) == 3:
                return sections
    raise ArithmeticError("Missing plane-map numerators")


def degree_of_function(f, numerator, denominator, leading):
    # Specializing Res_Y(f,numerator-Z*denominator) at 33 distinct constants
    # recovers by Vandermonde the same coefficient span over F_79.
    content = None
    maximum = 0
    generic_degree = max(numerator.degrees()[0], denominator.degrees()[0])
    for z in range(33):
        g = numerator - z * denominator
        h = f.resultant(g, 0)
        univariate = nmod_poly([int(h[0, i]) for i in range(h.degrees()[1] + 1)], P)
        univariate *= leading ** (generic_degree - g.degrees()[0])
        content = univariate if content is None else content.gcd(univariate)
        maximum = max(maximum, univariate.degree())
    return maximum - content.degree()


def certify_map(ctx, f, rows):
    plane = ctx.from_dict({(j, i): a for j, r in enumerate(DECIC) for i, a in enumerate(r) if a})
    check(plane.degrees() == (10, 9) and plane.factor()[1] == [(plane, 1)], "Irreducible compact decic")
    sections = map_sections(f)
    polynomials = [
        ctx.from_dict({(j, i): r[i * 31 + j] for i in range(63) for j in range(31) if r[i * 31 + j]})
        for r in sections
    ]
    degrees = [degree_of_function(f, h, polynomials[2], rows[-1]) for h in polynomials[:2]]
    check(degrees == [10, 9], "Generic degrees of the two projected functions")
    # Pole degree of the pulled-back decic on the normalization is at most 9*10+10*9.
    checked = 0
    for s in range(P):
        fibre = nmod_poly([int(h(s)) for h in rows], P)
        if fibre.degree() != 32 or fibre.gcd(fibre.derivative()).degree():
            continue
        powers = [pow(s, i, P) for i in range(63)]
        numerators = [
            nmod_poly([sum(r[i * 31 + j] * powers[i] for i in range(63)) for j in range(31)], P)
            for r in sections
        ]
        divisor, inv, _ = numerators[2].xgcd(fibre)
        if divisor.degree():
            continue
        u, v = (h * inv % fibre for h in numerators[:2])
        value = nmod_poly([], P)
        for row in DECIC[::-1]:
            a = nmod_poly([], P)
            for c in row[::-1]:
                a = (a * u + c) % fibre
            value = (value * v + a) % fibre
        check(not value, "Decic pullback at a separable fibre")
        checked += 32
        if checked > 180:
            break
    check(checked > 180, "Too few verified geometric points for the decic identity")


def torus_counts(decic, prime, precision):
    # Work modulo prime^precision and use Kronecker substitution for powers of the decic.
    modulus = prime**precision
    accum = [1] * 6
    for h in range(1, precision + 1):
        degree = 10 * h
        stride = degree * (prime - 1) + 1
        f = nmod_poly([], modulus)
        for j, row in enumerate(decic):
            for i, a in enumerate(row):
                f[i + stride * j] = a
        power = array("I", (int(c) for c in f ** (h * (prime - 1))))
        indices = [(i, j) for j in range(degree + 1) for i in range(degree - j + 1)]
        rows = []
        for i, j in indices:
            row = []
            for u, v in indices:
                a, b = prime * i - u, prime * j - v
                k = b * stride + a
                row.append(power[k] if a >= 0 and b >= 0 and a + b < stride and k < len(power) else 0)
            rows.append(row)
        matrix = nmod_mat(rows, modulus)
        m = matrix
        for r in range(6):
            accum[r] = (
                accum[r] + (-1) ** h * comb(precision, h) * sum(int(m[k, k]) for k in range(len(indices)))
            ) % modulus
            if r < 5:
                m = m * matrix
    return [x * ((prime**r - 1) ** 2) % modulus for r, x in enumerate(accum, 1)]


def compact_corrections(n, projection, decic, prime):
    # Compactify in P1 x P1. Count its boundary, then replace each singular rational
    # point by the rational branches above it. Simple fibre roots need no change.
    q = prime**n
    x = nmod_poly([0, 1], prime)
    rows = [nmod_poly(a, prime) for a in decic]

    du, dv = max(row.degree() for row in rows), len(rows) - 1

    def boundary(coeffs, vertical, axes_done=False):
        h = nmod_poly(coeffs, prime)
        roots = h.gcd(pow(x, q, h) - x).degree() if h.degree() else 0
        return roots - int(axes_done and h[0] == 0) + int(vertical and h.degree() < dv)

    edges = boundary([h[0] for h in rows], True) + boundary([h[du] for h in rows], True)
    edges += boundary(decic[0], False, True) + boundary(decic[-1], False, True)
    field = fq_default_ctx(prime, n, "a", fq_type="FQ_NMOD" if n > 1 else "NMOD")
    ring = fq_default_poly_ctx(field)
    finite, reciprocal = charts(rows, ring)

    def difference(a, chart):
        h = ring([row(a) for row in chart])
        correction = 0
        for root in h.gcd(h.derivative()).roots(multiplicities=False):
            correction += len(branch_indices(translate(chart, a, root, ring), ring)) - 1
        if h.degree() < dv - 1:
            correction += len(branch_indices(translate(chart[::-1], a, field.zero(), ring), ring)) - 1
        return correction

    diff = difference(field.zero(), reciprocal)
    rational = projection.gcd(pow(x, q, projection) - x)
    for h, _ in rational.factor()[1]:
        roots = ring([int(c) for c in h]).roots(multiplicities=False)
        check(len(roots) == h.degree(), "Singular parameter orbit")
        diff += len(roots) * difference(roots[0], finite)
    return edges, diff


def compact_counts(decic, prime, precision):
    ring = nmod_mpoly_ctx.get(("Y", "s"), prime, "lex")
    plane = ring.from_dict({(j, i): a for j, row in enumerate(decic) for i, a in enumerate(row) if a})
    resultant = plane.resultant(plane.derivative(0), 0)
    projection = nmod_poly([int(resultant[0, i]) for i in range(resultant.degrees()[1] + 1)], prime)
    torus = torus_counts(decic, prime, precision)
    modulus = prime**precision
    check(modulus > 24 * prime**3, "Unique lift in the Weil interval for genus at most six")
    counts, boundaries, corrections = [], [], []
    for r, residue in enumerate(torus, 1):
        edges, difference = compact_corrections(r, projection, decic, prime)
        boundaries.append(edges)
        corrections.append(difference)
        residue = (residue + edges + difference) % modulus
        centre = prime**r + 1
        value = residue + ((centre - residue + modulus // 2) // modulus) * modulus
        check((value - centre) ** 2 <= 144 * prime**r, "Weil interval")
        counts.append(value)
    print(f"Torus residues {torus}. Boundary {boundaries}. Normalization correction {corrections}.")
    return counts


def verify(archive):
    ctx, f, rows = horizontal(archive)
    certify_map(ctx, f, rows)
    counts = compact_counts(DECIC, P, 4)
    check(counts == COUNTS, "Normalized point counts at W=45")
    order = int(frobenius(counts, P)(1))
    check(order == 228213032354 and order % 4 == 2, "Jacobian order at 79")
    print(f"Normalized counts {counts}. Jacobian order {order}, congruent to 2 modulo 4.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    verify(parser.parse_args().archive)
