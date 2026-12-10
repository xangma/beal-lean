# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the degree-31 quotient-scalar polynomial at precision 19^4."""

import argparse
import json
import lzma
import subprocess
from functools import partial
from pathlib import Path

from flint import nmod_mat, nmod_poly
from recover_cover19 import recover
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_singer_point31 import (
    evaluate_quadratics,
    local_model,
    verify as verify_residue_orbit,
)

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
P, MODULUS = 19, 19**4
PAIRS = (
    (0, 0),
    (0, 1),
    (0, 2),
    (0, 3),
    (0, 4),
    (0, 5),
    (0, 6),
    (0, 7),
    (1, 3),
    (1, 4),
    (1, 5),
    (1, 6),
    (1, 7),
    (2, 3),
    (2, 7),
    (3, 3),
    (4, 4),
    (4, 5),
    (4, 6),
    (4, 7),
    (5, 7),
)


def cuspidal_jets(rows, forms, w, width, length):
    b, weight = (0, 364) if width == 1 else (3, 1984)
    power = [nmod_poly([1], MODULUS)]
    for _ in range(220):
        power.append((power[-1] * w).truncate(length))

    def expand(coefficients, offset):
        total = nmod_poly([], MODULUS)
        for j, row in enumerate(coefficients):
            for i, c in enumerate(row):
                shift = weight - offset - width * i - 10 * j
                if c and shift < length:
                    check(shift >= 0, "Nonintegral cusp chart")
                    total += int(c) * power[b * i + j].left_shift(shift)
        return total.truncate(length)

    check(not expand(rows, 0) and int(w[0]) % P, "Cusp equation")
    leading = {}
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c and width * i + 10 * j == weight:
                leading[b * i + j] = int(c)
    derivative = sum(i * a * pow(int(w[0]), i - 1, P) for i, a in leading.items() if i)
    check(derivative % P, "Simple cusp root")
    return [expand(form, width + 11) for form in forms]


def signed_divisor_conditions(rows, forms, quadratics, origin):
    """Cut out a representative of U5-2O in the degree-13 section model over F19."""
    edge = nmod_poly([int(rows[j][4 - 2 * j]) for j in range(3)], P)
    edge *= pow(int(edge[2]), -1, P)
    check(edge == nmod_poly([2, 2, 1], P) and not edge.roots(), "Quadratic point U5")
    adjoints = [nmod_poly([int(form[0][2]), int(form[1][0])], P) for form in forms]
    at_u = [v % edge for v in quadratics(adjoints)]

    def vanishing(sections, expected):
        conditions = nmod_mat([[int(s[k]) for s in sections] for k in range(2)], P)
        columns, dimension = conditions.nullspace()
        check(dimension == expected, "Two independent vanishing conditions")
        return [
            [int(columns[i, j]) for i in range(columns.nrows())]
            for j in range(dimension)
        ]

    at_two_o = vanishing(origin, 6)
    for section in at_two_o:
        if sum(a * int(s[2]) for a, s in zip(section, origin, strict=True)) % P and any(
            sum(a * int(s[k]) for a, s in zip(section, at_u, strict=True)) % P
            for k in range(2)
        ):
            at_closed = vanishing([at_u[i] * at_u[j] % edge for i, j in PAIRS], 19)
            return at_two_o, section, at_closed
    raise ArithmeticError(
        "No section with exactly two zeros at O and nonzero value at U5"
    )


