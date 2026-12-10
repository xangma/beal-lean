"""Exact finite checks accompanying ForcedFreyDivisor.md (standard library)."""

from fractions import Fraction
from math import gcd, isqrt, prod


def crt(pairs):
    value, modulus = 0, 1
    for local_modulus, residue in pairs:
        assert gcd(modulus, local_modulus) == 1
        value += modulus * ((residue - value) * pow(modulus, -1, local_modulus) % local_modulus)
        modulus *= local_modulus
    return value, modulus


def valuation(x, prime):
    assert x
    depth = 0
    while x % prime == 0:
        depth += 1
        x //= prime
    return depth


def points_on_reference(q):
    return 1 + sum(
        (y * y - x * (x - 3) * (x - 128)) % q == 0
        for x in range(q) for y in range(q)
    )


def genus_at_divisor_of_30(n):
    # Index, elliptic points of orders 2 and 3, and cusps for squarefree n.
    primes = [l for l in (2, 3, 5) if n % l == 0]
    elliptic_2 = prod(sum((i*i + 1) % l == 0 for i in range(l)) for l in primes)
    elliptic_3 = prod(sum((i*i + i + 1) % l == 0 for i in range(l)) for l in primes)
    return (1 + Fraction(prod(l+1 for l in primes), 12) - Fraction(elliptic_2, 4)
            - Fraction(elliptic_3, 3) - Fraction(2**len(primes), 2))


