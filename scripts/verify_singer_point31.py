# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify a Singer-orbit point in the Jacobian over the degree-31 extension of F_19."""

import argparse
import json
import lzma
import subprocess
from functools import partial
from pathlib import Path

from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly
from recover_cover19 import recover
from verify_canonical31 import load_adjoints, scaled_plane
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
P = 19


def local_model(data, modulus, w):
    """Specialize the global plane equation and its six adjoints at sqrt(5) = w."""
    rows = [
        nmod_poly([(a + w * b) % modulus for a, b in row], modulus)
        for row in scaled_plane(data)
    ]
    monomials, denominator, canonical = load_adjoints()
    check(denominator % P, "Unit adjoint denominator")
    forms = []
    for form in canonical:
        coefficients = [nmod_poly([], modulus) for _ in range(31)]
        for (i, j), (a, b) in zip(monomials, form, strict=True):
            coefficients[j][i] = (a + w * b) % modulus
        forms.append(coefficients)
    return rows, forms


def evaluate_quadratics(pairs, combinations, values):
    products = [values[i] * values[j] for i, j in pairs]
    return [
        sum((c * x for c, x in zip(row, products, strict=True)), 0 * products[0])
        for row in combinations
    ]


def cusp_jets(rows, forms):
    # At O, tau=1/s and w=tau^10 Z have a simple-root chart of weight 364.
    zero = nmod_poly([], P)
    expansion = {}
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            shift = 364 - i - 10 * j
            if c and shift < 7:
                check(shift >= 0, "Integral cusp equation")
                expansion.setdefault(j, nmod_poly([], P))[shift] = int(c)

    def evaluate(coefficients, w):
        total = zero
        for j in range(max(coefficients), -1, -1):
            total = (total * w + coefficients.get(j, zero)).truncate(7)
        return total

    derivative = {j - 1: j * v for j, v in expansion.items() if j % P}
    w = nmod_poly([7 * pow(64 * 253125, -1, P) % P], P)
    for _ in range(3):
        w = (
            w - evaluate(expansion, w) * evaluate(derivative, w).inverse_series_trunc(7)
        ).truncate(7)
    check(not evaluate(expansion, w), "Width-one cusp lift")
    powers = [nmod_poly([1], P)]
    for _ in range(30):
        powers.append((powers[-1] * w).truncate(7))
    jets = []
    for form in forms:
        total = zero
        for j, row in enumerate(form):
            for i, c in enumerate(row):
                shift = 352 - i - 10 * j
                if c and shift < 7:
                    check(shift >= 0, "Integral differential")
                    total += int(c) * powers[j].left_shift(shift)
        jets.append(total.truncate(7))
    return jets


def verify(data, gp="gp"):
    with lzma.open(DATA / "SingerPoint31.json.xz", "rt") as handle:
        certificate = json.load(handle)
    modulus = nmod_poly(certificate["field_modulus"], P)
    check(
        modulus.degree() == 31 and modulus.factor()[1] == [(modulus, 1)],
        "Degree-31 residue field",
    )
    field = fq_default_ctx(
        modulus=fmpz_mod_poly_ctx(P)(certificate["field_modulus"]), fq_type="FQ_NMOD"
    )
    ring = fq_default_poly_ctx(field)
    rows, forms = local_model(data, P, 9)
    quadratic_sections = partial(
        evaluate_quadratics,
        certificate["quadratic_monomials"],
        certificate["quadratic_forms"],
    )

    check(
        all(not h.truncate(7) for h in quadratic_sections(cusp_jets(rows, forms))),
        "Quadratic sections vanish to order seven at O",
    )

    def specialize(coefficients, s):
        return ring([ring([int(c) for c in row])(s) for row in coefficients])

    evaluations, cycle, seen = [], [], set()
    for (s_coefficients, z_coefficients), length in zip(
        certificate["points"], (31, 31, 1, 1, 1, 1), strict=True
    ):
        s, z = field(s_coefficients), field(z_coefficients)
        fibre = specialize(rows, s)
        check(
            fibre(z).is_zero() and not fibre.derivative()(z).is_zero(),
            "Smooth evaluation point",
        )
        values = quadratic_sections([specialize(form, s)(z) for form in forms])
        check(not values[0].is_zero(), "Evaluation denominator")
        values = [v / values[0] for v in values]
        start, ss, zz = len(evaluations), s, z
        for k in range(length):
            key = tuple(map(int, ss.to_list())), tuple(map(int, zz.to_list()))
            check(key not in seen, "Distinct evaluation points")
            seen.add(key)
            evaluations.append([list(map(int, v.to_list())) for v in values])
            cycle.append(start + 1 + (k + 1) % length)
            values = [v.frobenius() for v in values]
            ss, zz = ss.frobenius(), zz.frobenius()
        check(ss == s and zz == z, "Frobenius cycle")
    h = nmod_poly([1, 0, 1, 0, 0, 1], 2)
    x = nmod_poly([0, 1], 2)
    check(h.factor()[1] == [(h, 1)] and pow(x, 31, h) == 1, "Singer order")
    args = (
        certificate["field_modulus"],
        cycle,
        evaluations,
        certificate["torsion_subspace"],
    )
    literal = ",".join(json.dumps(a, separators=(",", ":")) for a in args)
    source = (HERE / "singer_point31.gp").read_text()
    source += f'\niferr(if(verifyorbit({literal}),print("orbit verified")),err,print(err);quit(1));\n'
    process = subprocess.run(
        [gp, "-fq", "-s", "250000000"],
        input=source,
        text=True,
        capture_output=True,
        check=True,
    )
    check(
        process.stdout.strip() == "orbit verified" and not process.stderr,
        "PARI finite-field Jacobian check",
    )
    print(
        "A nonzero point has exact order two and Frobenius polynomial x^5+x^2+1. Its orbit has length 31."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)), args.gp)
