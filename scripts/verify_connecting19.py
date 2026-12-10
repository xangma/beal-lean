# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the connecting class in the degree-27 bitangent field; --output exports its representative."""

import argparse
import json
from itertools import pairwise
from math import factorial, gcd, isqrt, lcm
from pathlib import Path

from flint import acb_poly, arb, ctx, fmpq, fmpq_poly, nmod_mat, nmod_poly
from verify_canonical19 import HERE, add, check
DATA = HERE.parent / "data"
from verify_cover19 import product
from verify_prym19 import (
    bitangent_conditions,
    determinant,
    exact_div,
    mons,
    rank,
    symmetric_matrix,
    total,
)
from verify_tritangent19 import subtract

X = (fmpq_poly([0, 1]), fmpq_poly())
ZERO = (fmpq_poly(), fmpq_poly())


def primitive(polys):
    """Joint rational scaling of the coefficients of a polynomial in the second variable."""
    den = lcm(*(int(f.denom()) for pair in polys for f in pair))
    content = gcd(*(int((f * den).numer().content()) for pair in polys for f in pair))
    return [tuple(f * den / content for f in pair) for pair in polys]


def pseudo_remainder(dividend, divisor):
    current = dividend[:]
    while len(current) >= len(divisor):
        aligned = [ZERO] * (len(current) - len(divisor)) + divisor
        current = [
            subtract(product(f, divisor[-1]), product(g, current[-1])) for f, g in zip(current, aligned)
        ]
        check(not any(current.pop()), "Pseudo-division failed to cancel the leading term")
    return current


def evaluate_fraction(polys, numerator, denominator):
    result = polys[-1]
    power = (1, 0)
    for coefficient in reversed(polys[:-1]):
        power = product(power, denominator)
        result = add(product(result, numerator), product(coefficient, power))
    return result


def ordinate(quartic, field):
    lead, g, h = bitangent_conditions(quartic)
    quadratic = primitive([exact_div(f, lead) for f in pseudo_remainder(h, g)])
    common = product(lead, g[-1])
    common = product(common, common)
    constant, linear = primitive([exact_div(f, common) for f in pseudo_remainder(g, quadratic)])
    numerator = tuple(-f for f in constant)
    # Check t=n/d on the universal bitangent independently of the pseudo-division.
    for condition in (g, h):
        exact_div(evaluate_fraction(condition, numerator, linear), field)
    return numerator, linear


def restricted_conics(conics, n, d):
    """Coefficients of U², UV, V² in q(sU+nV,U,dV), as three vectors of length four."""
    rows = []
    for a, b, c, e, f, g in conics:
        first = add(add(product(a, product(X, X)), product(b, X)), e)
        tangent = add(product(n, add(product((2, 0), product(a, X)), b)), product(d, add(product(c, X), f)))
        last = add(add(product(a, product(n, n)), product(c, product(n, d))), product(g, product(d, d)))
        rows.append((first, tangent, last))
    return list(zip(*rows, strict=True))


def cone_entry(a, b, c, i, j):
    return subtract(product(b[i], b[j]), product((2, 0), add(product(a[i], c[j]), product(c[i], a[j]))))


def check_reference(model, data):
    a, b, c = ([q[i] for q in data["symmetroid"]] for i in (3, 4, 5))
    cone = [product((1 if i == j else 2, 0), cone_entry(a, b, c, i, j)) for i, j in mons(4, 2)]
    quadric, known = model["quadric"], data["theta_quadrics"][0]
    check(
        rank([quadric, cone]) == 2 and rank([quadric, cone, known]) == 2,
        "The reference cone must cut out the known tritangent pair on the quadric",
    )


def adjugate(matrix):
    return [
        [
            product(
                ((-1) ** (i + j), 0),
                determinant([[matrix[a][b] for b in range(4) if b != i] for a in range(4) if a != j]),
            )
            for j in range(4)
        ]
        for i in range(4)
    ]


def pairing(a, matrix, b):
    return total(product(v, product(x, y)) for row, x in zip(matrix, a) for v, y in zip(row, b))


