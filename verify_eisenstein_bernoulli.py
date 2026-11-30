"""Compare the two primitive-conductor Bernoulli sums in EisensteinSupport.md."""

from math import gcd, prod


def log_table(prime):
    for generator in range(2, prime):
        table = {pow(generator, k, prime): k for k in range(prime - 1)}
        if len(table) == prime - 1:
            return generator, table
    raise ValueError(f"Expected an odd prime, got {prime}")


def check_pair(d, e, p):
    """Return the character count and zeta residue for a split coefficient prime."""
    if min(d, e) < 3 or d % 2 == 0 or e % 2 == 0 or p < 5:
        raise ValueError("Use odd primes d,e and a prime p >= 5")
    d_order, e_order = (d - 1) // 2, (e - 1) // 2
    if len({d, e, p}) != 3 or (p - 1) % d_order or (p - 1) % e_order:
        raise ValueError("Use distinct odd primes with both character orders dividing p-1")
    _, log_d = log_table(d)
    _, log_e = log_table(e)
    generator, _ = log_table(p)
    factors = []
    for i in range(d_order):
        for j in range(e_order):
            conductor = (d if i else 1) * (e if j else 1)

            def character(a):
                exponent = (p - 1) // d_order * i * log_d.get(a % d, 0)
                exponent += (p - 1) // e_order * j * log_e.get(a % e, 0)
                return pow(generator, exponent, p)

            # x^p modulo p² is the Teichmüller lift of x modulo p.
            numerator = sum(
                a * pow(a * character(a), p, p * p)
                for a in range(1, conductor * p + 1) if gcd(a, conductor * p) == 1
            )
            assert numerator % p == 0
            b1 = numerator // p * pow(conductor, -1, p) % p
            b2_numerator = sum(
                character(a) * (6 * a * a - 6 * a * conductor + conductor**2)
                for a in range(1, conductor + 1) if gcd(a, conductor) == 1
            )
            b2_half = b2_numerator * pow(12 * conductor, -1, p) % p
            assert b1 == b2_half, (d, e, p, conductor, i, j, b1, b2_half)
            factors.append(-b2_half)
    return len(factors), prod(factors) % p


if __name__ == "__main__":
    for prime, expected in ((31, 5), (61, 25), (151, 114)):
        count, residue = check_pair(7, 11, prime)
        assert (count, residue) == (15, expected)
        print(f"p={prime}: {count} character comparisons, zeta residue {residue}")
