# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Recover the 36-triple incidence field and test its norm on supplied bitangent squareclasses."""

import argparse
import json
import sys
from itertools import combinations
from math import comb, lcm
from pathlib import Path
from typing import NamedTuple

from flint import (
    acb,
    acb_mat,
    acb_poly,
    arb,
    ctx,
    fmpq,
    fmpq_poly,
    fmpz,
    fmpz_mat,
    fmpz_poly,
    nmod_poly,
)
from verify_bitangent19_field import absolute, inverse, multiply, slope_generator_change
from verify_canonical19 import HERE, add, check
DATA = HERE.parent / "data"
from verify_connecting19 import ordinate
from verify_prym19 import mons


class Geometry(NamedTuple):
    theta: list
    phi: arb
    spread: list
    residual: list
    directions: list
    compact: list


def read_data():
    field = json.loads((DATA / "Bitangents19.json").read_text())
    quartic = json.loads((DATA / "Prym19.json").read_text())["prym_quartic"]
    tower = json.loads((DATA / "CubicTower19.json").read_text())
    p = tuple(fmpq_poly([c[k] for c in field]) for k in (0, 1))
    num, den = ordinate(quartic, p)
    a, b = (v.numer() for v in p)
    compact = json.loads((DATA / "CompactBitangent19.json").read_text())
    return field, quartic, tower, num, den, a * a - 5 * b * b, compact


def contact_coefficients(quartic, s, t):
    # The restriction is A(U²+hUV+jV²)². Recover h,j from its first three coefficients.
    coefficients = [acb(0) for _ in range(3)]
    for m, coeff in zip(mons(3, 4), quartic, strict=True):
        n, v = m.count(0), m.count(2)
        for k in range(min(n, 2 - v) + 1):
            coefficients[v + k] += coeff * comb(n, k) * s ** (n - k) * t**k
    a, b, c = coefficients
    return b / (2 * a), (4 * a * c - b * b) / (8 * a * a)


def syzygetic_triples(slopes, quartic, numerator, denominator):
    with ctx.workprec(1536):
        h0, j0 = contact_coefficients(quartic, acb(0), acb(0))
        rows = []
        for s in slopes:
            t = numerator(s) / denominator(s)
            h, j = contact_coefficients(quartic, s, t)
            # Conics through the reference bitangent contacts have four free coefficients.
            rows.append([[2 * s * t - h * s * s, t - h * s, s, h0 - h], [t * t - j * s * s, -j * s, t, j0 - j]])
        edges = {(i, j) for i, j in combinations(range(27), 2) if acb_mat(rows[i] + rows[j]).det().contains(0)}
        triples = [(i, j, k) for i, j, k in combinations(range(27), 3) if {(i, j), (j, k), (i, k)} <= edges]
        # Exactly 135 pairs and 45 triples are syzygetic by the minus-type quadratic space.
        check(
            len(edges) == 135 and len(triples) == 45,
            "The interval determinants did not separate the incidence graph",
        )
        return triples


def conjugate_models(data):
    field, quartic, tower, num, den, polynomial, bitangent = data
    roots = [r for r, _ in polynomial.complex_roots()]
    compact = tower["reduced_F"]
    old = acb_poly(compact["z_numerator"])
    compact_roots = [
        (r, old(r) / compact["z_denominator"]) for r, _ in fmpz_poly(compact["polynomial"]).complex_roots()
    ]
    theta_map = bitangent["theta"]
    theta_poly = acb_poly(theta_map["numerator"])
    bitangent_roots = [
        (r, theta_poly(r) / theta_map["denominator"])
        for r, _ in fmpz_poly(bitangent["polynomial"]).complex_roots()
    ]
    d, _, mu, center = slope_generator_change()
    out = []
    for sign in (1, -1):
        w = sign * arb(5).sqrt()
        phi = (1 + w) / 2
        p = acb_poly([a + w * b for a, b in field])
        slopes = [r for r in roots if p(r).contains(0)]
        check(len(slopes) == 27, "The field embeddings were not separated")
        theta = [
            (mu[0] + phi * mu[1]) * s / (d[0] + phi * d[1]) - (center[0] + phi * center[1]) for s in slopes
        ]
        g, h = [
            acb_poly([v[0][j] + w * v[1][j] for j in range(max(f.degree() for f in v) + 1)]) for v in (num, den)
        ]
        triples = syzygetic_triples(slopes, [a + w * b for a, b in quartic], g, h)
        trace = [(u, sum(theta[j] for j in u)) for u in triples]
        f9 = acb_poly([a + phi * b for a, b in tower["f"]])
        spread = [(u, z) for u, z in trace if f9(z).contains(0)]
        residual = [(u, z) for u, z in trace if not f9(z).contains(0)]
        check(
            len(residual) == 36 and sorted(i for u, _ in spread for i in u) == list(range(27)), "Wrong spread"
        )
        index = {j: i for i, (u, _) in enumerate(spread) for j in u}
        block_triples = [tuple(sorted(index[j] for j in u)) for u, _ in residual]
        directions = [
            d for d in combinations(sorted(set(block_triples)), 3) if len({j for u in d for j in u}) == 9
        ]
        check(
            len(set(block_triples)) == 12
            and all(block_triples.count(u) == 3 for u in block_triples)
            and len(directions) == 4,
            "Wrong affine plane on the nine blocks",
        )
        eta = []
        for _, z in spread:
            matches = [v for v, image in compact_roots if (image - z).contains(0)]
            check(len(matches) == 1, "Could not identify the compact nonic generator")
            eta.extend(matches)
        direction_values = []
        for direction in directions:
            selected = [u for (u, _), t in zip(residual, block_triples, strict=True) if t in direction]
            check(
                sorted(j for u in selected for j in u) == list(range(27)),
                "A direction must cover every point once",
            )
            direction_values.append(sum(sum(eta[i] for i in t) ** 2 for t in direction))
        small_theta = []
        for value in theta:
            matches = [r for r, image in bitangent_roots if (value - image).contains(0)]
            check(len(matches) == 1, "Could not identify the compact generator at a bitangent")
            small_theta.extend(matches)
        out.append(Geometry(theta, phi, spread, residual, direction_values, small_theta))
    return out


