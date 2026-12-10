"""Replay the marked partition 32 + 49 = 81 with cypari==2.5.7."""

from itertools import combinations
from math import gcd, isqrt, prod

from cypari import pari


def marked_points(coefficients, roots):
    n = prod(coefficients)
    terms = [c * r**3 for c, r in zip(coefficients, roots)]
    assert sum(terms) == 0 and all(gcd(a, b) == 1 for a, b in combinations(terms, 2))
    points = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        x = -pari(coefficients[j] * coefficients[k] * roots[j] * roots[k]) / roots[i]**2
        y = pari(n * terms[k]) / terms[i]
        points.append(pari([x, y]))
    return points


def denominator_root(point):
    denominator = int(point[0].denominator())
    root = isqrt(denominator)
    assert root**2 == denominator
    return root


def main():
    coefficients = (4, 49, 3)
    n = prod(coefficients)
    curve = pari.ellinit([0, 0, n, 0, 0])
    points = marked_points(coefficients, (2, 1, -3))
    for i, point in enumerate(points):
        assert curve.ellisoncurve(point)
        assert curve.elladd(point, [0, 0]) == points[(i + 1) % 3]
    assert points[1] == pari([72, 384]) and points[1][1] == 6 * 4**3
    descent = curve.ellrankinit()
    # PARI 2.15.4 stores the cubic fields for 2-descent in the third component.
    two_division_field, = descent[2]
    assert pari.bnfcertify(two_division_field) == 1
    lower, upper, _, _ = descent.ellrank(0, [points[1]])
    assert (int(lower), int(upper)) == (1, 1)
    print(f"n={n}, PARI {pari('version()')}, certified cubic field, rank bounds [{lower},{upper}]")

    multiples = [curve.ellmul(point, 28) for point in points]
    roots = [denominator_root(point) for point in multiples]
    roots[2] = -roots[2]
    assert marked_points(coefficients, roots) == multiples
    terms = [abs(c * r**3) for c, r in zip(coefficients, roots)]
    inside = (2, 7, 3)
    outside = (5, 41, 11)
    multiplicities = tuple(int(pari.valuation(t, q)) for t, q in zip(terms, inside))
    assert multiplicities == (11, 5, 4)
    assert all(int(pari.valuation(t, q)) == 3 for t, q in zip(terms, outside))
    print("k=28, primitive sum with seed signs, multiplicities at (2,7,3):", multiplicities)
    print("respective multiplicities at (5,41,11): (3,3,3)")

    # Check the same index at all six places without expanding its rational coordinates.
    k = 4 * 7**4
    assert k == 28 * 7**3 and k % 3 == 1
    for i, point in enumerate(points):
        for q, expected in [(inside[i], (11, 14, 4)[i]), (outside[i], 3)]:
            precision = pari(f"O({q}^70)")
            local_curve = pari.ellinit([0, 0, n, 0, 0], precision)
            local_point = [coordinate + precision for coordinate in point]
            x = local_curve.ellmul(local_point, k)[0]
            vx = int(pari.valuation(x, q))
            assert vx < 0 and vx % 2 == 0 and int(pari.padicprec(x, q)) > vx
            depth = -vx // 2
            assert int(pari.valuation(coefficients[i], q)) + 3 * depth == expected
    print(f"k={k}, certified local multiplicities (11,14,4) and (3,3,3)")


if __name__ == "__main__":
    main()
