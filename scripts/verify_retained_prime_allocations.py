"""Check necessary allocation conditions for (prod(q**i) * a**p)**r + B**p = 2**n.

Use survivors(p, weights) after p | n is known. weights[q] = r*i modulo p
for every retained odd q. Each tuple records (cofactor primes, delta, B/z
modulo p, n/p modulo p, root exponents). See RetainedPrimeAllocations.md.
"""

from functools import lru_cache
from itertools import product


def factor(n):
    if n < 1:
        raise ValueError("expected a positive integer")
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors[n] = 1
    return factors


@lru_cache(None)
def fermat(p, m):
    if m % p == 0:
        raise ValueError("Fermat quotient of a nonunit")
    return (pow(m, p - 1, p * p) - 1) // p


@lru_cache(None)
def root_table(p, q):
    if q % p != 1:
        raise ValueError("no roots of order p")
    exponent = (q - 1) // p
    for base in range(2, q):
        omega = pow(base, exponent, q)
        if omega != 1:
            break
    return omega, {pow(omega, j, q): j for j in range(p)}


@lru_cache(None)
def character(p, q, m):
    if m % q == 0:
        raise ValueError("power residue character of a nonunit")
    return root_table(p, q)[1][pow(m, (q - 1) // p, q)]


def first_digits(p, weights):
    yield 1, 1, pow(2, -1, p)
    if p in weights:
        return
    beta = sum(h * fermat(p, q) for q, h in weights.items()) % p
    for x in range(p):
        if x != 1 and fermat(p, 1 - pow(x, p, p * p)) == beta:
            yield 0, x, pow(1 - x, -1, p)


def reciprocity_row(p, terms, m, gamma, j):
    # j is 2 at a prime of z, 1 at a prime of z-B or z+B, 0 at a prime of B.
    lhs = sum(y * character(p, q, m) for q, y in terms.items())
    return (2 * lhs - (2 * gamma + j - 2) * fermat(p, m)) % p == 0


def local_factors(p, weights, roots, delta, k):
    cofactor = {q for q, t in roots.items() if t}
    linear = weights.keys() - cofactor
    if delta and (k * fermat(p, 2) + sum(weights[q] * fermat(p, q) for q in cofactor)) % p:
        return False
    for q, t in roots.items():
        if t:
            omega, _ = root_table(p, q)
            one_minus_B_over_z = 1 - pow(omega, -t, q)
            expected = (delta * character(p, q, p) + k * character(p, q, 2)
                        + character(p, q, one_minus_B_over_z))
            observed = sum(weights[l] * character(p, q, l) for l in linear)
        else:
            expected = (1 - delta) * character(p, q, p) - k * character(p, q, 2)
            observed = sum(weights[l] * character(p, q, l) for l in cofactor)
        if (observed - expected) % p:
            return False
    return True


def survivors(p, weights, *, reciprocity=True):
    if p < 5 or factor(p) != {p: 1}:
        raise ValueError("p must be prime and at least 5")
    if any(q < 3 or factor(q) != {q: 1} or h % p == 0 for q, h in weights.items()):
        raise ValueError("expected retained odd primes with nonzero multiplicities mod p")
    eligible = sorted(q for q in weights if q % p == 1)
    digits = list(first_digits(p, weights))
    for ts in product(range(p), repeat=len(eligible)):
        roots = dict(zip(eligible, ts))
        terms = {q: weights[q] * pow(t, -1, p) % p for q, t in roots.items() if t}
        for delta, x, gamma in digits:
            if reciprocity:
                if not reciprocity_row(p, terms, 2, gamma, 2):
                    continue
                if any(not reciprocity_row(p, terms, l, gamma, 1)
                       for l in weights.keys() - terms.keys() if l != p):
                    continue
            for k in range(p):
                if local_factors(p, weights, roots, delta, k):
                    yield tuple(sorted(terms)), delta, x, k, ts


def cycle_certificate(p, primes):
    """Test a directed cycle in the supplied order and disjoint root conditions."""
    if p < 5 or factor(p) != {p: 1} or len(primes) < 2 or len(set(primes)) != len(primes):
        raise ValueError("expected a prime exponent and distinct primes in cycle order")
    profiles = []
    for i, q in enumerate(primes):
        if factor(q) != {q: 1} or q % (p * p) != 1:
            return None
        two = character(p, q, 2)
        if not two or character(p, q, p):
            return None
        # Each row prime q measures the next prime in cycle order nontrivially.
        for j, l in enumerate(primes):
            if j != i and bool(character(p, q, l)) != (j == (i + 1) % len(primes)):
                return None
        omega, _ = root_table(p, q)
        scale = pow(two, -1, p)
        profiles.append({scale * character(p, q, 1 - pow(omega, t, q)) % p
                         for t in range(1, p)})
    return None if set.intersection(*profiles) else profiles


def check_integer_identity(p, k, B):
    z = 2**k
    D = z - B
    phi = (z**p - B**p) // D
    weights = {q: h % p for q, h in factor(D * phi).items() if h % p}
    delta = int(D % p == 0)
    x = B * pow(z, -1, p) % p
    gamma = pow(2 if delta else 1 - x, -1, p)
    roots = {}
    terms = {}
    for q, h in weights.items():
        if q % p == 1:
            xq = z * pow(B, -1, q) % q
            t = root_table(p, q)[1][xq]
            roots[q] = t
            if t:
                terms[q] = h * pow(t, -1, p) % p
                assert phi % q == 0
    assert (delta, x, gamma) in first_digits(p, weights)
    assert local_factors(p, weights, roots, delta, k)
    for number, j in ((z, 2), (B, 0), (D, 1), (z + B, 1)):
        for l in factor(number):
            if l != p:
                assert reciprocity_row(p, terms, l, gamma, j), (p, z, B, l)
    return len(terms)


def main():
    # Exact power differences with known root choices and both p-adic branches.
    assert [check_integer_identity(*v) for v in [(5, 8, 31), (5, 4, 9), (7, 4, 3),
                                                (5, 6, 13)]] == [2, 3, 2, 3]
    weights = {11: 1, 101: 4}
    local = list(survivors(5, weights, reciprocity=False))
    counts = {s: sum(t[0] == s for t in local) for s in ((), (11,), (101,), (11, 101))}
    assert list(counts.values()) == [2, 2, 2, 4] and not list(survivors(5, weights))
    for q, h in weights.items():
        assert next(survivors(5, {q: h}), None)
    print("p=5, weights {11:1, 101:4}, factor-only counts", counts, "joint survivors 0")

    # Even the same nonspecial digit and height can pass each singleton.
    weights = {101: 2, 601: 1}
    common = (0, 0, 1)
    for q, h in weights.items():
        assert common in {row[1:4] for row in survivors(5, {q: h})}
    local = list(survivors(5, weights, reciprocity=False))
    counts = [sum(row[0] == s for row in local) for s in ((), (101,), (601,), (101, 601))]
    assert common in {row[1:4] for row in local}
    assert counts == [1, 2, 2, 4] and not list(survivors(5, weights))
    print("p=5, weights {101:2, 601:1}, common singleton digits", common, "joint survivors 0")

    for p, primes, expected in [
        (5, [601, 3701], [{1, 4}, {2, 3}]),
        (7, [15877, 84967], [{2, 6}, {0, 3, 4}]),
        (5, [601, 22901, 2851], [{1, 4}, {0}, {2, 3}]),
    ]:
        assert cycle_certificate(p, primes) == expected
        print("all nonzero weights excluded", p, primes, [sorted(s) for s in expected])

    for h, j in product(range(1, 5), repeat=2):
        assert not list(survivors(5, {601: h, 3701: j}))
        assert next(survivors(5, {601: h}), None)
        assert next(survivors(5, {3701: j}), None)

    # Finite precision in the all-linear branch at a Wieferich exponent.
    # z=1 stands for a sufficiently large 2**(p*t) in these unit classes.
    p, r = 1093, 7
    coefficient = (3 * 4373)**r
    gap = coefficient * p**(r * p - 1)
    b = 1 - gap
    assert fermat(p, 2) == fermat(p, b) == 0
    for modulus in (p**(r * p + 2), 3**(r + 2), 4373**(r + 2)):
        assert pow(b, p, modulus) == (1 - p * gap) % modulus
    print("PASS: all weight pairs, four exact identities and three Wieferich local lifts")


if __name__ == "__main__":
    main()
