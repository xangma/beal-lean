"""Check the two rational isogenies, reduced plane denominators and lift indices."""

from fractions import Fraction
from math import gcd, lcm

from verify_cubic_halving import add_finite, cubic_point


def plane(point, n):
    x, y = point
    assert y**2 == x**3 - 432 * n**2
    return (36*n + y) / (6*x), (36*n - y) / (6*x)


def image(point, n):
    x, y = point
    assert y**2 == x**3 + 16 * n**2
    return (x**3 + 64*n**2) / x**2, y * (x**3 - 128*n**2) / x**3


def triple(point):
    return add_finite(add_finite(point, point), point)


def denominator(affine):
    return lcm(*(coordinate.denominator for coordinate in affine))


def check_sum(x, y, n, t):
    m = x*y*(x+y)
    assert gcd(x, y) == 1 and m == n * t**3
    marked = cubic_point(x, y, t)
    forward = image(marked, n)
    for sign in (-1, 1):
        assert forward == image(add_finite(marked, (0, sign*4*n)), n)
    u, v = plane(forward, n)
    assert u**3 + v**3 == n
    g = x*x + x*y + y*y
    content = 9 if m % 3 else 1
    assert denominator((u, v)) == 3*t*g // content
    assert gcd(g // gcd(3, g), 6*m) == 1
    return forward


def check_lift(a, b, c, n):
    assert gcd(a, b) == gcd(a*b, c) == 1
    assert a**3 + b**3 == n*c**3 > 0
    terms = sorted((abs(a)**3, abs(b)**3, n*c**3))
    assert terms[0] + terms[1] == terms[2]
    forward = check_sum(terms[0], terms[1], n, abs(a*b)*c)
    u, v = Fraction(a, c), Fraction(b, c)
    k = u*u - u*v + v*v
    q = 12*k, 36*k*(u-v)
    assert plane(q, n) == (u, v) and denominator((u, v)) == c
    # Each control twist here is squarefree and prime to six. At its bad
    # primes the singular point is the affine origin on the minimal model.
    assert gcd(n, gcd(q[0].numerator, q[1].numerator)) == gcd(n, a*a - a*b + b*b)
    q3 = triple(q)
    assert q3 in (forward, (forward[0], -forward[1]))
    return plane(q3, n)


def main():
    tested = 0
    for h in range(3, 73):
        for x in range(1, (h+1)//2):
            y = h-x
            if gcd(x, y) > 1:
                continue
            m = x*y*h
            t = max(k for k in range(1, h) if m % k**3 == 0)
            check_sum(x, y, m // t**3, t)
            tested += 1
    print(f"All three translates and the reduced denominator agree on {tested} primitive sums.")

    # Both cancellation regimes and a difference of cubes.
    check_lift(2, 5, 1, 133)
    check_lift(3, -2, 1, 19)
    assert check_lift(2, 3, 1, 35) == (Fraction(8693, 18162), Fraction(59347, 18162))

    # This point is itself a rational triple. Its 3-multiple has the same 2-valuation.
    a, b, c = 8693, 59347, 18162
    affine = check_lift(a, b, c, 35)
    assert c % 6 == 0 and (a+b) % 35 == 0 and gcd(c, 35) == 1
    assert denominator(affine) % 4 == c % 4 == 2
    print("At n=35 the lift has W_1=18162 and v2(W_1)=v2(W_3)=1.")

    # The same S is the forward image of the primitive sum 8 + 27 = 35.
    # On the half branch, 19 to valuation one certifies that W_2 is no power.
    s = check_sum(8, 27, 35, 6)
    w2 = denominator(plane(add_finite(s, s), 35))
    assert w2 % 8 == 4 and w2 % 19 == 0 and w2 % 19**2 != 0


if __name__ == "__main__":
    main()
