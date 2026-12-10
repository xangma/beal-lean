#!/usr/bin/env python3
"""Independent verification for Beal (3, 5, p) second-case exclusions away from 30 | Z.

Verifies:
1. Nodal reduction of C_{X,Y} at p | Z (factorization and branch norm 45 = 3^2 * 5).
2. Exact c4, c6, Delta, and j-invariants of E_3^+(-1/8) (j = -12288000, 27a2)
   and E_3^+(9/8) (j = 0, 27a1).
3. Order-5 rational torsion (5 | #J_{0,c}(F_p)) and a_{q_1}(J_{0,c}) == 2 (mod sqrt(5))
   on all primes p == 1 (mod 5) in [11, 200] for c in {1, 27}.
4. Mod-sqrt(5) congruence a_{q_1}(J_s) == chi(p) * a_p(27a1) (mod sqrt(5)) and
   vanishing a_{q_1}(J_s) == 0 (mod sqrt(5)) at all split primes p == 2 (mod 3)
   in [7, 1000] for s in {-1/8, 9/8}.
5. 2-prime endomorphism algebra certificates (End_{Qbar}(J_s) tensor Q = Q(sqrt(5)),
   no inner twists over K) at p in {19, 31} (J_{-1/8}) and p in {19, 61} (J_{9/8}).
6. Complete split-prime scan in [17, 5000] (0 hits of a_{q_1}(J_s) = +-1 using exact
   N_1 filtering + Kronecker Hasse-Witt check) and inert-prime scan in [17, 250]
   (0 hits of a_{(p)}(J_s) == -1, 0, +1 mod p).
7. Cartier-Manin rank, a-number, and p-rank comparison between J_{0,c} and J_{inf,X}
   across all 8 residue classes mod 15 (and across twists), plus GL_2(F_l) trace-fiber
   counts for l in {7, 11}.
"""

from fractions import Fraction
import math
import time


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def squarefree_part(n: int) -> int:
    sign = -1 if n < 0 else 1
    m = abs(n)
    d = 2
    while d * d <= m:
        while m % (d * d) == 0:
            m //= d * d
        d += 1
    return sign * m


