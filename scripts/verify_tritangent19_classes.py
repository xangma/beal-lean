# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Evaluate the tritangent Kummer character at the first theta divisor and rational 2-torsion."""

import json
from itertools import product as cartesian_product
from math import comb, gcd

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx

from verify_bitangent19_field import multiply as phi_product, translate as translate_phi
from verify_canonical19 import HERE, add, check
DATA = HERE.parent / "data"
from verify_cover19 import product
from verify_tritangent19 import (
    SECOND_TRITANGENT,
    TRITANGENT,
    contact_cubic,
    cubic_remainder,
    plane_eliminant,
    subtract,
)


def coefficient(poly, n):
    return poly[0][n], poly[1][n]


def cubic_norm(poly, cubic):
    # Determinant of multiplication by poly in K[x]/cubic on the basis (1,x,x²).
    columns = [cubic_remainder(tuple(p.left_shift(i) for p in poly), cubic) for i in range(3)]
    a, b, c = [[coefficient(column, i) for i in range(3)] for column in columns]

    def minor(i, j):
        return subtract(product(b[i], c[j]), product(b[j], c[i]))

    return add(add(product(a[0], minor(1, 2)), product(a[1], minor(2, 0))), product(a[2], minor(0, 1)))


def contact_derivative(model, plane, other):
    # P(s,x) cuts out the plane L-sM. Its degree in s is at most 16:
    # a,b,c have degree <=2, i,k,e,d have degree <=3, and u,v have degree <=7.
    _, _, p = plane_eliminant(model, plane)
    c = coefficient(p, 6)
    cubic = contact_cubic(p)
    # Lagrange interpolation gives P_s(0,x) modulo cubic, where P(0,x)=0.
    derivative = (fmpq_poly(), fmpq_poly())
    for s in range(1, 17):
        pencil = [subtract(line, (s * a, s * b)) for line, (a, b) in zip(plane, other, strict=True)]
        sample = cubic_remainder(plane_eliminant(model, pencil)[2], cubic)
        weight = fmpq((-1) ** (s + 1) * comb(16, s), s)
        derivative = add(derivative, (sample[0] * weight, sample[1] * weight))
    return cubic, c, derivative


def leading_squareclass(model, plane, other):
    cubic, c, derivative = contact_derivative(model, plane, other)
    norm = cubic_norm(derivative, cubic)
    check(any(norm), "The pencil derivative must be nonzero at every contact")
    # P(L/M,x)=0 and ord(L/M)=2 imply cubic is a parameter there.
    # The leading coefficient is -c/P_s(0,x), whose norm has class -c*N(P_s).
    return product((-c[0], -c[1]), norm)


def square_in_field(value):
    # Work in FLINT throughout, including for norms with >4300 decimal digits.
    a, b = map(fmpq, value)

    def rational_square(q):
        return q >= 0 and q.p.is_square() and q.q.is_square()

    if not b:
        return rational_square(a) or rational_square(a / 5)
    norm = a * a - 5 * b * b
    return rational_square(norm) and any(rational_square((a + s) / 2) for s in (norm.sqrt(), -norm.sqrt()))


