"""Exact checks for the Frey normalization, four modular curves and the BVY exception."""

from fractions import Fraction
from itertools import product
from math import gcd


def check_frey_model():
    # With a=4h-1 and b=16t, both identities have degree at most four
    # in each variable. Five distinct values of each certify them by interpolation.
    for h, t in product(range(5), repeat=2):
        a, b = 4 * h - 1, 16 * t
        a2, a4 = (b - a - 1) // 4, -(a * b) // 16
        b2, b4, b8 = 1 + 4 * a2, 2 * a4, -a4**2
        c4 = b2**2 - 24 * b4
        delta = -b2**2 * b8 - 8 * b4**3
        assert c4 == a**2 + a * b + b**2
        assert 256 * delta == (a * b * (a + b)) ** 2
    print("Normalized c4 and discriminant identities verified by interpolation.")


def modular_curve_data(level):
    # Cosets for Gamma_0(level) are the primitive projective lines modulo level.
    units = [u for u in range(level) if gcd(u, level) == 1]

    def line(x, y):
        return min((u * x % level, u * y % level) for u in units)

    points = {line(x, y) for x, y in product(range(level), repeat=2)
              if gcd(x, y, level) == 1}
    e2 = sum(line(-y, x) == (x, y) for x, y in points)
    e3 = sum(line(-y, x + y) == (x, y) for x, y in points)
    unseen = points.copy()
    cusps = 0
    while unseen:
        point = next(iter(unseen))
        cusps += 1
        while point in unseen:
            unseen.remove(point)
            x, y = point
            point = line(x + y, y)
    index = len(points)
    genus = 1 + Fraction(index, 12) - Fraction(e2, 4) - Fraction(e3, 3) - Fraction(cusps, 2)
    return index, e2, e3, cusps, genus


def check_levels():
    expected = {1: (1, 1, 1, 1, 0), 2: (3, 1, 0, 2, 0),
                3: (4, 0, 1, 2, 0), 6: (12, 0, 0, 4, 0)}
    for level, data in expected.items():
        assert modular_curve_data(level) == data
    print("Genus zero at every lowered level: 1, 2, 3, 6.")


def check_exception():
    signed = {(x, y, z) for x, y, z in product((-2, 2), (-1, 1), (-5, 5))
              if x**7 + 3 * y**7 == z**3}
    assert signed == {(2, -1, 5), (-2, 1, -5)}
    assert all(z % 2 and x % 2 == 0 for x, y, z in signed)
    print("Both signs of the sole C=1 exception have an odd cube and even x.")


if __name__ == "__main__":
    check_frey_model()
    check_levels()
    check_exception()
