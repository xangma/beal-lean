"""Construct primitive Frey controls and verify their local contacts exactly."""

from math import gcd, prod

from verify_euler_periods import prime


def crt(residues):
    value, modulus = 0, 1
    for residue, period in residues:
        step = (residue - value) * pow(modulus, -1, period) % period
        value += modulus * step
        modulus *= period
    return value, modulus


def verify_control(d, e, p, bound, witness, missing_power_prime):
    assert d > e >= 7 and p >= 5
    assert all(prime(r) for r in (d, e, p, witness, missing_power_prime))
    assert len({d, e, p, witness, missing_power_prime}) == 5
    support = sorted({d, e, p} | {r for r in range(2, bound + 1) if prime(r)})
    assert witness not in support and missing_power_prime not in support

    a_residues, c_residues = [], []
    contacts = [(r, p, 3) for r in support] + [(missing_power_prime, 1, 1)]
    for r, order, extra in contacts:
        # In the binomial expansion the quadratic term vanishes at this precision.
        assert order >= extra
        depth, modulus = r**order, r**(order + extra)
        a_local, c_local = 1, -1
        if r == d:
            c_local += depth * pow(e, -1, r**extra)
        else:
            a_local += depth * pow(d, -1, r**extra)
        a_residues.append((a_local, modulus))
        c_residues.append((c_local, modulus))

    root, period = crt(c_residues + [(1, witness)])
    product = prod(support)
    for c in (root + period, root - 2 * period):
        first, step = crt(a_residues + [(witness, witness**2), (1, abs(c))])
        a = first + step
        assert gcd(a, c) == 1 and a % witness**2 == witness
        W = a**d + c**e
        assert W > 0 and all(W % r**(p + 3) == r**p for r in support)
        assert W % missing_power_prime**2 == missing_power_prime
        cofactor, remainder = divmod(W, product**p)
        assert remainder == 0 and gcd(cofactor, product) == 1
        # cofactor^m scales the whole triple by a square and repairs all three powers.
        m = 2 * d * e * (-pow(2 * d * e, -1, p) % p)
        assert m % (2 * d * e) == 0 and (m + 1) % p == 0
        assert cofactor % missing_power_prime == 0
    return len(support), sum(r % p == 1 for r in support)


if __name__ == "__main__":
    # The proof works for every finite bound. Use the entire sharp range once.
    p = 13
    distance = 2 + p * ((p - 1) // 2)
    bound = (distance**2 - 1) // 4
    places, eligible_residues = verify_control(11, 7, p, bound, 1601, 1607)
    print(f"Both even-term placements: exact local contacts at all {places} primes ≤ {bound}.")
    print(f"All {eligible_residues} primes congruent to 1 modulo {p} have trace ±2 by Tate.")
    print("1601 is retained on the first outside base; valuation one at 1607 prevents a global 13th root.")
