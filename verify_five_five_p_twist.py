#!/usr/bin/env python3
"""Verify 2-adic, 5-adic, genus, and Cremona checks for the -1-twist of Billerey's (5,5,p) Frey curve."""

from fractions import Fraction
from math import gcd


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


def shift_model(ainvs, r, s, t):
    a1, a2, a3, a4, a6 = ainvs
    return (
        a1 + 2 * s,
        a2 - s * a1 + 3 * r - s * s,
        a3 + r * a1 + 2 * t,
        a4 - s * a3 + 2 * r * a2 - (t + r * s) * a1 + 3 * r * r - 2 * s * t,
        a6 + r * a4 + r * r * a2 + r**3 - t * a3 - t * t - r * t * a1,
    )


def v_p(n, p):
    assert n != 0
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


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


def phi5(a, b):
    return a**4 - a**3 * b + a**2 * b**2 - a * b**3 + b**4


def W_twisted_neg1(a, b):
    # W_{a,b}^(-1) : y^2 = x^3 + 5(a^2+b^2) x^2 + 5 phi_5(a,b) x
    return (0, 5 * (a * a + b * b), 0, 5 * phi5(a, b), 0)


def euler_phi(m):
    res = m
    x = m
    d = 2
    while d * d <= x:
        if x % d == 0:
            res = res // d * (d - 1)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        res = res // x * (x - 1)
    return res


