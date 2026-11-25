# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the unrestricted conic reduction and evaluate a supplied global norm point."""

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import fmpq, fmpq_poly

from verify_canonical19 import HERE, check
from verify_dyadic19_adjoint import HILBERT_GP, RHO_C, RHO_Y, WITNESSES, adjoint_numerator, modpoly, reference_basis_map
from verify_scalar_transfer19 import export, load


def conic_input(path, point=None):
    data = load("NormConic19.json")
    cert = load("StrictClassSpan19.json")
    polynomial = reference_basis_map(cert)
    modulus = fmpq_poly(load("CompactBitangent19.json")["polynomial"])
    alpha = polynomial(data["alpha"])
    ratio = alpha
    for i in WITNESSES:
        ratio = ratio * polynomial(cert["elements"][i-1]) % modulus
    definitions = ["beal19_helpers_only=1;", "beal19_conic_helpers=1;", HILBERT_GP,
                   f"adjratio={adjoint_numerator(ratio)};", f"dualalpha={modpoly(alpha)};",
                   f"markedc={modpoly(polynomial(RHO_C))};", f"markedy={modpoly(polynomial(RHO_Y))};"]
    for key, names in (("dyadic_norm_lift", ("conicc", "conicy")),
                       ("dyadic_reference", ("referencec", "referencey"))):
        for name, coords in zip(names, data[key], strict=True):
            definitions.append(f"{name}={modpoly(polynomial(coords))};")
    mode = 0
    if point is not None:
        raw = json.loads(point.read_text())
        check(isinstance(raw, dict) and set(raw) == {"norm", "u", "v"}, "Expected norm, u and v")
        check(raw["norm"] in ("beta", "alpha"), "Expected norm beta or alpha")
        mode = 1 if raw["norm"] == "beta" else 2
        for key in ("u", "v"):
            coords = raw[key]
            check(isinstance(coords, list) and len(coords) == 54 and
                  all(type(c) in (int, str) for c in coords), "Expected 54 rational integral-basis coordinates")
            definitions.append(f"point{key}={modpoly(polynomial(list(map(fmpq, coords))))};")
    definitions.append(f"pointmode={mode};")
    path.write_text("\n".join(definitions) + "\n")


def verify(gp, point):
    with TemporaryDirectory() as directory:
        root = Path(directory)
        points, coefficients = root / "points.gp", root / "coefficients.gp"
        export(points)
        conic_input(coefficients, point)
        scripts = ("verify_bitangent19_arithmetic.gp", "verify_middle19_minus.gp", "verify_middle19_reciprocity.gp",
                   "verify_scalar_transfer19.gp", "dyadic_reference19.gp", "verify_norm_conic19.gp")
        run = subprocess.run([gp, "-fq", "-s", "260000000", str(points), str(coefficients),
                              *(str(HERE / name) for name in scripts)], stdin=subprocess.DEVNULL,
                             capture_output=True, text=True)
        check(run.returncode == 0 and "VERIFIED NORM CONIC REDUCTION" in run.stdout.splitlines(),
              f"Conic verification failed.\n{run.stdout[-1400:]}\n{run.stderr[-1400:]}")
        print(run.stdout.rstrip())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--point", type=Path, help="JSON with norm (alpha or beta) and two rational 54-vectors u,v")
    args = parser.parse_args()
    verify(args.gp, args.point)