def scalar_fibre(model, numerator, denominator, value):
    """Eliminant for the specified tritangent ratio normalized at O."""
    plane = [
        subtract(product(denominator[3], left), product(product(value, numerator[3]), right))
        for left, right in zip(numerator, denominator, strict=True)
    ]
    content = gcd(*(a for pair in plane for a in pair))
    plane = [(a // content, b // content) for a, b in plane]
    u, _, f = plane_eliminant(model, plane)

    def norm(pair):
        return pair[0] ** 2 - 5 * pair[1] ** 2

    polynomial = norm(f)
    check(
        polynomial.degree() == 12 and polynomial.gcd(polynomial.derivative()).degree() == 0,
        "The plane must give six distinct affine slopes over K",
    )
    check(norm(u).gcd(polynomial).degree() == 0, "The fibre must recover its ordinate")
    return f


def dyadic_scalar(model):
    """Exhibit a local squareclass outside the span of D,H,T at the prime over 2."""
    f = scalar_fibre(model, TRITANGENT, SECOND_TRITANGENT, (3, 2))
    # In the basis (1,phi), substitute x=1+phi+2Y and extract the integral primitive equation.
    coeffs = [(f[0][i] - f[1][i], 2 * f[1][i]) for i in range(7)]
    shift = translate_phi(coeffs, (1, 1))
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(2)([1, 1, 1]), var="h")
    scaled = [[2**i * a for a in pair] for i, pair in enumerate(shift)]
    check(
        all(a.q == 1 and int(a) % 2**29 == 0 for pair in scaled for a in pair),
        "Unexpected dyadic fibre content",
    )
    residues = [[int(a) // 2**29 % 2 for a in pair] for pair in scaled]
    poly = fq_default_poly_ctx(k)([k(a) + k(b) * k.gen() for a, b in residues])
    check(
        poly.degree() == 6 and poly(k(1)) == 0 and poly.derivative()(k(1)) == 1 + k.gen(),
        "Missing simple dyadic root",
    )

    # Every unit congruent to 1 modulo 8 is a square, by Hensel's lemma.
    def mod8(pair):
        return tuple(x % 8 for x in pair)

    squares = {
        mod8(phi_product(u, u)) for u in cartesian_product(range(8), repeat=2) if any(x % 2 for x in u)
    }
    check(
        all(mod8(z) in squares for z in ((-19, 0), (-3, 0), (-6, 27))),
        "Known scalar values must be dyadic squares",
    )
    value = (1, 4)  # 3+2*sqrt(5)
    candidate = (1, 5)  # phi*(4+phi)
    check(value not in squares and mod8(phi_product(value, candidate)) in squares, "Wrong dyadic candidate")
    # Images of the six S-generators that are units at 2, together with their square multiples.
    units = squares.copy()
    for generator in ((-1, 0), (0, 1), (3, 0), (-1, 2), (4, 1), (5, -1)):
        units |= {mod8(phi_product(z, generator)) for z in units}
    check(len(units) == 48 and len(squares) == 6, "The S-units must give eight dyadic unit classes")
    at_eleven = [-3 * (1 + 5 * ((1 + w) * 6)) % 11 for w in (4, 7)]  # 6 = 1/2 in F_11
    check(
        at_eleven == [9, 3] and all(pow(x, 5, 11) == 1 for x in at_eleven),
        "The fourth candidate must pass both cusp squareclass conditions",
    )
    print("The dyadic Kummer image contains the class of 1+5*phi; D,H,T all give dyadic squares.")


def local_scalar_images(model):
    """Certify generators of the full scalar images at 3, 5, and each prime above 19."""
    f = scalar_fibre(model, SECOND_TRITANGENT, TRITANGENT, (3, 3))
    # Substitute x=Y/27, clear the denominator, then divide by the exact 3-content.
    scaled = [[27 ** (6 - i) * coeff[i] for coeff in f] for i in range(7)]
    check(
        all(a.q == 1 and int(a) % 3**206 == 0 for pair in scaled for a in pair),
        "Unexpected denominators or valuation on the fibre",
    )
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(3)([1, 0, 1]), var="w")
    ring = fq_default_poly_ctx(k)
    residues = [[int(a) // 3**206 % 3 for a in pair] for pair in scaled]
    poly = ring([k(a) + k(b) * k.gen() for a, b in residues])
    check(
        poly.degree() == 6 and poly(k(-1)) == 0 and poly.derivative()(k(-1)) == 1 + 2 * k.gen(),
        "Missing simple Hensel root in the cubic-prime fibre",
    )
    # Pair this point with H, whose value is -3. The resulting unit is -(1+w) modulo squares.
    check((-(1 + k.gen())) ** 4 == k(-1), "Missing nonsquare residue unit at 3")
    check(pow(-3, 2, 5) == 4, "Missing nonsquare residue unit at 5")
    # At w=9 use T=3w(9+w)/2. At w=-9 use T/D=-3w/((9-w)/2).
    for unit in (3 * 9 * 9, 3):
        check(pow(unit, 9, 19) == 18, "Missing nonsquare residue unit at a prime above 19")
    print("Full scalar images at 3, 5 and both places over 19. The fibre at 3 has a simple Hensel root.")


def verify(model):
    left = leading_squareclass(model, TRITANGENT, SECOND_TRITANGENT)
    right = leading_squareclass(model, SECOND_TRITANGENT, TRITANGENT)
    check(model["cusps"]["O"] == [[0, 0], [0, 0], [0, 0], [1, 0]], "Cusp O changed")
    # In the squareclass group a product represents a quotient and cubing is the identity.
    at_o = product(TRITANGENT[3], SECOND_TRITANGENT[3])
    first_theta = product(left, at_o)
    torsion = product(left, right)
    torsion_class = (fmpq(15, 2), fmpq(27, 2))
    check(
        any(first_theta) and square_in_field(product(first_theta, (-3, 0))), "First theta evaluation changed"
    )
    check(
        any(torsion) and square_in_field(product(torsion, torsion_class)), "Two-torsion evaluation changed"
    )
    local_scalar_images(model)
    dyadic_scalar(model)
    print("Squareclasses verified: [E1-3O] gives -3 and [E1-E2] gives (15+27*sqrt(5))/2.")


if __name__ == "__main__":
    verify(json.loads((DATA / "Canonical19.json").read_text()))
