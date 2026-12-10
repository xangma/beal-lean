# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the genus-three Prym quartic and its degree-27 bitangent field over Q(sqrt(5))."""

import json
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, gcd

from flint import (
    fmpq_mat, fmpq_poly, fmpz_mpoly_ctx, fmpz_poly,
    fq_default_ctx, fq_default_poly_ctx, nmod_mat, nmod_poly,
)

from verify_canonical19 import HERE, add, check, forms_at, indices
DATA = HERE.parent / "data"
from verify_cover19 import product, reduction
from verify_tritangent19 import (
    SECOND_TRITANGENT,
    TRITANGENT,
    contact_cubic,
    cubic_remainder,
    plane_eliminant,
    subtract,
)


ZERO = (0, 0)


def mons(n, degree):
    return list(combinations_with_replacement(range(n), degree))


def total(terms):
    result = ZERO
    for value in terms:
        result = add(result, value)
    return result


def proportional(left, right):
    pivot = next((i for i, q in enumerate(right) if any(q)), None)
    return (
        pivot is not None
        and any(left[pivot])
        and all(
            product(a, right[pivot]) == product(b, left[pivot]) for a, b in zip(left, right, strict=True)
        )
    )


def rank(rows):
    """Restrict scalars to Q by including the sqrt(5) multiples of all rows."""
    matrix = []
    for row in rows:
        matrix.append([v for pair in row for v in pair])
        matrix.append([v for a, b in row for v in (5 * b, a)])
    return fmpq_mat(matrix).rank() // 2


def contact_rows(model, plane, prime, root5):
    u, v, eliminant = plane_eliminant(model, plane)
    h = contact_cubic(eliminant)
    h_mod, u_mod = (reduction(value, prime, root5) for value in (h, u))
    check(
        h_mod.degree() == 3 and h_mod.factor()[1] == [(h_mod, 1)] and h_mod.gcd(u_mod).degree() == 0,
        "Expected three distinct contacts with unique coordinates",
    )
    x = fmpq_poly([0, 1])
    xu = (x * u[0], x * u[1])
    # Clear u and the x3 pivot in all four coordinates.
    point = [product(plane[3], z) for z in (u, xu, (-v[0], -v[1]))]
    point.append(subtract(product(plane[2], v), add(product(plane[0], u), product(plane[1], xu))))
    point = [cubic_remainder(z, h) for z in point]
    values = [cubic_remainder(product(point[i], point[j]), h) for i, j in indices(2)]
    return [[(a[k], b[k]) for a, b in values] for k in range(3)]


def coefficients(form, n, degree):
    return [tuple(f[tuple(t.count(i) for i in range(n))] for f in form) for t in mons(n, degree)]


def symmetric_matrix(coeffs, size):
    """Twice the Gram matrix, avoiding halves on the off-diagonal."""
    matrix = [[ZERO] * size for _ in range(size)]
    for (i, j), value in zip(mons(size, 2), coeffs, strict=True):
        matrix[i][j] = matrix[j][i] = add(value, value) if i == j else value
    return matrix


def determinant(matrix):
    size = len(matrix)
    terms = []
    for perm in permutations(range(size)):
        inversions = sum(perm[i] > perm[j] for i, j in combinations(range(size), 2))
        term = ((-1) ** inversions, 0)
        for i, j in enumerate(perm):
            term = product(term, matrix[i][j])
        terms.append(term)
    return total(terms)


