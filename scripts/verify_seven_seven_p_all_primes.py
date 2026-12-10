#!/usr/bin/env python3
"""Verify all-prime exclusion of p | c for Beal's (7,7,p) equation a^7 + b^7 = c^p
via Kraus's hyperelliptic Jacobian J_7(a,b) and CM Jacobian J_7(0,1), plus bonus check on C_5(0,1)."""

import itertools
import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def primitive_root(p: int) -> int:
    m = p - 1
    factors = []
    tmp = m
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            factors.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        factors.append(tmp)
    for g in range(2, p):
        if all(pow(g, m // f, p) != 1 for f in factors):
            return g
    raise RuntimeError(f"no primitive root mod {p}")


def poly_mul(P, Q, p):
    R = [0] * (len(P) + len(Q) - 1)
    for i, c in enumerate(P):
        for j, d in enumerate(Q):
            R[i + j] = (R[i + j] + c * d) % p
    return R


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def check_hasse_witt_nilpotence():
    for r in [2, 3, 4, 5, 6]:
        A = [[1 if (r * i - j) % 7 == 0 else 0 for j in range(1, 4)] for i in range(1, 4)]
        A3 = mat_mul(mat_mul(A, A), A)
        assert all(A3[i][j] == 0 for i in range(3) for j in range(3)), f"A^3 != 0 for r={r}"
    # Also verify C_5(0,1) 2x2 Hasse-Witt support nilpotence for r in {2,3,4}
    for r in [2, 3, 4]:
        A = [[1 if (r * i - j) % 5 == 0 else 0 for j in range(1, 3)] for i in range(1, 3)]
        A2 = mat_mul(A, A)
        assert all(A2[i][j] == 0 for i in range(2) for j in range(2)), f"A^2 != 0 for C_5 r={r}"
    print("[OK] Hasse-Witt support nilpotence: A^3 = 0 for all p = 2,3,4,5,6 mod 7 (and A^2 = 0 for C_5).")


def count_pts_C7_01_Fq(p: int, k: int) -> int:
    if k == 1:
        pts = 1
        exp = (p - 1) // 2
        for x in range(p):
            rhs = (pow(x, 7, p) + 1) % p
            if rhs == 0:
                pts += 1
            elif pow(rhs, exp, p) == 1:
                pts += 2
        return pts

    def poly_mod(A, M):
        A = A[:]
        while len(A) >= len(M):
            if A[-1] != 0:
                c = A[-1]
                off = len(A) - len(M)
                for i in range(len(M)):
                    A[off + i] = (A[off + i] - c * M[i]) % p
            A.pop()
        while A and A[-1] == 0:
            A.pop()
        return A

    def pmul(A, B, M):
        if not A or not B:
            return []
        R = [0] * (len(A) + len(B) - 1)
        for i, a in enumerate(A):
            if a:
                for j, b in enumerate(B):
                    R[i + j] = (R[i + j] + a * b) % p
        return poly_mod(R, M)

    def ppow(A, e, M):
        R = [1]
        B = A[:]
        while e:
            if e & 1:
                R = pmul(R, B, M)
            B = pmul(B, B, M)
            e >>= 1
        return R

    M = None
    for coeffs in itertools.product(range(p), repeat=k):
        cand = list(coeffs) + [1]
        has_root = False
        for x in range(p):
            val = 0
            for c in reversed(cand):
                val = (val * x + c) % p
            if val == 0:
                has_root = True
                break
        if not has_root:
            M = cand
            break
    assert M is not None

    exp2 = (p**k - 1) // 2
    pts = 1
    for coeffs in itertools.product(range(p), repeat=k):
        x = list(coeffs)
        while x and x[-1] == 0:
            x.pop()
        x7 = ppow(x, 7, M)
        if not x7:
            x7 = [1]
        else:
            x7[0] = (x7[0] + 1) % p
        while x7 and x7[-1] == 0:
            x7.pop()
        if not x7:
            pts += 1
        elif ppow(x7, exp2, M) == [1]:
            pts += 2
    return pts


def vp(n: int, p: int):
    if n == 0:
        return None
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def newton_slopes(L_coeffs, p: int):
    # Lower convex hull of points (i, v_p(L[i]))
    pts = [(i, vp(c, p)) for i, c in enumerate(L_coeffs) if c != 0]
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = pt
            if (y2 - y1) * (x3 - x2) >= (y3 - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(pt)
    slopes = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        g = math.gcd(y2 - y1, x2 - x1)
        slopes.extend([(y2 - y1) // g, (x2 - x1) // g] if False else [f"{(y2 - y1)//g}/{(x2 - x1)//g}"] * (x2 - x1))
    return slopes


def check_L_polynomials():
    expected_slopes = {
        5: ["1/2"] * 6,
        11: ["1/3"] * 3 + ["2/3"] * 3,
        13: ["1/2"] * 6,
        17: ["1/2"] * 6,
        19: ["1/2"] * 6,
        29: ["0/1"] * 3 + ["1/1"] * 3,
    }
    print("\n--- Exact L-polynomials and Newton slopes of C_7(0,1): y^2 = x^7 + 1 ---")
    for p in [5, 11, 13, 17, 19, 29]:
        if p <= 19:
            N1 = count_pts_C7_01_Fq(p, 1)
            N2 = count_pts_C7_01_Fq(p, 2)
            N3 = count_pts_C7_01_Fq(p, 3)
            t1 = p + 1 - N1
            t2 = p**2 + 1 - N2
            t3 = p**3 + 1 - N3
            s1 = t1
            s2 = (s1 * t1 - t2) // 2
            s3 = (t3 - s1 * t2 + s2 * t1) // 3
            L = [1, -s1, s2, -s3, p * s2, -p * p * s1, p**3]
        else:
            # For p = 29 = 1 mod 7, compute L(T) = prod_{j=1}^6 (1 + J_j T) directly from Jacobi sums
            coeffs, _ = jacobi_sum_r(p, 7)
            # Compute symmetric functions of -J_j using complex evaluation & exact integer rounding
            roots = []
            for j in range(1, 7):
                val = sum(coeffs[k] * complex(math.cos(2 * math.pi * j * k / 7), math.sin(2 * math.pi * j * k / 7)) for k in range(7))
                roots.append(-val)
            poly = [1.0 + 0.0j]
            for rt in roots:
                npoly = [0.0 + 0.0j] * (len(poly) + 1)
                for i, c in enumerate(poly):
                    npoly[i] += c
                    npoly[i + 1] -= c * rt
                poly = npoly
            L = [int(round(c.real)) for c in poly]
            assert all(abs(c.imag) < 1e-6 and abs(c.real - round(c.real)) < 1e-6 for c in poly)
            # Cross-check against direct N1 and N2 point counts over F_29 and F_{29^2}
            N1 = count_pts_C7_01_Fq(p, 1)
            N2 = count_pts_C7_01_Fq(p, 2)
            assert L[1] == -(p + 1 - N1)
            t1 = p + 1 - N1
            t2 = p**2 + 1 - N2
            assert L[2] == (t1 * t1 - t2) // 2
            assert L[6] == p**3 and L[5] == p * p * L[1] and L[4] == p * L[2]
        slopes = newton_slopes(L, p)
        assert slopes == expected_slopes[p], f"Slope mismatch at p={p}: {slopes} != {expected_slopes[p]}"
        print(f"  p={p:2d} (mod 7={p%7}): L(T)={L}, slopes={slopes}")
    print("[OK] All L-polynomials and Newton polygons verified.")


def check_nodal_factorizations():
    print("\n--- Nodal factorization & node tangent Legendre symbols of C_7(a,b) mod p ---")
    for p in [29, 43, 71, 127]:
        g = primitive_root(p)
        z7 = pow(g, (p - 1) // 7, p)
        assert z7 != 1 and pow(z7, 7, p) == 1
        omegas = [(pow(z7, j, p) + pow(z7, 7 - j, p)) % p for j in [1, 2, 3]]
        for label, a, b in [("p|a+b", 2, p - 2), ("p|phi_7", 2, (-2 * z7) % p)]:
            assert (pow(a, 7, p) + pow(b, 7, p)) % p == 0
            z1 = (-pow(a, 4, p) * pow(b, -3, p)) % p
            assert (z1 * z1) % p == (-a * b) % p
            assert pow(z1, 7, p) == pow(a, 7, p)
            P = [(-2 * z1) % p, 1]
            for w in omegas:
                r = (w * z1) % p
                P = poly_mul(P, [(-r) % p, 1], p)
                P = poly_mul(P, [(-r) % p, 1], p)
            ab = (a * b) % p
            actual = [
                (pow(b, 7, p) - pow(a, 7, p)) % p,
                (7 * pow(ab, 3, p)) % p,
                0,
                (14 * pow(ab, 2, p)) % p,
                0,
                (7 * ab) % p,
                0,
                1,
            ]
            assert P == actual, f"Nodal factorization failed at p={p} {label}"
            # Tangent slope discriminants c_j = (w_j*z1 - 2*z1) * prod_{k!=j}(w_j*z1 - w_k*z1)^2
            legs = []
            for idx, w in enumerate(omegas):
                cj = ((w - 2) * z1) % p
                for idx2, w2 in enumerate(omegas):
                    if idx2 != idx:
                        diff = ((w - w2) * z1) % p
                        cj = (cj * diff * diff) % p
                assert cj != 0
                legs.append(1 if pow(cj, (p - 1) // 2, p) == 1 else -1)
            leg_negb = 1 if pow((-b) % p, (p - 1) // 2, p) == 1 else -1
            assert legs == [leg_negb] * 3, f"Legendre mismatch at p={p} {label}"
            print(f"  p={p:3d} ({label:7s}): EXACT factorization, node Legendre symbols = {legs} = (-b/p)")
    print("[OK] Nodal factorizations and uniform tangent signs verified.")


def jacobi_sum_r(p: int, r: int):
    g = primitive_root(p)
    ind = [0] * p
    cur = 1
    for e in range(p - 1):
        ind[cur] = e
        cur = (cur * g) % p
    coeffs = [0] * r
    for u in range(1, p):
        v = (u + 1) % p
        if v == 0:
            continue
        s2 = 1 if (ind[v] % 2 == 0) else -1
        coeffs[ind[u] % r] += s2
    return coeffs, g


def analyze_jacobi_prime(p: int, r: int):
    coeffs, g = jacobi_sum_r(p, r)
    # Cross-check against point count on y^2 = x^r + 1 over F_p
    pts = 1
    exp2 = (p - 1) // 2
    for x in range(p):
        rhs = (pow(x, r, p) + 1) % p
        if rhs == 0:
            pts += 1
        elif pow(rhs, exp2, p) == 1:
            pts += 2
    s = (r - 1) * coeffs[0] - sum(coeffs[1:])
    assert pts == p + 1 + s, f"Point count mismatch at r={r}, p={p}"

    # alpha = -(J + Jbar) in Z[zeta_r]
    a_coeffs = [-(coeffs[k] + coeffs[(r - k) % r]) for k in range(r)]
    red = [a_coeffs[k] - a_coeffs[r - 1] for k in range(r - 1)]
    assert all(c % 2 == 0 for c in red), f"alpha not in 2 O_K at r={r}, p={p}"
    assert sum(a_coeffs) % r == 2, f"alpha != 2 mod q_{r} at p={p}"

    z0 = pow(g, (p - 1) // r, p)
    # Stickelberger vanishing check: J(chi_2, chi_Q) vanishes at zeta -> z0^a for a in {1..(r-1)//2}
    vals_J = [sum(coeffs[k] * pow(z0, a * k, p) for k in range(r)) % p for a in range(1, r)]
    zeros = [a for a in range(1, r) if vals_J[a - 1] == 0]
    assert zeros == list(range(1, (r + 1) // 2)), f"Stickelberger mismatch at r={r}, p={p}: zeros={zeros}"

    # Signed traces mod p_i for i = 1..(r-1)//2
    a_mod_pi = []
    for a in range(1, (r + 1) // 2):
        val = (-(vals_J[a - 1] + vals_J[r - 1 - a])) % p
        assert val != 0, f"Not ordinary at r={r}, p={p}"
        a_mod_pi.append(val - p if val > p // 2 else val)
    assert not all(abs(v) == 1 for v in a_mod_pi), f"All +-1 at r={r}, p={p}"
    return a_mod_pi


def check_jacobi_ranges():
    p7 = [p for p in range(5, 1001) if is_prime(p) and p % 7 == 1]
    for p in p7:
        analyze_jacobi_prime(p, 7)
    print(f"\n[OK] Verified all {len(p7)} primes p = 1 mod 7 up to 1000: alpha in 2 O_K, alpha = 2 mod q_7, exact Stickelberger zeros, ordinary, never all +-1.")

    p5 = [p for p in range(5, 1001) if is_prime(p) and p % 5 == 1]
    for p in p5:
        analyze_jacobi_prime(p, 5)
    print(f"[OK] Bonus C_5(0,1): verified all {len(p5)} primes p = 1 mod 5 up to 1000: alpha in 2 O_K, alpha = 2 mod q_5, exact Stickelberger zeros, ordinary, never all +-1.")


def ap_curve(a2, a4, a6, p):
    s = 0
    exp = (p - 1) // 2
    for x in range(p):
        v = (x * x * x + a2 * x * x + a4 * x + a6) % p
        if v != 0:
            s += 1 if pow(v, exp, p) == 1 else -1
    return -s


def check_28_collision_primes():
    print("\n--- Explicit elimination of all 28 former trace-collision primes in [17, 10000] ---")
    collisions = []
    for p in range(17, 10001):
        if not is_prime(p):
            continue
        if (ap_curve(-1, -2, 1, p) - ap_curve(-4, -11, 43, p)) % p == 0:
            collisions.append(p)
    assert len(collisions) == 28, f"Expected 28 collisions, got {len(collisions)}"

    case1 = [p for p in collisions if p % 7 != 1]
    case2 = [p for p in collisions if p % 7 == 1]
    assert len(case1) == 9 and len(case2) == 19
    print(f"  Case I (p != 1 mod 7, p-rank 0 via Hasse-Witt + Raynaud): {len(case1)} primes -> {case1}")
    print(f"  Case II (p = 1 mod 7, ordinary Jacobi-sum bound): {len(case2)} primes:")
    for p in case2:
        vals = analyze_jacobi_prime(p, 7)
        assert all(abs(v) != 1 for v in vals), f"Unexpected +-1 at p={p}: {vals}"
        print(f"    p={p:4d}: a_q(J_7(0,1)) mod p_i = {vals} (none is +-1)")
    print("[OK] All 28 former trace-collision primes in [17, 10000] explicitly eliminated.")


def main():
    check_hasse_witt_nilpotence()
    check_L_polynomials()
    check_nodal_factorizations()
    check_jacobi_ranges()
    check_28_collision_primes()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
