"""Exact certificates for SharedPowerCofactor.md. Uses only the standard library."""

from math import gcd, isqrt


def prime_divisors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def order_mod_prime(x, p):
    assert p >= 2 and all(p % a for a in range(2, isqrt(p) + 1))
    assert x % p
    order = p - 1
    for q in prime_divisors(order):
        while order % q == 0 and pow(x, order // q, p) == 1:
            order //= q
    return order


def trim(coefficients):
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def remainder(dividend, divisor, modulus):
    result = dividend.copy()
    inverse = pow(divisor[-1], -1, modulus)
    while len(result) >= len(divisor):
        offset = len(result) - len(divisor)
        multiple = result[-1] * inverse % modulus
        for i, a in enumerate(divisor):
            result[offset + i] = (result[offset + i] - multiple * a) % modulus
        trim(result)
    return result


def resultant_mod(first, second, modulus):
    """Res(first, second) over a prime field, with ascending coefficients."""
    a = trim([x % modulus for x in first])
    b = trim([x % modulus for x in second])
    assert a
    factor = 1
    while len(b) > 1:
        m, n = len(a) - 1, len(b) - 1
        rem = remainder(a, b, modulus)
        if not rem:
            return 0
        sign = -1 if m * n % 2 else 1
        factor = factor * sign * pow(b[-1], m - (len(rem) - 1), modulus) % modulus
        a, b = b, rem
    return factor * pow(b[0], len(a) - 1, modulus) % modulus if b else 0


def class_residue(p, g, t):
    """Return the character-product resultant and the relative class number mod t."""
    assert order_mod_prime(g, p) == p - 1 and gcd(2 * p, t) == 1
    d = (p - 1) // 2
    odd_roots = [1] + [0] * (d - 1) + [1]
    character_sum = [2 * pow(g, j, p) - p for j in range(d)]
    res = resultant_mod(odd_roots, character_sum, t)
    hminus = (2 * p * pow(-2 * p, -d, t) * res) % t
    return res, hminus


def dyadic_data(p):
    f = order_mod_prime(2, p)
    s = f // 2 if f % 2 == 0 else f
    sign = -1 if f % 2 == 0 else 1
    assert pow(2, s, p) == sign % p
    return s, sign, (p - 1) // (2 * s), 2**s - sign


def check_wieferich_class_witnesses():
    # Modulo 5, X=2 is a common root. Modulo 7, X^546+1=(X^78+1)^7.
    p, n = 1093, 78
    coefficients = [2 * pow(5, j, p) - p for j in range(546)]
    assert (pow(2, 546, 5) + 1) % 5 == 0
    assert sum(a * pow(2, j, 5) for j, a in enumerate(coefficients)) % 5 == 0

    inverse = list(map(int, "461352432115422120040105566000356414136045255006665415331223303150246061401135"))
    assert len(inverse) == n
    product = [0] * n
    for j, a in enumerate(coefficients):
        for k, b in enumerate(inverse):
            turns, exponent = divmod(j + k, n)
            product[exponent] += (-1 if turns % 2 else 1) * a * b
    assert [a % 7 for a in product] == [1] + [0] * (n - 1)


def check_cofactor_bounds():
    # Test the inequalities before taking a root, including even linear factors.
    p = 5
    for base in (2, 3, 6):
        z = base**p
        for b in (1, 2, z - 1, z - p, z - 2 * p):
            if gcd(z, b) != 1:
                continue
            diff = z - b
            norm = (z**p - b**p) // diff
            if diff % p:
                assert (norm - z**(p - 1)) % b == 0
                assert z**p < z * norm < (z + b)**p
            else:
                assert norm % p == 0 and (norm // p - z**(p - 1)) % diff == 0
                assert b**p < z * (norm // p) < z**p


def main():
    assert (order_mod_prime(2, 17), order_mod_prime(2, 5)) == (8, 4)
    assert pow(2, 8, 85) == 1 and 2 % 5 != 1
    # Class numbers 1 and 3, including a zero resultant and repeated roots.
    for p, g, known in [(5, 2, 1), (23, 5, 3)]:
        for t in (3, 7, 11, 13):
            assert class_residue(p, g, t)[1] == known % t
    for p in (3, 5):
        assert class_residue(p, 2, 1093)[1] == 1 and dyadic_data(p)[3] == p
    assert order_mod_prime(2, 4373) == 4372 and pow(2, 4372 // 1093, 4373) == 16

    p = 1093
    s, sign, places, m = dyadic_data(p)
    assert pow(2, p - 1, p * p) == 1
    assert (s, sign, places, gcd(places, m)) == (182, -1, 3, 1)
    assert m % 7 == 5 and m % 5 == 0
    check_wieferich_class_witnesses()
    check_cofactor_bounds()
    print(f"p={p}: s={s}, sign={sign}, real dyadic primes={places}, gcd={gcd(places,m)}")
    for t in (5, 7):
        res, h = class_residue(p, 5, t)
        print(f"t={t}: resultant={res}, relative class number mod t={h}, local order mod t={m % t}")
        assert (res, h) == {5: (0, 0), 7: (2, 4)}[t]
    print("PASS: splitting counterexample, class-number controls and Wieferich certificate")


if __name__ == "__main__":
    main()