def check_levels_and_cosets():
    divisors = [n for n in range(1, 31) if 30 % n == 0]
    assert [genus_at_divisor_of_30(n) for n in divisors] == [0, 0, 0, 0, 0, 0, 1, 3]
    assert genus_at_divisor_of_30(30) - 2*genus_at_divisor_of_30(15) == 1
    # Nodal tangent coefficients on the same reference at 2, 3 and 5.
    assert ((-128-3-1)//4) % 2 == 1 and -128 % 3 == 1 and pow(3, 2, 5) == 4
    residues = {pow(i, 5, 11) for i in range(11)}
    assert residues & {(-4*(b+c)) % 11 for b in residues for c in residues} == {0}
    assert points_on_reference(11) == 12
    print("Level 30 new dimension 1; fifth-power row forces 11 | A; a_11 = 0.")

    # Check the selection proof on a single field, allowing all coefficient cosets.
    q, p = 47, 23
    logs = {pow(5, i, q): i % p for i in range(q-1)}
    assert len(logs) == q-1
    J = {pow(i, p, q) for i in range(1, q)}
    bad = {logs[pow(1+h, -1, q)] for h in J | {0} if h != q-1}
    assert J == {1, 46} and bad == {0, 5}
    zero_patterns = {}
    for g in range(p):
        d = pow(5, g, q)
        zero_patterns[g] = {
            (w == 0, x == 0, y == 0)
            for w in J | {0} for x in J | {0} for y in J | {0}
            if (w or x or y) and (w - d*(x+y)) % q == 0
        }
        assert (True, False, False) in zero_patterns[g]
        assert any(not pattern[0] for pattern in zero_patterns[g]) == (g in bad)
    u2, u3, u5 = (logs[b] for b in (2, 3, 5))
    g, j, r0, s0, t = 1, 10, 6, 1, 17
    assert g == ((t*u2 + u3)*r0) % p == (u5*s0) % p
    assert t*r0 % p == j and g not in bad
    assert {pow(x % p, (p-1)//2, p) for x in (j-4, 3*r0, s0)} == {1}
    assert points_on_reference(q) == 48 and (p-2)**2 > 4*q
    print("All 23 common cosets at 47 checked; selected (t,r0,s0)=(17,6,1), a_47=0.")
    for r, s in ((3, 7), (4, 7), (7, 7)):
        differences = {(r*i - s*j) % 84 for i in range(84) for j in range(84)}
        assert differences == set(range(0, 84, gcd(84, gcd(r, s))))


def check_forcing_on_reciprocal_rows():
    """List primes forcing A=0 on the 52 compressed witness equations."""
    expected = {
        5: {(2, 4): [11], (3, 1): [11, 41], (4, 1): [61], (4, 3): [11]},
        7: {(1, 3): [29], (3, 2): [29], (3, 4): [127],
            (5, 1): [29], (6, 3): [71], (6, 4): [29]},
    }
    for p, expected_rows in expected.items():
        found = {}
        for s in range(p + 1, p**4, p):
            if any(s % d == 0 for d in range(2, isqrt(s) + 1)):
                continue
            units = {pow(t, p, s) for t in range(1, s)}
            powers = units | {0}
            for i in range(1, p):
                coeff_b = pow(p, i, s)
                # If A is nonzero, scale to A=1 and allow B or C to vanish.
                left = {(1 + coeff_b * b) % s for b in powers}
                for j in range(1, p):
                    k = (2 * j) % p
                    coeff_c = pow(2, j, s) * pow(3, k, s) % s
                    axis_point = coeff_c * pow(coeff_b, -1, s) % s in units
                    right = {coeff_c * c % s for c in powers}
                    if axis_point and left.isdisjoint(right):
                        found.setdefault((i, j), []).append(s)
        assert found == expected_rows
        print(f"p={p}: a prime forces A=0 on {len(found)} of {(p-1)**2} rows: "
              f"{dict(sorted(found.items()))}")


def unit_root_of_D(p, l, depth, target):
    """Hensel lift 2^(p-2) v^(2p) = target to modulus l^depth."""
    coeff = 2**(p-2)
    v = next(v for v in range(1, l) if (coeff*pow(v, 2*p, l) - target) % l == 0)
    inverse_derivative = pow(coeff*2*p*pow(v, 2*p-1, l), -1, l)
    modulus = l
    for _ in range(1, depth):
        defect = coeff*pow(v, 2*p, modulus*l) - target
        assert defect % modulus == 0
        v += (-(defect//modulus)*inverse_derivative % l)*modulus
        modulus *= l
    assert (coeff*pow(v, 2*p, modulus) - target) % modulus == 0
    return v


def certificate_prime(odd_congruences, progression_index):
    """Single integer with a prime certificate from the 2-part of its order."""
    k = prod(mod for mod, _ in odd_congruences).bit_length() + 17
    base, step = crt([(2**k, 1), *odd_congruences])
    prime = base + progression_index * step
    assert 2**(2*k) > prime and pow(3, (prime-1)//2, prime) == prime-1
    # Every prime factor has ord(3) divisible by the full 2-part of prime-1.
    return prime


def check_norm():
    p, r, s = 13, 59, 61
    cond = [(3, 2), (5, 2), (13, 2), (53, 2)]
    for l, e, sign in ((7, r, 1), (11, s, -1), (17, 1, 1), (41, 1, -1)):
        modulus = l**(e+1)
        v = unit_root_of_D(p, l, e+1, sign+l**e)
        cond.append((modulus, v*pow(15, -1, modulus) % modulus))
    V = certificate_prime(cond, 143)
    w = 2*(15*V)**2
    D = w**p // 4
    a, c = D-1, D+1
    assert a*a + w**p == c*c and gcd(a*c, w) == gcd(a, c) == 1
    assert all(l % p != 1 for l in (2, 3, 5, V))
    assert valuation(w**p, 5) == 2*p
    assert (valuation(a, 7), valuation(c, 11)) == (r, s)
    assert (valuation(a, 17), valuation(c, 41)) == (1, 1)
    small_tests = (2, 3, 5, 7, 11, 13, 53)
    for l in small_tests:
        assert valuation(a, l) % r == valuation(c, l) % s == 0
        assert gcd(r*s, l*(l-1)) == 1
    assert (a % V, c % V) == (V-1, 1)

    # A whole r-power on the *same* designated base, with v_41(H') = 2.
    # At 11 carry enough precision through the cancellation of c^2.
    cond = [(V, -pow(7, -1, V)), (r, 2)]
    for l in (3, 5, 7, 11, 13, 41, 53):
        depth = 2*s+3 if l == 11 else 3
        modulus = l**depth
        unit = a // l**valuation(a, l)
        root = pow(unit, pow(r, -1, (l-1)*l**(depth-1)), modulus)
        residue = root if l == 7 else root*pow(7, -1, modulus)
        cond.append((modulus, residue % modulus))
    L = certificate_prime(cond, 202)
    A = 7*L
    height = A**(2*r) + w**p
    assert gcd(A, w) == 1 and valuation(A, 7) == 1
    assert all(l % r != 1 for l in (7, L))
    assert valuation(height, 41) == 2 and w**p < 2*A**r + 1 and gcd(height, 6) == 1
    for l in small_tests:
        assert valuation(height, l) == 2*valuation(c, l)
        if l == 2:
            assert height % 8 == 1
        else:
            assert gcd(2*s, l) == 1 and (height-c*c) % l**(2*valuation(c,l)+1) == 0
    assert height % V == 1
    print(f"Exact square norm with certified {V.bit_length()}-bit prime V; "
          "reciprocal valuations at 5,7,11.")
    print(f"Exact two-power sum with certified {L.bit_length()}-bit prime L; "
          "both genuine bases miss their order class, v_41(H')=2.")


if __name__ == "__main__":
    check_levels_and_cosets()
    check_forcing_on_reciprocal_rows()
    check_norm()