def root_polynomial(roots):
    polynomial = acb_poly([1])
    for root in roots:
        polynomial *= acb_poly([-root, 1])
    return polynomial


class InsufficientPrecision(Exception):
    pass


def integral_coefficients(left, right):
    root5 = arb(5).sqrt()
    phi = (1 + root5) / 2
    result = []
    for x, y in zip(left, right, strict=True):
        check(x.imag.contains(0) and y.imag.contains(0), "A coefficient should be real in both embeddings")
        b = ((x.real - y.real) / root5).unique_fmpz()
        if b is None:
            raise InsufficientPrecision
        a = (x.real - phi * b).unique_fmpz()
        if a is None:
            raise InsufficientPrecision
        result.append([int(a), int(b)])
    return result


def trace_lines(generators, lines):
    return [(u, sum(generators[j] for j in u)) for u, _ in lines]


def cubic_equation(generators, lines):
    roots = [z for _, z in lines]
    second, third = acb_poly([]), acb_poly([])
    for k, (indices, _) in enumerate(lines):
        x, y, z = [generators[j] for j in indices]
        lagrange = root_polynomial(roots[:k] + roots[k + 1 :])
        second += (x * y + y * z + z * x) * lagrange
        third += x * y * z * lagrange
    return root_polynomial(roots), second, third


def field_equations(conjugates):
    def recover_cubic(pair):
        return {
            key: integral_coefficients(*coeffs)
            for key, coeffs in zip(("f", "a", "b"), zip(*pair, strict=True), strict=True)
        }

    original = recover_cubic([cubic_equation(m.theta, m.residual) for m in conjugates])
    original["directions"] = integral_coefficients(*[root_polynomial(m.directions) for m in conjugates])
    for key in ("spread", "residual"):
        cubic = recover_cubic(
            [cubic_equation(m.compact, trace_lines(m.compact, getattr(m, key))) for m in conjugates]
        )
        cubic["absolute"] = list(map(int, absolute(cubic["f"]).coeffs()))
        original["compact_" + key] = cubic
    return original


def reduction(polynomial, phi, prime):
    return nmod_poly([a + phi * b for a, b in polynomial], prime)


def verify_equations(equations, original, tower):
    for name, degree in [("f", 72), ("directions", 8)]:
        polynomial = absolute(equations[name])
        check(
            polynomial.degree() == degree
            and [(v.degree(), n) for v, n in polynomial.factor()[1]] == [(degree, 1)],
            "The incidence field must be absolutely generated and have the stated degree",
        )
    for name, degree, bits in [("compact_spread", 18, 37), ("compact_residual", 72, 141)]:
        poly = fmpz_poly(equations[name]["absolute"])
        check(
            poly.degree() == degree
            and poly.height_bits() == bits
            and [(g.degree(), e) for g, e in poly.factor()[1]] == [(degree, 1)],
            "Unexpected degree, height or factorization of compact triple traces",
        )
    p, w = 131, 23
    for polynomial, base, degree in [(tower["f"], (1 + w) * pow(2, -1, p) % p, 3), (original, w, 9)]:
        factors = reduction(polynomial, base, p).factor()[1]
        check(
            sorted((f.degree(), n) for f, n in factors) == [(degree, 1)] * 3,
            "Wrong Frobenius action for the scalar subgroup",
        )


