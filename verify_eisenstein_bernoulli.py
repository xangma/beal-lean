"""Check the Bernoulli congruence for all characters of Q(ζ₇)⁺Q(ζ₁₁)⁺."""

from math import gcd, prod


def log_table(prime):
    for generator in range(2, prime):
        table = {pow(generator, k, prime): k for k in range(prime - 1)}
        if len(table) == prime - 1:
            return generator, table


d, e = 7, 11
_, log_d = log_table(d)
_, log_e = log_table(e)
for p in (31, 61, 151):
    g, _ = log_table(p)
    factors = []
    for i in range((d - 1) // 2):
        for j in range((e - 1) // 2):
            f = (d if i else 1) * (e if j else 1)

            def character(a):
                k = (2 * (p - 1) // (d - 1)) * i * log_d.get(a % d, 0)
                k += (2 * (p - 1) // (e - 1)) * j * log_e.get(a % e, 0)
                return pow(g, k, p)

            # The p-th power lifts a residue to its Teichmüller value modulo p².
            numerator = sum(a * pow(a * character(a), p, p*p)
                            for a in range(1, f*p + 1) if gcd(a, f*p) == 1)
            assert numerator % p == 0
            b1 = (numerator // p) * pow(f, -1, p) % p
            # Evaluate the second Bernoulli polynomial at each a/f.
            b2_half = sum(character(a) * (6*a*a - 6*a*f + f*f)
                          for a in range(1, f + 1) if gcd(a, f) == 1)
            b2_half = b2_half * pow(12*f, -1, p) % p
            assert b1 == b2_half
            factors.append(-b2_half)
    residue = prod(factors) % p
    assert residue == -228652872826880 * pow(231, -1, p) % p
    print(f'p={p}: {len(factors)} primitive-conductor character comparisons, zeta residue {residue}')
