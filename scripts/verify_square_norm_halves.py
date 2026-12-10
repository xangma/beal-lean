"""Exact algebra and one square-norm control for SquareNormHalves.md."""

from itertools import product
from math import gcd, isqrt


def check_halves_induction():
    # At an odd index write alpha^s = sqrt(L) x + sqrt(-M) y.
    # Multiplying by alpha² takes s to s+2. Differences in the three
    # identities have degree <= 3 in L,M and <= 2 in x,y.
    for left, right, x, y in product(range(4), range(4), range(3), range(3)):
        f, weight = left - right, 4 * left * right
        real = left * x**2 - right * y**2
        norm = left * x**2 + right * y**2
        next_x, next_y = f * x - 2 * right * y, 2 * left * x + f * y
        assert left * next_x**2 - right * next_y**2 == (f**2 - weight) * real - 2 * f * weight * x * y
        assert next_x * next_y == 2 * f * real + (f**2 - weight) * x * y
        assert left * next_x**2 + right * next_y**2 == (left + right)**2 * norm
        assert norm + real == 2 * left * x**2
        assert norm - real == 2 * right * y**2
        assert (left - 3 * right) * (3 * left - right) == 3 * f**2 - weight
    print("Odd-index induction and both signed half identities verified by interpolation.")


def check_cubic_correction():
    for d, f, g in product((2, 3, 6), range(9), range(9)):
        if f % 3 and d * g % 3 == 0:
            correction = 3 * f**2 - d * g**2
            assert correction % 3 == 0
            assert (correction % 9 == 0) == (d == 3 and g % 3 != 0)
    print("All correction residues modulo nine checked at index three.")


def power_mod(element, exponent, modulus):
    # Arithmetic in (Z/modulus)[sqrt(-2)], including inert primes.
    def multiply(left, right):
        x, y = left
        z, w = right
        return (x * z - 2 * y * w) % modulus, (x * w + y * z) % modulus

    value = (1, 0)
    while exponent:
        if exponent % 2:
            value = multiply(value, element)
        element = multiply(element, element)
        exponent //= 2
    return value


def norm_one_mod(modulus):
    inverse = pow(9, -1, modulus)
    return -7 * inverse % modulus, 4 * inverse % modulus


def divisible_to_depth(residue, prime, depth):
    return residue % prime**depth == 0 and residue % prime**(depth + 1) != 0


def check_actual_orders():
    # Each entry is (order, rational prime, desired valuation on the coordinate).
    data = ((31, 61, 5), (62, 69191, 5), (124, 32768829230393, 7))
    multiplier = 1
    for order, prime, depth in data:
        assert prime % 2 and all(prime % i for i in range(3, isqrt(prime) + 1, 2))
        tau = norm_one_mod(prime)
        assert power_mod(tau, order, prime) == (1, 0)
        for divisor in (2, 31):
            if order % divisor == 0:
                assert power_mod(tau, order // divisor, prime) != (1, 0)
        multiplier *= prime**(depth - 1)
    assert gcd(multiplier, 4 * 31) == 1

    gamma = (-7, 4)
    for order, prime, depth in data:
        for index, expected in ((1, 1), (multiplier, depth)):
            modulus = prime**(expected + 1)
            tau_power = power_mod(norm_one_mod(modulus), order * index, modulus)
            # Both coordinates vanish in tau^j-1 at precisely the stated
            # rational-prime depth (one coordinate may vanish more deeply).
            assert divisible_to_depth(gcd(tau_power[0] - 1, tau_power[1]), prime, expected)
            a, b = power_mod(gamma, 31 * index, modulus)
            assert divisible_to_depth(a if order == 124 else b, prime, expected)
            if order != 124:
                c = pow(9, 31 * index, prime)
                assert (c - a if order == 31 else c + a) % prime == 0
    print("One primitive norm: orders 31, 62, 124 and depths (1,1,1) lifted to (5,5,7).")

    # The dyadic depth on 2 b² is five. The extra divisors give depth two
    # on each leg. Thus the tested norm guarantees only the target power.
    q = 280487
    assert all(q % i for i in range(3, isqrt(q) + 1, 2))
    for index in (1, multiplier):
        assert divisible_to_depth(power_mod(gamma, 31 * index, 8)[1], 2, 2)
        assert divisible_to_depth(power_mod(gamma, 31 * index, 49)[0], 7, 1)
        assert divisible_to_depth(power_mod(gamma, 31 * index, q**2)[1], q, 1)
    print("Dyadic depth five and the independent failures on both whole coordinates verified.")


if __name__ == "__main__":
    check_halves_induction()
    check_cubic_correction()
    check_actual_orders()