def prepare(data, point, quotient):
    m, w = quotient["modulus"], quotient["sqrt_five"]
    check(m == MODULUS and w * w % m == 5 and w % P == 9, "Coefficient embedding")
    rows, forms = local_model(data, m, w)
    qforms = quotient["basis_coefficients"]
    free = (0, 1, 2, 3, 6, 7, 8, 9)
    check(
        all(
            [row[j] for j in free] == [int(k == i) for k in range(8)]
            for i, row in enumerate(qforms)
        ),
        "Global quadratic basis normalization",
    )

    quadratics = partial(evaluate_quadratics, point["quadratic_monomials"], qforms)

    for k, (width, length) in enumerate(((1, 21), (31, 7))):
        root = nmod_poly(quotient["cusp_roots"][k], m)
        jets = cuspidal_jets(rows, forms, root, width, length)
        at_cusp = quadratics(jets)
        if width == 1:
            check(all(not value.truncate(7) for value in at_cusp), "Seven zeros at O")
            first = [jets[i] * jets[j] for i, j in point["quadratic_monomials"]]
            pivots = [j for j in range(15) if j not in free]
            check(
                nmod_mat(
                    [[int(first[j][i]) for j in pivots] for i in range(7)], P
                ).rank()
                == 7,
                "Unique global quadratic basis",
            )
            at_cusp = [v.right_shift(7) for v in at_cusp]
            signed_conditions = signed_divisor_conditions(
                rows, forms, quadratics, at_cusp
            )
        products = [at_cusp[i] * at_cusp[j] for i, j in PAIRS]
        kernel = quotient["chart_kernels"][k]
        check(
            nmod_mat([[int(v[i]) for v in products] for i in range(7)], P).rank() == 7
            and nmod_mat(kernel, P).rank() == 14,
            "Marked chart dimensions",
        )
        for col in zip(*kernel, strict=True):
            value = sum(
                (a * v for a, v in zip(col, products, strict=True)), 0 * products[0]
            )
            check(not value.truncate(7), "Marked Riemann–Roch chart space")

    modulus = nmod_poly(point["field_modulus"], m)
    one = nmod_poly([1], m)
    sigma = nmod_poly(quotient["frob_generator"], m)

    def apply_y(coefficients, s, z):
        result = nmod_poly([], m)
        for row in coefficients[::-1]:
            result = (result * z + row.compose_mod(s, modulus)) % modulus
        return result

    def reduce(a):
        return nmod_poly([int(c) for c in a], P)

    evaluations, cycle = [], []
    for seed, old, length in zip(
        quotient["points"], point["points"], (31, 31, 1, 1, 1, 1), strict=True
    ):
        s, z = [nmod_poly(a, m) for a in seed]
        check(
            reduce(s) == nmod_poly(old[0], P) and reduce(z) == nmod_poly(old[1], P),
            "Specialized point",
        )
        check(
            not apply_y(rows, s, z)
            and reduce(apply_y([j * rows[j] for j in range(1, 33)], s, z)),
            "Smooth lifted evaluation point",
        )
        values = [
            v % modulus for v in quadratics([apply_y(form, s, z) for form in forms])
        ]
        reduced_modulus = reduce(modulus)
        inverse = nmod_poly(
            [int(c) for c in pow(reduce(values[0]), P**31 - 2, reduced_modulus)], m
        )
        for _ in range(2):
            inverse = (inverse * (2 - values[0] * inverse)) % modulus
        check(values[0] * inverse % modulus == one, "Unit chart denominator")
        values = [v * inverse % modulus for v in values]
        start, ss, zz = len(evaluations), s, z
        for i in range(length):
            evaluations.append([list(map(int, v)) for v in values])
            cycle.append(start + 1 + (i + 1) % length)
            values = [v.compose_mod(sigma, modulus) for v in values]
            ss, zz = ss.compose_mod(sigma, modulus), zz.compose_mod(sigma, modulus)
        check(ss == s and zz == z, "Lifted evaluation orbit")
    return cycle, evaluations, signed_conditions


def verify(data, gp="gp"):
    verify_residue_orbit(data, gp)
    with lzma.open(DATA / "SingerPoint31.json.xz", "rt") as handle:
        point = json.load(handle)
    with lzma.open(DATA / "QuotientScalar31.json.xz", "rt") as handle:
        quotient = json.load(handle)
    cycle, vone, signed_conditions = prepare(data, point, quotient)
    args = (
        point["field_modulus"],
        quotient["frob_generator"],
        cycle,
        vone,
        PAIRS,
        quotient["torsion_coordinates"],
        quotient["chart_kernels"],
        signed_conditions,
        point["torsion_subspace"],
        quotient["orbit_polynomial"],
    )
    source = (HERE / "singer_point31.gp").read_text() + (
        HERE / "quotient_scalar31.gp"
    ).read_text()
    literal = ",".join(json.dumps(x, separators=(",", ":")) for x in args)
    source += f'\niferr(if(verifyquotient({literal}),print("quotient verified")),err,print(err);quit(1));\n'
    proc = subprocess.run(
        [gp, "-fq", "-s", "1200000000"], input=source, text=True, capture_output=True
    )
    check(
        proc.returncode == 0
        and proc.stdout.strip() == "quotient verified"
        and not proc.stderr,
        f"PARI quotient check: {proc.stdout} {proc.stderr}",
    )
    print(
        "Verified 31 distinct conjugates of the quotient scalar and all coefficients modulo 130321."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)), args.gp)
