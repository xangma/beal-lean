"""Exact marked quotients on J_588, and a finite-precision check at 41."""

from math import gcd, prod

from cypari import pari

from verify_cube_partition_depths import denominator_root, marked_points


def first_factors(curve, point, m):
    """Test first occurrence independently at each smaller index."""
    previous = [denominator_root(curve.ellmul(point, s)) for s in range(1, m)]
    current = denominator_root(curve.ellmul(point, m))
    primes, exponents = pari.factorint(current)
    factors = {}
    for prime, exponent in zip(primes, exponents):
        assert pari.isprime(prime)
        q = int(prime)
        if all(old % q for old in previous):
            factors[q] = int(exponent)
    return factors


def main():
    coefficients = (4, 49, 3)
    labels = (11, 5, 4)
    n = prod(coefficients)
    curve = pari.ellinit([0, 0, n, 0, 0])
    points = marked_points(coefficients, (2, 1, -3))
    seed = points[0]
    torsion = pari([0, 0])
    assert all(curve.elladd(seed, curve.ellmul(torsion, i)) == point
               for i, point in enumerate(points))
    assert 14**32 > 5 * 81**2 * 80**16 and 13**3 < 4*n
    at_five = pari.ellinit([0, 0, n, 0, 0], 5)
    assert at_five.ellcard() == 6 and at_five.ellorder(seed) == 2

    quotient_curve = pari.ellinit([0, 0, 0, 0, -432 * n**2])
    image = pari([pari(4993)/9, -pari(124865)/27])
    for x, v in points:
        assert pari([4*(x + n**2/x**2), 8*(v + pari(n)/2)*(1 - 2*n**2/x**3)]) == image
    assert quotient_curve.ellisoncurve(image)

    # m=4 exhibits precisely one old factor 2. At m=7, 7 itself is first.
    good_parts_at_seven = []
    for m, ell in ((4, 2), (7, 7)):
        good = {}
        for i, point in enumerate(points):
            first = first_factors(curve, point, m)
            old = denominator_root(curve.ellmul(point, m//ell))
            current = denominator_root(curve.ellmul(point, m))
            correction = ell if old % ell == 0 else 1
            assert current == old * correction * prod(q**h for q, h in first.items())
            if m == 4 and i == 0:
                assert correction == 2
            if m == 7 and i == 1:
                assert first[7] == 1 and correction == 1
            good_first = {q: h for q, h in first.items() if gcd(q, 6*n) == 1}
            if m == 7:
                good_parts_at_seven.append(good_first)
            assert good.keys().isdisjoint(good_first)
            good.update(good_first)
        image_first = first_factors(quotient_curve, image, m)
        assert good == {q: h for q, h in image_first.items() if gcd(q, 6*n) == 1}
        print(f"m={m}: {len(good)} disjoint good first primes, full isogeny product verified")

    witnesses = (107255047, 41, 46829)
    for i, q in enumerate(witnesses):
        residue_curve = pari.ellinit([0, 0, n, 0, 0], q)
        assert int(residue_curve.ellcard()) % 21 == 0
        for j, point in enumerate(points):
            assert residue_curve.ellorder(point) == (7 if i == j else 21)
    for k in (14, 28):
        actual = []
        for i in range(3):
            j = (pow(k, -1, 3) * i) % 3
            point = curve.ellmul(points[j], k)
            assert point == curve.elladd(curve.ellmul(seed, k), curve.ellmul(torsion, i))
            root = denominator_root(point)
            for t, q in enumerate(witnesses):
                assert pari.valuation(root, q) == int(t == j)
            actual.append(point)
        if k == 28:
            roots = [denominator_root(point) for point in actual]
            roots[2] *= -1
            assert marked_points(coefficients, roots) == actual
            terms = [abs(c*r**3) for c, r in zip(coefficients, roots)]
            assert tuple(int(pari.valuation(t, q)) for t, q in zip(terms, (2, 7, 3))) == labels
            assert all(pari.valuation(t, q) == 3 for t, q in zip(terms, witnesses))
            assert pari.valuation(terms[0], 5) == 3
        print(f"k={k}: chart permutation and all three first depths verified")

    # Raise all eleven known first depths on one rational reindexing, preserving the defect at 5.
    known_primes = prod(prod(part) for part in good_parts_at_seven)
    prescribed = prod(q**(label-h) for part, label in zip(good_parts_at_seven, labels)
                      for q, h in part.items())
    modulus = 6*n*7*5
    # Choose a unit that is 1 at the known primes and inverts prescribed modulo modulus.
    residue = (pow(prescribed, -1, modulus) - 1) * pow(known_primes, -1, modulus)
    unit = 1 + known_primes * (residue % modulus)
    b = prescribed * unit
    assert b % modulus == 1 and gcd(unit, known_primes) == 1
    assert [len(part) for part in good_parts_at_seven] == [2, 6, 3]
    for part, label in zip(good_parts_at_seven, labels):
        assert all(h == 1 and h + pari.valuation(b, q) == label for q, h in part.items())

    # On each formal point S below, [b-b_local]S has depth at least 8 by (1).
    # Thus computing [b_local]S suffices to certify a depth of 5 for [b]S.
    q = 41
    b_local = b % q**7
    precision = pari("O(41^80)")
    local_curve = pari.ellinit([0, 0, n, 0, 0], precision)
    for index in (7, 28):
        point = curve.ellmul(points[1], index)
        assert pari.valuation(denominator_root(point), q) == 1
        local_point = [c + precision for c in point]
        x = local_curve.ellmul(local_point, b_local)[0]
        assert pari.valuation(x, q) == -10 and pari.padicprec(x, q) > -10
    print(f"n={n}, PARI {pari('version()')}: one multiplier raises the 2/6/3 known first depths"
          " to 11/5/4, with the depth at 41 also checked 41-adically")


if __name__ == "__main__":
    main()
