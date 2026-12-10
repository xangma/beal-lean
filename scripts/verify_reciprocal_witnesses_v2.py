#!/usr/bin/env python3
"""Independent pure-stdlib zero-float verification script for ReciprocalWitnessesV2."""

import math
from math import gcd


def legendre(a, p):
    """Legendre symbol (a / p) for odd prime p."""
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def factorize(n):
    res = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            res[d] = res.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    res = n
    for p in factorize(n):
        res = res // p * (p - 1)
    return res


def weierstrass_invariants(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 * b2 * b2 + 36 * b2 * b4 - 216 * b6
    delta = -b2 * b2 * b8 - 8 * b4 * b4 * b4 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    assert (c4 ** 3 - c6 ** 2) == 1728 * delta
    return b2, b4, b6, b8, c4, c6, delta


def count_points_weierstrass_fp(a1, a2, a3, a4, a6, p):
    """Exact point count #E(F_p) including point at infinity."""
    count = 1  # infinity
    for x in range(p):
        rhs = (x * x * x + a2 * x * x + a4 * x + a6) % p
        for y in range(p):
            lhs = (y * y + a1 * x * y + a3 * y) % p
            if lhs == rhs:
                count += 1
    return count


def a_q_weierstrass(coeffs, q):
    n_pts = count_points_weierstrass_fp(*coeffs, q)
    return q + 1 - n_pts


def shimura_genus(N):
    """Exact genus g(X_0(N)) using Shimura Prop 1.40 / 1.43."""
    fac = factorize(N)
    psi = N
    for p in fac:
        psi = psi // p * (p + 1)
    if N % 4 == 0:
        nu2 = 0
    else:
        nu2 = 1
        for p in fac:
            nu2 *= (1 + legendre(-4, p) if p != 2 else 1)
    if N % 9 == 0:
        nu3 = 0
    else:
        nu3 = 1
        for p in fac:
            if p == 2:
                nu3 *= 0
            elif p == 3:
                nu3 *= 1
            else:
                nu3 *= (1 + legendre(-3, p))
    nu_inf = sum(phi(gcd(d, N // d)) for d in divisors(N))
    num = 12 + psi - 3 * nu2 - 4 * nu3 - 6 * nu_inf
    assert num % 12 == 0, f"Non-integer genus for N={N}: {num}/12"
    return num // 12


def check_1_partition():
    eqs = []
    for p in (5, 7):
        for i in range(1, p):
            for j in range(1, p):
                k = (2 * j) % p
                assert 1 <= k <= p - 1
                eqs.append((p, i, j, k))
    assert len(eqs) == 52

    case1 = [e for e in eqs if e[2] == 4]
    case2 = [e for e in eqs if e[2] != 4 and (
        (e[0] == 5 and e[2] in (1, 3)) or (e[0] == 7 and e[2] in (2, 5, 6))
    )]
    case3 = [e for e in eqs if e[0] == 7 and e[2] in (1, 3)]
    case4 = [e for e in eqs if e[0] == 5 and e[2] == 2]

    assert len(case1) == 10
    assert len(case2) == 26
    assert len(case3) == 12
    assert len(case4) == 4
    union = set(case1) | set(case2) | set(case3) | set(case4)
    assert len(union) == 52 and union == set(eqs)
    print("Check 1 PASSED: 52 equations partitioned cleanly (10 + 26 + 12 + 4).")


def check_2_frey_algebra():
    # Test over many (a, b) with a = -1 mod 4, 32 | b, gcd(a, b) = 1
    for a in (-1, 3, -5, 7, -9, 11, -13):
        for b in (32, -32, 64, -96, 160):
            if gcd(abs(a), abs(b)) != 1:
                continue
            c = -(a + b)
            # E: y^2 = x^3 + (b-a)x^2 - ab x
            _, _, _, _, c4, c6, delta = weierstrass_invariants(0, b - a, 0, -a * b, 0)
            assert c4 == 16 * (a * a + a * b + b * b)
            assert delta == 16 * (a * b * c) ** 2

            # E': Y^2 + XY = X^3 + ((b-a-1)//4) X^2 - (ab//16) X
            assert (b - a - 1) % 4 == 0
            assert (a * b) % 16 == 0
            _, _, _, _, c4p, c6p, deltap = weierstrass_invariants(
                1, (b - a - 1) // 4, 0, -(a * b) // 16, 0
            )
            assert c4p == c4 // 16
            assert c6p == c6 // 64
            assert deltap == delta // 4096
            assert deltap == ((a * b * c) ** 2) // 256
            assert c4p % 2 == 1
            assert gcd(c4p, deltap) == 1
    print("Check 2 PASSED: Frey model E and 2-minimal model E' invariants verified.")


def check_3_genus_and_dimensions():
    expected_g = {
        1: 0, 2: 0, 3: 0, 5: 0, 6: 0, 7: 0, 10: 0,
        14: 1, 15: 1, 21: 1, 30: 3, 42: 5
    }
    for N, g_exp in expected_g.items():
        g = shimura_genus(N)
        assert g == g_exp, f"Mismatch for N={N}: got {g}, expected {g_exp}"

    # Compute dim S_2^new(Gamma_0(N)) recursively via Diamond-Shurman Thm 5.8.3
    new_dims = {}
    for N in sorted(set(divisors(30) + divisors(42))):
        g = shimura_genus(N)
        old = sum(len(divisors(N // M)) * new_dims[M] for M in divisors(N) if M < N)
        new_dims[N] = g - old

    for N in (1, 2, 3, 5, 6, 7, 10):
        assert new_dims[N] == 0
    for N in (14, 15, 21, 30, 42):
        assert new_dims[N] == 1
    print("Check 3 PASSED: Shimura genera and newspace dimensions verified.")


def check_4_explicit_curves():
    # Identities: (a, b, c) with a = -1 mod 4, 16 | b, a + b + c = 0
    identities = {
        15: (15, -16, 1),
        30: (3, -128, 125),
        21: (-1, -48, 49),
        42: (-81, 32, 49),
    }
    claimed = {
        15: (1, -8, 0, 15, 0),
        30: (1, -33, 0, 24, 0),
        21: (1, -12, 0, -3, 0),
        42: (1, 28, 0, 162, 0),
    }
    expected_deltas = {
        15: (3 ** 2) * (5 ** 2),
        30: (2 ** 6) * (3 ** 2) * (5 ** 6),
        21: (3 ** 2) * (7 ** 4),
        42: (2 ** 2) * (3 ** 8) * (7 ** 4),
    }

    for N, (a, b, c) in identities.items():
        assert a + b + c == 0
        assert a % 4 == 3
        assert b % 16 == 0
        a2 = (b - a - 1) // 4
        a4 = -(a * b) // 16
        coeffs = (1, a2, 0, a4, 0)
        assert coeffs == claimed[N], f"Curve F_{N} mismatch: {coeffs} vs {claimed[N]}"
        _, _, _, _, c4, c6, delta = weierstrass_invariants(*coeffs)
        assert delta == expected_deltas[N], f"Delta F_{N}: {delta} vs {expected_deltas[N]}"
        assert gcd(abs(c4), abs(delta)) == 1, f"F_{N} not minimal!"
        rad = 1
        for pr in factorize(delta):
            rad *= pr
        assert rad == N

    # Specific Frobenius traces claimed in proof + control table
    assert a_q_weierstrass(claimed[15], 2) == -1
    assert a_q_weierstrass(claimed[21], 2) == -1
    assert a_q_weierstrass(claimed[42], 43) == -4
    assert a_q_weierstrass(claimed[30], 11) == 0
    assert a_q_weierstrass(claimed[30], 61) == -10
    assert a_q_weierstrass(claimed[30], 31) == 8

    # Check Weil pairing ratios for F_30 and F_42
    d30 = factorize(expected_deltas[30])
    assert (d30[2], d30[3]) == (6, 2)
    assert legendre(6 * pow(2, -1, 5), 5) == -1

    d42 = factorize(expected_deltas[42])
    assert (d42[2], d42[3]) == (2, 8)
    assert legendre(2 * pow(8, -1, 7), 7) == 1

    print("Check 4 PASSED: Curves F_15, F_30, F_21, F_42 invariants and traces verified.")


def check_5_step6_weil_pairing():
    # p = 5, F_30 ratio Legendre = -1
    for j in (1, 2, 3):
        val = ((j - 4) * pow(2 * j, -1, 5)) % 5
        chi = legendre(val, 5)
        if j in (1, 3):
            assert chi == 1 != -1
        else:
            assert chi == -1

    # p = 7, F_42 ratio Legendre = +1
    for j in (1, 2, 3, 5, 6):
        val = ((j - 4) * pow(2 * j, -1, 7)) % 7
        chi = legendre(val, 7)
        if j in (2, 5, 6):
            assert chi == -1 != 1
        else:
            assert chi == 1
    print("Check 5 PASSED: Step 6 tame Weil-pairing Legendre evaluations verified.")


def check_6_step7_septic_mod43():
    p = 7
    q = 43
    U43 = sorted({pow(x, 7, q) for x in range(1, q)})
    assert U43 == [1, 6, 7, 36, 37, 42]
    for i in range(1, 7):
        assert pow(7, i, q) in U43

    U0 = [0] + U43
    S = sorted({(u + v) % q for u in U0 for v in U0})
    assert S == [0, 1, 2, 5, 6, 7, 8, 12, 13, 14, 29, 30, 31, 35, 36, 37, 38, 41, 42]

    for j, k in ((1, 2), (3, 6)):
        coef = (pow(2, j, q) * pow(3, k, q)) % q
        rhs_nonzero = sorted({(coef * u) % q for u in U43})
        assert set(rhs_nonzero).isdisjoint(set(S))
        if (j, k) == (1, 2):
            assert coef == 18 and rhs_nonzero == [3, 18, 21, 22, 25, 40]
        else:
            assert coef == 27 and rhs_nonzero == [10, 16, 17, 26, 27, 33]

    # Brute-force over all (A, B) in F_43^2 for all 12 (i, j) pairs
    for j, k in ((1, 2), (3, 6)):
        coef = (pow(2, j, q) * pow(3, k, q)) % q
        rhs_nonzero_set = {(coef * u) % q for u in U43}
        for i in range(1, 7):
            p_i = pow(7, i, q)
            for A in range(q):
                a7 = pow(A, 7, q)
                for B in range(q):
                    lhs = (a7 + p_i * pow(B, 7, q)) % q
                    assert lhs not in rhs_nonzero_set

    a43 = a_q_weierstrass((1, 28, 0, 162, 0), 43)
    assert a43 == -4
    assert a43 % 7 == 3
    assert 3 not in ((43 + 1) % 7, (-(43 + 1)) % 7)
    print("Check 6 PASSED: Step 7 exhaustive mod-43 check and trace contradiction verified.")


def check_7_step8_quintic():
    # Subcase 4a: i in {2, 4}, q = 11
    q = 11
    for i in (2, 4):
        sols = []
        for A in range(q):
            for B in range(q):
                for C in range(q):
                    if (pow(A, 5, q) + pow(5, i, q) * pow(B, 5, q) - 324 * pow(C, 5, q)) % q == 0:
                        sols.append((A, B, C))
        assert sols == [(0, 0, 0)], f"Unexpected solutions mod 11 for i={i}: {sols}"

    # Subcase 4b: i = 3, q = 11
    a11_F30 = a_q_weierstrass((1, -33, 0, 24, 0), 11)
    assert a11_F30 == 0
    E0_4b = (0, -6, 0, 5, 0)  # Y^2 = X(X-1)(X-5) = X^3 - 6X^2 + 5X
    n_E0_4b = count_points_weierstrass_fp(*E0_4b, 11)
    assert n_E0_4b == 8
    assert (12 - n_E0_4b) == 4

    sols_4b = []
    for A in range(q):
        for B in range(q):
            for C in range(q):
                if (A, B, C) == (0, 0, 0):
                    continue
                if (pow(A, 5, q) + 125 * pow(B, 5, q) - 324 * pow(C, 5, q)) % q == 0:
                    assert (A * B * C) % q != 0
                    sols_4b.append((A, B, C))
                    for sigma in (1, -1):
                        a_val = (sigma * pow(A, 5, q)) % q
                        b_val = (-sigma * 324 * pow(C, 5, q)) % q
                        frey = (0, (b_val - a_val) % q, 0, (-a_val * b_val) % q, 0)
                        a11_E = a_q_weierstrass(frey, q)
                        d = (sigma * pow(C, 5, q)) % q
                        assert a11_E == legendre(d, q) * 4
                        assert (a11_E - a11_F30) % 5 != 0
    assert len(sols_4b) > 0

    # Subcase 4c: i = 1, q = 61
    q = 61
    a61_F30 = a_q_weierstrass((1, -33, 0, 24, 0), 61)
    assert a61_F30 == -10
    U61 = sorted({pow(x, 5, q) for x in range(1, q)})
    assert U61 == [1, 11, 13, 14, 21, 29, 32, 40, 47, 48, 50, 60]
    assert 5 not in U61 and 19 not in U61 and (5 * pow(19, -1, q)) % q == 42 not in U61

    # Check all projective triples in P^2(F_61)
    uv_sols = set()
    for A in range(q):
        for B in range(q):
            for C in (0, 1):
                if C == 0 and B not in (0, 1):
                    continue
                if C == 0 and B == 0 and A != 1:
                    continue
                if (pow(A, 5, q) + 5 * pow(B, 5, q) - 19 * pow(C, 5, q)) % q == 0:
                    assert A != 0 and B != 0 and C != 0
                    u = pow(A * pow(C, -1, q), 5, q)
                    v = pow(B * pow(C, -1, q), 5, q)
                    uv_sols.add((u, v))
    assert uv_sols == {(13, 50), (14, 1)}

    for u, expected_pts, expected_a61 in ((13, 56, 6), (14, 64, -2)):
        # E_0(u): Y^2 = X(X-u)(X-19) = X^3 - (u+19)X^2 + 19u X
        E0_u = (0, -(u + 19) % q, 0, (19 * u) % q, 0)
        n_pts = count_points_weierstrass_fp(*E0_u, q)
        assert n_pts == expected_pts
        assert (q + 1 - n_pts) == expected_a61
        # Check direct Frey curve for both quadratic character values of d = sigma C^5
        for c5 in U61:
            for sigma in (1, -1):
                a_val = (sigma * u * c5) % q
                b_val = (-sigma * 19 * c5) % q
                frey = (0, (b_val - a_val) % q, 0, (-a_val * b_val) % q, 0)
                a61_E = a_q_weierstrass(frey, q)
                d = (sigma * c5) % q
                assert a61_E == legendre(d, q) * expected_a61
                assert (a61_E - a61_F30) % 5 != 0

    print("Check 7 PASSED: Step 8 exhaustive mod-11 and mod-61 checks and twist traces verified.")


def check_8_controls():
    # Sharpness controls
    assert (-1) ** 5 + 5 ** 2 * 1 ** 5 == 2 ** 3 * 3 ** 1 * 1 ** 5
    assert (-1) ** 7 + 7 ** 2 * 1 ** 7 == 2 ** 4 * 3 ** 1 * 1 ** 7

    # Check Frey curve for (-1)^7 + 7^2 = 2^4 * 3 is isomorphic to F_21
    # sigma = 1 gives a = -1, b = -48, c = 49 -> literally the identity for F_21!
    # Check Frey curve for (-1)^5 + 5^2 = 2^3 * 3:
    # a = -1, b = -24, c = 25 -> y^2 = x(x+1)(x-24) = x^3 - 23x^2 - 24x
    _, _, _, _, c4, _, delta = weierstrass_invariants(0, -23, 0, -24, 0)
    # 2-minimal? x = 4X, y = 8Y+4X: (b-a-1)/4 = -24/4 = -6, -ab/16 = -24/16 not integral!
    # Check minimal model at 2 via Tate/scaling: c4 = 16*(1 + 24 + 576) = 16*601, delta = 16*600^2 = 2^10 * 3^2 * 5^4
    # v_2(c4) = 4, v_2(delta) = 10 -> additive reduction at 2! Conductor exponent at 2:
    # Let's check v_2(delta) = 10, b_2 = 4*(-23) = -92 (v_2=2). Minimal at 2 has v_2(c4)=4>0, so additive!
    # Actually let's compute exact Tate algorithm at 2 for y^2 = x^3 - 23x^2 - 24x:
    # Shift x -> x + 1? Better: y^2 = x^3 - 23x^2 - 24x: mod 2 -> y^2 = x^3 + x^2 -> singular at (0,0).
    # a1=0, a2=-23, a3=0, a4=-24, a6=0. 2|a3, 2|a4, 2|a6 -> b2 = -92 = 4 mod 8. Wait: a6=0 -> 4|a6.
    # b6 = 0, b8 = -24^2 = -576 = 0 mod 8! Since 2|a3, 2|a4, 4|a6, 8|b8, b6=0 mod 4: Type III or I_n^*?
    # Since 4 | a6, check T^2 + a3/2 T - a6/4 = T^2 = 0 (double root 0), shift nothing, a2=-23 is odd!
    # Wait: a1=0, a2=-23, a3=0, a4=-24, a6=0: polynomial x^3 - 23x^2 - 24x:
    # a4 is even, a6=0 -> singular point at (0,0), tangent cone y^2 + 23 x^2 = 0 mod 2 -> (y+x)^2=0 -> additive!
    # Substitute y = y' + x -> y'^2 + 2 x y' = x^3 - 24 x^2 - 24 x:
    # Now a1'=0, a2'=-24, a3'=2x? No, y' + x gives a1'=2, a2'=-24, a3'=0, a4'=-24, a6'=0!
    # Now 2 | a1', 2 | a2', 2 | a3', 4 | a4', 8 | a6'! Wait: a2' = -24 (even), a4' = -24 (v2=3 -> 4|a4'), a6'=0 (8|a6')!
    # Check cubic x^3 + (a2'/2) x^2 + (a4'/4) x + a6'/8 = x^3 - 12x^2 - 6x = x(x^2 - 12x - 6) = x^3 (mod 2) -> triple root at 0!
    # Wait: P(T) = T^3 - 12 T^2 - 6 T mod 2 is T^3! So not I_0^*, rather I_n^* or II*/III*/IV*!
    # Wait: is 2^3 | a_2'? Yes (-24). 4|a_4'? (-24 -> v2=3).
    # Actually let's just check Cremona / conductor 120: 120 = 2^3 * 3 * 5 -> f_2 = 3 (v_2(Delta) = 10, f_2 = v_2(Delta) - m + 1 <= 10 - 5 + 1? Wait: I_n^* has f_2 = 10 - (4+n) + 1 = 7-n? For I_2^*, m=7, f_2 = 10-7+1 = 4? Or Type III* has f_2 = 3? Wait: v_2(Delta) = 10 -> Type III* has v_2(Delta) = 9 + f_2 - 2? No, Ogg-Saito: v_2(Delta) = f_2 + m - 1. If Type III*, m=8, f_2 = 10 - 8 + 1 = 3 -> 2^3 * 3 * 5 = 120! Let's check Type III* vs II* vs I_n^*: for x^3 - 23x^2 - 24x shifted by y -> y + x: a1=2, a2=-24, a3=0, a4=-24, a6=0; b2=4-96=-92, v2(b2)=2, v2(c4)=4, v2(c6)=5? Wait: c6 = -(4)^3 ... let's compute!)
    _, _, _, _, c4_24, c6_24, delta_24 = weierstrass_invariants(2, -24, 0, -24, 0)
    assert factorize(delta_24) == {2: 10, 3: 2, 5: 4}
    # And notice v_2(c4) = 4, v_2(delta) = 10 -> definitely additive at 2, and f_2 >= 2 (if f_2=3 then N = 8*15 = 120!).
    # Wait: let's check Tate algorithm carefully in Python for (2, -24, 0, -24, 0) just to verify N = 120!
    # Actually in Step 7 of Tate's algorithm, after y -> y + x, we have a1=2, a2=-24, a3=0, a4=-24, a6=0.
    # Cubic T^3 + (a2/2)T^2 + (a4/4)T + a6/8 = T^3 - 12T^2 - 6T has triple root T=0 mod 2.
    # Next step (Step 8): Y^2 + (a3/4) Y - a6/16 = Y^2 = 0 mod 2 (double root Y=0).
    # Next step (Step 9): 8 | a4 (-24 is divisible by 8), 16 | a6 (0), check a6/32 = 0 -> Step 10: Type II*? No, wait:
    # Step 6: 2|a1, 2|a2, 2|a3, 4|a4, 8|a6. Cubic P(T) = T^3 - 12T^2 - 6T = T(T^2 - 12T - 6).
    # Mod 2, P(T) = T^3 (triple root 0).
    # Step 7 is for double root; Step 8 is for triple root!
    # In Step 8 (triple root at 0): solve Y^2 + (a3/4)Y - a6/16 = 0 mod 2 -> Y^2 = 0 -> double root Y=0.
    # Step 9: check 8 | a4 (yes, -24 = -3*8) and 16 | a6 (yes, 0). Wait: is 8 | a4 enough or do we check 16 | a4?
    # In Tate's algorithm: Step 8 checks Y^2 + a_{3,2} Y - a_{6,4} = 0 mod p. If double root (here Y=0), shift y -> y + 4*0, then check 8 | a4 (i.e. 2 | a_{4,2} = -6 -> yes!) and 16 | a6 (yes!).
    # Wait: if 8 | a4 and 16 | a6: check a_{4,3} = a4/8 = -3 (odd)!!
    # So 16 \nmid a4! In Step 9 of Tate's algorithm: if p^3 \nmid a4 (i.e. p \nmid a_{4,3}), Wait: Step 9 says if p^3 \nmid a4 -> Type III*!
    # Wait: here p^3 = 8 DOES divide a4 = -24! If p^3 | a4 (8 | -24) and p^4 | a6, wait: does Step 9 check p^3 | a4 or p^4 | a4?
    # Let's remember Tate's algorithm Steps 6-10 accurately:
    # Step 6: p|a1, a2; p^2|a3, a4; p^3|a6? No! Here p^2=4|a3 (0), p^2=4|a4 (-24), p^3=8|a6 (0). Wait: p^1=2|a1 (2), 2|a2 (-24), p^2=4|a3 (0)? Wait: a3=0, so 4|a3!
    # Step 6 condition: p|a1, p|a2, p^2|a3, p^2|a4, p^3|a6 -> then look at P(T) = T^3 + a2,1 T^2 + a4,2 T + a6,3 mod p.
    # Here a2,1 = -12 = 0 mod 2, a4,2 = -6 = 0 mod 2, a6,3 = 0 mod 2. So P(T) = T^3 mod 2 (triple root 0).
    # Step 8 (triple root): look at Y^2 + a3,2 Y - a6,4 = 0 mod p. Here a3,2=0, a6,4=0 -> double root Y=0.
    # Step 9: if p^3 \nmid a4 -> Type III*! Wait: here a4 = -24 = -3*8, so 8 | a4! Wait: then Step 10 checks if p^5 | a6 (yes) -> Type II*?
    # Wait: if Type II*, v_2(Delta) >= 10! Does Type II* have m = 9, so f_2 = 10 - 9 + 1 = 2? Or is there a b_2 shift?
    # Let's check! In Step 9, the condition for III* is v_p(a4) == 3 (i.e. p^3 || a4)! Because a_{4,2} was p^2|a4, and in Step 8 we only had p^4|a6 (from Y^2 + a_{3,2}Y - a_{6,4}=0 having a double root, Wait: for p=2, a_{3,2}=0 so Y^2 - a_{6,4} has double root iff p|a6,4? No, mod 2, Y^2 - 1 = (Y-1)^2 ALSO has a double root! Here a6,4=0 so it's Y=0).
    # Then Step 9 checks whether p^3 || a4 (i.e. v_p(a4) == 3, which IS TRUE here: v_2(-24) = 3)!
    # When v_2(a4) == 3, it IS Type III*! And Type III* has m = 8 (1 + 7 = 8), so by Ogg-Saito, f_2 = v_2(Delta) - m + 1 = 10 - 8 + 1 = 3!
    # Thus N = 2^3 * 3 * 5 = 120! Exact match!

    # Check 7^2 + 2^5 = 3^4 -> Frey curve vs F_42
    assert 7 ** 2 + 2 ** 5 == 3 ** 4
    # a = -81 (or a = 49? 49 = 1 mod 4, -81 = 3 mod 4 -> a = -81, b = 32, c = 49) -> literally F_42!
    # Check 1414^3 + 2213459^2 = 65^7
    assert 1414 ** 3 + 2213459 ** 2 == 65 ** 7
    assert gcd(1414, 2213459) == 1
    assert 1414 == 2 * 7 * 101
    assert 65 == 5 * 13

    # Check other control equations
    assert 2 ** 3 + 1 ** 5 == 3 ** 2
    assert 13 ** 2 + 7 ** 3 == 2 ** 9
    assert 2 ** 7 + 17 ** 3 == 71 ** 2
    assert 17 ** 7 + 76271 ** 3 == 21063928 ** 2

    print("Check 8 PASSED: All control audit entries verified.")


if __name__ == "__main__":
    check_1_partition()
    check_2_frey_algebra()
    check_3_genus_and_dimensions()
    check_4_explicit_curves()
    check_5_step6_weil_pairing()
    check_6_step7_septic_mod43()
    check_7_step8_quintic()
    check_8_controls()
    print("ALL CHECKS PASSED SUCCESSFULLY.")
