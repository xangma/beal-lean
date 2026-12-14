"""Exact local and symmetry checks for QuarticPairs.md. No candidate search."""

from itertools import product
from math import isqrt


def prime(q):
    return q > 1 and all(q % j for j in range(2, isqrt(q) + 1))


def power_root(a, seed, exponent, q, precision):
    """Simple Hensel lift with a prescribed residue."""
    z, modulus = seed, q
    assert (z**exponent - a) % q == 0
    inv = pow(exponent * z ** (exponent - 1), -1, q)
    for _ in range(1, precision):
        z += (((a - z**exponent) // modulus) * inv % q) * modulus
        modulus *= q
    assert (z**exponent - a) % modulus == 0
    return z


def local(m, q, depth):
    precision = (m + 2) * depth + 2
    modulus = q**precision
    t = q**depth
    i = power_root(
        -1, next(a for a in range(q) if (a * a + 1) % q == 0), 2, q, precision
    )
    roots = [a for a in range(q) if pow(a, m, q) == 1]
    assert len(roots) == m

    def order(a):
        assert a % modulus
        n = 0
        while a % q == 0:
            a //= q
            n += 1
        return n

    def branch(c, r):
        A = (1 - c * t) * pow(1 + c * t, -1, modulus) % modulus
        z = power_root(A, r, m, q, precision)
        inv = pow(z, -1, modulus)
        assert ((1 - inv) ** m * (1 - A) - (1 - z) ** m * (1 - inv**m)) % modulus == 0
        assert order(1 - A) == depth and order(1 - z) == (depth if r == 1 else 0)
        return z

    xs = [branch(1, r) for r in roots]
    ys = [branch(i, r) for r in roots]
    for x, y in product(xs, ys):
        num = (1 - x) ** m * (1 - y**m) % modulus
        den = (1 - y) ** m * (1 - x**m) % modulus
        a, b = order(num), order(den)
        assert abs(a - b) == m * depth * ((x % q == 1) != (y % q == 1))
        assert (
            num * (1 + i * t) * (1 - y) ** m - den * i * (1 + t) * (1 - x) ** m
        ) % modulus == 0
        if x % q != 1 and y % q != 1:
            xi = power_root(1, x % q, m, q, depth)
            eta = power_root(1, y % q, m, q, depth)
            assert (num // t * (1 - eta) ** m - den // t * i * (1 - xi) ** m) % t == 0
    return len(xs) * len(ys)


def symmetries(m):
    # A rank-one class quotient is a character of the dihedral action.
    for u, v in product(range(1, m), repeat=2):
        if (u**4 - 1) % m or (v**2 - 1) % m or (v * u * v * u - 1) % m:
            continue
        assert u**2 % m == 1
        if sum(pow(u, j, m) for j in range(4)) % m == 0:
            assert u == m - 1
    # A decomposition element acting on a mixed residue must preserve each
    # opposite pair. The action on the nontrivial root then gives q = ±1.
    models = 0
    for a in range(1, m):
        for b, sign in product(range(4), (1, -1)):
            for x, y in product(range(m), repeat=2):
                if (x == 0) == (y == 0):
                    continue
                values = [x, y, -x, -y]
                if all(
                    (a * v - values[(b + sign * j) % 4]) % m == 0
                    for j, v in enumerate(values)
                ):
                    assert b % 2 == 0 and a in (1, m - 1)
                    models += 1
    return models


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 2 ** (53 - 27) > 53**4 and 2 * 53**4 > 54**4
    pairs = models = 0
    for m in (5, 7, 11, 13, 17, 19, 23):
        models += symmetries(m)
        qs = [1 + 4 * m * j for j in range(1, 300) if prime(1 + 4 * m * j)][:2]
        assert len(qs) == 2
        for q in qs:
            for depth in (1, 2, 3):
                pairs += local(m, q, depth)
    print(pairs, "lifted phase pairs and", models, "mixed Frobenius models verified")