def verify_geometry(model, data):
    sections, conics, quartic = [data[key] for key in ("theta_quadrics", "symmetroid", "prym_quartic")]
    at_cusp = forms_at(model["cusps"]["O"])
    values = [at_cusp(s, indices(2)) for s in sections]
    check(values[1:] == [ZERO, ZERO] and (values[0][0]+17*values[0][1]) % 71 == 25,
          "Wrong Prym-canonical tangent at the selected cusp")
    rows = contact_rows(model, TRITANGENT, 29, 18) + contact_rows(model, SECOND_TRITANGENT, 41, 13)

    # Six independent rows at this place certify rank six over K.
    def at_131(value):
        return int(value.numerator) * pow(int(value.denominator), -1, 131) % 131

    check(
        nmod_mat([[at_131(a) + 23 * at_131(b) for a, b in row] for row in rows], 131).rank() == 6,
        "The six contacts do not impose six independent conditions",
    )
    check(rank([model["quadric"]] + sections) == 4, "The three sections must be independent modulo Q")
    for section in sections:
        check(
            all(not any(total(product(a, b) for a, b in zip(row, section, strict=True))) for row in rows),
            "A proposed Prym-canonical section misses a contact point",
        )

    xs = fmpz_mpoly_ctx.get(("x0", "x1", "x2", "x3"), "lex").gens()
    x = [(z, 0) for z in xs]
    at_x = forms_at(x)
    q = at_x(model["quadric"], indices(2))
    plane_product = product(at_x(TRITANGENT, indices(1)), at_x(SECOND_TRITANGENT, indices(1)))
    check(
        proportional(sections[0], coefficients(plane_product, 4, 2)), "The distinguished section has changed"
    )
    check(rank(conics) == 4, "The conics must span a four-dimensional system")
    matrices = [symmetric_matrix(v, 3) for v in conics]
    sym = [[total(product(x[a], matrices[a][i][j]) for a in range(4)) for j in range(3)] for i in range(3)]
    linear_multiples = [coefficients(product(q, z), 4, 3) for z in x]
    ideal = linear_multiples + [model["cubic"]]
    eq = coefficients(determinant(sym), 4, 3)
    check(
        rank(linear_multiples + [eq]) == 5 and rank(ideal + [eq]) == 5,
        "The symmetroid and original cubic must give the same intersection with Q",
    )
    basis = [at_x(s, indices(2)) for s in sections]
    relations = [
        coefficients(total(product(a, b) for a, b in zip(row, basis, strict=True)), 4, 3) for row in sym
    ]
    check(rank(ideal + relations) == 5, "The kernel of the symmetroid misses the Prym-canonical system")
    at_o = model["cusps"]["O"]
    cusp_matrix = [
        [total(product(at_o[a], matrices[a][i][j]) for a in range(4)) for j in range(3)] for i in range(3)
    ]
    check(rank(cusp_matrix) == 2, "The kernel map must have generic rank two on the curve")

    ys = fmpz_mpoly_ctx.get(("y0", "y1", "y2"), "lex").gens()
    at_y = forms_at([(y, 0) for y in ys])
    dual_coords = [at_y(v, mons(3, 2)) for v in conics]
    gram = symmetric_matrix(model["quadric"], 4)
    terms = []
    for i in range(4):
        for j in range(4):
            minor = [[gram[a][b] for b in range(4) if b != j] for a in range(4) if a != i]
            cofactor = product(((-1) ** (i + j), 0), determinant(minor))
            terms.append(product(cofactor, product(dual_coords[i], dual_coords[j])))
    check(
        proportional(quartic, coefficients(total(terms), 3, 4)),
        "The quartic must pull back the dual quadric",
    )
    return quartic


def smooth_mod(quartic, p, w):
    """The degree-seven part of the three partial derivatives spans every monomial."""
    columns = {z: j for j, z in enumerate(mons(3, 7))}
    rows = []
    for coord in range(3):
        for multiplier in mons(3, 4):
            row = [0] * len(columns)
            for t, (a, b) in zip(mons(3, 4), quartic, strict=True):
                if coord in t:
                    derivative = list(t)
                    derivative.remove(coord)
                    row[columns[tuple(sorted(multiplier + tuple(derivative)))]] += t.count(coord) * (
                        a + w * b
                    )
            rows.append(row)
    check(w * w % p == 5 and nmod_mat(rows, p).rank() == len(columns), "The quartic smoothness check failed")