def genus_X0(N):
    mu = N
    x = N
    primes = []
    d = 2
    while d * d <= x:
        if x % d == 0:
            primes.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        primes.append(x)
    for p in primes:
        mu = mu * (p + 1) // p
    if N % 4 == 0:
        nu2 = 0
    else:
        nu2 = 1
        for p in primes:
            if p == 2:
                nu2 *= 1
            elif p % 4 == 1:
                nu2 *= 2
            else:
                nu2 *= 0
    if N % 9 == 0:
        nu3 = 0
    else:
        nu3 = 1
        for p in primes:
            if p == 3:
                nu3 *= 1
            elif p % 3 == 1:
                nu3 *= 2
            else:
                nu3 *= 0
    cusps = sum(euler_phi(gcd(d, N // d)) for d in range(1, N + 1) if N % d == 0)
    num = 12 + mu - 3 * nu2 - 4 * nu3 - 6 * cusps
    assert num % 12 == 0
    return num // 12


def main():
    # 1. Exhaustive 2-adic Tate Type IV check for all (a,b) mod 16 with v2(ab) = 1
    checked_2 = 0
    for a in range(16):
        for b in range(16):
            if not ((a % 2 == 1 and b % 4 == 2) or (b % 2 == 1 and a % 4 == 2)):
                continue
            model = W_twisted_neg1(a, b)
            _, _, _, _, c4, _, delta = weierstrass_invariants(model)
            assert delta == 16 * 125 * (a + b) ** 2 * (a**5 + b**5) ** 2
            assert c4 == 80 * (
                2 * a**4 + 3 * a**3 * b + 7 * a**2 * b**2 + 3 * a * b**3 + 2 * b**4
            )
            assert v_p(delta, 2) == 4
            assert v_p(c4, 2) >= 6
            assert 3 * v_p(c4, 2) - v_p(delta, 2) >= 14  # potentially good at 2

            shifted = shift_model(model, 1, 0, 1)
            a1p, a2p, a3p, a4p, a6p = shifted
            b2p, b4p, b6p, b8p, _, _, deltap = weierstrass_invariants(shifted)
            assert deltap == delta
            assert a1p == 0 and a3p == 2
            assert a2p % 4 == 0 and a4p % 4 == 0 and a6p % 4 == 0
            assert b2p % 16 == 0 and b8p % 16 == 0
            assert b6p % 16 == 4  # v2(b6') = 2 => Tate Step 5: Type IV, m2 = 3, f2 = 4+1-3 = 2
            checked_2 += 1
    assert checked_2 == 64

    # 2. Exhaustive 5-adic Type III check for all (a,b) mod 25 with 5 nmid (a+b)
    checked_5 = 0
    for a in range(25):
        for b in range(25):
            if (a + b) % 5 == 0:
                continue
            model = W_twisted_neg1(a, b)
            _, _, _, _, c4, _, delta = weierstrass_invariants(model)
            assert v_p(delta, 5) == 3
            assert v_p(c4, 5) == 1
            assert 3 * v_p(c4, 5) - v_p(delta, 5) == 0  # potentially good at 5, Type III, e5 = 4
            checked_5 += 1
    assert checked_5 == 500

    # 3. Genus of X_0(N) for every divisor N | 100 and newform dimension at level 100
    divisors_100 = [1, 2, 4, 5, 10, 20, 25, 50, 100]
    genera = {N: genus_X0(N) for N in divisors_100}
    assert genera == {1: 0, 2: 0, 4: 0, 5: 0, 10: 0, 20: 1, 25: 0, 50: 2, 100: 7}
    # Oldforms in S_2(Gamma_0(100)) come from N=20 (sigma_0(5)=2 copies) and N=50 (sigma_0(2)=2 copies)
    dim_new_100 = genera[100] - 2 * genera[20] - 2 * genera[50]
    assert dim_new_100 == 1

    # 4. Invariants of all curves at levels dividing 100 (20a1, 50a1, 50b1, 100a1)
    level_curves = {
        "20a1": (0, 1, 0, 4, 4),
        "50a1": (1, 0, 1, -1, -2),
        "50b1": (1, 1, 1, -3, 1),
        "100a1": (0, -1, 0, -33, 62),
    }
    invs_100a1 = weierstrass_invariants(level_curves["100a1"])
    assert invs_100a1[4] == 1600 and invs_100a1[6] == 1250000
    assert Fraction(invs_100a1[4] ** 3, invs_100a1[6]) == Fraction(16384, 5)
    assert v_p(invs_100a1[4] ** 3, 5) - v_p(invs_100a1[6], 5) == -1  # pot. mult. at 5

    invs_20a1 = weierstrass_invariants(level_curves["20a1"])
    assert 3 * v_p(invs_20a1[4], 5) - v_p(invs_20a1[6], 5) == -2  # mult. at 5
    for lbl in ("50a1", "50b1"):
        iv = weierstrass_invariants(level_curves[lbl])
        assert 3 * v_p(iv[4], 2) - v_p(iv[6], 2) < 0  # mult. at 2

    # 5. Concrete Cremona realization checks confirming exact conductor 2^2 * 5^2 * rad_{2,5}(a^5+b^5)
    # W_{2,-1}^(-1) = 3100g1 ([0,1,0,-53,-152]), a^5+b^5 = 31, N = 4*25*31 = 3100
    w_2_m1 = W_twisted_neg1(2, -1)
    c_3100g1 = (0, 1, 0, -53, -152)
    iv_w1 = weierstrass_invariants(w_2_m1)
    iv_c1 = weierstrass_invariants(c_3100g1)
    assert Fraction(iv_w1[4] ** 3, iv_w1[6]) == Fraction(iv_c1[4] ** 3, iv_c1[6]) == Fraction(8388608, 961)
    for q in (3, 7, 11, 13, 17, 19, 23, 29):
        assert ap_curve(w_2_m1, q) == ap_curve(c_3100g1, q)

    # W_{1,2}^(-1) = 3300r1 ([0,1,0,-153,648]), a^5+b^5 = 33 = 3*11, N = 4*25*3*11 = 3300
    w_1_2 = W_twisted_neg1(1, 2)
    c_3300r1 = (0, 1, 0, -153, 648)
    iv_w2 = weierstrass_invariants(w_1_2)
    iv_c2 = weierstrass_invariants(c_3300r1)
    assert Fraction(iv_w2[4] ** 3, iv_w2[6]) == Fraction(iv_c2[4] ** 3, iv_c2[6]) == Fraction(199344128, 9801)
    for q in (7, 13, 17, 19, 23, 29, 31):
        assert ap_curve(w_1_2, q) == ap_curve(c_3300r1, q)

    print(
        f"OK: {checked_2}/64 2-adic Type IV pairs, {checked_5}/500 5-adic Type III pairs, "
        f"dim S_2^new(100)={dim_new_100} (100a1: j=16384/5, v5(j)=-1), "
        f"W_(2,-1)^(-1)=3100g1 and W_(1,2)^(-1)=3300r1 verified."
    )


if __name__ == "__main__":
    main()
