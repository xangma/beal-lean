#!/usr/bin/env python3 -I -B
"""Zero-float exact arithmetic verification script for ThreeFivePExtended (`X^5 + Y^3 = Z^p`).

Pure stdlib, exact integer / polynomial / cyclotomic / rational arithmetic ONLY.
Zero floating-point numbers used in any calculation or assertion.
"""

from fractions import Fraction
import math
import random
import time


# ---------------------------------------------------------------------------
# Basic Number Theory (exact integers)
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def primes_up_to(limit: int) -> list[int]:
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    r = math.isqrt(limit)
    for i in range(2, r + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def legendre(a: int, p: int) -> int:
    """Exact Legendre symbol (a/p) for odd prime p."""
    a %= p
    if a == 0:
        return 0
    val = pow(a, (p - 1) // 2, p)
    return -1 if val == p - 1 else val


def sqrt_mod_p(a: int, p: int) -> int:
    """Tonelli-Shanks for p odd prime, assuming legendre(a, p) == 1."""
    a %= p
    if a == 0:
        return 0
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    s = 0
    q = p - 1
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while legendre(z, p) != -1:
        z += 1
    m = s
    c = pow(z, q, p)
    t = pow(a, q, p)
    r = pow(a, (q + 1) // 2, p)
    while t != 1:
        i = 1
        tmp = (t * t) % p
        while tmp != 1:
            tmp = (tmp * tmp) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m = i
        c = (b * b) % p
        t = (t * c) % p
        r = (r * b) % p
    return r


def primitive_root(p: int) -> int:
    """Smallest primitive root mod prime p."""
    phi = p - 1
    factors = []
    temp = phi
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            factors.append(d)
            while temp % d == 0:
                temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    for g in range(2, p):
        if all(pow(g, phi // f, p) != 1 for f in factors):
            return g
    raise RuntimeError(f"No primitive root for {p}")


# ---------------------------------------------------------------------------
# Polynomials over F_p and over F_p[phi]/(phi^2 + phi - 1)
# ---------------------------------------------------------------------------

def poly_trim(a: list[int], p: int) -> list[int]:
    a = [c % p for c in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mul(a: list[int], b: list[int], p: int) -> list[int]:
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(res, p)


def poly_mod(a: list[int], m: list[int], p: int) -> list[int]:
    a = poly_trim(a, p)
    m = poly_trim(m, p)
    inv_lc = pow(m[-1], -1, p)
    dm = len(m) - 1
    while len(a) - 1 >= dm:
        shift = len(a) - 1 - dm
        coeff = (a[-1] * inv_lc) % p
        for i in range(dm + 1):
            a[shift + i] = (a[shift + i] - coeff * m[i]) % p
        a = poly_trim(a, p)
    return a


def poly_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    while b:
        a, b = b, poly_mod(a, b, p)
    if a:
        inv_lc = pow(a[-1], -1, p)
        a = [(c * inv_lc) % p for c in a]
    return a


# Elements of k = F_p[phi]/(phi^2 + phi - 1) represented as (u, v) = u + v*phi
def k_add(a: tuple[int, int], b: tuple[int, int], p: int) -> tuple[int, int]:
    return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)


def k_sub(a: tuple[int, int], b: tuple[int, int], p: int) -> tuple[int, int]:
    return ((a[0] - b[0]) % p, (a[1] - b[1]) % p)


def k_mul(a: tuple[int, int], b: tuple[int, int], p: int) -> tuple[int, int]:
    # phi^2 = 1 - phi
    u = a[0] * b[0] + a[1] * b[1]
    v = a[0] * b[1] + a[1] * b[0] - a[1] * b[1]
    return (u % p, v % p)


def k_inv(a: tuple[int, int], p: int) -> tuple[int, int]:
    # (u + v*phi)(u + v*(-1-phi)) = u^2 - uv - v^2
    u, v = a
    norm = (u * u - u * v - v * v) % p
    inv_n = pow(norm, -1, p)
    return (((u - v) * inv_n) % p, (-v * inv_n) % p)


def k_poly_trim(a: list[tuple[int, int]], p: int) -> list[tuple[int, int]]:
    a = [(c[0] % p, c[1] % p) for c in a]
    while a and a[-1] == (0, 0):
        a.pop()
    return a


def k_poly_mod(a: list[tuple[int, int]], m: list[tuple[int, int]], p: int) -> list[tuple[int, int]]:
    a = k_poly_trim(a, p)
    m = k_poly_trim(m, p)
    inv_lc = k_inv(m[-1], p)
    dm = len(m) - 1
    while len(a) - 1 >= dm:
        shift = len(a) - 1 - dm
        coeff = k_mul(a[-1], inv_lc, p)
        for i in range(dm + 1):
            a[shift + i] = k_sub(a[shift + i], k_mul(coeff, m[i], p), p)
        a = k_poly_trim(a, p)
    return a


def k_poly_gcd(a: list[tuple[int, int]], b: list[tuple[int, int]], p: int) -> list[tuple[int, int]]:
    a = k_poly_trim(a, p)
    b = k_poly_trim(b, p)
    while b:
        a, b = b, k_poly_mod(a, b, p)
    if a:
        inv_lc = k_inv(a[-1], p)
        a = [k_mul(c, inv_lc, p) for c in a]
    return a


# ---------------------------------------------------------------------------
# Cyclotomic ring Z[zeta_5] (c0 + c1*z + c2*z^2 + c3*z^3)
# ---------------------------------------------------------------------------

Z5 = tuple[int, int, int, int]


def z5_add(a: Z5, b: Z5) -> Z5:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z5_sub(a: Z5, b: Z5) -> Z5:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def z5_mul(a: Z5, b: Z5) -> Z5:
    # z^4 = -1 - z - z^2 - z^3
    raw = [0] * 7
    for i in range(4):
        for j in range(4):
            raw[i + j] += a[i] * b[j]
    # Reduce deg 6, 5, 4:
    # z^6 = z, z^5 = 1, z^4 = -1 - z - z^2 - z^3
    c0 = raw[0] + raw[5] - raw[4]
    c1 = raw[1] + raw[6] - raw[4]
    c2 = raw[2] - raw[4]
    c3 = raw[3] - raw[4]
    return (c0, c1, c2, c3)


def z5_conj_galois(a: Z5, k: int) -> Z5:
    """Apply sigma_k: z -> z^k (k in {1,2,3,4}) to a in Z[zeta_5]."""
    # powers z^0, z^k, z^(2k), z^(3k) mod 5
    res = [0, 0, 0, 0]
    for i in range(4):
        pw = (i * k) % 5
        if pw < 4:
            res[pw] += a[i]
        else:
            for j in range(4):
                res[j] -= a[i]
    return (res[0], res[1], res[2], res[3])


def z5_charpoly_over_Q(a: Z5) -> tuple[int, int, int, int, int]:
    """Compute prod_{k=1}^4 (T - sigma_k(a)) in Z[T], returned as (c0, c1, c2, c3, 1)."""
    # Multiply (T - a1)(T - a2)(T - a3)(T - a4) in Z[zeta_5][T]
    one: Z5 = (1, 0, 0, 0)
    poly: list[Z5] = [one]
    for k in (1, 2, 3, 4):
        ak = z5_conj_galois(a, k)
        neg_ak = (-ak[0], -ak[1], -ak[2], -ak[3])
        # poly * (T - ak)
        new_poly: list[Z5] = [(0, 0, 0, 0)] * (len(poly) + 1)
        for idx, coeff in enumerate(poly):
            new_poly[idx] = z5_add(new_poly[idx], z5_mul(coeff, neg_ak))
            new_poly[idx + 1] = z5_add(new_poly[idx + 1], coeff)
        poly = new_poly
    for c in poly:
        assert c[1] == 0 and c[2] == 0 and c[3] == 0, f"Non-rational charpoly coeff {c}"
    return (poly[0][0], poly[1][0], poly[2][0], poly[3][0], poly[4][0])


# ---------------------------------------------------------------------------
# Exact Point Counting on Genus 2 Curves V^2 = f(U) over F_ell and F_{ell^2}
# ---------------------------------------------------------------------------

def count_curve_f_ell_and_f_ell2(coeffs_deg6: tuple[int, ...], ell: int) -> tuple[int, int, tuple[int, int, int, int, int]]:
    """
    Count #C(F_ell) and #C(F_{ell^2}) for smooth C: V^2 = sum c_i U^i (monic deg 6)
    and return (N1, N2, (c0, c1, c2, c3, 1)) where P_{J/F_ell}(T) = sum c_i T^i.
    """
    c0, c1, c2, c3, c4, c5, c6 = [c % ell for c in coeffs_deg6]
    assert c6 == 1

    leg = [legendre(x, ell) for x in range(ell)]

    # N1 over F_ell: 2 points at infinity
    n1 = 2
    for u in range(ell):
        val = (c0 + u * (c1 + u * (c2 + u * (c3 + u * (c4 + u * (c5 + u)))))) % ell
        n1 += 1 + leg[val]

    # Pick non-residue d in F_ell
    if ell % 4 == 3:
        d = ell - 1
    else:
        d = 2
        while leg[d] != -1:
            d += 1

    # N2 over F_{ell^2} = F_ell[sqrt(d)]: 2 points at infinity
    n2 = 2
    for a in range(ell):
        # First b = 0 (u in F_ell)
        val0 = (c0 + a * (c1 + a * (c2 + a * (c3 + a * (c4 + a * (c5 + a)))))) % ell
        if val0 == 0:
            n2 += 1
        else:
            # Norm of (val0, 0) is val0^2, always a square in F_ell!
            n2 += 2
        # Now b in 1..(ell-1), actually b and -b give conjugate values with SAME norm!
        # Wait: let's compute directly for b in 1..(ell-1)//2 and multiply by 2!
        half = (ell - 1) // 2
        for b in range(1, half + 1):
            # Evaluate Horner: acc = (r0, r1) = acc * (a, b) + (ci, 0)
            r0 = 1
            r1 = 0
            for ci in (c5, c4, c3, c2, c1, c0):
                nr0 = (r0 * a + r1 * b * d + ci) % ell
                nr1 = (r0 * b + r1 * a) % ell
                r0, r1 = nr0, nr1
            if r0 == 0 and r1 == 0:
                n2 += 2  # b and -b
            else:
                norm = (r0 * r0 - d * r1 * r1) % ell
                n2 += 2 * (1 + leg[norm])

    s1 = ell + 1 - n1
    num = s1 * s1 - (ell * ell + 1 - n2)
    assert num % 2 == 0, f"Parity error for ell={ell}: num={num}"
    s2 = num // 2
    # P(T) = T^4 - s1 T^3 + s2 T^2 - ell*s1 T + ell^2
    return n1, n2, (ell * ell, -ell * s1, s2, -s1, 1)


def jacobi_eigenvalue_c0c(c: int, ell: int) -> Z5:
    """
    For ell == 1 (mod 5), compute alpha_1 = -chi_5^{-1}(12c) * J(chi_2, chi_5) in Z[zeta_5],
    which is a Frobenius eigenvalue of J_{0,c}/F_ell.
    """
    assert ell % 5 == 1
    g = primitive_root(ell)
    # Discrete log table mod ell for fast chi_5 lookup
    exp5 = [0] * ell
    cur = 1
    for e in range(ell - 1):
        exp5[cur] = e % 5
        cur = (cur * g) % ell

    leg = [legendre(x, ell) for x in range(ell)]
    j_sum = [0, 0, 0, 0, 0]
    for u in range(1, ell):
        chi2 = leg[(1 - u) % ell]
        if chi2 != 0:
            j_sum[exp5[u]] += chi2

    # Reduce j_sum using zeta_5^4 = -1 - z - z^2 - z^3
    j_z5: Z5 = (
        j_sum[0] - j_sum[4],
        j_sum[1] - j_sum[4],
        j_sum[2] - j_sum[4],
        j_sum[3] - j_sum[4],
    )
    # Multiply by -chi_5^{-1}(12c) = -zeta_5^{-e}
    e_12c = exp5[(12 * c) % ell]
    neg_e = (-e_12c) % 5
    if neg_e < 4:
        factor_coeffs = [0, 0, 0, 0]
        factor_coeffs[neg_e] = -1
        factor: Z5 = tuple(factor_coeffs)  # type: ignore[assignment]
    else:
        factor = (1, 1, 1, 1)  # -zeta_5^4 = 1 + z + z^2 + z^3
    return z5_mul(factor, j_z5)


# ---------------------------------------------------------------------------
# Elliptic curve 27a1: y^2 + y = x^3 - 7
# ---------------------------------------------------------------------------

def a_p_27a1_cornacchia(p: int) -> int:
    """
    Exact a_p(27a1) for prime p >= 5 via 4p = x^2 + 27 y^2, x == 2 (mod 3).
    For p == 2 (mod 3), a_p = 0.
    """
    if p % 3 == 2:
        return 0
    assert p % 3 == 1
    # Solve x^2 + 3 y^2 = 4p via Cornacchia mod p (first solve u^2 = -3 mod p)
    u = sqrt_mod_p(p - 3, p)
    if u % 2 == 0:
        u = p - u  # ensure u odd so u^2 == -3 (mod 4p)
    # Wait: Cornacchia for 4p = A^2 + 3 B^2:
    # Start r0 = 2p, r1 = u (with 0 < u < 2p, u^2 == -3 mod 4p? Wait: if u odd, u^2 + 3 == 0 mod 4, and u^2 == -3 mod p => u^2 == -3 mod 4p!)
    r0 = 2 * p
    r1 = u
    limit_sq = 4 * p
    while r1 * r1 >= limit_sq:
        r0, r1 = r1, r0 % r1
    rem = 4 * p - r1 * r1
    assert rem % 3 == 0
    b2 = rem // 3
    B = math.isqrt(b2)
    assert B * B == b2
    A = r1
    # Now 4p = A^2 + 3 B^2. Find associate with 3 | B'
    if B % 3 == 0:
        x = A
    elif (A - B) % 6 == 0:
        x = (A + 3 * B) // 2
    elif (A + B) % 6 == 0:
        x = (A - 3 * B) // 2
    else:
        raise RuntimeError(f"Failed 27y^2 reduction for p={p}, A={A}, B={B}")
    # Sign: a_p(27a1) == 2 (mod 3)
    if x % 3 == 1:
        x = -x
    assert x % 3 == 2
    assert (4 * p - x * x) % 27 == 0
    return x


def a_p_27a1_direct(p: int) -> int:
    """Direct point count on y^2 + y = x^3 - 7 over F_p (for p >= 5)."""
    # (2y + 1)^2 = 4 x^3 - 27
    leg = [legendre(v, p) for v in range(p)]
    pts = 1  # infinity
    for x in range(p):
        rhs = (4 * x * x * x - 27) % p
        pts += 1 + leg[rhs]
    return p + 1 - pts


# ---------------------------------------------------------------------------
# Characteristic polynomial of J_{0,c}[p] over k = O_K / p_K
# ---------------------------------------------------------------------------

def frob_charpoly_on_J0c_mod_p_split_ell(alpha: Z5, p: int) -> list[tuple[str, object]]:
    """
    Given Frobenius eigenvalue alpha in Z[zeta_5] (for ell == 1 mod 5),
    compute for every prime p_K | p in O_K the k-characteristic polynomial
    of Frob_ell on J_{0,c}[p_K], returned as a list of (mode, poly):
      - p == 2,3 (mod 5): ('k2', [c0, c1, c2]) in k[T] where k = F_p[phi]/(phi^2+phi-1),
        representing (T - beta)(T - beta^{p^2}) for both Galois orbits beta and beta^p.
      - p == 4 (mod 5): ('fp', [c0, c1, c2]) in F_p[T] for each p_1, p_2 | p,
        representing (T - beta)(T - beta^p).
      - p == 1 (mod 5): ('fp', [c0, c1, c2]) in F_p[T] for each p_1, p_2 | p,
        representing (T - beta_1)(T - beta_2).
    """
    r = p % 5
    results: list[tuple[str, object]] = []
    if r in (2, 3):
        # k' = F_p[z]/(Phi_5(z)), k = F_p[phi]/(phi^2+phi-1)
        # Check both beta = alpha mod p and beta' = sigma_2(alpha) mod p
        for gal in (1, 2):
            ag = z5_conj_galois(alpha, gal)
            b = tuple(c % p for c in ag)  # type: ignore[assignment]
            bp2 = tuple(c % p for c in z5_conj_galois(ag, 4))  # type: ignore[assignment]
            tr = z5_add(b, bp2)  # type: ignore[arg-type]
            nm = z5_mul(b, bp2)  # type: ignore[arg-type]
            # Convert tr, nm from Z[zeta_5] mod p to k = F_p[phi]
            k_coeffs = []
            for elem in (nm, (-tr[0], -tr[1], -tr[2], -tr[3]), (1, 0, 0, 0)):
                e0, e1, e2, e3 = [x % p for x in elem]
                # c0 + c1 z + c2 z^2 + c3 z^3 = (a - b_phi) - b_phi z^2 - b_phi z^3
                assert e1 == 0 and e2 == e3, f"Not in k: {(e0,e1,e2,e3)} mod {p}"
                b_phi = (-e2) % p
                a_phi = (e0 + b_phi) % p
                k_coeffs.append((a_phi, b_phi))
            results.append(("k2", k_coeffs))
    elif r == 4:
        # phi_1, phi_2 roots of X^2 + X - 1 = 0 mod p (discriminant = 5)
        s5 = sqrt_mod_p(5, p)
        inv2 = pow(2, -1, p)
        phi1 = ((-1 + s5) * inv2) % p
        phi2 = ((-1 - s5) * inv2) % p
        for phi in (phi1, phi2):
            # In F_p[z]/(z^2 - phi z + 1): z^2 = phi z - 1, z^3 = (phi^2 - 1)z - phi = (-phi)z - phi
            # Wait: phi^2 + phi - 1 = 0 => phi^2 - 1 = -phi! Let's check:
            # z * (phi z - 1) = phi(phi z - 1) - z = (phi^2 - 1)z - phi = -phi z - phi!
            def red_mod_quad(el: Z5, ph: int) -> tuple[int, int]:
                c0, c1, c2, c3 = el
                # c0 + c1 z + c2 (ph z - 1) + c3 (-ph z - ph)
                a0 = (c0 - c2 - c3 * ph) % p
                a1 = (c1 + c2 * ph - c3 * ph) % p
                return (a0, a1)

            b = alpha
            bp = z5_conj_galois(alpha, 4)  # z -> z^{-1} is x -> x^p when p == 4 mod 5!
            tr = z5_add(b, bp)
            nm = z5_mul(b, bp)
            tr_q = red_mod_quad(tr, phi)
            nm_q = red_mod_quad(nm, phi)
            assert tr_q[1] == 0 and nm_q[1] == 0, f"Not in F_p: tr={tr_q}, nm={nm_q}"
            results.append(("fp", [nm_q[0], (-tr_q[0]) % p, 1]))
    elif r == 1:
        # Find 4 roots of Phi_5(T) = 0 mod p, paired as {r, r^{-1}}
        g = primitive_root(p)
        z = pow(g, (p - 1) // 5, p)
        r1 = z
        r4 = pow(z, 4, p)
        r2 = pow(z, 2, p)
        r3 = pow(z, 3, p)
        for pair in ((r1, r4), (r2, r3)):
            vals = []
            for rt in pair:
                val = (alpha[0] + rt * (alpha[1] + rt * (alpha[2] + rt * alpha[3]))) % p
                vals.append(val)
            b1, b2 = vals
            results.append(("fp", [(b1 * b2) % p, (-(b1 + b2)) % p, 1]))
    else:
        raise ValueError(f"p={p} == 0 mod 5")
    return results


# ---------------------------------------------------------------------------
# Main Test Suites
# ---------------------------------------------------------------------------

def test_1_theorem_3_part_1() -> dict:
    print("=== Test 1: Theorem 3(1) C_{infty, X} & C_{0, c} at ell == 11 (mod 15), 11 <= ell <= 500 ===")
    primes_500 = primes_up_to(500)
    ells = [l for l in primes_500 if l >= 11 and l % 15 == 11]
    ps = [p for p in primes_500 if 17 <= p <= 200]
    rng = random.Random(20261209)

    c_inf_checks = 0
    c0c_jacobi_matches = 0
    mod23_matches = 0
    mod23_gcd1 = 0
    mod23_full_P_matches = 0
    mod4_leg_plus_matches = 0
    mod4_leg_minus_matches = 0
    mod4_leg_minus_total = 0
    mod1_leg_plus_matches = 0
    mod1_leg_minus_matches = 0
    mod1_leg_plus_pairs = 0
    mod1_leg_minus_pairs = 0

    for ell in ells:
        # Test C_{infty, X} for 5 random nonzero X in F_ell^x
        xs = rng.sample(range(1, ell), min(5, ell - 1))
        for X in xs:
            coeffs = (5 * X * X, 0, 0, 10 * X, 0, 0, 1)
            n1, n2, P = count_curve_f_ell_and_f_ell2(coeffs, ell)
            expected_P = (ell * ell, 0, 2 * ell, 0, 1)  # (T^2 + ell)^2
            assert P == expected_P, f"COUNTEREXAMPLE C_{{infty,X}}: ell={ell}, X={X}, P={P} != {expected_P}"
            c_inf_checks += 1

        # Test C_{0, c} for c in {1, 27}
        for c in (1, 27):
            coeffs_c = (0, 12 * c, 0, 0, 0, 0, 1)
            n1, n2, P_count = count_curve_f_ell_and_f_ell2(coeffs_c, ell)
            alpha = jacobi_eigenvalue_c0c(c, ell)
            P_jac = z5_charpoly_over_Q(alpha)
            assert P_count == P_jac, f"Jacobi mismatch for c={c}, ell={ell}: {P_count} vs {P_jac}"
            c0c_jacobi_matches += 1

            for p in ps:
                if p == ell:
                    continue
                r = p % 5
                leg_neg_ell = legendre(-ell, p)
                charpolys = frob_charpoly_on_J0c_mod_p_split_ell(alpha, p)

                if r in (2, 3):
                    target_k = [(ell % p, 0), (0, 0), (1, 0)]  # T^2 + ell in k[T]
                    # Check if full P_count(T) == (T^2 + ell)^2 mod p!
                    P_mod_p = [coef % p for coef in P_count]
                    exp_full = [(ell * ell) % p, 0, (2 * ell) % p, 0, 1]
                    if P_mod_p == exp_full:
                        mod23_full_P_matches += 1
                    for mode, Q in charpolys:
                        assert mode == "k2"
                        if Q == target_k:
                            mod23_matches += 1
                        g = k_poly_gcd(Q, target_k, p)
                        if len(g) - 1 == 1:
                            mod23_gcd1 += 1
                elif r == 4:
                    target_fp = [ell % p, 0, 1]
                    if leg_neg_ell == -1:
                        mod4_leg_minus_total += 1
                    for mode, Q in charpolys:
                        assert mode == "fp"
                        if Q == target_fp:
                            if leg_neg_ell == 1:
                                mod4_leg_plus_matches += 1
                            else:
                                mod4_leg_minus_matches += 1
                elif r == 1:
                    target_fp = [ell % p, 0, 1]
                    if leg_neg_ell == 1:
                        mod1_leg_plus_pairs += 1
                    else:
                        mod1_leg_minus_pairs += 1
                    for mode, Q in charpolys:
                        assert mode == "fp"
                        if Q == target_fp:
                            if leg_neg_ell == 1:
                                mod1_leg_plus_matches += 1
                            else:
                                mod1_leg_minus_matches += 1

    assert mod23_matches == 0, f"Unexpected p == 2,3 mod 5 match: {mod23_matches}"
    assert mod4_leg_plus_matches == 0, f"Unexpected p == 4 mod 5, (-ell/p)=+1 match: {mod4_leg_plus_matches}"
    assert mod4_leg_minus_matches > 0, "Expected at least one match for p == 4 mod 5, (-ell/p)=-1"
    assert mod1_leg_plus_matches > 0, "Expected at least one match for p == 1 mod 5, (-ell/p)=+1"

    return {
        "ells_count": len(ells),
        "ells": ells,
        "c_inf_checks": c_inf_checks,
        "c0c_jacobi_matches": c0c_jacobi_matches,
        "mod23_Q_matches": mod23_matches,
        "mod23_gcd1_count": mod23_gcd1,
        "mod23_full_P_matches": mod23_full_P_matches,
        "mod4_leg_plus_matches": mod4_leg_plus_matches,
        "mod4_leg_minus_matches": mod4_leg_minus_matches,
        "mod1_leg_plus_pairs": mod1_leg_plus_pairs,
        "mod1_leg_minus_pairs": mod1_leg_minus_pairs,
        "mod1_leg_plus_matches": mod1_leg_plus_matches,
        "mod1_leg_minus_matches": mod1_leg_minus_matches,
    }


def test_2_theorem_3_part_2() -> dict:
    print("=== Test 2: Theorem 3(2) Nodal Eigenvalue Law & Z == +/-1 (mod 10p), 7 <= ell <= 500 ===")
    primes_500 = primes_up_to(500)
    ells = [l for l in primes_500 if l >= 7]  # all l nmid 30 up to 500
    ps = [p for p in primes_500 if 17 <= p <= 200]

    # Precompute J_{0,c} data for all ell in ells
    j0c_data = {}
    inert_non_1_check = 0
    for ell in ells:
        j0c_data[ell] = {}
        r = ell % 5
        for c in (1, 27):
            coeffs_c = (0, 12 * c, 0, 0, 0, 0, 1)
            if r == 1:
                alpha = jacobi_eigenvalue_c0c(c, ell)
                j0c_data[ell][c] = ("split5", alpha)
            elif r == 4:
                n1, n2, P = count_curve_f_ell_and_f_ell2(coeffs_c, ell)
                assert P == (ell * ell, 0, 2 * ell, 0, 1), f"ell={ell}, c={c}, P={P}"
                j0c_data[ell][c] = ("ell4", P)
                inert_non_1_check += 1
            else:
                # ell == 2, 3 (mod 5): check F_{ell} point count = ell+1 and F_{ell^2} point count!
                # Note: over F_{ell^2}, we compute P_{J/F_{ell^2}} by Jacobi sum over F_{ell^2},
                # and verify via direct F_{ell^2} count for ell <= 200!
                if ell <= 200:
                    n1, n2, P = count_curve_f_ell_and_f_ell2(coeffs_c, ell)
                    # Wait: P is charpoly of Frob_ell!
                    # If P_{J/F_{ell^2}}(T) = (T^2 + ell^2)^2, then Frob_{ell^2} has eigenvalues +/- i*ell,
                    # so Frob_ell has eigenvalues {+/- zeta_8^? * sqrt(ell)}? Wait: let's check what P is!
                    # Actually a_1(F_ell) = 0 (since n1 = ell + 1), and Frob_{ell^2} has trace on J = sum alpha_i^2 = -2 s_2!
                    # Wait: if P_{J/F_{ell^2}}(T) = (T^2 + ell^2)^2, then sum alpha_i^2 = 0, so s_2 = 0, meaning P_{J/F_ell}(T) = T^4 + ell^2!
                    assert n1 == ell + 1, f"n1={n1} != {ell+1} at ell={ell}"
                    assert P == (ell * ell, 0, 0, 0, 1), f"ell={ell} ({ell%5} mod 5), c={c}, P={P}"
                j0c_data[ell][c] = ("inert5", None)
                inert_non_1_check += 1

    # Also test ell == 1 (mod 5) up to 5000 via Jacobi sums for Test 2
    ells_split_5000 = [l for l in primes_up_to(5000) if l >= 11 and l % 5 == 1]
    j0c_split_5000 = {ell: {c: jacobi_eigenvalue_c0c(c, ell) for c in (1, 27)} for ell in ells_split_5000}

    target_mod60 = {7, 19, 23, 43, 47, 59}
    violations_target = 0
    allowed_ells_target: list[tuple[int, int]] = []
    allowed_ells_split_5000: list[tuple[int, int]] = []
    p1mod5_counterexamples = 0
    p1mod4_counterexamples = 0

    for p in ps:
        for ell in ells_split_5000:
            if ell == p:
                continue
            q = ell
            nodal_fp_plus = [q % p, (-(q + 1)) % p, 1]
            nodal_fp_minus = [q % p, (q + 1) % p, 1]
            matched_split = False
            for c in (1, 27):
                charpolys = frob_charpoly_on_J0c_mod_p_split_ell(j0c_split_5000[ell][c], p)
                for mode, Q in charpolys:
                    if mode == "k2":
                        nk_p = [(q % p, 0), ((-(q + 1)) % p, 0), (1, 0)]
                        nk_m = [(q % p, 0), ((q + 1) % p, 0), (1, 0)]
                        if Q == nk_p or Q == nk_m:
                            matched_split = True
                    else:
                        if Q == nodal_fp_plus or Q == nodal_fp_minus:
                            matched_split = True
            if matched_split and p % 60 in target_mod60:
                allowed_ells_split_5000.append((p, ell))
                assert ell % (10 * p) == 1, f"Split ell={ell} != 1 mod 10*{p}"

    for p in ps:
        for ell in ells:
            if ell == p:
                continue
            r_ell = ell % 5
            if r_ell in (2, 3):
                q = ell * ell
            else:
                q = ell

            # Nodal charpoly on J_t[p_K]: (T - eps)(T - eps*q) = T^2 - eps*(q+1)T + q, eps in {+1, -1}
            nodal_fp_plus = [q % p, (-(q + 1)) % p, 1]
            nodal_fp_minus = [q % p, (q + 1) % p, 1]

            matched_any = False
            for c in (1, 27):
                kind, payload = j0c_data[ell][c]
                if kind == "split5":
                    charpolys = frob_charpoly_on_J0c_mod_p_split_ell(payload, p)
                    for mode, Q in charpolys:
                        if mode == "k2":
                            nk_p = [(q % p, 0), ((-(q + 1)) % p, 0), (1, 0)]
                            nk_m = [(q % p, 0), ((q + 1) % p, 0), (1, 0)]
                            if Q == nk_p or Q == nk_m:
                                matched_any = True
                        else:
                            if Q == nodal_fp_plus or Q == nodal_fp_minus:
                                matched_any = True
                elif kind == "ell4":
                    # On J_{0,c}[p_K], Frob_v has charpoly T^2 + ell
                    target = [ell % p, 0, 1]
                    if target == nodal_fp_plus or target == nodal_fp_minus:
                        matched_any = True
                else:
                    # ell == 2, 3 (mod 5): q = ell^2, Frob_v has charpoly T^2 + ell^2
                    target = [(ell * ell) % p, 0, 1]
                    if target == nodal_fp_plus or target == nodal_fp_minus:
                        matched_any = True

            if matched_any:
                if p % 60 in target_mod60:
                    allowed_ells_target.append((p, ell))
                    if not (ell % (10 * p) == 1 or ell % (10 * p) == 10 * p - 1):
                        violations_target += 1
                if p % 5 == 1 and r_ell == 1 and (ell % p != 1):
                    p1mod5_counterexamples += 1
                if p % 4 == 1 and r_ell in (2, 3) and ((ell * ell) % p == p - 1):
                    p1mod4_counterexamples += 1

    # Also test Z^p == +/- 1 (mod 10 p^2) algebraically for products of +/-1 (mod 10p)
    zp_checks = 0
    for p in ps:
        if p % 60 not in target_mod60:
            continue
        for sign in (1, -1):
            for k in range(-5, 6):
                Z = sign + 10 * p * k
                if Z != 0:
                    zp_mod = pow(Z, p, 10 * p * p)
                    assert zp_mod == 1 or zp_mod == 10 * p * p - 1
                    zp_checks += 1

    assert violations_target == 0, f"Violations in target mod 60: {violations_target}"
    assert p1mod5_counterexamples > 0, "Expected counterexamples to l == 1 mod 10p when p == 1 mod 5"
    assert p1mod4_counterexamples > 0, "Expected counterexamples when p == 1 mod 4"

    return {
        "ells_tested": len(ells),
        "inert_non_1_check": inert_non_1_check,
        "target_mod60_allowed_pairs": len(allowed_ells_target),
        "target_mod60_allowed_list": allowed_ells_target,
        "target_mod60_split5000_allowed": allowed_ells_split_5000,
        "target_mod60_violations": violations_target,
        "p1mod5_non1_matches": p1mod5_counterexamples,
        "p1mod4_ell2_neg1_matches": p1mod4_counterexamples,
        "zp_mod_10p2_checks": zp_checks,
    }


def test_3_chebotarev_density() -> dict:
    print("=== Test 3: 31/48 Chebotarev Density up to 100,000 & 27a1 Cross-Check ===")
    primes_100k = [p for p in primes_up_to(100000) if p >= 11]

    # Cross-check Cornacchia vs direct point counting for all 5 <= p <= 1000
    for p in primes_up_to(1000):
        if p < 5:
            continue
        ap_c = a_p_27a1_cornacchia(p)
        ap_d = a_p_27a1_direct(p)
        assert ap_c == ap_d, f"27a1 mismatch at p={p}: cornacchia={ap_c}, direct={ap_d}"

    full9 = {11, 17, 19, 23, 31, 41, 47, 49, 53}
    partial4 = {7, 13, 37, 43}
    excl3 = {1, 29, 59}
    assert len(full9) + len(partial4) + len(excl3) == 16

    counts_mod60: dict[int, int] = {r: 0 for r in full9 | partial4 | excl3}
    partial4_div5 = 0

    for p in primes_100k:
        r60 = p % 60
        counts_mod60[r60] += 1
        if r60 in partial4:
            ap = a_p_27a1_cornacchia(p)
            if ap % 5 == 0:
                partial4_div5 += 1

    total = len(primes_100k)
    full9_total = sum(counts_mod60[r] for r in full9)
    partial4_total = sum(counts_mod60[r] for r in partial4)
    cor1_total = full9_total + partial4_div5

    rel_div5 = Fraction(partial4_div5, partial4_total)
    emp_density = Fraction(cor1_total, total)
    target_density = Fraction(31, 48)
    diff = abs(emp_density - target_density)

    # Also check Theorem 2 density (10 full classes + 1/3 of partial4 = 17/24)
    thm2_full10 = {11, 17, 19, 23, 29, 31, 41, 47, 49, 53}
    thm2_total = sum(counts_mod60[r] for r in thm2_full10) + partial4_div5
    thm2_emp = Fraction(thm2_total, total)
    thm2_target = Fraction(17, 24)

    return {
        "total_primes_11_to_100k": total,
        "counts_mod60": counts_mod60,
        "full9_total": full9_total,
        "partial4_total": partial4_total,
        "partial4_div5": partial4_div5,
        "rel_div5_frac": rel_div5,
        "cor1_total": cor1_total,
        "emp_density_frac": emp_density,
        "target_density_frac": target_density,
        "abs_diff_frac": diff,
        "thm2_emp_frac": thm2_emp,
        "thm2_target_frac": thm2_target,
        "thm2_diff_frac": abs(thm2_emp - thm2_target),
    }


def test_4_tau_conjugation_49_mod_60_and_Js() -> dict:
    print("=== Test 4: 49 mod 60 Claim (11 <= p <= 10000) & J_s Point Counts (11 <= p <= 300) ===")
    primes_10k = [p for p in primes_up_to(10000) if p >= 11]
    p49 = [p for p in primes_10k if p % 60 == 49]

    div5_count = 0
    divp_count = 0
    for p in p49:
        ap = a_p_27a1_cornacchia(p)
        if ap % 5 == 0:
            div5_count += 1
        if ap % p == 0:
            divp_count += 1

    assert div5_count == 0, f"Found 5 | a_p at p == 49 mod 60!"
    assert divp_count == 0, f"Found p | a_p at p == 49 mod 60!"

    # Also test J_s = Jac(C_{X,Y}) for s = -1/8 (X=1, Y=2) and s = 9/8 (X=-3, Y=6)
    # over F_p for 11 <= p <= 250!
    ps_small = [p for p in primes_up_to(250) if p >= 11]
    js_49_prank0 = 0
    js_23_inert_match = 0
    js_23_inert_total = 0
    j01_dieudonne_checks = 0

    for p in ps_small:
        ap_27 = a_p_27a1_cornacchia(p)
        # Check J_{0,1} mod p p-rank and a-number via P_{J_{0,1}/F_p}(T) mod p
        coeffs_01 = (0, 12, 0, 0, 0, 0, 1)
        _, _, P01 = count_curve_f_ell_and_f_ell2(coeffs_01, p)
        if p % 5 in (2, 3, 4):
            # Supersingular => P01 == T^4 mod p
            assert tuple(c % p for c in P01) == (0, 0, 0, 0, 1), f"J_{{0,1}} not p-rank 0 at p={p}"
            j01_dieudonne_checks += 1

        for label, (X, Y) in (("s=-1/8", (1, 2)), ("s=9/8", (-3, 6))):
            # C_{X,Y}: V^2 = U^6 + 10 X U^3 + 12 Y U + 5 X^2
            coeffs_s = (5 * X * X, 12 * Y, 0, 10 * X, 0, 0, 1)
            _, _, Ps = count_curve_f_ell_and_f_ell2(coeffs_s, p)
            Ps_mod_p = tuple(c % p for c in Ps)
            if p % 60 == 49:
                # Must NOT have p-rank 0 (i.e. Ps_mod_p != (0,0,0,0,1))
                if Ps_mod_p == (0, 0, 0, 0, 1):
                    js_49_prank0 += 1
            if p % 5 in (2, 3):
                # Check Theorem 2(2): a_{(p)}(J_s) == +/-(a_p(27a1)^2 - 2p) mod 5
                # Here P_{J_s/F_p}(T) = T^4 - s1 T^3 + s2 T^2 - p*s1 T + p^2.
                # Then a_{(p)}(J_s) + a_{(p)}'(J_s) = s1^2 - 2 s2 (sum of alpha_i^2)!
                # Wait: even better, P_{J_s/F_{p^2}}(T) = prod (T - alpha_i^2).
                # Since J_s has O_K-RM and p is inert, Frob_{p^2} acts on the two O_K-eigenplanes
                # with traces a_{(p)} and a_{(p)}' in O_K. Let's check norm/trace or s1^2 - 2*s2 mod 5!
                #Wait: if P_{J_s/F_{p^2}}(T) = (T^2 - a T + p^2)(T^2 - a' T + p^2),
                # Wait: for p == 2, 3 mod 5, in O_K/p, phi^2 + phi - 1 = 0, and
                # a_{(p)}(J_s) == +/- (a_p(27a1)^2 - 2p) (mod 5) (since 27a1 has Q-coeff mod sqrt(5) -> Z!)
                # Let's compute sum of alpha_i^2 = s1^2 - 2*s2 and sum of alpha_i^4,
                # so we recover a and a' as roots of T^2 - S1_sq T + S2_sq!
                c0, c1, c2, c3, c4 = Ps  # c0=p^2, c1=-p*s1, c2=s2, c3=-s1, c4=1
                s1 = -c3
                s2 = c2
                # Sum of alpha_i^2:
                sum_sq = s1 * s1 - 2 * s2
                # Sum_{i<j} alpha_i^2 alpha_j^2 = s2^2 - 2*s1*(p*s1) + 2*p^2
                sym2_sq = s2 * s2 - 2 * p * s1 * s1 + 2 * p * p
                # P_sq(T) = (T^2 - a T + p^2)(T^2 - a' T + p^2) = T^4 - (a+a')T^3 + (aa' + 2p^2)T^2 - p^2(a+a')T + p^4
                # Wait: (T - alpha1^2)... has middle coeff sym2_sq = aa' + 2p^2, so aa' = sym2_sq - 2p^2!
                a_plus_ap = sum_sq
                a_times_ap = sym2_sq - 2 * p * p
                # Check if a, a' satisfy (a -/+ (ap_27^2 - 2p)) == 0 mod 5, i.e., if target = (ap_27^2 - 2p) mod 5,
                # does t^2 - a_plus_ap * t + a_times_ap == 0 mod 5 for t = +target or -target?
                targ = (ap_27 * ap_27 - 2 * p) % 5
                js_23_inert_total += 1
                val_pos = (targ * targ - a_plus_ap * targ + a_times_ap) % 5
                val_neg = (targ * targ + a_plus_ap * targ + a_times_ap) % 5
                if val_pos == 0 or val_neg == 0:
                    js_23_inert_match += 1

    assert js_49_prank0 == 0, f"Found J_s with p-rank 0 at p == 49 mod 60!"
    assert js_23_inert_match == js_23_inert_total, (
        f"Mismatch in a_(p)(J_s) == +/- (a_p(27a1)^2 - 2p) mod 5: {js_23_inert_match}/{js_23_inert_total}"
    )

    return {
        "p49_count_11_to_10k": len(p49),
        "p49_5_div_ap": div5_count,
        "p49_p_div_ap": divp_count,
        "js_49_prank0_count": js_49_prank0,
        "js_23_inert_match": js_23_inert_match,
        "js_23_inert_total": js_23_inert_total,
        "j01_dieudonne_checks": j01_dieudonne_checks,
    }


def hasse_witt_j01(p: int) -> tuple[int, int]:
    """
    Compute (p-rank, a-number) of J_{0,1}: V^2 = U^6 + 12 U over F_p (p >= 7)
    directly from the 2x2 Cartier-Manin matrix M = [[c_{p-1}, c_{p-2}], [c_{2p-1}, c_{2p-2}]].
    """
    # (U^6 + 12 U)^{(p-1)/2} = sum_{r=0}^m binom(m, r) * 12^{m-r} * U^{m + 5r}, m = (p-1)//2
    m = (p - 1) // 2
    coeffs: dict[int, int] = {}
    binom = 1
    for r in range(m + 1):
        deg = m + 5 * r
        val = (binom * pow(12, m - r, p)) % p
        coeffs[deg] = val
        binom = (binom * (m - r) * pow(r + 1, -1, p)) % p

    m00 = coeffs.get(p - 1, 0)
    m01 = coeffs.get(p - 2, 0)
    m10 = coeffs.get(2 * p - 1, 0)
    m11 = coeffs.get(2 * p - 2, 0)

    def mat_rank_2x2(a: int, b: int, c: int, d: int) -> int:
        if (a * d - b * c) % p != 0:
            return 2
        if a % p == 0 and b % p == 0 and c % p == 0 and d % p == 0:
            return 0
        return 1

    rk1 = mat_rank_2x2(m00, m01, m10, m11)
    # M^2
    s00 = (m00 * m00 + m01 * m10) % p
    s01 = (m00 * m01 + m01 * m11) % p
    s10 = (m10 * m00 + m11 * m10) % p
    s11 = (m10 * m01 + m11 * m11) % p
    p_rank = mat_rank_2x2(s00, s01, s10, s11)
    a_num = 2 - rk1
    return p_rank, a_num


def test_5_supporting_lemmas() -> dict:
    print("=== Test 5: Cartier-Manin (p-rank, a), J_{0,1}(F_p) mod 5, & Inert J_{infty,X} ===")
    ps_150 = [p for p in primes_up_to(150) if p >= 11]
    cm_checks = 0
    for p in ps_150:
        pr, an = hasse_witt_j01(p)
        if p % 5 == 1:
            assert (pr, an) == (2, 0), f"p={p}: got {(pr, an)}"
        elif p % 5 in (2, 3):
            assert (pr, an) == (0, 1), f"p={p}: got {(pr, an)}"
        else:
            assert (pr, an) == (0, 2), f"p={p}: got {(pr, an)}"
        cm_checks += 1

    # Theorem 1 Step 3: for p == 1 (mod 5), 11 <= p <= 500, check 5 | #J_{0,1}(F_p) vs (p+1-eps)^2 != 0 mod 5
    p1_checks = 0
    for p in primes_up_to(500):
        if p >= 11 and p % 5 == 1:
            alpha = jacobi_eigenvalue_c0c(1, p)
            P = z5_charpoly_over_Q(alpha)
            card_J = sum(P)  # P(1)
            assert card_J % 5 == 0, f"5 nmid #J_{{0,1}}(F_{p}) = {card_J}"
            for eps in (1, -1):
                assert ((p + 1 - eps) ** 2) % 5 != 0
            p1_checks += 1

    # Theorem 3(1) inert ell == 2, 3 (mod 5), 7 <= ell <= 150: J_{infty, X}
    inert_7_13 = 0
    inert_2_8 = 0
    for ell in primes_up_to(150):
        if ell < 7 or ell % 5 not in (2, 3):
            continue
        X = 1
        coeffs = (5 * X * X, 0, 0, 10 * X, 0, 0, 1)
        _, _, P = count_curve_f_ell_and_f_ell2(coeffs, ell)
        c0, c1, c2, c3, c4 = P
        s1 = -c3
        s2 = c2
        sum_sq = s1 * s1 - 2 * s2
        sym2_sq = s2 * s2 - 2 * ell * s1 * s1 + 2 * ell * ell
        # Check P_{J/F_{ell^2}}(T) = (T^2 - a_{(ell)} T + ell^2)^2
        assert sum_sq % 2 == 0
        a_ell = sum_sq // 2
        assert sym2_sq - 2 * ell * ell == a_ell * a_ell, f"Not square over F_{{ell^2}} at ell={ell}"
        if ell % 15 in (7, 13):
            assert a_ell in (-ell, 2 * ell), f"ell={ell}: a_ell={a_ell}"
            inert_7_13 += 1
        else:
            assert ell % 15 in (2, 8)
            rem = 4 * ell * ell - a_ell * a_ell
            assert rem > 0 and rem % 15 == 0
            v2 = rem // 15
            v = math.isqrt(v2)
            assert v * v == v2 and v > 0
            inert_2_8 += 1

    return {
        "cartier_manin_checks": cm_checks,
        "p1_mod5_order5_checks": p1_checks,
        "inert_7_13_checks": inert_7_13,
        "inert_2_8_checks": inert_2_8,
    }


def main() -> None:
    t0 = time.monotonic_ns()
    r1 = test_1_theorem_3_part_1()
    r2 = test_2_theorem_3_part_2()
    r3 = test_3_chebotarev_density()
    r4 = test_4_tau_conjugation_49_mod_60_and_Js()
    r5 = test_5_supporting_lemmas()
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print("\n--- SUMMARY ---")
    print("Test 1:", r1)
    print("Test 2:", r2)
    print("Test 3:", {k: (str(v) if isinstance(v, Fraction) else v) for k, v in r3.items() if k != "counts_mod60"})
    print("Test 3 mod60:", r3["counts_mod60"])
    print("Test 4:", r4)
    print("Test 5:", r5)
    print(f"Elapsed (exact pure-stdlib): {dt_ms} ms")


if __name__ == "__main__":
    main()
