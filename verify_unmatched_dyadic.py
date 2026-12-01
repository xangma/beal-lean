"""Exact finite checks for UnmatchedDyadicPowers.md. Run with Python 3."""

from math import gcd, isqrt, prod


def odd_powers_up_to(limit):
    powers = set()
    base = 3
    while base**3 <= limit:
        value = base**3
        while value <= limit:
            powers.add(value)
            value *= base
        base += 2
    return powers


def check_small_heights():
    powers = odd_powers_up_to(2**46)
    for n in range(3, 47):
        for x in powers:
            assert 2**n - x not in powers, (n, x)
    print(f"{len(powers)} distinct odd powers above 1. No pair sums to 2^n for 3 <= n <= 46.")


def valuation(value, prime):
    assert value != 0
    value = abs(value)
    count = 0
    while value % prime == 0:
        count += 1
        value //= prime
    return count


def check_coordinates(left, right, primes_left, primes_right):
    c = (left + right) // 4
    assert left + right == 4 * c and c > 1 and c & (c - 1) == 0
    prev_v, v = 1, left - 3 * c
    prev_u, u = 1, left - c
    for w in range(3, 153, 2):
        x, y = left * v**2, right * u**2
        assert x + y == 4 * c**w and gcd(x, y) == 1
        odd_part_product = 1
        for term, ramified_primes, cubic in (
            (x, primes_left, left - 3 * c), (y, primes_right, left - c)
        ):
            for prime in ramified_primes:
                correction = valuation(cubic, 3) - 1 if prime == 3 and w % 3 == 0 else 0
                depth = valuation(term, prime)
                assert depth == 1 + 2 * (valuation(w, prime) + correction)
                odd_part_product *= prime**depth
        if w % (left * right) == 0:
            bound = w**3 if (left * right) % 3 else w**5
            assert odd_part_product <= bound
        prev_v, v = v, (left - 2 * c) * v - c**2 * prev_v
        prev_u, u = u, (left - 2 * c) * u - c**2 * prev_u


def is_prime(number):
    return number > 1 and all(number % q for q in range(2, isqrt(number) + 1))


def check_balanced_example():
    # The previous dyadic class condition admits this n. The depth at 23 excludes it.
    left_primes = (23, 83, 761, 252283)
    right_primes = (41, 797, 22431917)
    assert all(is_prime(q) for q in (*left_primes, *right_primes, 383, 8963))
    left, right = prod(left_primes), prod(right_primes)
    assert left + right == 2**40 and left % 23 == 0
    w, r, p = 19, 13, 11
    n = 2 + (40 - 2) * w
    a, b = left * 383**2, right * 8963**2
    x, y, height = a**r, b**p, 2**n
    assert gcd(a, b) == gcd(n, r * p) == gcd(w, left * right) == 1
    assert all(height <= 3 * z <= 2 * height for z in (x, y))
    assert r * valuation(a, 23) != 1 + 2 * valuation(w, 23)
    assert x + y != height
    print("Balanced control at n=724 passes the class condition and fails the depth at 23.")


if __name__ == "__main__":
    check_small_heights()
    for seed in (
        (5, 11, (5,), (11,)), (3, 13, (3,), (13,)), (13, 3, (13,), (3,)),
        (39, 89, (3, 13), (89,)), (89, 39, (89,), (3, 13)),
    ):
        check_coordinates(*seed)
    assert 3**5 + 13 == 2**8
    print("Both coordinate recurrences and the ramified valuations pass for five seeds, including 3.")
    check_balanced_example()
