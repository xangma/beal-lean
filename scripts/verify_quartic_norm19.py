# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Reconstruct the exponent-19 quartic norm problem and test a supplied field element."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import fmpq, fmpq_mat, fmpq_poly

from verify_canonical19 import HERE, check
from verify_compact19 import evaluate, fraction, pari_poly
from verify_dyadic19_adjoint import reference_basis_map
from verify_norm_conic19 import verify as evaluate_conic
from verify_scalar_transfer19 import load


def rational_polynomial(raw, length):
    check(
        isinstance(raw, list) and 1 <= len(raw) <= length and all(type(c) in (int, str) for c in raw),
        f"Expected 1 to {length} rational coefficients in ascending powers of the generator",
    )
    return fmpq_poly(list(map(fmpq, raw)))


def gp_input(path, element=None, quadratic=None):
    compact = load("CompactBitangent19.json")
    reference = load("StrictClassSpan19.json")
    field = fmpq_poly(compact["polynomial"])
    y = fraction(compact["y"])
    base = load("CubicTower19.json")["reduced_F"]["polynomial"]
    check(evaluate(fmpq_poly(base), y, field) == 0, "Incorrect embedding of the degree-18 base")
    coordinates = reference_basis_map(reference)
    epsilon = coordinates(load("NormUnit19.json")["unit_coordinates"])
    phi = coordinates([0, 1] + [0] * 52)

    powers = [fmpq_poly([1])]
    for _ in range(17):
        powers.append((powers[-1] * y) % field)
    basis = [(z * b) % field for z in [1, epsilon, epsilon**2 % field] for b in powers]
    matrix = fmpq_mat([[b[i] for b in basis] for i in range(54)])

    def relative_coordinates(value):
        column = fmpq_mat([[value[i]] for i in range(54)])
        solution = matrix.solve(column)
        check(matrix * solution == column, "Relative coordinate reconstruction")
        entries = solution.entries()
        return [fmpq_poly(entries[i : i + 18]) for i in (0, 18, 36)]

    coefficients = relative_coordinates(-(epsilon**3 % field))
    check(coefficients[0] == -1, "Relative norm of epsilon must equal one")
    phi_f = relative_coordinates(phi)
    check(not any(phi_f[1:]) and (phi**2 - phi - 1) % field == 0, "Wrong base-field phi")

    def in_base(poly):
        return f"Mod(subst({pari_poly(poly)},x,y),fn)"

    cert = load("QuarticField19.json")
    lines = [
        "beal19_helpers_only=1;",
        f"fn=Polrev({base},y); F0=nfinit(fn);",
        f"s1=-{in_base(coefficients[2])}; s2={in_base(coefficients[1])};",
        "Q=x^4-2*s1*x^2-8*x+s1^2-4*s2;",
        f"phiF={in_base(phi_f[0])}; kapF=-3*(1+5*phiF);",
        f"compactbit=Polrev({compact['polynomial']});",
        f"qbase=Mod({pari_poly(y)},compactbit); qunit=Mod({pari_poly(epsilon)},compactbit);",
        f"qaction=Mat(apply(Col,{reference['multiplication_by_xi_columns']}));",
        f"qprime19_coeffs={cert['prime19_generator_times_F_derivative']};",
        f"qaux239_coeffs={cert['auxiliary239_generator_times_F_derivative']};",
        f"qlinear_coeffs={cert['linear_slope_times_F_derivative']};",
        f"qroot_coeffs={cert['normalization_root_times_F_derivative']};",
        f"q_unit_witnesses={cert['unit_witnesses_times_F_derivative']};",
    ]
    for key, name in (
        ("polynomial", "qabs_pol"),
        ("quartic_root_times_derivative", "qabs_quartic"),
        ("subfield_root_times_derivative", "qabs_subfield"),
        ("compact_root_times_original_derivative", "qabs_reverse"),
    ):
        lines.append(f"{name}=Polrev({cert[key]});")
    if element is not None:
        poly = rational_polynomial(json.loads(element.read_text()), 72)
        lines.append(f"qcandidate=Mod({pari_poly(poly)},qabs_pol);")
    if quadratic is not None:
        raw = json.loads(quadratic.read_text())
        check(isinstance(raw, list) and len(raw) == 2, "Expected the two coefficient vectors [a,b]")
        a, b = (in_base(rational_polynomial(v, 18)) for v in raw)
        lines.append(f"qquadratic=[{a},{b}];")
    path.write_text("\n".join(lines) + "\n")


def verify(gp, element, quadratic=None):
    executable = shutil.which(gp)
    check(executable is not None, f"PARI/GP executable unavailable: {gp}")
    gp = str(Path(executable).resolve())
    with TemporaryDirectory() as directory:
        root = Path(directory)
        model = root / "model.gp"
        gp_input(model, element, quadratic)
        run = subprocess.run(
            [
                gp,
                "-fq",
                "-s",
                "260000000",
                str(model),
                str(HERE / "verify_bitangent19_arithmetic.gp"),
                str(HERE / "verify_middle19_reciprocity.gp"),
                str(HERE / "quadratic_norm19.gp"),
                str(HERE / "verify_quartic_norm19.gp"),
            ],
            cwd=root,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
        )
        check(
            run.returncode == 0 and "VERIFIED QUARTIC NORM REDUCTION" in run.stdout.splitlines(),
            f"Quartic verification failed.\n{run.stdout[-1600:]}\n{run.stderr[-1600:]}",
        )
        print(run.stdout.rstrip(), flush=True)
        if element is not None or quadratic is not None:
            evaluate_conic(gp, root / "point.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    operation = parser.add_mutually_exclusive_group()
    operation.add_argument(
        "--gp-input", type=Path, help="Export the model for an interactive PARI/GP search"
    )
    operation.add_argument(
        "--element", type=Path, help="Check a compact quartic element and evaluate its conic point"
    )
    operation.add_argument(
        "--quadratic", type=Path, help="Check X²+aX+b given [a,b] in the degree-18 power basis"
    )
    args = parser.parse_args()
    if args.gp_input:
        gp_input(args.gp_input)
    else:
        verify(args.gp, args.element, args.quadratic)
