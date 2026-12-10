# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the marked canonical curve and its two rational maps over Q(sqrt(5))."""

import json
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from pathlib import Path

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_mat, nmod_mpoly_ctx, nmod_poly

from verify_cover19 import product
from verify_cover19_discriminant import scaled_rows


HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
PRIME, ROOT5 = 1009, 244


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def indices(degree):
    return list(combinations_with_replacement(range(4), degree))


def exponent(t):
    return tuple(t.count(i) for i in range(4))


def forms_at(coordinates):
    """Evaluate homogeneous forms with quadratic-field coefficients on the same point."""

    @lru_cache(maxsize=None)
    def monomial(t):
        if not t:
            return 1, 0
        return product(monomial(t[:-1]), coordinates[t[-1]])

    def evaluate(coefficients, monomials):
        value = (0, 0)
        for coefficient, t in zip(coefficients, monomials, strict=True):
            if any(coefficient):
                value = add(value, product(coefficient, monomial(tuple(t))))
        return value

    return evaluate


def verify_quadric(coefficients):
    matrix = [[(0, 0)] * 4 for _ in range(4)]
    for (i, j), (a, b) in zip(indices(2), coefficients, strict=True):
        matrix[i][j] = matrix[j][i] = (2 * a, 2 * b) if i == j else (a, b)
    determinant = (0, 0)
    for perm in permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i, j in combinations(range(4), 2))
        term = ((-1) ** inversions, 0)
        for i, j in enumerate(perm):
            term = product(term, matrix[i][j])
        determinant = add(determinant, term)
    a, b = determinant
    check(a * a - 5 * b * b < 0, "The quadric determinant must have negative rational norm")


def jacobian_ideal(model, prime, root5):
    check(root5**2 % prime == 5, "Invalid reduction homomorphism")
    ring = nmod_mpoly_ctx.get(("x0", "x1", "x2", "x3"), prime, "lex")
    q, c = [
        ring.from_dict(
            {
                exponent(t): (a + root5 * b) % prime
                for t, (a, b) in zip(indices(d), model[name], strict=True)
            }
        )
        for name, d in (("quadric", 2), ("cubic", 3))
    ]
    jacobian_minors = [
        q.derivative(i) * c.derivative(j) - q.derivative(j) * c.derivative(i)
        for i, j in combinations(range(4), 2)
    ]
    return [(q, 2), (c, 3)] + [(f, 3) for f in jacobian_minors]


def verify_smooth(model, prime, root5):
    # Full span in degree six excludes any projective point of the singular locus.
    columns = {exponent(t): i for i, t in enumerate(indices(6))}
    rows = []
    for polynomial, degree in jacobian_ideal(model, prime, root5):
        for t in indices(6 - degree):
            row = [0] * len(columns)
            for m, coeff in polynomial.to_dict().items():
                key = tuple(a + b for a, b in zip(m, exponent(t)))
                row[columns[key]] = int(coeff)
            rows.append(row)
    check(nmod_mat(rows, prime).rank() == len(columns) == 84, "Singular-locus rank certificate failed")


def vanishes_mod_plane(value, equation):
    """Divide by F over Q(sqrt(5)) using its integral primitive norm as divisor."""
    a, b = equation
    norm = a * a - 5 * b * b
    content = (
        gcd(*(int(c) for c in norm.to_dict().values())) if hasattr(norm, "to_dict") else norm.content()
    )
    primitive = norm // content
    return all(not divmod(c, primitive)[1] for c in product(value, (a, -b)))


