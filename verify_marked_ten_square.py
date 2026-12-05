"""Exact marked-map and five-line checks for the two content cases."""

from fractions import Fraction
from math import gcd, isqrt


def j_invariant(a, b):
    """j of y²=x(x²+a*x+b), with (0,0) marked."""
    return Fraction(256 * (a*a - 3*b)**3, b*b * (a*a - 4*b))


def check_five_line(a, b, root_sum, root_product):
    """Verify that doubling swaps the two roots of x²-root_sum*x+root_product."""
    s, p = root_sum, root_product
    assert p and s*s != 4*p
    # Neither root is a pole of x(2P)=(x²-b)²/[4x(x²+a*x+b)].
    assert (s+a)**2*p + (s+a)*(b-p)*s + (b-p)**2 != 0
    # The other root is p/x. Reduce (x²-b)²=4p(x²+a*x+b)
    # modulo x²-s*x+p and compare its linear and constant coefficients.
    assert s**3 - 2*s*(p+b) == 4*p*(s+a)
    assert (p+b)**2 - s*s*p == 4*p*(b-p)


def check_parameter(m, n, expected, kernel):
    assert gcd(m, n) == 1 and m % 2 == 1 and n > 0
    odd = m**5 * (m-4*n)
    even = 64 * n**5 * (m+n)
    g = gcd(odd, even)
    assert g == gcd(m+n, 5)
    odd, even = odd // g, even // g
    square = odd + even
    assert (odd, even, square) == expected and gcd(odd, even) == 1
    assert square == (m*m+4*n*n) // g * (m*m-2*m*n-4*n*n)**2
    k = isqrt(square)
    assert k*k == square and square % 3 != 0
    if k % 4 != 1:
        k = -k
    a, b = k, even // 4  # x'=4x, y'=8(y+x/2) in Bennett–Skinner's model.
    t = Fraction(m, n) - 4
    t2 = t * (t+4)**5 / (t+5)
    assert t2 == Fraction(64*odd, even)
    assert (t2+16)**3/t2 == j_invariant(a, b)
    assert (t2+256)**3/t2**2 == j_invariant(-2*a, a*a-4*b)
    check_five_line(a, b, *kernel)
    print(f"content {g}: {odd} + ({even}) = {square}, marked source, quotient and 5-line verified")


if __name__ == "__main__":
    check_parameter(-3, 2, (3**5*11, -2**11, 5**4), (80, 1024))
    check_parameter(-11, 1, (3*11**5, -2**7, (5*139)**2), (-20, Fraction(16, 5)))
