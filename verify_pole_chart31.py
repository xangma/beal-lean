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

from recover_cover19 import recover
from verify_canonical31 import load_adjoints, scaled_plane
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_quotient_scalar31 import HERE, PAIRS, prepare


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


def pole_chart(data, gp, *, export_tables=False):
    plane = scaled_plane(data)
    monomials, _, adjoints = load_adjoints()
    chart = [
        at_cusp(
            (((i, j), c) for j, row in enumerate(plane) for i, c in enumerate(row)),
            364,
        )
    ]
    chart.extend(at_cusp(zip(monomials, form, strict=True), 352) for form in adjoints)
    with lzma.open(HERE / "SingerPoint31.json.xz", "rt") as handle:
        point = json.load(handle)
    with lzma.open(HERE / "QuotientScalar31.json.xz", "rt") as handle:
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)), args.gp)
