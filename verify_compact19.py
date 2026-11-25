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


def boundary_polynomial(path, phi, theta, modulus):
    boundary = json.loads(path.read_text())
    check(
        boundary["basis"] == ["1", "sqrt(5)"] and boundary["generator"] == "s from Bitangents19.json",
        "Supply the connecting-class export in the slope coordinate",
    )
    d, _, mu, center = slope_generator_change()

    def at_phi(pair):
        return pair[0] + pair[1] * phi

    slope = (at_phi(d) * (theta + at_phi(center)) * inverse(at_phi(mu), modulus)) % modulus
    b0, b1 = [fmpq_poly(list(col)) for col in zip(*boundary["coefficients"], strict=True)]
    return (evaluate(b0, slope, modulus) + (2 * phi - 1) * evaluate(b1, slope, modulus)) % modulus


def verify(pari_input=None, boundary=None):
    data = json.loads((HERE / "CompactBitangent19.json").read_text())
    tower = json.loads((HERE / "CubicTower19.json").read_text())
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
            beta = boundary_polynomial(boundary, phi_e, theta, modulus)
            source += f"rootfive=Mod({pari_poly(2 * phi_e - 1)},compactbit);\n"
            source += f"beta=Mod({pari_poly(beta)},compactbit);\n"
        pari_input.write_text(source)
    print("Verified the 70-bit degree-54 equation, both tower embeddings and the discriminant squareclass -19.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pari-input", type=Path, help="export the compact absolute polynomial to PARI/GP")
    parser.add_argument("--boundary", type=Path, help="include a verify_connecting19.py export in the PARI file")
    args = parser.parse_args()
    if args.boundary and not args.pari_input:
        parser.error("--boundary requires --pari-input")
    verify(args.pari_input, args.boundary)
