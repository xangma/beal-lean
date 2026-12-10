# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Compute ideal-class relations induced by the two bitangent norm maps at good primes."""

import argparse
import json
from math import isqrt
from pathlib import Path

from flint import ctx, fmpz, fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly

from verify_canonical19 import check
from verify_middle19_valuations import binary_basis
from verify_middle19_incidence import conjugate_models, field_equations, read_data, verify_equations


def factors(poly):
    rows = [(list(map(int, g)), n) for g, n in poly.factor()[1]]
    check(all(n == 1 for _, n in rows), "Prime does not separate the integral generators")
    return sorted((g for g, _ in rows), key=lambda g: (len(g), g))


def mask(row):
    return sum((entry % 2) << i for i, entry in enumerate(row))


def cubic_relations(p, model, trace_factors, point_factors, multiplicity):
    f, a, b = [tuple(nmod_poly(list(v), p) for v in zip(*model[k], strict=True)) for k in ("f", "a", "b")]
    rows = []
    for coeff in trace_factors:
        h = nmod_poly(coeff, p)
        d = h.degree()
        gcd, inv, _ = f[1].xgcd(h)
        check(gcd == 1, "The base-field embedding must be distinct at this trace prime")
        phi = (-f[0] * inv) % h
        check((phi**2 - phi - 1) % h == 0, "Invalid reduction of the base field")
        gcd, inv, _ = ((f[0].derivative() + phi * f[1].derivative()) % h).xgcd(h)
        check(gcd == 1, "The trace derivative must be a unit")

        residue = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)(coeff), var="z")
        polynomials = fq_default_poly_ctx(residue)

        def reduce_to_residue(value):
            return residue(list(map(int, value % h)))

        linear, constant = (reduce_to_residue(inv * (pair[0] + phi * pair[1])) for pair in (a, b))
        cubic = polynomials([-constant, linear, -reduce_to_residue(nmod_poly([0, 1], p)), residue.one()])
        check(cubic.gcd(cubic.derivative()).degree() == 0, "A triple has repeated points")
        row = []
        for g in point_factors:
            degree = len(g) - 1
            k = cubic.gcd(polynomials(g)).degree()
            exponent, remainder = divmod(d * k, degree)
            check(remainder == 0, "The incidence product must give an integral ideal exponent")
            row.append(exponent)
        check(
            sum(n * (len(g) - 1) for n, g in zip(row, point_factors, strict=True)) == 3 * d,
            "The prime-ideal norm must have degree 3d",
        )
        rows.append(row)
    check(all(sum(col) == multiplicity for col in zip(*rows, strict=True)), "Wrong number of triples per point")
    return [mask(row) for row in rows]


def at_prime(p, point_poly, models):
    polys = [nmod_poly(point_poly, p), *(nmod_poly(m["absolute"], p) for m in models)]
    if any(f.gcd(f.derivative()).degree() > 0 for f in polys):
        return None
    points, spread, residual = map(factors, polys)
    return (
        points,
        cubic_relations(p, models[0], spread, points, 1),
        cubic_relations(p, models[1], residual, points, 4),
    )


def verify(bound, output):
    data = read_data()
    with ctx.workprec(12000):
        equations = field_equations(conjugate_models(data))
    verify_equations(equations, data[0], data[2])
    points = data[6]["polynomial"]
    models = [equations[k] for k in ("compact_spread", "compact_residual")]
    _, spread, residual = at_prime(23, points, models)
    check(
        spread == [7, 104, 400] and residual == [64, 256, 32, 16, 128, 8, 224, 88, 280, 208, 416, 296],
        "The relations at 23 must match the Lean certificate",
    )
    signs = [i for i in range(512) if all((i & row).bit_count() % 2 == 0 for row in spread + residual)]
    check(signs == [0, 3, 5, 6], "Wrong admissible signs at 23")
    places, spread, residual = at_prime(73, points, models)
    check(len(places) == len(binary_basis(spread + residual)) == 5, "Every prime above 73 must split")
    table, omitted = [], []
    total = cubic_rank = combined_rank = 0
    for p in range(2, bound + 1):
        if p in (2, 3, 5, 19) or not fmpz(p).is_prime():
            continue
        if p > isqrt(bound) and not nmod_poly(points, p).roots():
            continue
        calculation = at_prime(p, points, models)
        if calculation is None:
            omitted.append(p)
            continue
        primes, spread, residual = calculation
        small = [g for g in primes if p ** (len(g) - 1) <= bound]
        if not small:
            continue
        k = len(small)
        both = [r for r in binary_basis(spread + residual) if r.bit_length() <= k]
        total += k
        cubic_rank += sum(r.bit_length() <= k for r in binary_basis(spread))
        combined_rank += len(both)
        table.append({"p": p, "factors": small, "relations_mod_2": both})
    if bound == 4314:
        check(
            (len(table), total, cubic_rank, combined_rank) == (189, 534, 81, 148),
            "The reference factor-base calculation changed",
        )
    if output is not None:
        output.write_text(
            json.dumps({"norm_bound": bound, "omitted_model_primes": omitted, "places": table}) + "\n"
        )
    print(
        f"Norm bound {bound}: {total} prime ideals at {len(table)} rational primes. "
        f"Cubic relation rank {cubic_rank}, joint relation rank {combined_rank}."
    )
    print("Omitted primes with inseparable model reductions:", omitted)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=4314, help="maximum absolute norm of retained prime ideals")
    parser.add_argument("--output", type=Path, help="export prime factors and relations in binary mask form")
    args = parser.parse_args()
    if args.bound < 2:
        parser.error("--bound must be at least 2")
    verify(args.bound, args.output)
