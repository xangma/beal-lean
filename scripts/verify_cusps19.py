# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Prove that the difference of the two marked cusps has infinite order."""

import json
from itertools import combinations
from math import gcd, prod

from flint import nmod_mat, nmod_poly

from verify_canonical19 import HERE, PRIME, ROOT5, check, exponent, indices, jacobian_ideal
DATA = HERE.parent / "data"
from verify_cover19_reduction import POINT_COUNTS, frobenius


def canonical_piece(equations, degree):
    """Monomial basis and quotient coordinates for the indicated degree of the canonical ring."""
    exponents = list(map(exponent, indices(degree)))
    ring = equations[0][0].context()
    relations = [f * ring.from_dict({exponent(t): 1}) for f, d in equations for t in indices(degree - d)]
    echelon, rank = nmod_mat([[int(f[e]) for e in exponents] for f in relations], PRIME).rref()
    pivots = [next(j for j in range(len(exponents)) if echelon[i, j]) for i in range(rank)]
    free = [j for j in range(len(exponents)) if j not in pivots]

    def coordinates(f):
        values = [int(f[e]) for e in exponents]
        return [
            (values[j] - sum(values[k] * int(echelon[i, j]) for i, k in enumerate(pivots))) % PRIME
            for j in free
        ]

    return [ring.from_dict({exponents[j]: 1}) for j in free], coordinates


def local_evaluation(equations, point, length):
    """Evaluate sections in a smooth affine chart through a specified Taylor order."""
    chart = next(i for i, value in enumerate(point) if value)
    scale = pow(point[chart], -1, PRIME)
    point = [value * scale % PRIME for value in point]
    gradients = [[int(f.derivative(i)(*point)) for i in range(4)] for f, _ in equations]
    affine = [i for i in range(4) if i != chart]
    for a, b in combinations(affine, 2):
        determinant = (gradients[0][a] * gradients[1][b] - gradients[0][b] * gradients[1][a]) % PRIME
        if determinant:
            break
    else:
        raise ArithmeticError("The cusp is singular in this chart")
    (parameter,) = set(affine) - {a, b}
    t = nmod_poly([0, 1], PRIME)
    series = [nmod_poly([value], PRIME) for value in point]
    series[parameter] += t

    def evaluate(f):
        value = nmod_poly([], PRIME)
        for powers, coefficient in f.to_dict().items():
            value += int(coefficient) * prod(x**i for x, i in zip(series, powers))
        return value.truncate(length)

    inverse = pow(determinant, -1, PRIME)
    for degree in range(1, length):
        u, v = [int(evaluate(f)[degree]) for f, _ in equations]
        series[a] += ((-u * gradients[1][b] + v * gradients[0][b]) * inverse % PRIME) * t**degree
        series[b] += ((u * gradients[1][a] - v * gradients[0][a]) * inverse % PRIME) * t**degree
    check(all(not evaluate(f) for f, _ in equations), "Cusp expansions failed the curve equations")
    return evaluate


def verify():
    orders = [int(frobenius(counts, p)(1)) for (p, _), counts in POINT_COUNTS.items()]
    check(gcd(*orders) == 6, "Unexpected global torsion bound")
    model = json.loads((DATA / "Canonical19.json").read_text())
    equations = jacobian_ideal(model, PRIME, ROOT5)[:2]
    variables = equations[0][0].context().gens()
    o, r = [[(a + ROOT5 * b) % PRIME for a, b in model["cusps"][key]] for key in ("O", "R")]
    check(all(not f(*point) for point in [o, r] for f, _ in equations), "Invalid marked point")
    tangent = [sum(int(f.derivative(i)(*o)) * y for i, y in enumerate(variables)) for f, _ in equations]
    at_o = local_evaluation(equations, o, 2)
    check(all(not at_o(plane) for plane in tangent), "The tangent planes must vanish twice at O")

    # A function with divisor 6R-6O gives cubics g=fH^3, h=fL^3.
    # Their identity gL^3=hH^3 is linear in the two spaces of cubics.
    cubics, _ = canonical_piece(equations, 3)
    sextics, coordinates = canonical_piece(equations, 6)
    check((len(cubics), len(sextics)) == (15, 33), "Wrong dimensions of canonical ring pieces")
    h, l = tangent
    columns = [coordinates(v * l**3) for v in cubics] + [coordinates(-v * h**3) for v in cubics]
    basis, dimension = nmod_mat(columns, PRIME).transpose().nullspace()
    check(dimension == 3, "Unexpected dimension for the pairs of cubics")

    # The first three Taylor coefficients of g already distinguish all such pairs.
    at_r = local_evaluation(equations, r, 3)
    jets = [at_r(v) for v in cubics]
    rows = [[int(j[k]) for j in jets] + [0] * len(cubics) for k in range(3)]
    projected = nmod_mat(rows, PRIME) * basis
    minor = [[int(projected[i, j]) for j in range(3)] for i in range(3)]
    check(minor == [[967, 832, 598], [772, 158, 346], [849, 537, 924]], "Lean jet matrix changed")
    check(int(nmod_mat(minor, PRIME).det()) == 879, "The cusp jet matrix must be invertible")
    print("Torsion order divides 6. The three cusp jets have determinant 879 mod 1009.")
    print("6(R-O) is nonprincipal in the reduction, so [O-R] has infinite order over Q(sqrt(5)).")


if __name__ == "__main__":
    verify()
