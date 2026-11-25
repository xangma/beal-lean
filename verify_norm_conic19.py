# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the unrestricted conic reduction and evaluate a supplied global norm point."""

import argparse
from collections import defaultdict
from itertools import product
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx

from verify_canonical19 import HERE, check
from verify_dyadic19_adjoint import HILBERT_GP, RHO_C, RHO_Y, WITNESSES, adjoint_numerator, modpoly, reference_basis_map
from verify_scalar_transfer19 import export, load


def check_cubic_slopes(field, alpha, epsilon):
    ring = fmpz_mod_poly_ctx(19)
    t = ring.gen()
    divisor = (t - 5) * (t - 6)**4 * (t - 11)
    denominators = defaultdict(list)
    numerators = []
    for coeffs in product(range(-9, 10), repeat=4):
        if coeffs <= (0, 0, 0, 0):
            continue  # Independent sign changes preserve both squares.
        square = ring(list(coeffs))**2
        numerators.append((coeffs, tuple(map(int, (square % divisor).coeffs()))))
        key = tuple(map(int, ((t * square) % divisor).coeffs()))
        denominators[key].append(coeffs)
    pairs = [(a, b) for a, key in numerators for b in denominators.get(key, ())]
    check(len(numerators) == 65160 and len(pairs) == 1638, "Incorrect cubic slope residue counts")

    def evaluate(coeffs, x):
        a, b, c, d = coeffs
        return a + x * (b + x * (c + x*d))

    def residue(poly, root, p):
        value = poly(root)
        return int(value.p) * pow(int(value.q), -1, p) % p

    # Each simple root gives a degree-one place of E. Zero is a valid square residue.
    for prime, root in [(89, 15), (239, 23), (191, 73), (131, 20),
                        (311, 97), (331, 86), (401, 67), (31, 20)]:
        check(field(root) % prime == 0 and field.derivative()(root) % prime != 0,
              "Expected a simple residue root")
        ep, al = residue(epsilon, root, prime), residue(alpha, root, prime)
        check(al != 0, "Expected a unit target at the cubic probe")
        squares = {i*i % prime for i in range(prime)}
        pairs = [(a, b) for a, b in pairs
                 if al * (evaluate(a, ep)**2 - ep * evaluate(b, ep)**2) % prime in squares]
    check(not pairs, "A cubic slope survived the residue tests")
    print("Excluded cubic ratios in epsilon with all integer coefficients from -9 through 9.")


def conic_input(path, point=None, subfields=False):
    data = load("NormConic19.json")
    cert = load("StrictClassSpan19.json")
    polynomial = reference_basis_map(cert)
    compact = load("CompactBitangent19.json")
    modulus = fmpq_poly(compact["polynomial"])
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
    unit = load("NormUnit19.json")
    epsilon = polynomial(unit['unit_coordinates'])
    definitions.append(f"conicepsilon={modpoly(epsilon)};")
    definitions.append(f"switchroot={modpoly(polynomial(data['switched_square_root']))};")
    definitions.append(f"checksubfields={int(subfields)};")
    if subfields:
        check_cubic_slopes(modulus.numer(), alpha, epsilon)
        f = load("CubicTower19.json")["reduced_F"]["polynomial"]
        y = compact["y"]
        definitions.extend([f"conicfpol=Polrev({f});",
                            f"conicfy=Mod(Polrev({y['numerator']})/{y['denominator']},compactbit);"])
    mode = 0
    if point is not None:
        raw = json.loads(point.read_text())
        check(isinstance(raw, dict) and set(raw) == {"norm", "u", "v"}, "Expected norm, u and v")
        modes = {"beta": 1, "alpha": 2, "alpha_from_sqrt_epsilon": 3}
        check(isinstance(raw["norm"], str) and raw["norm"] in modes, "Unknown norm conic")
        mode = modes[raw["norm"]]
        for key in ("u", "v"):
            coords = raw[key]
            check(isinstance(coords, list) and len(coords) == 54 and
                  all(type(c) in (int, str) for c in coords), "Expected 54 rational integral-basis coordinates")
            definitions.append(f"point{key}={modpoly(polynomial(list(map(fmpq, coords))))};")
    definitions.append(f"pointmode={mode};")
    path.write_text("\n".join(definitions) + "\n")


def verify(gp, point, subfields=False):
    with TemporaryDirectory() as directory:
        root = Path(directory)
        points, coefficients = root / "points.gp", root / "coefficients.gp"
        export(points)
        conic_input(coefficients, point, subfields)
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
    parser.add_argument("--point", type=Path, help="JSON with norm beta, alpha or alpha_from_sqrt_epsilon and two rational 54-vectors u,v")
    parser.add_argument("--subfields", action="store_true", help="certify the fields of definition of norm witnesses")
    args = parser.parse_args()
    verify(args.gp, args.point, args.subfields)
