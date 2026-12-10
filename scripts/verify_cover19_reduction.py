# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Count points on the normalized level-19 curve at the marked primes over 11 and 31."""

import argparse
import json
from functools import reduce
from math import gcd
from pathlib import Path

from flint import (
    fmpz_mod_poly_ctx,
    fmpz_mpoly_ctx,
    fmpz_poly,
    fq_default_ctx,
    fq_default_poly_ctx,
    nmod_mpoly_ctx,
    nmod_poly,
)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


POINT_COUNTS = {
    (11, 4): [17, 167, 1340, 14411],
    (11, 7): [11, 119, 1304, 14363],
    (31, 6): [22, 942, 30028, 923170],
}


def horizontal_component(model, w, p=11):
    rows = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in model]
    content = reduce(nmod_poly.gcd, rows)
    degree = 4 if p == 11 else 0
    check(content == nmod_poly([-1, 1], p) ** degree, "Unexpected vertical content")
    rows = [h // content for h in rows]
    ctx = nmod_mpoly_ctx.get(["Y", "s"], p)
    curve = ctx.from_dict({(j, i): int(c) for j, h in enumerate(rows) for i, c in enumerate(h) if int(c)})
    check(
        curve.degrees() == (20, 40 - degree)
        and curve.factor()[1] == [(curve / curve.leading_coefficient(), 1)],
        "Unexpected factorization of the horizontal component",
    )
    if p == 31:
        # The three marked fibres give genus at least four by Riemann–Hurwitz.
        # The generic genus bounds the genus of this component from above.
        return rows
    check_off_branch_nodes(curve, rows, p)
    return rows


def check_off_branch_nodes(curve, rows, p):
    """Certify every other discriminant zero is an unramified double collision."""
    # Compute the discriminant of the binary form, including roots at infinity.
    resultant = curve.resultant(curve.derivative(0), 0)
    coeffs = [int(resultant[(0, i)]) for i in range(resultant.degrees()[1] + 1)]
    discriminant, rem = divmod(nmod_poly(coeffs, p), rows[-1])
    check(not rem, "Inexact discriminant")
    check(p != 2 and discriminant, "Expected a generically separable cover in odd characteristic")
    degree = len(rows) - 1
    for h, multiplicity in discriminant.factor()[1]:
        if h(0) == 0 or h(1) == 0:
            continue
        residue = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([int(c) for c in h]))
        ring = fq_default_poly_ctx(residue)
        fibre = ring([residue([int(c) for c in row % h]) for row in rows])
        excess = fibre.gcd(fibre.derivative()).degree() + max(0, degree - fibre.degree() - 1)
        # A unique double root with discriminant order 2 splits into two
        # unramified branches over the strictly henselian base.
        check((multiplicity, excess) == (2, 1), "Unresolved off-branch discriminant zero")


def charts(rows, ring):
    finite = [ring([int(c) for c in h]) for h in rows]
    degree = max(h.degree() for h in finite)
    reciprocal = [ring([h[degree - i] for i in range(degree + 1)]) for h in finite]
    return finite, reciprocal


def translate(rows, a, b, ring):
    shifted = [h(ring([a, 1])) for h in rows]
    y = ring([b, 1])
    terms = {}
    for i in range(1 + max(h.degree() for h in shifted)):
        for j, c in enumerate(ring([h[i] for h in shifted])(y)):
            if not c.is_zero():
                terms[i, j] = c
    return terms


def branch_indices(terms, ring, orders=(1, 0)):
    """Resolve one rational point by blowups. The base parameter is a unit times x^a y^b."""
    check(terms and (0, 0) not in terms, "Expected a nonempty pointed plane germ")
    e = min(i + j for i, j in terms)
    a, b = orders
    if e == 1:

        def axis_order(axis):
            return min(ij[1 - axis] for ij in terms if ij[axis] == 0)

        if (0, 1) in terms:  # x is a uniformizer
            return [a + (b * axis_order(1) if b else 0)]
        return [b + (a * axis_order(0) if a else 0)]
    tangent = ring([terms.get((e - j, j), 0) for j in range(e + 1)])
    rows = {}
    for (i, j), c in terms.items():
        rows.setdefault(i + j - e, {})[j] = c
    homogeneous = {i: ring([v.get(j, 0) for j in range(1 + max(v))]) for i, v in rows.items()}
    branches = []
    for m in tangent.roots(multiplicities=False):
        # y = x(m+z), with x^e removed from the strict transform.
        z = ring([m, 1])
        germ = {(i, j): c for i, h in homogeneous.items() for j, c in enumerate(h(z)) if not c.is_zero()}
        branches.extend(branch_indices(germ, ring, (a + b, b if m.is_zero() else 0)))
    if tangent.degree() < e:
        # The vertical direction uses old x = new x * new y, old y = new x.
        germ = {(i + j - e, i): c for (i, j), c in terms.items()}
        branches.extend(branch_indices(germ, ring, (a + b, a)))
    return branches


