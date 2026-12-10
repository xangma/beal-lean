"""Exact polynomial replay for TwoFreyTargetPrimes.md.

Run: uv run --with sympy python -B verify_two_frey_target_primes.py
"""

from sympy import Matrix, cancel, discriminant, resultant, symbols


def check(description, actual, expected):
    if cancel(actual - expected) != 0:
        raise AssertionError(description)


def invariants(a2, a4, a6):
    u = symbols("u")
    b2, b4, b6 = 4 * a2, 2 * a4, 4 * a6
    c4 = b2**2 - 24 * b4
    c6 = -b2**3 + 36 * b2 * b4 - 216 * b6
    delta = 16 * discriminant(u**3 + a2 * u**2 + a4 * u + a6, u)
    check("Weierstrass discriminant", c4**3 - c6**2, 1728 * delta)
    return c4, c6, delta


def check_tate_models():
    A, B, a, b, x, y, t = symbols("A B a b x y t")
    W = A + B
    G = A**2 + A * B + B**2
    c4e, c6e, delta_e = invariants(B - A, -A * B, 0)
    check("classical discriminant", delta_e, 16 * (A * B * W)**2)
    check("classical c4", c4e, 16 * G)
    check("classical splitting class", -c6e.subs(B, A * (t - 1)),
          64 * A**3 * (1 + t) * (1 - 2 * t) * (1 - t / 2))

    values = {A: a * x**3, B: b * y**3}
    c4j, c6j, delta_j = invariants(0, 3 * a * b * x * y,
                                    a * b * (A - B).subs(values))
    check("covariant discriminant", delta_j, -432 * (a * b * W.subs(values))**2)
    check("covariant j", c4j**3, delta_j * (6912 * A * B / W**2).subs(values))
    check("covariant splitting class", -c6j,
          (1728 * a * b * A * (1 - t / 2)).subs(t, W / A).subs(values))

    inverse_e = (delta_e / c4e**3).subs(B, A * (t - 1))
    inverse_j = (W**2 / (6912 * A * B)).subs(B, A * (t - 1))
    check("classical inverse j", inverse_e,
          t**2 * (1 - t)**2 / (256 * (1 - t + t**2)**3))
    check("covariant inverse j", inverse_j, -t**2 / (6912 * (1 - t)))
    check("quotient of inverse j-invariants", inverse_j / inverse_e,
          -(1 - t + t**2)**3 / (27 * (1 - t)**3))
    print("Both signed models: discriminants, splitting factors and inverse j identities pass.")


def check_reference_roots():
    a, b, x, y, u, theta = symbols("a b x y u theta")
    cubic = u**3 + 3 * a * b * x * y * u + a * b * (a * x**3 - b * y**3)
    root_equation = theta * u + theta**2 * x - a * b * y
    check("three roots with multiplicity",
          resultant(theta**3 - a**2 * b, root_equation, theta), a**2 * b * cubic)
    check("reference roots are distinct at a good target divisor",
          discriminant(cubic, u), -27 * (a * b)**2 * (a * x**3 + b * y**3)**2)
    print("The generic resultant and reference 2-division discriminant pass.")


def check_frobenius_and_hasse():
    a, b, d, h, h_star, k = symbols("a b d h h_star k")
    change = Matrix([[a, b], [0, d]])
    source, target = Matrix([[1, h], [0, 1]]), Matrix([[1, h_star], [0, 1]])
    pairing = Matrix([[0, 1], [-1, 0]])
    assert change * source - target * change == Matrix([[0, a * h - d * h_star], [0, 0]])
    assert change.T * pairing * change == a * d * pairing
    p = k + 7
    check("strict upper Hasse bound for k >= 0", (p - 1)**2 - 4 * p, k**2 + 8 * k + 8)
    print("The intertwiner, its pairing multiplier and the p >= 7 Hasse inequality pass.")


if __name__ == "__main__":
    check_tate_models()
    check_reference_roots()
    check_frobenius_and_hasse()
