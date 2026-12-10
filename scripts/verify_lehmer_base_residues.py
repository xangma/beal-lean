"""Replay with python3 -B verify_lehmer_base_residues.py (standard library)."""

from math import gcd, prod

from verify_complementary_lehmer import norm_coordinates, prime, valuation


def local_power(z, d, q, v):
    modulus = q**v
    order = (q-1) * q**(v-1)
    assert z % q
    return pow(z, order // gcd(d, order), modulus) == 1


def check_local_formula():
    for q in (3, 5, 7):
        for v in (1, 2, 3):
            modulus = q**v
            units = [n for n in range(modulus) if n % q]
            for d in (2, 3, 5, 7):
                powers = {pow(n, d, modulus) for n in units}
                for n in units:
                    result = local_power(n, d, q, v)
                    assert result == (n in powers)
                    if d == q:
                        assert result == (v == 1 or pow(n, q-1, q*q) == 1)
                    else:
                        assert result == local_power(n, d, q, 1)
    print("Prime-power rule agrees with direct powers on all units for q=3,5,7 at depths 1,2,3")


def norm_tests(generator, p, labels, roots, places):
    F, G, f, g = generator
    r, s = labels
    a, b = roots
    L, M = F*f*f, G*g*g
    C, k = L+M, (p-1)//2
    assert prime(p) and p >= 5
    assert all(prime(q) for q in places) and C == prod(q**v for q, v in places.items())
    x, y, V, U = norm_coordinates(F, G, f, g, p)
    assert F*x*x > 1 and G*y*y > 1
    cL = p if L % p == 0 else 1
    cM = p if M % p == 0 else 1
    assert cL*cL*L == a**r and cM*cM*M == b**s
    assert V % C == U % C == pow(2, p-1, C)*pow(L, k, C) % C

    results = []
    for factor, correction, e, root, orientation in ((V, cL, r, a, 1), (U, cM, s, b, (-1)**k)):
        sign = 1 if factor > 0 else -1
        d = e // gcd(e, 2)
        z = sign * orientation * pow(2, p-1, C) * pow(correction, -p, C) % C
        adjusted = abs(factor) // correction
        assert adjusted % C == z*pow(root, e*k, C) % C
        tests = all(local_power(z, d, q, v) for q, v in places.items())
        direct = {pow(i, d, C) for i in range(C) if gcd(i, C) == 1}
        assert tests == (adjusted % C in direct)
        results.append(tests)
    return V, U, tuple(results)


def check_fixed_base():
    C = 3133
    assert 8+3125 == C == 13*241
    assert pow(2, 4, 13) == 3 and pow(2, 12, 241) == 240
    for p in (13, 47, 67, 241):
        V, U, tests = norm_tests((2, 5, 2, 25), p, (3, 5), (2, 5), {13: 1, 241: 1})
        assert tests == (p % 3 == 1, True)
        if p == 67:
            assert V > 0 and U > 0
            assert abs(V) % C == pow(128, 3, C) == abs(U) % C == pow(200, 5, C) == 1175
            assert U % 11 == 4

    def advance(pair, steps):
        v, u = pair
        for _ in range(steps):
            v, u = (7*v + 9*u) % 11, (5*v + 7*u) % 11
        return v, u

    assert advance((1, 0), 10) == (1, 0) and advance((0, 1), 10) == (0, 1)
    assert advance((1, 1), 3) == (2, 4)
    assert {pow(i, 5, 11) for i in range(1, 11)} == {1, 10}
    print("3133 = 13*241: roots 128 and 200 at p=67; U_p = 4 mod 11 on p = 7 mod 60")


def check_corrections():
    V, U, tests = norm_tests((1, 2, 5, 2), 5, (4, 3), (5, 2), {3: 1, 11: 1})
    assert (V, U, tests) == (-1055, 1189, (False, True))
    assert (25*V*V) % 33 == pow(7, 4, 33) and (8*U*U) % 33 == pow(2, 3, 33)
    assert norm_tests((2, 1, 2, 5), 5, (3, 4), (2, 5), {3: 1, 11: 1})[2] == (True, False)
    # Tied place and label. Every nonzero residue is a fifth power modulo 5.
    V, _, tests = norm_tests((2, 7, 4, 7), 5, (5, 3), (2, 7), {3: 1, 5: 3})
    assert tests == (False, True)
    assert local_power(abs(V), 5, 5, 1) and not local_power(abs(V), 5, 5, 2)
    # p=e with the p correction present and a different residue characteristic.
    _, _, tests = norm_tests((5, 6, 5, 6), 5, (5, 3), (5, 6), {11: 1, 31: 1})
    assert tests[0] is False
    print("Both correction positions, the fourth-power sign and the tied prime at depth three")


def check_raw_congruence():
    C, p, b = 3133, 47, 1
    target, modulus = C**p, C
    for _ in range(p):
        error = 8+3125*b**10-target
        assert error % modulus == 0
        derivative = 31250*pow(b, 9, C)
        digit = -(error//modulus)*pow(derivative, -1, C) % C
        b += digit*modulus
        modulus *= C
    b += (1 if b % 2 == 0 else 2)*modulus
    total = 8+(5*b*b)**5
    assert gcd(2*C, b) == 1 and total > target
    assert (total-target) % C**(p+1) == 0
    assert valuation(total, 13) == valuation(total, 241) == p
    print("Actual cube and fifth power at the same squarefree parts: exact depths 47 at 13 and 241")


if __name__ == "__main__":
    check_local_formula()
    check_fixed_base()
    check_corrections()
    check_raw_congruence()