def quartic_count(coeffs, p, degree):
    """Count the smooth quartic in the charts [y:x:1], [y:1:0] and [1:0:0]."""
    size = p**degree
    field = fq_default_ctx(p, degree, "u")
    ring = fq_default_poly_ctx(field)
    y = ring.gen()

    def roots(f):
        check(not f.is_zero(), "The quartic has a line component")
        return f.gcd(y.pow_mod(size, f) - y).degree() if f.degree() > 0 else 0

    rows = [ring([coeffs[i, j] for j in range(5-i)]) for i in range(5)]
    total = int(coeffs[4, 0] == 0) + roots(ring([coeffs[i, 4-i] for i in range(5)]))
    for n in range(size):
        x = field([(n // p**j) % p for j in range(degree)])
        total += roots(ring([row(x) for row in rows]))
    return total


def verify_prym_torsion(quartic):
    orders = []
    for p, w, expected in [(29, 18, [30, 808, 24390]), (31, 6, [32, 1004, 29792])]:
        smooth_mod(quartic, p, w)
        coeffs = {(m.count(0), m.count(1)): (a+w*b) % p
                  for m, (a, b) in zip(mons(3, 4), quartic, strict=True)}
        counts = [quartic_count(coeffs, p, degree) for degree in (1, 2, 3)]
        check(counts == expected and counts[0] == p+1 and counts[2] == p**3+1,
              "Wrong Prym quartic counts or nonzero odd Frobenius traces")
        middle, remainder = divmod(counts[1] - (p*p+1), 2)
        check(remainder == 0, "Nonintegral second coefficient")
        orders.append(1 + p**3 + (p+1)*middle)
    check(orders == [23880, 30464] and gcd(*orders) == 8, "Wrong Prym torsion bound")
    print(f"Verified the two twist-independent Prym reduction orders {orders}.")


def exact_div(numerator, denominator):
    a, b = denominator
    norm = a * a - 5 * b * b
    divided = [divmod(f, norm) for f in product(numerator, (a, -b))]
    check(all(not r for _, r in divided), "The polynomial division must be exact")
    return tuple(q for q, _ in divided)


def sylvester_det(matrix):
    """Fraction-free determinant over Q(sqrt(5))[s]."""
    m = [row[:] for row in matrix]
    previous = (fmpq_poly([1]), fmpq_poly())
    sign = 1
    for i in range(len(m) - 1):
        j = next((j for j in range(i, len(m)) if any(m[j][i])), None)
        check(j is not None, "The Sylvester determinant vanished")
        if i != j:
            m[i], m[j] = m[j], m[i]
            sign = -sign
        pivot = m[i][i]
        for j in range(i + 1, len(m)):
            for k in range(i + 1, len(m)):
                m[j][k] = exact_div(subtract(product(pivot, m[j][k]), product(m[j][i], m[i][k])), previous)
        previous = pivot
    return product((sign, 0), m[-1][-1])


def bitangent_conditions(quartic):
    """Lead coefficient and square conditions for the restricted binary quartic."""
    ring = fmpz_mpoly_ctx.get(("s", "t"), "lex")
    s, t = ring.gens()
    zero = ring.constant(0)
    binary = [(zero, zero)] * 5
    # Restrict to the line (y0,y1,y2) = (sU+tV,U,V) and group by the V-degree.
    for m, coefficient in zip(mons(3, 4), quartic, strict=True):
        u, v = m.count(0), m.count(2)
        for j in range(u + 1):
            term = comb(u, j) * s ** (u - j) * t**j
            binary[v + j] = add(binary[v + j], product(coefficient, (term, zero)))
    a, b, c, d, e = binary
    a2, b2 = product(a, a), product(b, b)
    middle = subtract(product((4, 0), product(a, c)), b2)
    g = subtract(product((8, 0), product(a2, d)), product(b, middle))
    h = subtract(product((64, 0), product(product(a2, a), e)), product(middle, middle))
    # For a nonzero leading coefficient, g=h=0 is equivalent to being scalar times a square.
    check(
        any(q[0, 0] for q in a) and all(q[0, 0] == 0 for u in (g, h) for q in u),
        "The line y0=0 must be a bitangent",
    )

    def in_t(pair, degree):
        return [
            tuple(fmpq_poly([int(f[i, j]) for i in range(f.degrees()[0] + 1)]) for f in pair)
            for j in range(degree + 1)
        ]

    (lead,) = in_t(a, 0)
    return lead, in_t(g, 3), in_t(h, 4)


def bitangent_resultant(quartic):
    lead, g, h = bitangent_conditions(quartic)
    zero_pair = (fmpq_poly(), fmpq_poly())
    matrix = [[zero_pair] * i + g + [zero_pair] * (3 - i) for i in range(4)]
    matrix += [[zero_pair] * i + h + [zero_pair] * (2 - i) for i in range(3)]
    return lead, sylvester_det(matrix)


def verify_field(quartic, field):
    p, w = 131, 23
    smooth_mod(quartic, p, w)
    lead, resultant = bitangent_resultant(quartic)
    poly = tuple(fmpq_poly([u[i] for u in field]) for i in (0, 1))
    x = fmpq_poly([0, 1])
    expected = (x * poly[0], x * poly[1])
    for _ in range(8):
        expected = product(expected, lead)
    check(all(a.degree() <= 60 for a in resultant + expected), "Unexpected resultant degree")
    check(
        proportional(
            [(resultant[0][i], resultant[1][i]) for i in range(61)],
            [(expected[0][i], expected[1][i]) for i in range(61)],
        ),
        "The resultant must be proportional to A^8 times s times the degree-27 field polynomial",
    )
    reduced = nmod_poly([a + w * b for a, b in field], p)
    a = nmod_poly([int(lead[0][j] + w * lead[1][j]) for j in range(5)], p)
    check(a.degree() == 4 and a.gcd(a.derivative()).degree() == 0, "The line y2=0 must be transverse")
    check(
        reduced.degree() == 27 and reduced[0] and a[0] and reduced.gcd(a).degree() == 0,
        "The residual slopes must avoid the known bitangent and exceptional roots",
    )
    check(
        sorted((f.degree(), e) for f, e in reduced.factor()[1]) == [(9, 1)] * 3,
        "The finite-field Frobenius check on the 27 slopes failed",
    )
    a, b = (fmpz_poly([u[j] for u in field]) for j in (0, 1))
    norm = a * a - 5 * b * b
    check(
        norm.degree() == 54 and [(f.degree(), e) for f, e in norm.factor()[1]] == [(54, 1)],
        "The norm must be irreducible of degree 54 over Q",
    )
    roots = norm.complex_roots()
    check(
        len(roots) == 54
        and sum(z.imag.is_zero() for z, _ in roots) == 6
        and sum(0 not in z.imag for z, _ in roots) == 48,
        "The field must have signature (6,24)",
    )


def verify_incidence():
    # Nonzero zeros of the minus form with two hyperbolic planes and an anisotropic plane.
    singular = []
    for n in range(1, 64):
        a, b, c, d, e, f = [(n >> i) & 1 for i in range(6)]
        if (a * b + c * d + e + e * f + f) % 2 == 0:
            singular.append(n)
    triples = [(a, b, a ^ b) for a, b in combinations(singular, 2) if b < (a ^ b) and (a ^ b) in singular]
    incidence = nmod_mat([[int(s in line) for s in singular] for line in triples], 2)
    check(
        len(singular) == 27 and len(triples) == 45 and incidence.rank() == 21,
        "The geometric equations for the six-dimensional middle module have changed",
    )


def verify():
    model = json.loads((DATA / "Canonical19.json").read_text())
    data = json.loads((DATA / "Prym19.json").read_text())
    field = json.loads((DATA / "Bitangents19.json").read_text())
    quartic = verify_geometry(model, data)
    verify_prym_torsion(quartic)
    verify_field(quartic, field)
    verify_incidence()
    print("Verified the Prym-canonical system, its cubic symmetroid and a smooth plane quartic.")
    print("Verified one rational bitangent and an irreducible degree-27 field for all others.")


if __name__ == "__main__":
    verify()
