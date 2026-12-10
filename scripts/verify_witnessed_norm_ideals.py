"""Exact maximal-order controls for WitnessedNormIdeals.md (cypari 2.5.7)."""

from math import gcd, prod

from cypari import pari


def coefficient_ideal(field, factors, p, theta, alpha, first):
    ideal = field.idealhnf(1)
    for t, exponent in factors.items():
        assert pari.isprime(t) and 0 < exponent < p
        prime, = field.idealprimedec(t)
        assert (int(prime[2]), int(prime[3])) == (p, 1)
        theta_depth = exponent if first else (p - 1) * exponent
        assert field.idealval(theta, prime) == theta_depth
        assert field.idealval(alpha, prime) == (0 if first else theta_depth)
        ideal = field.idealmul(ideal, field.idealpow(prime, exponent))
    coefficient = prod(t**e for t, e in factors.items())
    assert field.idealpow(ideal, p) == field.idealhnf(coefficient)
    return ideal


def check_norm_ideals(p, w, a_factors, b_factors, polynomial, theta, expected):
    # Both controls have u=v=1. The second expression uses the swapped ordering.
    a = prod(t**e for t, e in a_factors.items())
    b = prod(t**e for t, e in b_factors.items())
    assert gcd(a, b) == 1 and a + b == w**p
    field = pari.nfinit(polynomial)
    alpha = b + theta
    swapped = a + a * b / theta
    assert theta**p == a * b**(p - 1) and swapped == a * alpha / theta
    assert field.nfeltnorm(alpha) == b**(p - 1) * w**p
    first = coefficient_ideal(field, a_factors, p, theta, alpha, True)
    second = coefficient_ideal(field, b_factors, p, theta, alpha, False)
    assert b * (theta / b)**p == a
    assert first == field.idealmul(second, field.idealhnf(theta / b))
    for t in set(a_factors) | set(b_factors):
        if t != p:
            unit = b if t in a_factors else a
            assert pow(w, p, t) == unit % t and gcd(p * w, t) == 1

    corrected = field.idealhnf(1)
    assert prod(q**depth for q, (depth, _) in expected.items()) == w
    for q, (depth, local_data) in expected.items():
        assert pari.isprime(q)
        seen = []
        for prime in field.idealprimedec(q):
            e, f = int(prime[2]), int(prime[3])
            value = int(field.idealval(alpha, prime))
            assert field.idealval(swapped, prime) == value
            seen.append((e, f, value))
            if value:
                exponent = 1 if q == p and e == p - 1 else depth
                corrected = field.idealmul(corrected, field.idealpow(prime, exponent))
        assert sorted(seen) == local_data
        print(f"p={p}, q={q} gives (e,f,valuation) {sorted(seen)}")

    correction = p if w % p == 0 else 1
    assert field.idealnorm(corrected) == correction * w
    power = field.idealpow(corrected, p)
    assert power == field.idealmul(second, field.idealhnf(correction * alpha / b))
    assert power == field.idealmul(first, field.idealhnf(correction * swapped / a))
    return field, alpha


def main():
    x = pari("x")
    polynomial = x**7 - 1414**2 * 2213459
    theta = pari.Mod(2213459 * x**5 / 1414, polynomial)
    field, alpha = check_norm_ideals(
        7, 65, {2: 3, 7: 3, 101: 3}, {479: 2, 4621: 2}, polynomial, theta,
        {5: (1, [(1, 1, 7), (1, 6, 0)]), 13: (1, [(1, 1, 7)] + [(1, 2, 0)] * 3)},
    )
    witness, = field.idealprimedec(101)
    assert field.idealval(alpha / 2213459**2 - 1, witness) == 3
    assert 2213459 == 479 * 4621 and 65 == 5 * 13
    assert pari.poldisc(x**7 - 2213459**2) % 101 != 0

    polynomial = x**5 - 343 * 2782**4
    check_norm_ideals(
        5, 5, {7: 3}, {2: 1, 13: 1, 107: 1}, polynomial, pari.Mod(x, polynomial),
        {5: (1, [(1, 1, 4), (4, 1, 1)])},
    )
    assert 2782 % 4 == 2

    # A signed family member checks loss of parity on reducing depth 19 modulo 17.
    p, r = 17, 19
    first, target = 22**r, 91**p
    difference = abs(target - first)
    assert gcd(first, target) == 1 and difference % 9 in (3, 6)
    assert all(q < p and q < r for q in (2, 7, 11, 13))
    assert first % 11**r == 0 and first % 11**(r + 1) != 0 and r % p == 2
    assert target % 7**p == 0 and target % 7**(p + 1) != 0
    print(f"Both corrected ideal identities, the witness depths and the signed control pass (PARI {pari('version()')}).")


if __name__ == "__main__":
    main()