def finite_norm(equations, element, p, w, z):
    """Reduce the degree-three marked-line norm at a simple degree-one place."""
    check(p > 2 and fmpz(p).is_prime() and (w * w - 5) % p == 0, "Invalid split place")
    phi = (1 + w) * pow(2, -1, p) % p
    f, a, b = [reduction(equations[key], phi, p) for key in ("f", "a", "b")]
    df = int(f.derivative()(z))
    check(not f(z) and df, "The chosen z must be a simple root of the incidence field polynomial")
    cubic = nmod_poly([-int(b(z)), int(a(z)), -z * df, df], p) * pow(df, -1, p)
    return int(cubic.resultant(reduction(element, phi, p)))


def check_strictness(equations, tower):
    # c=theta*Norm_E/F(theta) has cubic norm Norm(theta)^4. Its residual norm is nonsquare.
    p, w, z = 181, 154, 173
    phi = (1 + w) * pow(2, -1, p) % p
    norms = []
    for eq in (tower, equations):
        f, a, b = [reduction(eq[key], phi, p) for key in ("f", "a", "b")]
        check(f.gcd(f.derivative()).degree() == 0, "The test prime must separate the triple traces")
        roots = f.roots() if eq is tower else [(z, 1)]
        table = {}
        for v, _ in roots:
            check(not f(v), "The residual trace must lift at this prime")
            df = int(f.derivative()(v))
            cubic = nmod_poly([-int(b(v)), int(a(v)), -int(v) * df, df], p)
            for y, n in cubic.roots():
                check(n == 1 and int(y) not in table, "Expected separated bitangent factors")
                table[int(y)] = int(b(v)) * pow(df, -1, p) % p
        norms.append(table)
    check(sorted(norms[1]) == [93, 105, 156], "Wrong three bitangents above the residue triple")
    value = 1
    for y in norms[1]:
        value = value * y * norms[0][y] % p
    check(value == 130 and pow(value, (p - 1) // 2, p) == p - 1, "The second norm must detect this squareclass")


def compact_is_integral(coeff, den, modulus):
    # The supplied rational power-basis coordinates can already represent an algebraic integer.
    # Test the characteristic polynomial before introducing a potentially large squared denominator.
    degree = modulus.degree()
    value = fmpz_poly([int(q * den) for q in coeff])
    x = fmpz_poly([0, 1])
    rows = []
    for _ in range(degree):
        rows.append([value[j] for j in range(degree)])
        value = (value * x) % modulus
    char = fmpz_mat(rows).charpoly()
    return all(char[j] % den ** (degree - j) == 0 for j in range(degree))


def candidate(data, polynomial):
    """Return an integral representative up to square, in theta or the compact absolute power basis."""
    rows = data["coefficients"]
    if data["generator"] == "compact":
        check(1 <= len(rows) <= 54, "Supply up to 54 rational coefficients in the compact generator")
        den = fmpq(data.get("denominator", 1))
        check(den != 0, "The common denominator must be nonzero")
        coeff = [fmpq(q) / den for q in rows]
        check(any(coeff), "Zero does not represent a squareclass")
        den = lcm(*(int(q.q) for q in coeff))
        if den != 1 and not compact_is_integral(coeff, den, fmpz_poly(polynomial)):
            coeff = [q * den**2 for q in coeff]
        return "compact", [(q, 0) for q in coeff]
    check(1 <= len(rows) <= 27 and all(len(u) == 2 for u in rows), "Supply at most 27 coefficient pairs")
    coeff = [tuple(map(fmpq, u)) for u in rows]
    basis = data["basis"]
    if basis == ["1", "sqrt(5)"]:
        coeff = [(a - b, 2 * b) for a, b in coeff]
    else:
        check(basis in (["1", "phi"], ["1", "phi=(1+sqrt(5))/2"]), "Unknown quadratic basis")
    gen = data["generator"]
    if gen in ("s", "s from Bitangents19.json"):
        d, _, mu, center = slope_generator_change()
        scale = multiply(d, inverse(mu))
        shift = multiply(scale, center)
        out = []
        for row in reversed(coeff):
            new = [row] + [(0, 0)] * len(out)
            for i, v in enumerate(out):
                new[i] = add(new[i], multiply(shift, v))
                new[i + 1] = add(new[i + 1], multiply(scale, v))
            out = new
        coeff = out
    else:
        check(gen == "theta", "Unknown bitangent generator")
    check(any(any(q) for q in coeff), "Zero does not represent a squareclass")
    denom = lcm(*(int(q.q) for pair in coeff for q in pair))
    return "theta", [[int(q * denom**2) for q in pair] for pair in coeff]


def element_values(model, element):
    generator, coeff = element
    polynomial = acb_poly([a + model.phi * b for a, b in coeff])
    return [polynomial(t) for t in getattr(model, generator)]


def norm_representatives(conjugates, element):
    """For each field return B(z)/f'(z), using exact integer recovery of B in O_K[z]."""
    all_rows = []
    for model in conjugates:
        values = element_values(model, element)
        rows = []
        for lines in (model.spread, model.residual):
            z = [r for _, r in lines]
            poly = acb_poly([])
            for k, (points, _) in enumerate(lines):
                i, j, k3 = points
                poly += values[i] * values[j] * values[k3] * root_polynomial(z[:k] + z[k + 1 :])
            # Leading coefficients are allowed to vanish. Pad to the full interpolation dimension.
            rows.append([poly[i] for i in range(len(lines))])
        all_rows.append(rows)
    return [integral_coefficients(a, b) for a, b in zip(*all_rows, strict=True)]


def is_square_norm(conjugates, element, index):
    # Translate a square root by a multiple of the primitive trace z to separate all conjugates.
    shift = 0
    while True:
        shift += 1
        characteristic = []
        for model in conjugates:
            values = element_values(model, element)
            poly = acb_poly([1])
            for (i, j, k), z in trace_lines(model.compact, model[index]):
                root = shift * z
                poly *= acb_poly([root * root - values[i] * values[j] * values[k], -2 * root, 1])
            characteristic.append(poly)
        rational = absolute(integral_coefficients(*characteristic))
        if rational.gcd(rational.derivative()).degree() == 0:
            break
    degree = len(conjugates[0][index])
    factors = sorted((f.degree(), e) for f, e in rational.factor()[1])
    check(factors in ([(2 * degree, 1)] * 2, [(4 * degree, 1)]), "Unexpected square-root algebra factorization")
    return len(factors) == 2


def verify(args):
    data = read_data()
    element = (
        None if args.element is None else candidate(json.loads(args.element.read_text()), data[6]["polynomial"])
    )
    bits = 12000
    while True:
        with ctx.workprec(bits):
            conjugates = conjugate_models(data)
            try:
                equations = field_equations(conjugates)
                need_norms = args.norm_output or (args.place and element[0] == "compact")
                norms = norm_representatives(conjugates, element) if need_norms else None
                if args.test:
                    cubic_square = is_square_norm(conjugates, element, 2)
                    middle = cubic_square and is_square_norm(conjugates, element, 3)
            except InsufficientPrecision:
                bits *= 2
                continue
            break
    verify_equations(equations, data[0], data[2])
    check_strictness(equations, data[2])
    if args.output:
        args.output.write_text(json.dumps({"basis": ["1", "phi"], **equations}) + "\n")
    if args.norm_output:
        args.norm_output.write_text(
            json.dumps(
                {
                    "basis": ["1", "phi"],
                    "denominators": "derivative of the respective monic equation",
                    "cubic_norm_numerator": norms[0],
                    "incidence_norm_numerator": norms[1],
                }
            )
            + "\n"
        )
    if args.test:
        print("Cubic norm square:", cubic_square, "| In H¹(K,W):", middle)
    if args.place:
        p, w, z = args.place
        if element[0] == "compact":
            check(p > 2 and fmpz(p).is_prime() and (w * w - 5) % p == 0, "Invalid split place")
            phi = (1 + w) * pow(2, -1, p) % p
            f = reduction(equations["f"], phi, p)
            df = int(f.derivative()(z))
            check(not f(z) and df, "The supplied trace must give a simple degree-one place")
            value = int(reduction(norms[1], phi, p)(z)) * pow(df, -1, p) % p
        else:
            value = finite_norm(equations, element[1], p, w, z)
        char = pow(value, (p - 1) // 2, p)
        print(
            f"Residual norm modulo {p} is {value}. "
            + (
                "The nonsquare residue excludes the class."
                if char == p - 1
                else "This place does not exclude the class."
            )
        )
    print(
        "Verified the residual incidence field (absolute degree 72, compact height 141 bits), the quartic directions and the strict cubic-norm example."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="export the residual field and cubic incidence equations")
    parser.add_argument(
        "--element",
        type=Path,
        help="JSON for a rational polynomial in the compact generator, or quadratic coefficient pairs in s or theta",
    )
    parser.add_argument("--norm-output", type=Path, help="export both exact norms of the supplied element")
    parser.add_argument(
        "--place",
        nargs=3,
        type=int,
        metavar=("PRIME", "ROOT5", "TRACE"),
        help="test the residual norm at one degree-one place",
    )
    parser.add_argument(
        "--test", action="store_true", help="decide both square-norm conditions by exact factorization"
    )
    args = parser.parse_args()
    if (args.norm_output or args.place or args.test) and args.element is None:
        parser.error("--element is required")
    if args.element and not (args.norm_output or args.place or args.test):
        parser.error("choose --norm-output, --test or --place when supplying an element")
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    verify(args)
