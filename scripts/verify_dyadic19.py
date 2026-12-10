# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the smooth canonical model at 2 and the coinciding tritangent specializations."""

import json
from functools import reduce
from itertools import combinations, product
from math import gcd, inf

from flint import fmpz_mpoly_ctx, nmod_mat, nmod_mpoly_ctx

from verify_bitangent19_field import multiply, translate
from verify_canonical19 import HERE, add, check, exponent, forms_at, indices
DATA = HERE.parent / "data"
from verify_tritangent19 import SECOND_TRITANGENT, TRITANGENT, subtract


def dyadic_coordinates():
    # Twice the integral coordinate change, in the original (1,sqrt(5)) basis.
    a, b, c, d = fmpz_mpoly_ctx.get(("a", "b", "c", "d"), "lex").gens()
    return [(2 * a, 0), (3 * a + 4 * b, a), (a + 4 * c, a), (4 * d, 0)]


def local_forms(model):
    evaluate = forms_at(dyadic_coordinates())

    def equation(coeffs, degree, divisor=None):
        r, s = evaluate(coeffs, indices(degree))
        r, s = r - s, 2 * s  # integral basis (1,phi)
        content = gcd(*(int(x) for f in (r, s) for x in f.to_dict().values()))
        if divisor is None:
            divisor = content
        check(
            content % divisor == 0 and (content // divisor) % 2 == 1,
            "Incorrect dyadic content",
        )
        return [
            (int(r[exponent(m)]) // divisor, int(s[exponent(m)]) // divisor)
            for m in indices(degree)
        ]

    forms = [
        equation(model[key], n, divisor)
        for key, n, divisor in (("quadric", 2, 32), ("cubic", 3, 128))
    ]
    planes = [equation(plane, 1) for plane in (TRITANGENT, SECOND_TRITANGENT)]
    return forms, planes


def check_smooth(forms):
    ring = nmod_mpoly_ctx.get(("a", "b", "c", "d"), 2, "lex")
    q, c = [
        tuple(
            ring.from_dict(
                {exponent(m): v[i] % 2 for m, v in zip(indices(n), coeffs, strict=True)}
            )
            for i in (0, 1)
        )
        for n, coeffs in enumerate(forms, 2)
    ]
    dq, dc = ([tuple(a.derivative(i) for a in f) for i in range(4)] for f in (q, c))
    minors = [
        subtract(multiply(dq[i], dc[j]), multiply(dq[j], dc[i]))
        for i, j in combinations(range(4), 2)
    ]
    monomials = [exponent(m) for m in indices(6)]
    rows = []
    for f, degree in [(q, 2), (c, 3)] + [(minor, 3) for minor in minors]:
        for t in indices(6 - degree):
            multiplier = ring.from_dict({exponent(t): 1})
            a, b = (poly * multiplier for poly in f)
            coeffs = [(int(a[m]), int(b[m])) for m in monomials]
            # Restrict scalars from F4. Include each row and its phi multiple.
            rows.append([v for pair in coeffs for v in pair])
            rows.append([v for x, y in coeffs for v in (y, x ^ y)])
    check(
        len(monomials) == 84 and nmod_mat(rows, 2).rank() == 168,
        "The singular ideal must contain every monomial of degree six",
    )


RESIDUES = ((0, 0), (1, 0), (0, 1), (1, 1))


def verify_p_rank(forms):
    # Frobenius on H^1(O_X) = H^3(P^3,O(-5)) squares a Čech fraction and multiplies by QC.
    qc = {}
    for i, a in zip(indices(2), forms[0], strict=True):
        for j, b in zip(indices(3), forms[1], strict=True):
            key = exponent(i + j)
            qc[key] = add(qc.get(key, (0, 0)), multiply(a, b))
    basis = [tuple(1 + int(i == j) for i in range(4)) for j in range(4)]
    matrix = [
        [
            qc.get(tuple(2 * b - a for a, b in zip(i, j, strict=True)), (0, 0))
            for j in basis
        ]
        for i in basis
    ]

    def frobenius(v):
        squares = [multiply(x, x) for x in v]
        return tuple(
            tuple(
                a % 2
                for a in reduce(
                    add,
                    (multiply(h, x) for h, x in zip(row, squares, strict=True)),
                    (0, 0),
                )
            )
            for row in matrix
        )

    image = set(product(RESIDUES, repeat=4))
    for _ in range(4):
        image = {frobenius(v) for v in image}
    check(len(image) == 4**3, "The stable rank of Hasse–Witt must be three")


def valuation(z):
    return min(((abs(x) & -abs(x)).bit_length() - 1 for x in z if x), default=inf)


def check_cusp_disk(model, forms):
    # Work in the degree-four canonical ring over O_F/8. Its relations are the
    # ten quadratic multiples of Q and four linear multiples of C.
    monomials = indices(4)
    pivots = []

    def remainder(row):
        for column, basis in pivots:
            coefficient = row[column]
            row = [
                tuple(z % 8 for z in subtract(value, multiply(coefficient, term)))
                for value, term in zip(row, basis, strict=True)
            ]
        return row

    for degree, form in enumerate(forms, 2):
        for multiplier in indices(4-degree):
            row = [(0, 0)] * len(monomials)
            for t, coeff in zip(indices(degree), form, strict=True):
                row[monomials.index(tuple(sorted(t + multiplier)))] = coeff
            row = remainder(row)
            column = next(i for i, coeff in enumerate(row) if valuation(coeff) == 0)
            a, b = row[column]
            inverse_norm = pow(a*a + a*b - b*b, -1, 8)
            inverse = ((a+b)*inverse_norm, -b*inverse_norm)
            pivots.append((column, [tuple(z % 8 for z in multiply(coeff, inverse)) for coeff in row]))
    check([i for i, _ in pivots] == list(range(14)), "Wrong integral quartic quotient")

    evaluate = forms_at(dyadic_coordinates())
    parameter = model["functions"]["s"]
    orders = []
    for name in ("numerator", "denominator"):
        real, irrational = evaluate(parameter[name], parameter["monomials"])
        real, irrational = real-irrational, 2*irrational  # change to (1,phi)
        coeffs = [(int(real[exponent(t)]), int(irrational[exponent(t)])) for t in monomials]
        content = min(map(valuation, coeffs))
        normalized = [(a >> content, b >> content) for a, b in coeffs]
        orders.append((content, min(map(valuation, remainder(normalized)))))
    check(orders == [(8, 2), (9, 1)], "Vertical order of the cusp parameter changed")

    for cusp, expected in [("O", [(0, 0)]*3 + [(1, 0)]),
                           ("R", [(0, 1), (1, 1), (1, 1), (1, 0)])]:
        a, b, c, d = [(x-y, 2*y) for x, y in model["cusps"][cusp]]
        point = [multiply((2, 0), a), subtract(b, multiply((1, 1), a)),
                 subtract(c, multiply((0, 1), a)), d]
        content = min(map(valuation, point))
        check([((x >> content) % 2, (y >> content) % 2) for x, y in point] == expected,
              f"Wrong dyadic reduction of {cusp}")
    check(pow(4, 6, 19) == 11 and pow(11, 3, 19) == 1, "Cubic Frobenius at R")
    # c/d is an integral parameter at O. Its generic expansion starts with tau.
    linear = [[tuple(x % 2 for x in form[indices(deg).index((i,) + (3,)*(deg-1))])
               for i in range(3)] for deg, form in enumerate(forms, 2)]
    check(linear == [[(1, 0), (1, 0), (0, 0)], [(1, 0), (0, 0), (0, 0)]],
          "The dyadic cusp chart changed")
    adj = json.loads((DATA / "Canonical19Map.json").read_text())
    weights = [i+8*j for i, j in adj["monomials"]]
    check(max(weights) == 174, "Wrong pole weight at O")
    for weight, pivot in [(174, 3), (173, 2)]:
        positions = [i for i, value in enumerate(weights) if value == weight]
        check(len(positions) == 1, "Ambiguous leading cusp coefficient")
        i = positions[0]
        check(adj["monomials"][i] == [weight-144, 18] and
              [row[i] for row in adj["coefficients"]] ==
              [[adj["denom"] if j == pivot else 0, 0] for j in range(4)],
              "The derivative with respect to tau must equal one")


def root_disks(poly, center=(0, 0), depth=0):
    # For each of the four residues, a simple root gives exactly one local root.
    # In a multiple-root disk substitute r+2x and divide out the content.
    disks = []
    for r in RESIDUES:
        shifted = translate(poly, r)
        if valuation(shifted[0]) == 0:
            continue
        new_center = add(center, tuple(x << depth for x in r))
        if valuation(shifted[1]) == 0:
            disks.append((depth, new_center))
            continue
        check(depth < 4, "Unresolved multiple-root disk")
        scaled = [(a << i, b << i) for i, (a, b) in enumerate(shifted)]
        content = min(map(valuation, scaled))
        disks.extend(
            root_disks(
                [(a >> content, b >> content) for a, b in scaled], new_center, depth + 1
            )
        )
    return disks


def check_fixed_vectors():
    slopes = [
        (a - b, 2 * b) for a, b in json.loads((DATA / "Bitangents19.json").read_text())
    ]
    blocks = json.loads((DATA / "CubicTower19.json").read_text())["f"]
    check(
        valuation(slopes[-1]) == valuation(blocks[-1]) == 0,
        "All local roots must be integral",
    )
    check(
        root_disks(slopes) == [(3, (8, 0)), (3, (0, 8)), (3, (8, 8))],
        "Expected three rational bitangents besides the reference",
    )
    check(root_disks(blocks) == [(4, (5, 29))], "Expected one rational syzygetic block")


def main():
    model = json.loads((DATA / "Canonical19.json").read_text())
    forms, planes = local_forms(model)
    check_smooth(forms)
    verify_p_rank(forms)
    check_fixed_vectors()
    check_cusp_disk(model, forms)
    reduced = [[(x % 2, y % 2) for x, y in plane] for plane in planes]
    check(
        reduced == [[(1, 0), (0, 0), (0, 0), (1, 0)], [(1, 1), (0, 0), (0, 0), (1, 1)]],
        "The contact planes must both reduce to a+d",
    )
    print(
        "Smooth dyadic canonical model. The singular ideal has rank 84 over F4 in degree six."
    )
    print(
        "Special-fibre 2-rank three. Three dyadic bitangents occupy one syzygetic block."
    )
    print(
        "Both tritangents reduce to a+d=0. Their order-two difference specializes to zero."
    )
    print("The cusp parameter has vertical order zero. O and R specialize separately, and the cubic is nonsplit at R.")


if __name__ == "__main__":
    main()
