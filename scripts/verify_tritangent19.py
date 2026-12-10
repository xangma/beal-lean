# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check two rational tritangents and evaluate their 2-descent function at the cusps."""

import json
from flint import fmpq_poly, fmpz_mpoly_ctx

from verify_canonical19 import HERE, add, check, forms_at, indices
DATA = HERE.parent / "data"
from verify_cover19 import normalise, product, reduction


# Entries are a+b*sqrt(5), in the x0,...,x3 coordinate order.
TRITANGENT = [
    (118608425069759490, -1349285479179826),
    (744979066657875, -5189901818625),
    (2874606468750, -13782656250),
    (7688671875, 0),
]
SECOND_TRITANGENT = [
    (153327352079864024250007143902152, 0),
    (966719465832500105660388009000, 2746001610059852941620707700),
    (3737217883460006414163600000, 15805767404511186871950000),
    (10036855157557388389453125, 73205734359046097109375),
]


def subtract(a, b):
    return a[0] - b[0], a[1] - b[1]


def restricted_equations(model, plane):
    """Eliminate x3 on x0=1 and return the two equations as polynomials in y over K[x]."""
    ring = fmpz_mpoly_ctx.get(("x", "y"), "lex")
    x, y = ring.gens()
    one = ring.constant(1)
    points = [product(plane[3], (z, 0)) for z in (one, x, y)] + [
        tuple(-(plane[0][k] * one + plane[1][k] * x + plane[2][k] * y) for k in (0, 1))
    ]
    check(any(plane[3]), "The affine plane chart must eliminate x3")
    evaluate = forms_at(points)
    result = []
    for key, degree in [("quadric", 2), ("cubic", 3)]:
        equation = evaluate(model[key], indices(degree))
        result.append(
            [
                tuple(fmpq_poly([int(f[i, j]) for i in range(degree + 1)]) for f in equation)
                for j in range(degree + 1)
            ]
        )
    return result


def plane_eliminant(model, plane):
    """Return u,v and the unscaled eliminant, with u(x)y+v(x)=0 on the section."""
    (c, b, a), (i, k, e, d) = restricted_equations(model, plane)
    check(any(a) and all(f.degree() <= 0 for f in a), "The coefficient of y² must be a nonzero constant")
    # Removing the cubic and quadratic terms of the second equation gives u(x)y+v(x).
    a2 = product(a, a)
    leading = subtract(product(a, e), product(b, d))
    u = subtract(subtract(product(a2, k), product(product(a, d), c)), product(leading, b))
    v = subtract(product(a2, i), product(leading, c))
    eliminant = add(
        subtract(product(a, product(v, v)), product(b, product(v, u))),
        product(c, product(u, u)),
    )
    return u, v, eliminant


def contact_cubic(eliminant):
    """The monic cubic whose square gives the normalized contact sextic."""
    eliminant = normalise(eliminant)
    check(eliminant[0].degree() == 6, "Expected the full plane section of degree six")
    root = (fmpq_poly([0, 0, 0, 1]), fmpq_poly())
    for j in (2, 1, 0):
        square = product(root, root)
        for t in (0, 1):
            root[t][j] = (eliminant[t][3 + j] - square[t][3 + j]) / 2
    check(product(root, root) == eliminant, "The section eliminant must be a square over K")
    return root


def cubic_remainder(poly, cubic):
    for i in range(max(p.degree() for p in poly), 2, -1):
        term = product((poly[0][i], poly[1][i]), cubic)
        poly = subtract(poly, tuple(p.left_shift(i - 3) for p in term))
    return poly


def verify_plane(model, plane, p, w):
    u, _, eliminant = plane_eliminant(model, plane)
    root = contact_cubic(eliminant)
    h, residue_u = (reduction(f, p, w) for f in (root, u))
    check(h.degree() == 3 and h.factor()[1] == [(h, 1)], "The three contacts must form one cubic orbit")
    check(h.gcd(residue_u).degree() == 0, "Each projected root must have a unique y-coordinate")
    print(f"Verified contact divisor twice one cubic point, irreducible modulo ({p}, sqrt(5)-{w}).")


def verify(model):
    verify_plane(model, TRITANGENT, 29, 18)
    verify_plane(model, SECOND_TRITANGENT, 41, 13)
    check(
        product(TRITANGENT[0], SECOND_TRITANGENT[3]) != product(SECOND_TRITANGENT[0], TRITANGENT[3]),
        "The tritangent planes coincide",
    )

    def value(plane, point):
        result = (0, 0)
        for coefficient, coordinate in zip(plane, point, strict=True):
            result = add(result, product(coefficient, coordinate))
        return result

    o, r = (model["cusps"][key] for key in ("O", "R"))
    numerator = product(value(TRITANGENT, o), value(SECOND_TRITANGENT, r))
    denominator = product(value(TRITANGENT, r), value(SECOND_TRITANGENT, o))
    ratio = product((-19, 0), product((9, -4), (9, -4)))
    check(any(denominator) and numerator == product(ratio, denominator), "Cusp descent value changed")
    print("The tritangent ratio on [O-R] has squareclass -19.")


if __name__ == "__main__":
    verify(json.loads((DATA / "Canonical19.json").read_text()))
