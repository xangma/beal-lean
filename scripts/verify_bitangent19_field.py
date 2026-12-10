# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify smaller defining polynomials for the field of the 27 bitangents.

Use --output PATH to export the relative and absolute defining polynomials.
Input pairs use (1,sqrt(5)); all output pairs use (1,phi), phi=(1+sqrt(5))/2.
"""

import argparse
import json
from pathlib import Path

from flint import acb_poly, arb, ctx, fmpq, fmpz_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"


ONE = (1, 0)
PHI = (0, 1)


def multiply(x, y):
    a, b = x
    c, d = y
    return a * c + b * d, a * d + b * c + b * d


def inverse(x):
    a, b = x
    norm = a * a + a * b - b * b
    return fmpq(a + b, norm), fmpq(-b, norm)


def power(x, exponent):
    if exponent < 0:
        return power(inverse(x), -exponent)
    if exponent == 0:
        return ONE
    half = power(x, exponent // 2)
    square = multiply(half, half)
    return multiply(x, square) if exponent % 2 else square


def integral(x):
    q = tuple(map(fmpq, x))
    if any(t.q != 1 for t in q):
        raise ArithmeticError("Nonintegral coefficient")
    return tuple(int(t.p) for t in q)


def parts(p):
    return tuple(fmpz_poly([row[i] for row in p]) for i in (0, 1))


def absolute(p):
    a, b = parts(p)
    return a * a + a * b - b * b


def translate(p, shift):
    q = p.copy()
    for j in range(1, len(q)):
        for i in range(len(q) - 1, j - 1, -1):
            u, v = multiply(q[i], shift)
            q[i - 1] = q[i - 1][0] + u, q[i - 1][1] + v
    return q


def slope_generator_change():
    """Return the scales and center in y=s/d and theta=mu*y-center."""
    d = (fmpq(-141900826946887119911338, 1029298166646981), fmpq(87699534084916163192086, 1029298166646981))
    balanced = (253091619753200313353561232, -232107055867721798610420480)
    leading = integral(multiply(balanced, power(PHI, -727)))
    mu = integral(multiply(balanced, power(PHI, -26)))
    center = (1305060372997289149509697277361129, -3201984205674007148421871331400223)
    return d, leading, mu, center


def verify(rows):
    p = [(a - b, 2 * b) for a, b in rows]
    check(len(p) == 28 and p[-1][1] == 0, "Unexpected input bitangent polynomial")
    d, leading, mu, center = slope_generator_change()
    # Q(Y)/leading = P(dY)/(P_27 d^27).
    q = [
        integral(multiply(multiply(a, leading), multiply(inverse(p[-1]), power(d, i - 27))))
        for i, a in enumerate(p)
    ]
    # Make the polynomial for theta monic. Integrality here certifies theta is an algebraic integer.
    m = [integral(multiply(multiply(a, inverse(leading)), power(mu, 27 - i))) for i, a in enumerate(q)]
    m = translate(m, center)
    n, n0, n1 = absolute(p), absolute(q), absolute(m)
    check(m[-1] == ONE and n1.leading_coefficient() == 1 and n1.degree() == 54, "Wrong monic field model")
    # The invertible change proves relative irreducibility from that of P.
    # Coprimality of the two conjugate factors proves the absolute generator has degree 54.
    check(
        n0.gcd(n0.derivative()).degree() == n1.gcd(n1.derivative()).degree() == 0,
        "Conjugate factors overlap",
    )
    check(
        n0.content() == 1 and max(v.bit_length() for row in q for v in row) == 727,
        "Unexpected relative height",
    )
    check(
        ((n // n.content()).height_bits(), n0.height_bits(), n1.height_bits()) == (4483, 1454, 5913),
        "Unexpected absolute heights",
    )
    a, b = parts(m)
    index = abs(a.resultant(b))
    # Res(M,M') = (-sqrt(5))^27 Res(A,B), M=A+phi B and M' its conjugate.
    # The discriminant in the relative order O_K[theta] is 5^27 Norm(disc M).
    check(index.bit_length() == 81538, "Unexpected index of the monogenic order")
    # FLINT's certified balls isolate the roots. Evaluate both relative polynomials
    # on each box to label the real places independently.
    with ctx.workprec(160):
        roots = [root for root, multiplicity in n.complex_roots() if multiplicity == 1]
        check(
            len(roots) == 54 and all(z.imag == 0 or not z.imag.contains(0) for z in roots),
            "Uncertified real root count",
        )
        counts = []
        for sign in (1, -1):
            v = (1 + sign * arb(5).sqrt()) / 2
            f = acb_poly([a + b * v for a, b in p])
            subset = [z for z in roots if f(z).contains(0)]
            counts.append((len(subset), sum(z.imag == 0 for z in subset)))
        check(counts == [(27, 3), (27, 3)], "Incorrect signature over the two embeddings")
    print(
        "Relative coefficient height 727 bits. Absolute heights 1454 bits (primitive) and 5913 bits (monic)."
    )
    print("Absolute signature (6,24). Index [O_K[theta]:Z[theta]] has 81538 bits.")
    return {
        "basis": ["1", "phi=(1+sqrt(5))/2"],
        "relative": q,
        "relative_monic": m,
        "absolute": list(map(int, n0.coeffs())),
        "absolute_monic": list(map(int, n1.coeffs())),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the certified polynomials as JSON")
    args = parser.parse_args()
    data = verify(json.loads((DATA / "Bitangents19.json").read_text()))
    if args.output is not None:
        args.output.write_text(json.dumps(data) + "\n")