def verify_map(model, adj, plane):
    ring = fmpz_mpoly_ctx.get(("s", "X"), "lex")
    mons = [tuple(t) for t in adj["monomials"]]
    check(len(mons) == len(set(mons)) == 670, "Repeated or missing plane monomial")
    check(all(i >= 0 and 0 <= j < 19 for i, j in mons), "Coordinates must have fibre degree at most 18")
    coordinates = [
        tuple(ring.from_dict({m: v for m, v in zip(mons, part, strict=True) if v}) for part in zip(*row))
        for row in adj["coefficients"]
    ]
    equation = tuple(
        ring.from_dict(
            {(i, j): pair[k] for j, row in enumerate(plane) for i, pair in enumerate(row) if pair[k]}
        )
        for k in range(2)
    )
    check(len(coordinates) == 4 and adj["denom"] != 0, "Invalid canonical coordinates")
    # Their four pivot coefficients give independence even in the function field, since deg_X F = 20.
    for j, coordinate in enumerate(coordinates):
        for k in range(4):
            value = tuple(int(poly[(27 + k, 18)]) for poly in coordinate)
            check(value == (adj["denom"] if k == j else 0, 0), "Lost independence of coordinates")

    evaluate = forms_at(coordinates)
    for key, d in (("quadric", 2), ("cubic", 3)):
        value = evaluate(model[key], indices(d))
        check(vanishes_mod_plane(value, equation), f"The plane map misses the {key}")

    points = {}
    for name, e in (("O", 1), ("R", 19)):
        weights = [e * i + 8 * j for i, j in mons]
        top = max(weights)
        check(weights.count(top) == 1, f"Ambiguous leading monomial at {name}")
        pivot = weights.index(top)
        leading = [tuple(row[pivot]) for row in adj["coefficients"]]
        point = [tuple(v) for v in model["cusps"][name]]
        check(any(any(v) for v in leading) and any(any(v) for v in point), f"Invalid cusp {name}")
        for i, j in combinations(range(4), 2):
            check(
                product(point[i], leading[j]) == product(point[j], leading[i]), f"Wrong marked cusp {name}"
            )
        evaluate_point = forms_at(point)
        for key, d in (("quadric", 2), ("cubic", 3)):
            check(evaluate_point(model[key], indices(d)) == (0, 0), f"{name} misses the {key}")
        points[name] = point
    check(
        any(
            product(points["O"][i], points["R"][j]) != product(points["O"][j], points["R"][i])
            for i, j in combinations(range(4), 2)
        ),
        "The two cusps must be distinct",
    )


def reduce_at_prime(pair):
    a, b = pair
    return nmod_poly([(int(a[i]) + ROOT5 * int(b[i])) % PRIME for i in range(max(len(a), len(b)))], PRIME)


def fibre_at(s, adj, plane):
    equation = tuple(
        fmpz_poly([sum(pair[k] * s**i for i, pair in enumerate(row)) for row in plane]) for k in range(2)
    )
    coordinates = []
    for row in adj["coefficients"]:
        coeffs = [[0] * 19 for _ in range(2)]
        for (i, j), (a, b) in zip(adj["monomials"], row, strict=True):
            coeffs[0][j] += a * s**i
            coeffs[1][j] += b * s**i
        coordinates.append(tuple(fmpz_poly(c) for c in coeffs))
    return equation, coordinates


def verify_inverse(name, function, adj, plane):
    d = function["degree"]
    monomials = function["monomials"]
    check(all(len(t) == d and all(0 <= i < 4 for i in t) for t in monomials), "Inhomogeneous function")
    # N - zD is a section of dK + (z)_infinity. More zeros than its degree certify the identity.
    degree_bound = 6 * d + (20 if name == "s" else 40)
    fibres = []
    denominator_seen = False
    for s in range(2, 80):
        equation, coordinates = fibre_at(s, adj, plane)
        f = reduce_at_prime(equation)
        if (
            f.degree() != 20
            or f.gcd(f.derivative()).degree()
            or f.gcd(reduce_at_prime(coordinates[0])).degree()
        ):
            continue
        evaluate = forms_at(coordinates)
        numerator = evaluate(function["numerator"], monomials)
        denominator = evaluate(function["denominator"], monomials)
        z = s if name == "s" else fmpz_poly([0, 1])
        difference = (numerator[0] - z * denominator[0], numerator[1] - z * denominator[1])
        check(vanishes_mod_plane(difference, equation), f"Wrong {name} on the fibre at {s}")
        denominator_seen |= not vanishes_mod_plane(denominator, equation)
        fibres.append(s)
        if 20 * len(fibres) > degree_bound and denominator_seen:
            print(
                f"{name} verified on {20 * len(fibres)} distinct points, section degree at most {degree_bound}"
            )
            return
    raise ArithmeticError(f"Insufficient fibres or identically zero denominator for {name}")


def main():
    model = json.loads((DATA / "Canonical19.json").read_text())
    adj = json.loads((DATA / "Canonical19Map.json").read_text())
    plane = scaled_rows()
    verify_quadric(model["quadric"])
    verify_smooth(model, PRIME, ROOT5)
    verify_smooth(model, 31, 6)
    for w, point in [(4, (1, 0, 0, 4)), (7, (1, 0, 0, 5))]:
        check(all(not f(*point) for f, _ in jacobian_ideal(model, 11, w)), "Wrong singular reduction at 11")
    verify_map(model, adj, plane)
    print("Verified smooth canonical intersection, nonsquare quadric discriminant and both marked cusps")
    for name in ("s", "X"):
        verify_inverse(name, model["functions"][name], adj, plane)


if __name__ == "__main__":
    main()
