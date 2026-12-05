"""Independent finite replay of the constants and the smooth-gap enumeration."""

from math import gcd, lcm, prod

from fixed_frey_targets import cutoff_parameters, models, prime_support


def prime_factors(n):
    result = set()
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            result.add(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        result.add(n)
    return result


def index(level):
    value = level
    for q in prime_factors(level):
        value = value // q * (q + 1)
    return value


def check_bounds(bound, expected):
    primes = prime_support(bound)
    base, exponent, bits = cutoff_parameters(primes)
    assert (base, exponent, bits) == expected
    dimension = exponent // 2
    assert (base - 2) ** 2 < dimension <= (base - 1) ** 2
    odd_limit = prod(primes[1:])
    assert index(8 * odd_limit) == 6 * dimension
    for odd in range(1, odd_limit + 1, 2):
        if odd_limit % odd == 0:
            for level in (odd, 2 * odd, 8 * odd):
                assert index(level) <= 6 * dimension
                assert index(lcm(4, level)) <= 6 * dimension


def check_models(bound, through):
    expected = set()
    for h in range(2, through + 1):
        for u in range(1, h // 2 + 1):
            v = h - u
            if gcd(u, v) != 1:
                continue
            factors = prime_factors(u * v * h)
            if 5 <= max(factors) <= bound:
                expected.update((d, u, v) for d in (1, -1, 2, -2))
    generated = list(models(bound, through))
    assert len(generated) == len(expected) and set(generated) == expected
    print(f"B={bound}, u+v <= {through}: {len(expected)} model triples.")


if __name__ == "__main__":
    check_bounds(5, (8, 96, 1_659_010))
    check_bounds(7, (21, 768, 18_144_130))
    assert list(models(3)) == list(models(4)) == []
    for bound in (5, 7):
        check_models(bound, 128)
    print("Both cutoffs and all level indices verified. B=3,4 return empty lists.")
