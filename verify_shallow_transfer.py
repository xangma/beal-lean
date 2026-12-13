"""Finite replay of the CRT construction in ShallowTransfer.md."""
from itertools import permutations
from math import gcd


def extend(product, lower):
    # Find a fresh prime and solve W = 1 + product*t = e (mod e²).
    e = 2
    while product % e == 0 or any(e % j == 0 for j in range(2, e)):
        e += 1
    step = product * e**2
    w = 1 + product * ((e - 1) * pow(product, -1, e**2) % e**2)
    return w + max(0, (lower - w) // step + 1) * step, e


def check(n, labels):
    p, q, r = labels
    bound, d = 1000, 1009  # prime outside all tested moduli and labels
    a = (n * p * q * r)**2 * d
    b, e = extend(a, bound)
    total = a**p + b**q
    c, f = extend(a * b, total)
    assert c**r > total and pow(c, r, n) == total % n
    assert gcd(a, b) == gcd(a * b, c) == 1
    for base, marker in zip((a, b, c), (d, e, f)):
        assert base > bound and all(marker % j for j in range(2, marker))
        # Valuation one on the base certifies the exact maximal term exponent.
        assert base % marker == 0 and base % marker**2 != 0
        assert all(base % t or base % t**2 == 0 for t in labels)


if __name__ == "__main__":
    cases = list(permutations((3, 5, 7))) + [(3, 3, 5)]
    for modulus in range(2, 211):
        for case in cases:
            check(modulus, case)
    print(209 * len(cases), "controls verified")
