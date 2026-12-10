# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the pointed double cover at level 31 and a nonsingular chart for its descent field."""

import argparse
import json
import lzma
import subprocess
from pathlib import Path

from flint import nmod_poly

from recover_cover19 import recover
from verify_canonical31 import load_adjoints, scaled_plane
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_quotient_scalar31 import HERE, PAIRS, prepare
DATA = HERE.parent / "data"


def at_cusp(terms, weight):
    """Coefficients in W after s=1/tau and Z=W/tau^10, through tau^60."""
    rows = [[] for _ in range(33)]
    for (i, j), (a, b) in terms:
        if a or b:
            order = weight - i - 10 * j
            check(order >= 0, "Negative order in the width-one cusp chart")
            if order < 61:
                rows[j].append((order, a, b))
    return rows


def origin_chart(data):
    plane = scaled_plane(data)
    monomials, _, adjoints = load_adjoints()
    chart = [
        at_cusp(
            (((i, j), c) for j, row in enumerate(plane) for i, c in enumerate(row)),
            364,
        )
    ]
    chart.extend(at_cusp(zip(monomials, form, strict=True), 352) for form in adjoints)
    return chart


def pole_chart(data, gp, *, export_tables=False):
    chart = origin_chart(data)
    with lzma.open(DATA / "SingerPoint31.json.xz", "rt") as handle:
        point = json.load(handle)
    with lzma.open(DATA / "QuotientScalar31.json.xz", "rt") as handle:
        quotient = json.load(handle)
    cycle, evaluations, _ = prepare(data, point, quotient)
    check(
        len({tuple(map(tuple, row)) for row in evaluations}) == 66,
        "Distinct evaluation points",
    )
    orbit = [
        point["field_modulus"],
        evaluations,
        PAIRS,
        point["quadratic_monomials"],
        quotient["basis_coefficients"],
        quotient["torsion_coordinates"],
        cycle,
    ]
    source = (HERE / "singer_point31.gp").read_text() + (
        HERE / "pole_chart31.gp"
    ).read_text()
    arguments = ",".join(json.dumps(v, separators=(",", ":")) for v in (chart, orbit))
    source += f"\niferr(print(verifypolechart({arguments},{int(export_tables)})),err,print(err);quit(1));\n"
    result = subprocess.run(
        [gp, "-fq", "-s", "1100000000"], input=source, text=True, capture_output=True
    )
    check(
        result.returncode == 0 and not result.stderr,
        f"Pole chart verification failed. {result.stdout[:500]} {result.stderr[:1000]}",
    )
    return json.loads(result.stdout)


def verify(data, gp):
    check(pole_chart(data, gp) == 1, "Signed cover and descent chart")
    print(
        "Exact signed cover over Q(sqrt(5)), with nonsingular norm equations at W and W+T."
    )


def verify_secant(data, gp):
    plane = scaled_plane(data)
    mons, _, adjoints = load_adjoints()
    equation = {(i, j): c for j, row in enumerate(plane) for i, c in enumerate(row) if any(c)}
    forms = [{ij: c for ij, c in zip(mons, row, strict=True) if any(c)} for row in adjoints]
    origin = [at_cusp(equation.items(), 364), *(at_cusp(form.items(), 352) for form in forms)]

    def other_cusp(polynomials):
        # s = W^3 / tau^31 and Z = W / tau^10. Remove the same unit
        # power of W and the same power of tau from each section in a frame.
        pole = max(31 * i + 10 * j for form in polynomials for i, j in form)
        charts = []
        for form in polynomials:
            terms = []
            for (i, j), c in form.items():
                order = pole - 31 * i - 10 * j
                if order < 31:
                    terms.append((3 * i + j, order, c))
            charts.append(terms)
        start = min(power for chart in charts for power, _, _ in chart)
        end = max(power for chart in charts for power, _, _ in chart)
        result = []
        for chart in charts:
            rows = [[] for _ in range(1 + end - start)]
            for power, order, c in chart:
                rows[power - start].append([order, *c])
            result.append(rows)
        return result

    other = other_cusp([equation]) + other_cusp(forms)
    axis = [[row[i] for row in plane] for i in (0, 1)]
    axis.extend([form.get((0, j), (0, 0)) for j in range(31)] for form in forms)
    scripts = ("singer_point31.gp", "pole_chart31.gp", "secant31.gp")
    source = "\n".join((HERE / name).read_text() for name in scripts)
    arguments = ",".join(json.dumps(v, separators=(",", ":")) for v in (origin, other, axis))
    source += f"\niferr(print(verifysecant({arguments})),err,print(err);quit(1));\n"
    result = subprocess.run([gp, "-fq", "-s", "900000000"], input=source, capture_output=True, text=True)
    check(
        result.returncode == 0 and not result.stderr and result.stdout.strip() == "1",
        f"Degree-two divisor verification failed. {result.stdout[:500]} {result.stderr[:500]}",
    )
    p, w, s = 661, 546, 209
    check(
        w * w % p == 5 and (375 * s**2 - (1145 + 141 * w) * s + 945 + 216 * w) % p == 0,
        "Reduction of the quadratic parameter",
    )
    fibre = nmod_poly(
        [sum((a + w * b) * pow(s, i, p) for i, (a, b) in enumerate(row)) % p for row in data], p
    )
    check(
        fibre.degree() == 32 and sorted((h.degree(), e) for h, e in fibre.factor()[1]) == [(1, 1), (31, 1)],
        "One fixed line and a single orbit on the other 31 lines",
    )
    print("The degree-two point has residue field K(i). Its twist class fails at 2. Its fibre has orbits 1 and 31.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--secant", action="store_true", help="check the degree-two divisor and its dyadic obstruction")
    args = parser.parse_args()
    check_requested = verify_secant if args.secant else verify
    check_requested(recover(primitive_norm(args.archive, level=31)), args.gp)
