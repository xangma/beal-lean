# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Transport the three marked roots by Vélu on every order-seven quotient, over Q."""

from flint import fmpq, fmpq_mat, fmpq_poly


def valuation(integer, prime):
    assert integer != 0
    depth = 0
    while integer % prime == 0:
        integer //= prime
        depth += 1
    return depth


def newton_vertices(poly, prime):
    vertices = []
    for i, coeff in enumerate(poly):
        if not coeff:
            continue
        depth = valuation(coeff.numerator, prime) - valuation(coeff.denominator, prime)
        while len(vertices) >= 2:
            j, v = vertices[-2]
            k, w = vertices[-1]
            if (w - v) * (i - k) < (depth - w) * (k - j):
                break
            vertices.pop()
        vertices.append((i, depth))
    return vertices


def check_quotients():
    X, Y = 6**7, 5**7
    H = X + Y
    assert H % 11 == 0 and H % 121 != 0
    x = fmpq_poly([0, 1])
    a, b = Y - X, -X * Y
    f = x**3 + a * x**2 + b * x
    b2, b4, b8 = 4 * a, 2 * b, -(b**2)

    # The usual division polynomials, with b6 = 0 and g = psi_4/(2y).
    psi3 = 3 * x**4 + b2 * x**3 + 3 * b4 * x**2 + b8
    g = (2 * x**6 + b2 * x**5 + 5 * b4 * x**4 + 10 * b8 * x**2
         + b2 * b8 * x + b4 * b8)
    psi5 = 16 * f**2 * g - psi3**3
    psi7 = psi5 * psi3**3 - 16 * f**2 * g**3
    assert psi7.degree() == 24 and psi7.gcd(psi7.derivative()) == 1

    # In this finite Q-algebra x runs through the abscissas of all ±Q of order 7.
    def inverse(poly):
        gcd, coeff, _ = (poly % psi7).xgcd(psi7)
        assert gcd == 1
        return coeff

    derivative = f.derivative()
    x2 = (derivative**2 * inverse(4 * f) - a - 2 * x) % psi7
    x3 = (x - 4 * f * g * inverse(psi3**2)) % psi7

    def image(e):
        # Omit the same translation -2*(x+x2+x3) from all three image roots.
        return 7 * e + 2 * derivative(e) * sum(inverse(w - e) for w in (x, x2, x3))

    e0, e1, estar = map(image, (X, -Y, 0))
    lam = ((estar - e0) * inverse(e1 - e0)) % psi7
    # The rows are the images of the basis elements under multiplication by lam.
    rows = []
    multiple = lam
    for _ in range(psi7.degree()):
        rows.append([multiple[i] for i in range(psi7.degree())])
        multiple = (x * multiple) % psi7
    char = fmpq_mat(rows).charpoly()
    octic = char // char.gcd(char.derivative())
    assert octic.degree() == 8 and octic**3 == char
    t = fmpq(X, H)
    assert octic(0) == t**8 and octic(1) == (1 - t)**8
    assert octic(0) + octic(1) < 1
    print(f"{X} + {Y} = {H}: 8 distinct marked parameters, 3 generator pairs per line")
    print(f"products ({t})^8 and ({1-t})^8, sum < 1")

    complement = octic(1 - x)
    positive = [(0, 56), (1, 7), (8, 0)]
    unit = [(0, 0), (8, 0)]
    negative = [(0, -8), (7, -7), (8, 0)]
    for prime, expected in [(3, (positive, unit)), (5, (unit, positive)),
                            (11, (negative, negative))]:
        assert tuple(newton_vertices(poly, prime) for poly in (octic, complement)) == expected
    print("both Newton polygons agree at 3 | X, 5 | Y and 11 | H")


if __name__ == "__main__":
    check_quotients()
