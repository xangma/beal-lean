# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the cubic extension of a nonic field and the nine syzygetic triples of bitangents."""

import argparse
import json
from itertools import pairwise
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_poly, nmod_mat, nmod_poly
from verify_bitangent19_field import (
    absolute,
    multiply,
    parts,
    slope_generator_change,
)
from verify_bitangent19_field import (
    verify as bitangent_models,
)
from verify_canonical19 import HERE, add, check
DATA = HERE.parent / "data"
from verify_prym19 import mons, smooth_mod


def relative_resultant(monic, second):
    """Interpolate in the coefficient phi. Monicity preserves specialization of the resultant."""
    a, b = monic
    c, d = second
    check(a.degree() == 9 and a.leading_coefficient() == 1 and b.degree() <= 8, "Expected a monic nonic")
    check(max(c.degree(), d.degree()) <= 8, "Unexpected second resultant degree")
    # Both inputs are linear in phi, so the resultant has degree at most 9+8 in phi.
    values = [(a + i * b).resultant(c + i * d) for i in range(18)]
    result, basis = (0, 0), (1, 0)
    for i in range(18):
        coefficient, remainder = divmod(values[0], factorial(i))
        check(not remainder, "The integer-polynomial interpolation lost integrality")
        result = add(result, tuple(coefficient * v for v in basis))
        basis = multiply(basis, (-i, 1))
        values = [y - x for x, y in pairwise(values)]
    return result


def verify_tower(data, monic):
    f, a, b = (parts(data[key]) for key in ("f", "a", "b"))
    df = tuple(g.derivative() for g in f)
    z = fmpz_poly([0, 1])
    # The cubic clears denominators as H(z,x) = f'(z)(x³-zx²)+a(z)x-b(z).
    # Reduce z*f' modulo its monic degree-9 equation before computing resultants.
    quadratic = tuple(9 * g - z * h for g, h in zip(f, df, strict=True))
    disc = relative_resultant(f, df)
    check(any(disc), "The nonic must be separable")
    m0, m1 = parts(monic)
    for x in range(28):
        h = tuple(der * x**3 + q * x**2 + u * x - v for der, q, u, v in zip(df, quadratic, a, b, strict=True))
        check(relative_resultant(f, h) == multiply(disc, (m0(x), m1(x))), "The cubic norm differs from M")
    # Both sides have degree at most 27 in x, so the 28 checks prove an identity in K[x].
    polynomial = absolute(data["f"])
    check(
        polynomial.degree() == 18 and [(g.degree(), e) for g, e in polynomial.factor()[1]] == [(18, 1)],
        "The absolute polynomial for the block field must be irreducible of degree 18",
    )
    roots = polynomial.complex_roots()
    check(
        len(roots) == 18
        and sum(z.imag.is_zero() for z, _ in roots) == 6
        and sum(not z.imag.contains(0) for z, _ in roots) == 12,
        "The block field must have signature (6,6)",
    )
    small = data["reduced_F"]
    reduced = fmpq_poly(small["polynomial"])
    z = fmpq_poly(small["z_numerator"]) / small["z_denominator"]
    value = fmpq_poly()
    for coefficient in reversed(polynomial.coeffs()):
        value = (value * z + coefficient) % reduced
    check(reduced.degree() == 18 and not value, "The trace must generate the reduced absolute field")
    x = nmod_poly([0, 1], 19)
    for root5, expected in ((9, x**9), (10, (x + 1) ** 3 * (x + 7) ** 6)):
        phi = (root5 + 1) * 10 % 19
        residue = nmod_poly([a + phi * b for a, b in data["f"]], 19)
        check(residue == expected, "Incorrect block factorization at a prime over 19")


