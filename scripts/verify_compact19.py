# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the compact bitangent field, its embedding of the cubic tower and its quadratic resolvent."""

import argparse
import json
from pathlib import Path

from flint import fmpq_poly, fmpz_poly

from verify_bitangent19_field import slope_generator_change
from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"


def evaluate(poly, at, modulus):
    value = fmpq_poly()
    for coefficient in reversed(poly.coeffs()):
        value = (value * at) % modulus + coefficient
    return value


def inverse(value, modulus):
    gcd, left, _ = value.xgcd(modulus)
    check(gcd == 1, "A denominator in the tower is zero")
    return left % modulus


def fraction(record):
    check(record["denominator"] > 0, "Expected a positive denominator")
    return fmpq_poly(record["numerator"]) / record["denominator"]


def pari_poly(value):
    return f"Polrev([{','.join(map(str, value.numer().coeffs()))}])/{value.denom()}"


def boundary_data(path, phi, modulus):
    boundary = json.loads(path.read_text())
    check(
        boundary["basis"] == ["1", "sqrt(5)"] and boundary["generator"] == "s from Bitangents19.json",
        "Supply the connecting-class export in the slope coordinate",
    )
    d, _, mu, center = slope_generator_change()

    def at_phi(pair):
        return pair[0] + pair[1] * phi

    scale = at_phi(d) * inverse(at_phi(mu), modulus) % modulus
    coeffs = [a + (2 * phi - 1) * b for a, b in boundary["coefficients"]]
    return scale, at_phi(center), coeffs


def rotated_boundary(theta, z, c, n, h, scale, center, coeffs, modulus):
    # In E[v]/(v²+19) the other cubic roots are u ± v*w.
    u = (z - theta) / 2
    w = (h * inverse((3 * theta - 2 * z) * theta + c, modulus) % modulus) / 2
    product = (u**2 + 19 * w**2) % modulus
    check(
        w != 0 and (product + 2 * theta * u - c) % modulus == 0 and (product * theta - n) % modulus == 0,
        "Incorrect conjugate cubic roots",
    )
    slope0 = scale * (u + center) % modulus
    slope1 = scale * w % modulus
    real = imag = fmpq_poly()
    for coefficient in reversed(coeffs):
        real, imag = (
            (real * slope0 - 19 * imag * slope1 + coefficient) % modulus,
            (real * slope1 + imag * slope0) % modulus,
        )
    check(imag != 0, "The rotated representatives coincide")
    return real, imag


def verify(pari_input=None, boundary=None, rotation=False):
    data = json.loads((DATA / "CompactBitangent19.json").read_text())
    tower = json.loads((DATA / "CubicTower19.json").read_text())
    g = fmpz_poly(data["polynomial"])
    check(g.degree() == 54 and g.leading_coefficient() == 1 and g.height_bits() == 70, "Compact equation changed")
    check(g.factor()[1] == [(g, 1)], "The degree-54 equation must be irreducible")
    modulus = fmpq_poly(g)
    fy = fmpq_poly(tower["reduced_F"]["polynomial"])
    y, theta = (fraction(data[key]) for key in ("y", "theta"))
    check(evaluate(fy, y, modulus) == 0, "The compact field does not contain the specified nonic generator")

    z = fmpq_poly(tower["reduced_F"]["z_numerator"]) / tower["reduced_F"]["z_denominator"]
    f, a, b = [tuple(fmpq_poly(list(v)) for v in zip(*tower[key], strict=True)) for key in ("f", "a", "b")]
    phi = (-evaluate(f[0], z, fy) * inverse(evaluate(f[1], z, fy), fy)) % fy
    check((phi**2 - phi - 1) % fy == 0, "The specified embedding of the base field is incorrect")

    def at_z(pair):
        return (evaluate(pair[0], z, fy) + phi * evaluate(pair[1], z, fy)) % fy

    denominator = inverse(at_z(tuple(h.derivative() for h in f)), fy)
    ac, bc = [(at_z(pair) * denominator) % fy for pair in (a, b)]
    ze, ae, be = [evaluate(h, y, modulus) for h in (z, ac, bc)]
    cubic_value = (((theta - ze) * theta % modulus + ae) * theta - be) % modulus
    check(cubic_value == 0, "The old bitangent generator must satisfy the cubic over the specified block")

    delta = (z**2 * ac**2 - 4 * ac**3 - 4 * z**3 * bc - 27 * bc**2 + 18 * z * ac * bc) % fy
    root = fraction(data["cubic_discriminant_root_in_y"])
    check(delta != 0 and (delta + 19 * root**2) % fy == 0, "The quadratic resolvent certificate failed")
    if pari_input is not None:
        source = f"compactbit=Polrev({data['polynomial']});\n"
        if boundary is not None:
            phi_e = evaluate(phi, y, modulus)
            scale, center, coeffs = boundary_data(boundary, phi_e, modulus)
            slope = scale * (theta + center) % modulus
            beta = fmpq_poly()
            for coefficient in reversed(coeffs):
                beta = (beta * slope + coefficient) % modulus
            source += f"rootfive=Mod({pari_poly(2 * phi_e - 1)},compactbit);\n"
            source += f"beta=Mod({pari_poly(beta)},compactbit);\n"
            if rotation:
                u, v = rotated_boundary(
                    theta, ze, ae, be, evaluate(root, y, modulus), scale, center, coeffs, modulus
                )
                source += f"gamma0=Mod({pari_poly(u)},compactbit);\n"
                source += f"gamma1=Mod({pari_poly(v)},compactbit);\n"
        pari_input.write_text(source)
    print("Verified the 70-bit degree-54 equation, both tower embeddings and the discriminant squareclass -19.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pari-input", type=Path, help="export the compact absolute polynomial to PARI/GP")
    parser.add_argument("--boundary", type=Path, help="include a verify_connecting19.py export in the PARI file")
    parser.add_argument("--rotation", action="store_true", help="also export both conjugate dyadic boundary classes")
    args = parser.parse_args()
    if args.boundary and not args.pari_input:
        parser.error("--boundary requires --pari-input")
    if args.rotation and not args.boundary:
        parser.error("--rotation requires --boundary")
    verify(args.pari_input, args.boundary, args.rotation)