def reduced_representative(delta, field):
    # Reduce modulo P over K by polynomial division after multiplying by the conjugate of P.
    conjugate = (field[0], -field[1])
    absolute = product(field, conjugate)[0]
    quotient = tuple(divmod(f, absolute)[0] for f in product(delta, conjugate))
    remainder = subtract(delta, product(quotient, field))
    den = lcm(*(int(f.denom()) for f in remainder))
    integral = [(f * den**2).numer() for f in remainder]
    content = gcd(*(int(f.content()) for f in integral))
    check(isqrt(content) ** 2 == content, "Normalizing the content would change the squareclass")
    result = tuple(f // content for f in integral)
    check(
        max(f.degree() for f in result) == 26 and max(f.height_bits() for f in result) == 12238,
        "Unexpected height or degree of the representative",
    )
    return result


def check_at_71(model, field, n, d, vectors, gram, adj, q00, minor, result):
    p, w, s = 71, 17, 63

    def reduce_poly(pair):
        return nmod_poly(
            [int(pair[0][i]) + w * int(pair[1][i]) for i in range(max(f.degree() for f in pair) + 1)], p
        )

    def value(pair):
        return int(reduce_poly(pair)(s))

    def scalar(pair):
        return (int(pair[0]) + w * int(pair[1])) % p

    polynomial = reduce_poly(field)
    check(
        w * w % p == 5
        and not polynomial(s)
        and sorted((f.degree(), e) for f, e in polynomial.factor()[1])
        == [(1, 1), (2, 1), (8, 1), (8, 1), (8, 1)],
        "Expected exactly one Frobenius-fixed bitangent in the 27-element orbit",
    )
    check(value(d) and value(n) * pow(value(d), -1, p) % p == 55, "The bitangent ordinate must be 55")
    check(
        value(result) == 21 and pow(21, (p - 1) // 2, p) == p - 1, "The connecting class must be a nonsquare"
    )
    a, b, c = [[value(z) for z in row] for row in vectors]
    coords = nmod_mat([a, b, c], p)
    dual = nmod_mat([[scalar(z) for z in row] for row in adj], p)
    check(
        (coords * dual * coords.transpose()).det() and value(q00) and value(minor),
        "The cone or the two points on its ruling degenerated",
    )
    factor = value(q00) * scalar(determinant(gram))
    pencil = nmod_mat(
        [
            [
                value(minor) * scalar(gram[i][j]) + factor * (b[i] * b[j] - 2 * (a[i] * c[j] + c[i] * a[j]))
                for j in range(4)
            ]
            for i in range(4)
        ],
        p,
    )
    kernel, dimension = pencil.nullspace()
    check(dimension == 2, "The pencil element must have rank two")
    point = [nmod_poly([int(kernel[i, 0]), int(kernel[i, 1])], p) for i in range(4)]
    restricted = []
    for key, degree in [("quadric", 2), ("cubic", 3)]:
        form = nmod_poly([], p)
        for m, coeff in zip(mons(4, degree), model[key], strict=True):
            term = nmod_poly([scalar(coeff)], p)
            for j in m:
                term *= point[j]
            form += term
        restricted.append(form)
    q, cub = restricted
    check(
        q.degree() == 2 and q.gcd(cub).degree() == 0,
        "The two planes' common line must miss the canonical curve",
    )


def verify_norm(field, result):
    """Interpolate Res_s(P0+wP1,B0+wB1) at w=sqrt(5) in the Newton basis."""
    a, b = [f.numer() for f in field]
    c, d = result
    bound = 27 + 26
    values = []
    for i in range(bound + 1):
        first, second = a + i * b, c + i * d
        check(first.degree() == 27 and second.degree() == 26, "A resultant interpolation point lost degree")
        values.append(first.resultant(second))
    total_resultant = (0, 0)
    basis = (1, 0)
    for i in range(bound + 1):
        coefficient, remainder = divmod(values[0], factorial(i))
        check(not remainder, "Unexpected denominator in the integer-polynomial interpolation")
        total_resultant = add(total_resultant, product((coefficient, 0), basis))
        basis = product(basis, (-i, 1))
        values = [y - x for x, y in pairwise(values)]
    u, v = total_resultant
    norm = u * u - 5 * v * v
    check(norm > 0 and norm.is_square(), "The absolute norm must be a positive square")
    for sign in (1, -1):
        doubled = u + sign * norm.isqrt()
        if doubled > 0 and doubled % 2 == 0 and (doubled // 2).is_square():
            root = (doubled // 2).isqrt()
            candidate = (root, fmpq(v, 2 * root))
            check(product(candidate, candidate) == total_resultant, "Incorrect relative square root")
            return
    raise ArithmeticError("The norm to K failed the square test")


def check_signs(field, result):
    a, b = [f.numer() for f in field]
    with ctx.workprec(384):
        roots = [z for z, mult in (a * a - 5 * b * b).complex_roots() if mult == 1 and z.imag.is_zero()]
        check(len(roots) == 6, "Expected six real embeddings of the bitangent field")
        for sign in (1, -1):
            w = sign * arb(5).sqrt()
            rel = acb_poly([a[i] + w * b[i] for i in range(28)])
            delta = acb_poly([result[0][i] + w * result[1][i] for i in range(27)])
            places = [z for z in roots if rel(z).contains(0)]
            check(
                len(places) == 3 and all(delta(z).real > 0 for z in places),
                "The connecting class must be totally positive",
            )


def verify():
    model = json.loads((DATA / "Canonical19.json").read_text())
    data = json.loads((DATA / "Prym19.json").read_text())
    p = json.loads((DATA / "Bitangents19.json").read_text())
    field = tuple(fmpq_poly([row[i] for row in p]) for i in (0, 1))
    n, d = ordinate(data["prym_quartic"], field)
    check_reference(model, data)
    vectors = restricted_conics(data["symmetroid"], n, d)
    a, b, _ = vectors
    gram = symmetric_matrix(model["quadric"], 4)
    adj = adjugate(gram)
    q00, q01, q11 = pairing(a, adj, a), pairing(a, adj, b), pairing(b, adj, b)
    minor = subtract(product(q01, q01), product(q00, q11))
    result = reduced_representative(product(determinant(gram), minor), field)
    check_at_71(model, field, n, d, vectors, gram, adj, q00, minor, result)
    check_signs(field, result)
    verify_norm(field, result)
    print("Verified a totally positive, norm-square connecting class in the bitangent field.")
    print("At (71, sqrt(5)-17, s-63), it reduces to the nonsquare 21.")
    return [[int(f[i]) for f in result] for i in range(27)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="write the integral coefficients in increasing slope degree"
    )
    args = parser.parse_args()
    coefficients = verify()
    if args.output:
        args.output.write_text(
            json.dumps(
                {
                    "generator": "s from Bitangents19.json",
                    "basis": ["1", "sqrt(5)"],
                    "coefficients": coefficients,
                }
            )
            + "\n"
        )