def ramification(rows, p=11, partitions=((5,) * 4, (1, 1) + (3,) * 6, (1, 19)), *, splitting_degree=12):
    field = fq_default_ctx(p, splitting_degree, "a")
    ring = fq_default_poly_ctx(field)
    finite, reciprocal = charts(rows, ring)
    degree = len(rows) - 1
    for (a, chart), expected in zip(((0, finite), (1, finite), (0, reciprocal)), partitions, strict=True):
        a = field(a)
        h = ring([row(a) for row in chart])
        indices = []
        for b, m in h.roots():
            indices.extend([1] if m == 1 else branch_indices(translate(chart, a, b, ring), ring))
        if h.degree() < degree:
            indices.extend(branch_indices(translate(chart[::-1], a, field.zero(), ring), ring))
        check(sum(indices) == degree and sorted(indices) == list(expected), "Unexpected normalized ramification indices")


def count_points(rows, n, p=11):
    field = fq_default_ctx(p, n, "a", fq_type="FQ_ZECH") if n > 1 else fq_default_ctx(p, n, "a")
    ring = fq_default_poly_ctx(field)
    finite, reciprocal = charts(rows, ring)
    q = p**n

    def fibre(a, chart):
        h = ring([row(a) for row in chart])
        check(not h.is_zero(), "Vertical component")
        x = ring.gen()
        count = h.gcd(x.pow_mod(q, h) - x).degree() if h.degree() > 0 else 0
        for b in h.gcd(h.derivative()).roots(multiplicities=False):
            count += len(branch_indices(translate(chart, a, b, ring), ring)) - 1
        if h.degree() < len(rows) - 1:
            count += len(branch_indices(translate(chart[::-1], a, field.zero(), ring), ring))
        return count

    total = fibre(field.zero(), reciprocal)
    seen = bytearray(q)
    for i in range(q):
        if seen[i]:
            continue
        a = field([(i // p**e) % p for e in range(n)])
        b, size = a, 0
        while True:
            j = sum(int(c) * p**e for e, c in enumerate(b.to_list()))
            if seen[j]:
                break
            seen[j] = 1
            size += 1
            b = b.frobenius()
        total += size * fibre(a, finite)
    return total


def frobenius(counts, p=11):
    traces = [0] + [p**i + 1 - n for i, n in enumerate(counts, 1)]
    genus = len(counts)
    coeffs = [1]
    for i in range(1, genus + 1):
        numerator = -sum(coeffs[i - j] * traces[j] for j in range(1, i + 1))
        check(numerator % i == 0, "Nonintegral Newton coefficient")
        coeffs.append(numerator // i)
    coeffs.extend(p**j * coeffs[genus - j] for j in range(1, genus + 1))
    return fmpz_poly(coeffs[::-1])


def absolute_simplicity(poly):
    check(poly.factor()[1] == [(poly, 1)], "Reducible Frobenius polynomial")
    ctx = fmpz_mpoly_ctx.get(["X", "Y"])
    py = ctx.from_dict({(0, i): int(c) for i, c in enumerate(poly)})
    pxy = ctx.from_dict({(i, i): int(c) for i, c in enumerate(poly)})
    resultant = py.resultant(pxy, 1)
    ratios = fmpz_poly([int(resultant[(i, 0)]) for i in range(resultant.degrees()[0] + 1)])
    orders = [(int(h.is_cyclotomic()), e) for h, e in ratios.factor()[1] if h.is_cyclotomic()]
    check(orders == [(1, poly.degree())], "Distinct Frobenius eigenvalues have a root-of-unity ratio")


def main(prime):
    model = json.loads((Path(__file__).resolve().parent.parent / "data" / "IsogenyCover19.json").read_text())["coefficients"]
    orders = []
    for (p, w), expected in POINT_COUNTS.items():
        if p != prime:
            continue
        if p == 11:
            # With tau=1/s and W=tau^8 Y, reduce tau^184 G(1/tau,W/tau^8).
            terms = {
                (j, 184 - i - 8 * j): (a + w * b) % p
                for j, row in enumerate(model)
                for i, (a, b) in enumerate(row)
                if (a + w * b) % p
            }
            check(min(d for _, d in terms) == 0, "Nonintegral cusp chart")
            at_zero = {j: c for (j, d), c in terms.items() if d == 0}
            check(at_zero == {19: (1 if w == 4 else 3), 20: 7}, "Unexpected unramified cusp")
        rows = horizontal_component(model, w, p)
        ramification(rows, p)
        counts = [count_points(rows, n, p) for n in range(1, 5)]
        check(counts == expected, "Point counts changed")
        poly = frobenius(counts, p)
        if p == 11:
            absolute_simplicity(poly)
        orders.append(int(poly(1)))
        print(f"sqrt(5) = {w} mod {p}: genus 4, counts {counts}, Frobenius {poly}, #Jac = {orders[-1]}")
    if prime == 11:
        print(f"Both finite-field Jacobians are absolutely simple; gcd of their orders = {gcd(*orders)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, choices=[11, 31], default=11)
    main(parser.parse_args().prime)
