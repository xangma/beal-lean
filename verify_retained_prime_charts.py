"""Exact signed charts and one finite-precision control for RetainedPrimeHeight.md."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod

from verify_median_base_prime import factor
from verify_square_target_levels import crt, valuation


def check_exact_sum():
    # The height 275 has no proper power label. The two summands are fifth powers.
    terms = (2**5, 3**5, 275)
    coefficients = (1, 1, 5**2 * 11)
    coordinates = (2, 3, 1)
    signs = (1, 1, -1)
    for k, term in enumerate(terms):
        assert term == coefficients[k] * coordinates[k]**5
        assert prod(q**(e % 5) for q, e in factor(term).items()) == coefficients[k]
        i, j = (index for index in range(3) if index != k)
        assert term == -signs[k] * (signs[i] * terms[i] + signs[j] * terms[j])
        assert gcd(term, coefficients[i] * coefficients[j]) == 1
        for numerator in (coordinates[i], coordinates[j]):
            assert Fraction(numerator, coordinates[k]).denominator == coordinates[k]
    print("32 + 243 = 275: three signed charts, unit coordinate, characteristic 5 in coefficient")


def unit_root(value, degree, prime, depth):
    modulus = prime**depth
    group_order = (prime - 1) * (modulus // prime)
    assert gcd(value, modulus) == gcd(degree, group_order) == 1
    root = pow(value, pow(degree, -1, group_order), modulus)
    assert pow(root, degree, modulus) == value % modulus
    return root


def check_simultaneous_control():
    p, r, s = 5, 7, 13
    q1, q2, q3 = 103, 107, 109
    assert all(all(n % d for d in range(2, isqrt(n) + 1)) for n in (p, r, s, q1, q2, q3))
    assert all(gcd(p * r * s, q * (q - 1)) == 1 for q in (q1, q2, q3))
    m = 2**4 * 3**3 * 25
    # m_0=25 and lcm(p,phi(m_0))=20. Recover the specified full powers at 2,3.
    h, j = pow(r, -1, 20), pow(s, -1, 20)
    k2, k3 = 3 * r * h, 2 * s * j
    even_part, three_part = 2**k2, 3**k3
    assert (k2, k3) == (63, 442)
    assert (1 + even_part - three_part) % 25 == 0

    rows = [(25, (1, 1, 1))]
    for prime, depth in ((2, k2 + 1), (3, k3 + 1)):
        root = unit_root(three_part - even_part, p, prime, depth)
        rows.append((prime**depth, (root, 1, 1)))

    mod1 = q1**(p + 1)
    target = (q1**p + even_part) * pow(three_part, -1, mod1)
    rows.append((mod1, (q1, 1, unit_root(target, p * s, q1, p + 1))))
    target = three_part - even_part * q2**(p * r)
    rows.append((q2**(p*r + 1), (unit_root(target, p, q2, p*r + 1), q2, 1)))
    target = three_part * q3**(p * s) - even_part
    rows.append((q3**(p*s + 1), (unit_root(target, p, q3, p*s + 1), 1, q3)))

    modulus = prod(mod for mod, _ in rows)
    a, b0, c0 = [crt([(residues[i], mod) for mod, residues in rows]) for i in range(3)]
    # Outside the common modulus, avoid the entire coprime part of each earlier root.
    b = crt([(b0, modulus), (1, a // q1)])
    earlier = (a // q1) * (b // q2)
    c = crt([(c0, modulus), (1, earlier)]) + modulus * earlier
    assert gcd(a, 6) == gcd(b, 6) == gcd(c, 6) == 1
    assert all(gcd(x, y) == 1 for x, y in combinations((a, b, c), 2))

    terms = (a**p, (8**h * b**p)**r, (9**j * c**p)**s)
    coordinates = (a, 2**((k2 - 3)//p) * b**r, 3**((k3 - 2)//p) * c**s)
    assert terms == tuple(coef*x**p for coef, x in zip((1, 8, 9), coordinates))
    assert all(gcd(x, y) == 1 for x, y in combinations(coordinates, 2))
    depths = tuple(valuation(term, q) for term, q in zip(terms, (q1, q2, q3)))
    assert depths == (p, p*r, p*s)
    assert (valuation(terms[1], 2), valuation(terms[2], 3)) == (k2, k3)
    assert (depths[0], gcd(depths[1], k2), gcd(depths[2], k3)) == (p, r, s)
    defect = terms[2] - terms[0] - terms[1]
    assert defect > 0 and defect % modulus == 0 and modulus % m == 0
    print("p=5, L=3: coefficients (1,8,9), maximal labels (5,7,13), private depths "
          "(5,35,65) at (103,107,109); positive defect passes all six moduli")


if __name__ == "__main__":
    check_exact_sum()
    check_simultaneous_control()