def verify_syzygetic(data, monic, field, quartic):
    p, w, phi, z = 101, 56, 79, 17
    check(w * w % p == 5 and (2 * phi - 1) % p == w, "Invalid reduction of the base field")
    smooth_mod(quartic, p, w)

    def reduce_poly(polynomial, root):
        return nmod_poly([a + root * b for a, b in polynomial], p)

    def mod_rational(v):
        q = fmpq(v)
        return int(q.p) * pow(int(q.q), -1, p) % p

    def specialize(pair):
        return (mod_rational(pair[0]) + phi * mod_rational(pair[1])) % p

    f, a, b = (reduce_poly(data[key], phi) for key in ("f", "a", "b"))
    slope_field, theta_field = reduce_poly(field, w), reduce_poly(monic, phi)
    for poly, expected in ((f, 9), (theta_field, 27), (slope_field, 27)):
        check(
            poly.degree() == expected and poly.gcd(poly.derivative()).degree() == 0,
            "The finite-field equations must separate every root",
        )
    check(slope_field(0), "The rational bitangent must have a separate slope")
    df = int(f.derivative()(z))
    check(not f(z) and df, "The degree-one block place must be simple")
    cubic = nmod_poly([-int(b(z)), int(a(z)), -z * df, df], p)
    roots = sorted(int(v) for v, multiplicity in cubic.roots() if multiplicity == 1)
    check(roots == [10, 11, 97] and all(not theta_field(v) for v in roots), "The cubic block changed")
    d, _, mu, center = slope_generator_change()
    scale = specialize(mu) * pow(specialize(d), -1, p) % p
    slopes = sorted((x + specialize(center)) * pow(scale, -1, p) % p for x in roots)
    check(
        slopes == [20, 48, 50] and all(not slope_field(s) for s in slopes),
        "Wrong bitangent slopes for the block",
    )

    quartic_mod = [(u + w * v) % p for u, v in quartic]
    # A pole in the ordinate of an integral slope would specialize its line to y2=0.
    infinity_line = nmod_poly([quartic_mod[i] for i in (10, 6, 3, 1, 0)], p)
    check(
        infinity_line.degree() == 4 and infinity_line.gcd(infinity_line.derivative()).degree() == 0,
        "The line y2=0 must be transverse at the reduction prime",
    )
    rows = []
    for s, t in [(0, 0), *zip(slopes, (50, 10, 64), strict=True)]:
        # Restrict the quartic to (sU+tV,U,V). Its four distinct lines have binary
        # equations A*(U²+hUV+jV²)², with two distinct contacts on each.
        restricted = [0] * 5
        for m, coeff in zip(mons(3, 4), quartic_mod, strict=True):
            r, v = m.count(0), m.count(2)
            for k in range(r + 1):
                restricted[v + k] += coeff * comb(r, k) * s ** (r - k) * t**k
        lead, lin, mid, cub, end = [v % p for v in restricted]
        check(lead != 0, "The bitangent must have a unit leading coefficient")
        h = lin * pow(2 * lead, -1, p) % p
        j = (4 * lead * mid - lin * lin) * pow(8 * lead * lead, -1, p) % p
        check(
            (h * h - 4 * j) % p and (cub - 2 * lead * h * j) % p == 0 and (end - lead * j * j) % p == 0,
            "The proposed line must cut out two double contacts",
        )
        # Two conditions for a ternary conic to restrict to a multiple of U²+hUV+jV².
        rows.extend(
            [[2 * s * t - h * s * s, t - h * s, s, -h, 1, 0], [t * t - j * s * s, -j * s, t, -j, 0, 1]]
        )
    check(nmod_mat(rows, p).rank() == 5, "The four bitangents' eight contacts must lie on a conic")


def verify(pari_input=None):
    data = json.loads((DATA / "CubicTower19.json").read_text())
    field = json.loads((DATA / "Bitangents19.json").read_text())
    quartic = json.loads((DATA / "Prym19.json").read_text())["prym_quartic"]
    models = bitangent_models(field)
    monic = models["relative_monic"]
    verify_tower(data, monic)
    verify_syzygetic(data, monic, field, quartic)
    print("Verified the cubic extension E/F, with [F:K]=9 and absolute signature (6,6).")
    print("Verified the syzygetic block at (101, sqrt(5)-56, z-17).")
    if pari_input is not None:
        equations = {
            "blockpol": list(map(int, absolute(data["f"]).coeffs())),
            "smallblock": data["reduced_F"]["polynomial"],
            "bitpol": models["absolute"],
            "monicbit": models["absolute_monic"],
        }
        pari_input.write_text("".join(f"{name}=Polrev({coeffs});\n" for name, coeffs in equations.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pari-input", type=Path, help="export exact defining polynomials for the place and order checks"
    )
    verify(parser.parse_args().pari_input)
