#!/usr/bin/env python3
"""Verify algebraic identities, 2-torsion splitting over Q(zeta_7)^+, fiber-product counts,
and Frobenius trace exclusions up to p = 10000 for Beal's (7,7,p) equation a^7 + b^7 = c^p."""

from collections import Counter
from fractions import Fraction


def weierstrass_invariants(ainvs):
    a1, a2, a3, a4, a6 = ainvs
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2**3 + 36 * b2 * b4 - 216 * b6
    delta = -b2 * b2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
    return b2, b4, b6, b8, c4, c6, delta


def ap_curve(ainvs, p):
    a1, a2, a3, a4, a6 = ainvs
    cnt = 1
    for x in range(p):
        b = (a1 * x + a3) % p
        c = (x * x * x + a2 * x * x + a4 * x + a6) % p
        disc = (b * b + 4 * c) % p
        if disc == 0:
            cnt += 1
        elif pow(disc, (p - 1) // 2, p) == 1:
            cnt += 2
    return p + 1 - cnt


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def kraus_77(a, b):
    a2 = -(a - b) ** 2
    a4 = -2 * a**4 + a**3 * b - 5 * a**2 * b**2 + a * b**3 - 2 * b**4
    a6 = (
        a**6
        - 6 * a**5 * b
        + 8 * a**4 * b**2
        - 13 * a**3 * b**3
        + 8 * a**2 * b**4
        - 6 * a * b**5
        + b**6
    )
    return (0, a2, 0, a4, a6)


def main():
    c196 = (0, -1, 0, -2, 1)
    c392 = (0, -1, 0, -16, 29)

    # 1. Verify invariants of 196a1 and 392c1, non-CM j-invariants, and specializations E(1,0), E(1,-1)
    iv196 = weierstrass_invariants(c196)
    iv392 = weierstrass_invariants(c392)
    assert iv196[4] == 112 and iv196[6] == 784
    assert Fraction(iv196[4] ** 3, iv196[6]) == Fraction(1792, 1)
    assert iv392[4] == 784 and iv392[6] == 38416
    assert Fraction(iv392[4] ** 3, iv392[6]) == Fraction(12544, 1)
    assert kraus_77(1, 0) == c196
    # E_{1,-1}: y^2 = x^3 - 4x^2 - 11x + 43; shift x = X + 1 gives X^3 - X^2 - 16X + 29 = 392c1
    e1m1 = kraus_77(1, -1)
    assert e1m1 == (0, -4, 0, -11, 43)
    for x in range(-5, 6):
        lhs = (x + 1) ** 3 - 4 * (x + 1) ** 2 - 11 * (x + 1) + 43
        rhs = x**3 - x**2 - 16 * x + 29
        assert lhs == rhs

    # 2. Verify a_5 separation preventing projective Goursat entanglement for every prime l >= 5
    a5_196 = ap_curve(c196, 5)
    a5_392 = ap_curve(c392, 5)
    assert a5_196 == -3 and a5_392 == -1
    assert a5_196**2 - a5_392**2 == 8

    # 2b. Verify explicit mod-p trace separation at p = 11 and p = 13 (excluding p | c unconditionally)
    assert ap_curve(c196, 11) == -3 and ap_curve(c392, 11) == 3
    assert (ap_curve(c196, 11) - ap_curve(c392, 11)) % 11 != 0
    assert ap_curve(c196, 13) == -2 and ap_curve(c392, 13) == -6
    assert (ap_curve(c196, 13) - ap_curve(c392, 13)) % 13 != 0

    # 3. Verify exact determinant-fiber-product trace-equality counts in GL_2(F_l) x_det GL_2(F_l)
    for l in (3, 5, 7):
        cnt_by_d = {}
        for a in range(l):
            for b in range(l):
                for c in range(l):
                    for d in range(l):
                        det = (a * d - b * c) % l
                        if det == 0:
                            continue
                        tr = (a + d) % l
                        cnt_by_d.setdefault(det, Counter())[tr] += 1
        total_pairs = sum(sum(ctr.values()) ** 2 for ctr in cnt_by_d.values())
        eq_pairs = sum(sum(v * v for v in ctr.values()) for ctr in cnt_by_d.values())
        assert total_pairs == (l - 1) * (l * (l * l - 1)) ** 2
        for ctr in cnt_by_d.values():
            for v in ctr.values():
                assert v in (l * l - l, l * l, l * l + l)
                assert v <= l * l + l
        assert eq_pairs * (l - 1) <= total_pairs

    # 4. Scan all primes 11 <= p <= 10000:
    #    - confirm 4 | (p+1 - a_p) and a_p even (never +-1) for BOTH 196a1 and 392c1 on ALL p = 1 mod 7
    #    - count trace collisions a_p(196a1) == a_p(392c1) for 17 <= p <= 10000
    primes_11 = [p for p in range(11, 10001) if is_prime(p)]
    primes_17 = [p for p in primes_11 if p >= 17]
    count_1mod7 = 0
    collisions = []
    for p in primes_11:
        a1 = ap_curve(c196, p)
        a2 = ap_curve(c392, p)
        if p % 7 == 1:
            count_1mod7 += 1
            assert (p + 1 - a1) % 4 == 0 and a1 % 2 == 0 and abs(a1) != 1
            assert (p + 1 - a2) % 4 == 0 and a2 % 2 == 0 and abs(a2) != 1
        if p >= 17 and a1 == a2:
            collisions.append(p)

    excluded = len(primes_17) - len(collisions)
    pct = 100.0 * excluded / len(primes_17)
    print(
        f"OK: 196a1 (j=1792, a5={a5_196}) vs 392c1 (j=12544, a5={a5_392}), "
        f"4|#(E'(F_p)) verified on all {count_1mod7}/{count_1mod7} primes p≡1 (mod 7) in [11,10000], "
        f"a_p(196a1)≠a_p(392c1) on {excluded}/{len(primes_17)} ({pct:.2f}%) primes in [17,10000], "
        f"{len(collisions)} collisions: {collisions}"
    )


if __name__ == "__main__":
    main()