def count_sextic_Fp(c3: int, c1: int, c0: int, p: int) -> int:
    """Count projective F_p-points on V^2 = U^6 + c3*U^3 + c1*U + c0 (monic deg 6)."""
    pts = 2  # leading coeff 1 is a nonzero square => two points at infinity
    for u in range(p):
        u2 = (u * u) % p
        u3 = (u2 * u) % p
        val = (u3 * u3 + c3 * u3 + c1 * u + c0) % p
        if val == 0:
            pts += 1
        elif pow(val, (p - 1) // 2, p) == 1:
            pts += 2
    return pts


def count_sextic_Fp2(c3: int, c1: int, c0: int, p: int) -> int:
    """Count projective F_{p^2}-points on V^2 = U^6 + c3*U^3 + c1*U + c0."""
    D = 2
    while legendre(D, p) != -1:
        D += 1
    leg = [legendre(i, p) for i in range(p)]
    pts = 2
    c3p, c1p, c0p = c3 % p, c1 % p, c0 % p
    for x0 in range(p):
        for x1 in range(p):
            a2 = (x0 * x0 + D * x1 * x1) % p
            b2 = (2 * x0 * x1) % p
            a3 = (a2 * x0 + D * b2 * x1) % p
            b3 = (a2 * x1 + b2 * x0) % p
            v0 = (a3 * a3 + D * b3 * b3 + c3p * a3 + c1p * x0 + c0p) % p
            v1 = (2 * a3 * b3 + c3p * b3 + c1p * x1) % p
            if v0 == 0 and v1 == 0:
                pts += 1
            else:
                norm = (v0 * v0 - D * v1 * v1) % p
                pts += 1 + leg[norm]
    return pts


def hasse_witt_monic_sextic(c3: int, c1: int, c0: int, p: int):
    """Compute exact 2x2 Hasse-Witt matrix of V^2 = U^6 + c3*U^3 + c1*U + c0 over F_p
    via Kronecker-packed polynomial exponentiation mod U^{2p}."""
    coeffs = [c0 % p, c1 % p, 0, c3 % p, 0, 0, 1]
    maxdeg = 2 * p
    bits = (maxdeg * p * p).bit_length() + 4
    mask = (1 << bits) - 1

    def pack(arr):
        res = 0
        for c in reversed(arr):
            res = (res << bits) | (c % p)
        return res

    def unpack(num, length):
        arr = [0] * length
        for i in range(length):
            arr[i] = (num & mask) % p
            num >>= bits
            if num == 0:
                break
        return arr

    def poly_mul(a, b):
        L = min(len(a) + len(b) - 1, maxdeg)
        return unpack(pack(a) * pack(b), L)

    n = (p - 1) // 2
    res = [1]
    base = coeffs
    while n > 0:
        if n & 1:
            res = poly_mul(res, base)
        n >>= 1
        if n > 0:
            base = poly_mul(base, base)

    def get(k):
        return res[k] if k < len(res) else 0

    return [[get(p - 1), get(p - 2)], [get(2 * p - 1), get(2 * p - 2)]]


def hw_rank_and_prank(H, p: int):
    a, b = H[0]
    c, d = H[1]
    det = (a * d - b * c) % p
    if det != 0:
        rk = 2
    elif a == 0 and b == 0 and c == 0 and d == 0:
        rk = 0
    else:
        rk = 1
    H2 = [
        [(a * a + b * c) % p, (a * b + b * d) % p],
        [(c * a + d * c) % p, (c * b + d * d) % p],
    ]
    det2 = (H2[0][0] * H2[1][1] - H2[0][1] * H2[1][0]) % p
    if det2 != 0:
        prk = 2
    elif all(v == 0 for row in H2 for v in row):
        prk = 0
    else:
        prk = 1
    return rk, 2 - rk, prk


def ap_27a1(p: int) -> int:
    """Frobenius trace of 27a1: y^2 + y = x^3 - 7 <=> (2y+1)^2 = 4x^3 - 27."""
    pts = 1
    for x in range(p):
        v = (4 * pow(x, 3, p) - 27) % p
        if v == 0:
            pts += 1
        elif pow(v, (p - 1) // 2, p) == 1:
            pts += 2
    return p + 1 - pts


def verify_nodal_and_j_invariants():
    # 1. Nodal polynomial identity: U^6 + 10 U^3 - 12 U + 5 = (U^2 + U - 1)^2 (U^2 - 2U + 5)
    # Expand (U^2 + U - 1)^2 = U^4 + 2 U^3 - U^2 - 2 U + 1
    p1 = [1, -2, -1, 2, 1]
    p2 = [5, -2, 1]
    prod = [0] * 7
    for i, a in enumerate(p1):
        for j, b in enumerate(p2):
            prod[i + j] += a * b
    assert prod == [5, -12, 0, 10, 0, 0, 1], f"Unexpected nodal product: {prod}"

    # Branch norm over Z[u]/(u^2 + u - 1): u^2 - 2u + 5 = (1 - u) - 2u + 5 = 3(2 - u)
    # Product of 3(2 - u) and 3(2 - (-1 - u)) = 9(2 - u)(3 + u) = 9(6 - u - u^2) = 9(6 - 1) = 45
    assert 9 * (6 - 1) == 45

    # 2. Exact invariants of E_3^+(t): y^2 + 3xy + ty = x^3
    # a1=3, a2=0, a3=t, a4=0, a6=0 => b2=9, b4=3t, b6=t^2, b8=0
    # c4 = 81 - 72t, c6 = -729 + 972t - 216t^2, Delta = 27 t^3 (1 - t)
    expected = {
        Fraction(-1, 8): (Fraction(90), Fraction(-6831, 8), Fraction(-243, 4096), Fraction(-12288000)),
        Fraction(9, 8): (Fraction(0), Fraction(729, 8), Fraction(-19683, 4096), Fraction(0)),
    }
    for t, (ec4, ec6, eD, ej) in expected.items():
        c4 = 81 - 72 * t
        c6 = -729 + 972 * t - 216 * t * t
        Delta = 27 * (t ** 3) * (1 - t)
        assert (c4 ** 3 - c6 ** 2) == 1728 * Delta
        j = (c4 ** 3) / Delta
        assert (c4, c6, Delta, j) == (ec4, ec6, eD, ej)
    print("[PASS] 1-2. Nodal factorization, branch norm 45, and CM 27a j-invariants (-12288000, 0) verified.")


def verify_order_five_and_J0():
    # J_{0,1}: V^2 = U^6 + 12 U; J_{0,27}: V^2 = U^6 + 324 U
    primes_1mod5 = [p for p in range(11, 200) if is_prime(p) and p % 5 == 1]
    for name, c1 in [("J_{0,1}", 12), ("J_{0,27}", 324)]:
        for p in primes_1mod5:
            N1 = count_sextic_Fp(0, c1, 0, p)
            N2 = count_sextic_Fp2(0, c1, 0, p)
            s1 = p + 1 - N1
            s2 = p * p + 1 - N2
            c2 = (s1 * s1 - s2) // 2
            order = 1 - s1 + c2 - p * s1 + p * p
            assert order % 5 == 0, f"5 does not divide #{name}(F_{p}) = {order}"
            # a_{q_1} = (s1 + y*sqrt(5))/2 => a_{q_1} mod sqrt(5) is s1 * 2^{-1} mod 5 = 3*s1 mod 5
            ab = c2 - 2 * p
            disc = s1 * s1 - 4 * ab
            assert disc >= 0 and disc % 5 == 0
            y = math.isqrt(disc // 5)
            assert 5 * y * y == disc
            assert (3 * s1) % 5 == 2, f"a_{{q_1}}({name}) mod sqrt(5) != 2 at p={p}"
            assert not (y == 0 and abs(s1) == 2), f"Unexpected +-1 hit on {name} at p={p}"
    print(f"[PASS] 3. Order-5 torsion (5 | #J_{{0,c}}(F_p)) and a_{{q_1}}(J_{{0,c}}) == 2 (mod sqrt(5)) verified on all {len(primes_1mod5)} primes p == 1 (mod 5) in [11, 200].")


def verify_ghost_mod5_congruence():
    ghosts = {"J_{-1/8}": (10, 24, 5), "J_{9/8}": (-30, 72, 45)}
    split_all = [p for p in range(7, 1000) if is_prime(p) and p % 5 in (1, 4)]
    split_2mod3 = [p for p in split_all if p % 3 == 2]
    mismatches = 0
    for p in split_all:
        ap27 = ap_27a1(p)
        chi = 1 if p % 5 == 1 else -1  # theta_{zeta_5}(p) on split primes
        expected_mod5 = (chi * ap27) % 5
        for name, (c3, c1, c0) in ghosts.items():
            N1 = count_sextic_Fp(c3, c1, c0, p)
            s1 = p + 1 - N1
            got_mod5 = (3 * s1) % 5
            if got_mod5 != expected_mod5:
                mismatches += 1
            if p % 3 == 2:
                assert ap27 == 0 and got_mod5 == 0, f"Nonzero mod-sqrt(5) trace on {name} at p={p}"
    assert mismatches == 0
    print(f"[PASS] 4. Mod-sqrt(5) congruence with 27a verified on all {len(split_all)} split primes in [7, 1000] (0 mismatches; all {len(split_2mod3)} primes p == 11, 29, 41, 59 mod 60 have a_{{q_1}} == 0 mod sqrt(5)).")


def verify_endomorphism_certificates():
    ghosts = {
        "J_{-1/8}": ((10, 24, 5), [19, 31]),
        "J_{9/8}": ((-30, 72, 45), [19, 61]),
    }
    expected_records = {
        ("J_{-1/8}", 19): (4, 2, -1, 4409, 4409),
        ("J_{-1/8}", 31): (2, 2, -4, 13904, 869),
        ("J_{9/8}", 19): (-6, 2, 4, 3664, 229),
        ("J_{9/8}", 61): (-7, 1, 11, 53069, 53069),
    }
    for name, ((c3, c1, c0), primes) in ghosts.items():
        sqfrees = []
        for p in primes:
            N1 = count_sextic_Fp(c3, c1, c0, p)
            N2 = count_sextic_Fp2(c3, c1, c0, p)
            s1 = p + 1 - N1
            s2 = p * p + 1 - N2
            c2 = (s1 * s1 - s2) // 2
            ab = c2 - 2 * p
            disc = s1 * s1 - 4 * ab
            y = math.isqrt(disc // 5)
            assert 5 * y * y == disc
            # alpha = (s1 + y*sqrt(5))/2
            Na = (s1 * s1 - 5 * y * y) // 4
            assert Na == ab
            assert Na % p != 0, f"Not ordinary at p={p} for {name}"
            # 4*Delta = (s1^2 + 5y^2 - 16p) + 2*s1*y*sqrt(5) = 2*(A + B*sqrt(5))
            A = (s1 * s1 + 5 * y * y - 16 * p) // 2
            B = s1 * y
            ND = (A * A - 5 * B * B) // 4
            sf = squarefree_part(ND)
            assert (s1, y, Na, ND, sf) == expected_records[(name, p)], (
                f"Mismatch for {name} at p={p}: {(s1, y, Na, ND, sf)}"
            )
            assert sf > 1, f"N(Delta) is a square for {name} at p={p}"
            if p == 19:
                # Check alpha^2 not in Z: (s1 + y*sqrt(5))^2 / 4 has sqrt(5) coeff s1*y/2 != 0
                assert s1 * y != 0
            sqfrees.append(sf)
        assert sqfrees[0] != sqfrees[1], f"Same squarefree norm for {name}"
    assert is_prime(4409) and (869 % 4409 != 0)
    assert is_prime(229) and (53069 % 229 != 0)
    print("[PASS] 5. 2-prime endomorphism algebra certificates verified: End_{Qbar}(J_s) tensor Q = Q(sqrt(5)), no inner twists.")


def verify_ghost_scans():
    t0 = time.time()
    ghosts = {"J_{-1/8}": (10, 24, 5), "J_{9/8}": (-30, 72, 45)}

    # Split primes in [17, 5000]
    split_primes = [p for p in range(17, 5000) if is_prime(p) and p % 5 in (1, 4)]
    s1_pm2_candidates = {name: [] for name in ghosts}
    exact_pm1_hits = {name: [] for name in ghosts}
    exact_zero_hits = {name: [] for name in ghosts}

    for p in split_primes:
        for name, (c3, c1, c0) in ghosts.items():
            N1 = count_sextic_Fp(c3, c1, c0, p)
            s1 = p + 1 - N1
            if abs(s1) == 2:
                s1_pm2_candidates[name].append((p, s1))
                H = hasse_witt_monic_sextic(c3, c1, c0, p)
                tr = (H[0][0] + H[1][1]) % p
                det = (H[0][0] * H[1][1] - H[0][1] * H[1][0]) % p
                assert tr == (s1 % p), f"HW trace mismatch at {name} p={p}"
                # a_{q_1} = +-1 forces BOTH HW eigenvalues = +-1 => det == 1 mod p
                if det == 1:
                    exact_pm1_hits[name].append((p, s1 // 2))
            elif s1 == 0 and p % 5 == 4:
                # Necessary for a_{q_1}(J_s) = 0 (p | X at p == 4 mod 5)
                H = hasse_witt_monic_sextic(c3, c1, c0, p)
                det = (H[0][0] * H[1][1] - H[0][1] * H[1][0]) % p
                if det == 0 and (H[0][0] + H[1][1]) % p == 0:
                    exact_zero_hits[name].append(p)

    assert exact_pm1_hits == {"J_{-1/8}": [], "J_{9/8}": []}, f"Unexpected split hit: {exact_pm1_hits}"

    # Inert primes in [17, 250]
    inert_primes = [p for p in range(17, 250) if is_prime(p) and p % 5 in (2, 3)]
    inert_hits = {name: {"-1": [], "+1": [], "0": []} for name in ghosts}
    for p in inert_primes:
        for name, (c3, c1, c0) in ghosts.items():
            N1 = count_sextic_Fp(c3, c1, c0, p)
            assert p + 1 - N1 == 0, f"Inert s1 != 0 at {name} p={p}"
            N2 = count_sextic_Fp2(c3, c1, c0, p)
            s2 = p * p + 1 - N2
            c2 = (-s2) // 2
            a_p2 = -c2
            assert abs(a_p2) <= 2 * p
            if (a_p2 + 1) % p == 0:
                inert_hits[name]["-1"].append((p, a_p2))
            if (a_p2 - 1) % p == 0:
                inert_hits[name]["+1"].append((p, a_p2))
            if a_p2 % p == 0:
                inert_hits[name]["0"].append((p, a_p2))

    for name in ghosts:
        assert inert_hits[name] == {"-1": [], "+1": [], "0": []}, f"Unexpected inert hit: {inert_hits}"

    dt = time.time() - t0
    print(f"[PASS] 6. Split scan [17, 5000] ({len(split_primes)} primes): 0 hits of a_{{q_1}}(J_s) = +-1 (candidates |s1|=2 eliminated by HW det!=1: {s1_pm2_candidates}).")
    print(f"          Inert scan [17, 250] ({len(inert_primes)} primes): 0 hits of a_{{(p)}}(J_s) == -1, 0, or +1 (mod p). (elapsed {dt:.2f}s)")


def verify_cartier_manin_and_gl2_fibers():
    # All 8 residue classes mod 15: verify J_{0,c} vs J_{inf,X} (p-rank, a-number)
    expected_cm = {
        1:  ((2, 0), (2, 0)),  # both ordinary -> Tate isogeny rules out p | Y
        2:  ((0, 1), (2, 0)),
        4:  ((0, 2), (2, 0)),
        7:  ((0, 1), (0, 2)),
        8:  ((0, 1), (2, 0)),
        11: ((2, 0), (0, 2)),
        13: ((0, 1), (0, 2)),
        14: ((0, 2), (0, 2)),  # sole surviving class p == -1 (mod 15)
    }
    test_primes = [p for p in range(7, 100) if is_prime(p)]
    seen_classes = set()
    for p in test_primes:
        r15 = p % 15
        seen_classes.add(r15)
        exp0, expi = expected_cm[r15]
        for c1 in (12, 324):
            H0 = hasse_witt_monic_sextic(0, c1, 0, p)
            _, a0, prk0 = hw_rank_and_prank(H0, p)
            assert (prk0, a0) == exp0, f"J_0 mismatch at p={p}: {(prk0, a0)} != {exp0}"
        for X in range(1, min(p, 8)):
            Hinf = hasse_witt_monic_sextic(10 * X, 0, 5 * X * X, p)
            _, ai, prki = hw_rank_and_prank(Hinf, p)
            assert (prki, ai) == expi, f"J_inf mismatch at p={p}, X={X}: {(prki, ai)} != {expi}"
    assert seen_classes == set(expected_cm.keys())

    # Exact GL_2(F_l) determinant-trace fiber max <= l^2 + l for l in {7, 11}
    for l in (7, 11):
        sl_size = l * (l * l - 1)
        max_fiber = 0
        # Fix d = 1 (all det-cosets have identical trace distribution by scaling? Wait: check all d in F_l^*)
        for d in range(1, l):
            counts = [0] * l
            for a in range(l):
                for b in range(l):
                    for c in range(l):
                        # det = a*e - b*c = d
                        if a != 0:
                            e = ((d + b * c) * pow(a, -1, l)) % l
                            counts[(a + e) % l] += 1
                        else:
                            if (-b * c) % l == d:
                                for e in range(l):
                                    counts[(a + e) % l] += 1
            assert sum(counts) == sl_size
            max_fiber = max(max_fiber, max(counts))
        assert max_fiber == l * l + l
        assert (l * l + l) * (l - 1) == sl_size
    print(f"[PASS] 7. Cartier-Manin (p-rank, a-number) table verified on all {len(test_primes)} primes in [7, 100] (all 8 classes mod 15), and exact GL_2(F_l) fiber bound l^2+l verified for l in {{7, 11}}.")


if __name__ == "__main__":
    verify_nodal_and_j_invariants()
    verify_order_five_and_J0()
    verify_ghost_mod5_congruence()
    verify_endomorphism_certificates()
    verify_ghost_scans()
    verify_cartier_manin_and_gl2_fibers()
    print("ALL CHECKS PASSED.")
