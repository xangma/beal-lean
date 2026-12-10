"""Exact certificates for DyadicCoordinateIndex.md. Run with Python 3."""

from fractions import Fraction
from math import isqrt, lcm


def trace_polynomial(index):
    # (alpha^j + beta^j)/(alpha + beta)^j, in z=alpha*beta/(alpha+beta)^2.
    prev, cur = [2], [1]
    for _ in range(2, index + 1):
        nxt = cur + [0] * (len(prev) + 1 - len(cur))
        for i, a in enumerate(prev):
            nxt[i + 1] -= a
        prev, cur = cur, nxt
    return cur


def multiply_truncated(a, b, k):
    result = [0] * (k + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[: k + 1 - i]):
            result[i + j] += x * y
    return result


def check_short_bound(t, q, expected):
    h = (t - 1) // 2
    k = (h + q - 1) // q
    a = trace_polynomial(t)
    assert len(a) == h + 1 and a[:2] == [1, -t]
    # Differentiate b^q = a, then independently multiply the series back out.
    b = [Fraction(1)]
    for j in range(1, k + 1):
        total = sum(((q + 1) * i - q * j) * a[i] * b[j - i] for i in range(1, j + 1))
        b.append(total / (q * j))
    power = [1]
    for _ in range(q):
        power = multiply_truncated(power, b, k)
    assert power == a[: k + 1]
    denominator = lcm(*(entry.denominator for entry in b))
    integers = [int(denominator * entry) for entry in b]
    assert all(n % q == 0 for n in integers[:-1]) and integers[-1] % q != 0
    bound = denominator * 4**k + sum(abs(n) * 4**(k - i) for i, n in enumerate(integers))
    assert bound == expected and bound < 2**t
    # Include a base divisible by q. Select the unique odd root modulo c^(k+1).
    s, c = q, 32
    w = s**q
    modulus = c**(k + 1)
    value = sum(a[i] * w**(h - i) * c**i for i in range(h + 1))
    y = pow(value, pow(q, -1, modulus // 2), modulus)
    difference = denominator * s**(q * k - h) * y
    difference -= sum(n * c**i * w**(k - i) for i, n in enumerate(integers))
    assert difference % modulus == 0 and difference % q != 0
    print(f"t={t}, q={q}: cleared coefficients {integers}, bound {bound} < {2**t}")


def check_cubic_range():
    exceptions = []
    for t in range(5, 26, 2):
        if any(t % i == 0 for i in range(2, isqrt(t) + 1)):
            continue
        k = (t // 2 + 2) // 3
        assert 1 <= k <= 4
        if (k + 2) * 8**k * 3**(k + k // 3) >= 2**t:
            exceptions.append(t)
    assert exceptions == [5, 11, 17]
    assert 4 * 7**2 * 27**5 < 3 * 64**5


if __name__ == "__main__":
    check_cubic_range()
    for index, bound in ((5, 29), (11, 431), (17, 20245)):
        check_short_bound(index, 3, bound)
