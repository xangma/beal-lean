# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Export integral local points and the bitangent pencil for the scalar transfer at exponent 19."""
import argparse
import json
import subprocess
import sys
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_bitangent19_field import multiply, translate
from verify_canonical19 import HERE, add, check
from verify_cover19 import product
from verify_dyadic19_adjoint import modpoly, reference_basis_map
from verify_middle19_minus import export as export_pencil, load
from verify_tritangent19 import SECOND_TRITANGENT, TRITANGENT, plane_eliminant, subtract


def reduce_pair(z, modulus):
    return z[0] % modulus, z[1] % modulus


def unit_inverse(z, modulus):
    a, b = z
    inv = pow(a*a + a*b - b*b, -1, modulus)
    return reduce_pair(((a+b)*inv, -b*inv), modulus)


def evaluate(coeffs, x, modulus):
    z = (0, 0)
    for row in reversed(coeffs):
        z = reduce_pair(add(multiply(z, x), row), modulus)
    return z


def local_point(model, p, digits):
    if p == 2:
        left, right, ratio = TRITANGENT, SECOND_TRITANGENT, (3, 2)
        shift, step, denominator, residue, content = (1, 1), 2, 1, 1, 29
    else:
        left, right, ratio = SECOND_TRITANGENT, TRITANGENT, (3, 3)
        shift, step, denominator, residue, content = (0, 0), 1, 27, -1, 206
    plane = [subtract(product(right[3], a), product(product(ratio, left[3]), b))
             for a, b in zip(left, right, strict=True)]
    common = gcd(*(x for row in plane for x in row))
    plane = [(a//common, b//common) for a, b in plane]
    u, v, f = plane_eliminant(model, plane)

    def transformed(poly, degree):
        # denominator^degree * poly((shift + step*Y)/denominator) in the integral phi basis.
        rows = []
        for j in range(degree+1):
            a, b = (z[j] for z in poly)
            check(a.q == b.q == 1, "Nonintegral eliminant coefficient")
            m = denominator**(degree-j)
            rows.append((int(a-b)*m, 2*int(b)*m))
        return [(a*step**j, b*step**j) for j, (a, b) in enumerate(translate(rows, shift))]

    coeffs = transformed(f, 6)
    scale = p**content
    check(all(t % scale == 0 for row in coeffs for t in row), "Wrong local content")
    coeffs = [(a//scale, b//scale) for a, b in coeffs]
    derivative = [(j*a, j*b) for j, (a, b) in enumerate(coeffs) if j]
    root, precision = (residue, 0), 1
    check(evaluate(coeffs, root, p) == (0, 0), "Wrong Hensel residue")
    while precision < digits:
        precision = min(digits, 2*precision)
        modulus = p**precision
        correction = multiply(evaluate(coeffs, root, modulus), unit_inverse(evaluate(derivative, root, modulus), modulus))
        root = reduce_pair(subtract(root, correction), modulus)
    check(evaluate(coeffs, root, modulus) == (0, 0), "Hensel lift failed")

    degree = max(z.degree() for z in (*u, *v))
    a, b = (evaluate(transformed(z, degree), root, modulus) for z in (u, v))
    numerator = add(shift, multiply((step, 0), root))
    xyz = [multiply((denominator, 0), a), multiply(numerator, a), multiply((-denominator, 0), b)]
    plane_phi = [(i-j, 2*j) for i, j in plane]
    last = (0, 0)
    for j, coord in enumerate(xyz):
        last = subtract(last, multiply(plane_phi[j], coord))
    coords = [reduce_pair(multiply(plane_phi[3], z), modulus) for z in xyz] + [reduce_pair(last, modulus)]
    common = gcd(modulus, *(t for row in coords for t in row))
    check(common < modulus, "Indeterminate projective point")
    integral = [[a//common, b//common] for a, b in coords]
    while common % p == 0:
        digits -= 1
        common //= p
    return integral, digits


def dyadic_root(digits):
    # lambda² (9-12*phi) = 1+4*phi, so lambda*(2*theta-1) is the chosen square root.
    d, u = (9, -12), (1, 4)
    root = next((a, b) for a in range(8) for b in range(8)
                if reduce_pair(subtract(multiply(d, multiply((a,b), (a,b))), u), 8) == (0, 0))
    for j in range(3, digits+1):
        diff = subtract(u, multiply(d, multiply(root, root)))
        digit = multiply((diff[0] >> j, diff[1] >> j), unit_inverse(multiply(d, root), 2))
        root = add(root, tuple((a%2) << (j-1) for a in digit))
    check(reduce_pair(subtract(multiply(d, multiply(root, root)), u), 2**(digits+1)) == (0, 0),
          "Dyadic square root failed")
    return root


def export(path):
    model = load("Canonical19.json")
    export_pencil(path)
    with path.open("a") as out:
        def put(name, value):
            out.write(f"{name}={json.dumps(value, separators=(',', ':'))};\n")
        certificate = load("NormFields19.json")
        to_polynomial = reference_basis_map(load("StrictClassSpan19.json"))
        for key, prefix in (("tritangent", "smallbeta"), ("kappa", "smallkappa")):
            data = certificate[key]
            out.write(f"{prefix}={modpoly(to_polynomial(data['square_coordinates']))};\n")
            put(prefix + "poly", data["polynomial_in_square"])
        prime = certificate["pairing_prime"]
        put("pairingprime", [prime[key] for key in ("norm", "xi", "theta")])
        put("cuspR", model["cusps"]["R"])
        put("sectionsraw", load("Prym19.json")["theta_quadrics"])
        for p, digits in ((2, 512), (3, 320)):
            point, accuracy = local_point(model, p, digits)
            put(f"point{p}", point)
            put(f"digits{p}", accuracy)
        put("lambdaphi", dyadic_root(512))
        put("lambdadigits", 512)


def verify(gp, lean):
    with TemporaryDirectory() as directory:
        scratch = Path(directory)
        model, adjoint = scratch / "points.gp", scratch / "adjoint.gp"
        export(model)
        subprocess.run([sys.executable, "-B", str(HERE / "verify_dyadic19_adjoint.py"),
                        "--gp", gp, "--pari-output", str(adjoint)], check=True)
        sources = [model, adjoint, HERE / "verify_bitangent19_arithmetic.gp", HERE / "verify_middle19_minus.gp",
                   HERE / "verify_middle19_reciprocity.gp", HERE / "verify_scalar_transfer19.gp"]
        run = subprocess.run([gp, "-fq", "-s", "260000000", *map(str, sources)],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True)
        check(run.returncode == 0 and "VERIFIED SCALAR TRANSFER" in run.stdout.splitlines(),
              f"PARI verification failed.\n{run.stdout[-700:]}\n{run.stderr[-700:]}")
        print(run.stdout.rstrip(), flush=True)
        subprocess.run([lean, "-j1", str(HERE.parent / "lean" / "ScalarTransfer19.lean")], check=True)
        print("Lean verified the scalar-lift / transfer cocycle identity.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--lean", default="lean")
    parser.add_argument("--pari-input", type=Path, help="only export local points, field generators and pencil")
    args = parser.parse_args()
    if args.pari_input:
        export(args.pari_input)
    else:
        verify(args.gp, args.lean)
