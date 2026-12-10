"""Exact dyadic arithmetic for OrderedSquareRoots.md. Uses only the standard library."""

from itertools import product
from math import comb, gcd


def v2(x):
    assert x
    return (abs(x) & -abs(x)).bit_length() - 1


def quadratic_power(a, b, d, index, modulus=None):
    """Return the coefficients of (a + b sqrt(d))**index."""
    def multiply(x, y, z, w):
        real, coeff = x * z + d * y * w, x * w + y * z
        if modulus is None:
            return real, coeff
        return real % modulus, coeff % modulus

    real, coeff = 1, 0
    while index:
        if index % 2:
            real, coeff = multiply(real, coeff, a, b)
        a, b = multiply(a, b, a, b)
        index //= 2
    return real, coeff


def slope(index, d, x, modulus):
    real, coeff = quadratic_power(1, x, d, index, modulus)
    return coeff * pow(real, -1, modulus) % modulus


def inverse_slope(index, d, y, bits):
    x = 0
    for j in range(bits):
        modulus = 1 << (j + 1)
        if slope(index, d, x, modulus) != y % modulus:
            x += 1 << j
        assert slope(index, d, x, modulus) == y % modulus
    return x


def leading_coefficient_check():
    # The coefficient at X^3 for d=1 comes directly from the binomial quotient.
    def cubic(n):
        return comb(n, 3) - n * comb(n, 2)

    # Both expressions are polynomials of degree at most three in each index.
    for r, s in product(range(4), repeat=2):
        first = s*cubic(r) - r**3*cubic(s)
        second = -r*cubic(s) + s**3*cubic(r)
        assert 3*(first - second) == 2*r*s*(r*r - 1)*(s*s - 1)
    print("universal cubic coefficient certified on a 4 by 4 interpolation grid")


def commutator_checks():
    first = (3, 5, 7, 9, 17, 65537)
    second = (3, 5, 11, 17, 257)
    slopes = (1, -3, 2, -2, 8, 32, 7 << 12)
    count = 0
    for d, r, s, x in product((2, 3, 6), first, second, slopes):
        if d * x * x % 2:
            continue
        depth = 1 + v2(d) + v2(r*r - 1) + v2(s*s - 1) + 3*v2(x)
        modulus = 1 << (depth + 1)
        f = slope(s, -d, slope(r, d, x, modulus), modulus)
        j = slope(r, d, slope(s, -d, x, modulus), modulus)
        assert (f - j) % modulus == 1 << depth
        assert v2(f) == v2(j) == v2(x)
        assert v2(f + j) == 1 + v2(x)
        count += 1
    print(f"{count} exact forward differences at their first unequal bit")


def coefficient_checks():
    # At a prime of the linear factor, the binomial quotient loses one copy.
    for h, l, d, prime in ((3, 1, -2, 7), (1, 2, -2, 7), (1, 1, 2, 3)):
        f, g = quadratic_power(h, l, d, 2)
        assert f % prime == 0 and gcd(f, 2*g) == 1
        whole, _ = quadratic_power(f, g, d, prime)
        assert whole % f == 0
        assert (whole // f) % (prime * prime) == prime * pow(d*g*g, (prime-1)//2, prime)
    print("three exact correction checks, including a negative factor and the index 3")


def diagnostic_checks():
    r, s = 7, 11
    for m, n in ((19, 20), (37, 20), (19, 1280)):
        assert gcd(m, 2*n) == 1 and (m % 9, n % 9) == (1, 2)
        base = 2*(m*n)**2
        real, coeff = m**5, 2*n**5
        a, c = abs(real**2 - 2*coeff**2), real**2 + 2*coeff**2
        assert gcd(a, c) == 1 and c**2 - a**2 == base**5
        assert c % 9 == 3
        k = v2(coeff)
        assert k == 1 + 5*v2(n) and 2*k + 3 == 5*v2(base)
        depth = 2 + v2(r*r - 1) + v2(s*s - 1) + 3*k
        bits = depth + 1
        modulus = 1 << bits
        y = coeff * pow(real, -1, modulus) % modulus
        x1 = inverse_slope(r, 2, inverse_slope(s, -2, y, bits), bits)
        x2 = inverse_slope(s, -2, inverse_slope(r, 2, y, bits), bits)
        assert (x1 - x2) % modulus == 1 << depth
        for odd_term, label in ((a, r), (c, s)):
            root = pow(odd_term, pow(label, -1, modulus // 4), modulus)
            assert pow(root, label, modulus) == odd_term % modulus
        print(f"m={m}, n={n}, sign={1 if real**2 > 2*coeff**2 else -1}, "
              f"v2(B^5)={5*v2(base)}, inverse difference depth={depth}, v3(c)=1")


if __name__ == "__main__":
    leading_coefficient_check()
    commutator_checks()
    coefficient_checks()
    diagnostic_checks()
