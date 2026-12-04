"""Replay the CRT constructions in TwoWitnessExponents.md with exact integers."""

from math import gcd, isqrt


def primes_through(n):
    return [p for p in range(2, n + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def valuation(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def crt(congruences):
    value, modulus = 0, 1
    for residue, n in congruences:
        correction = (residue - value) * pow(modulus, -1, n) % n
        value += modulus * correction
        modulus *= n
    return value, modulus


def floor_root(n, exponent):
    lower, upper = 0, 1 << ((n.bit_length() + exponent - 1) // exponent)
    while upper - lower > 1:
        mid = (lower + upper) // 2
        if mid**exponent <= n:
            lower = mid
        else:
            upper = mid
    return lower


def check(q, ell, split, a, b, sign, balanced=False):
    m, s, h = 13, 17, 19
    small = primes_through(max(q, ell))
    congruences = [(6, 12)]
    if q == ell:
        assert not split
        base = q
        congruences.append((1, q))
    elif split:
        base = ell**3
        congruences.extend([(1, ell), (q**4, q**5)])
    else:
        base = q**4 * ell**3
        congruences.append((1, q * ell))
    x = base**a
    for t in small:
        if t >= 5 and t not in (q, ell):
            congruences.append((pow(sign * x, pow(b, -1, t - 1), t), t))
    for prime, depth in [(m, h), (s, 1)]:
        power = prime**depth
        root = pow(sign * (power - x), pow(b, -1, power * (prime - 1)), power * prime)
        congruences.append((root, power * prime))
    d, modulus = crt(congruences)
    if balanced:
        near_half = floor_root(x // 2, b)
        d += modulus * ((near_half - d) // modulus)
        assert d > 0 and sign == -1
    y = d**b
    w = abs(x + sign * y)
    assert min(x, y, w) > 1 and sum((x, y, w)) == 2 * max(x, y, w)
    assert gcd(x, y) == gcd(x, w) == gcd(y, w) == 1
    assert valuation(y, 2) == b and valuation(w, s) == 1
    assert valuation(w, m) == h and h % max(a, b) != 0
    if balanced:
        assert x <= 3 * y <= 2 * x and x <= 3 * w <= 2 * x

    product = x * y * w
    assert next(t for t in small if t >= 5 and valuation(product, t) % 3) == q
    assert next(t for t in small if t >= 5 and valuation(x * w, t) % 4) == ell
    assert valuation(product, ell) == (a if q == ell else 3 * a)
    assert valuation(product, q) == (a if q == ell else 4 * (b if split else a))
    largest = max(a, b)
    assert (valuation(product, ell) % largest == 0) == (a == largest)
    assert (valuation(product, q) % largest == 0) == ((b if split else a) == largest)
    for t in [*small, m]:
        modulus = t**4
        unit = w // m**h if t == m else w
        assert gcd(unit, modulus) == 1
        local_root = pow(unit, pow(h, -1, t**3 * (t - 1)), modulus)
        assert pow(local_root, h, modulus) == unit % modulus


def main():
    pairs = [(5, 5), (7, 7), (5, 7), (7, 5), (7, 11), (11, 7)]
    count = balanced_count = 0
    for q, ell in pairs:
        for split in ([False] if q == ell else [False, True]):
            for a, b in [(29, 23), (23, 29), (29, 29)]:
                for sign in [-1, 1]:
                    check(q, ell, split, a, b, sign)
                    count += 1
            check(q, ell, split, 1009, 23, -1, balanced=True)
            balanced_count += 1
    level = 2**8 * 3**5
    assert level * 3 * 4 // (2 * 3) == 124416
    print(f"{count} signed controls and {balanced_count} middle-third controls passed")
    print("least witnesses, multiplicities, removal, local roots, and level index checked")


if __name__ == "__main__":
    main()
