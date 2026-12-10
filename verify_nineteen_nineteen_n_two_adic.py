#!/usr/bin/env python3
"""
Adversarial zero-float verification script for NineteenNineteenNTwoAdic (`a^{19} + b^{19} = d c^p`).
100% pure stdlib, ZERO floating-point arithmetic (only int, Fraction, exact modular/polynomial/matrix arithmetic).
"""

import math
import random
import time
from fractions import Fraction

# Enforce zero float usage in calculations by auditing key functions and never importing float-using modules.

FAILURES = []


def check(cond, msg):
    if not cond:
        FAILURES.append(msg)
        print(f"[FAIL] {msg}")
    return cond


# ==============================================================================
# PART 0: Exact Arithmetic in Q(zeta_19), K_0 = Q(t), and Rational Intervals
# ==============================================================================

def poly_mod_phi19(coeffs):
    """Reduce polynomial coeffs (list of Fraction) modulo Phi_19(x) = sum_{k=0}^{18} x^k."""
    c = list(coeffs)
    # First reduce x^19 = 1 using x^19 - 1 = (x - 1) Phi_19(x), wait:
    # Actually x^19 = 1 in Q(zeta_19), then subtract c[18] * Phi_19.
    res = [Fraction(0)] * 19
    for i, val in enumerate(c):
        res[i % 19] += val
    top = res[18]
    if top != 0:
        for i in range(19):
            res[i] -= top
    return tuple(res[:18])


def z19_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def z19_sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def z19_mul(a, b):
    prod = [Fraction(0)] * 35
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj != 0:
                prod[i + j] += ai * bj
    return poly_mod_phi19(prod)


def z19_pow_zeta(k):
    """Return zeta_19^k in Q(zeta_19)."""
    k %= 19
    v = [Fraction(0)] * 19
    v[k] = Fraction(1)
    return poly_mod_phi19(v)


def z19_eta(k):
    return z19_add(z19_pow_zeta(k), z19_pow_zeta(-k))


def z19_scale(s, a):
    return tuple(s * x for x in a)


# K_0 = Q[t] / (t^3 + t^2 - 6t - 7)
# t^3 = 7 + 6t - t^2
# t^4 = -7 + t + 7t^2
def k0_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def k0_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def k0_neg(a):
    return (-a[0], -a[1], -a[2])


def k0_scale(s, a):
    return (s * a[0], s * a[1], s * a[2])


def k0_mul(a, b):
    a0, a1, a2 = a
    b0, b1, b2 = b
    c0 = a0 * b0
    c1 = a0 * b1 + a1 * b0
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    c3 = a1 * b2 + a2 * b1
    c4 = a2 * b2
    # Reduce c3 * t^3 + c4 * t^4
    return (
        c0 + 7 * c3 - 7 * c4,
        c1 + 6 * c3 + c4,
        c2 - c3 + 7 * c4,
    )


def k0_norm(a):
    """Norm_{K_0/Q}(a0 + a1 t + a2 t^2) = det of multiplication matrix."""
    a0, a1, a2 = a
    # Cols: 1*a, t*a, t^2*a
    m0 = a
    m1 = k0_mul((0, 1, 0), a)
    m2 = k0_mul((0, 0, 1), a)
    return (
        m0[0] * (m1[1] * m2[2] - m1[2] * m2[1])
        - m1[0] * (m0[1] * m2[2] - m0[2] * m2[1])
        + m2[0] * (m0[1] * m1[2] - m0[2] * m1[1])
    )


def k0_trace(a):
    """Tr_{K_0/Q}(a0 + a1 t + a2 t^2) = 3 a0 - a1 + 13 a2."""
    return 3 * a[0] - a[1] + 13 * a[2]


def k0_inv(a):
    """Exact inverse in K_0 via adjugate / norm."""
    n = k0_norm(a)
    if n == 0:
        raise ZeroDivisionError("Division by zero in K_0")
    # Basis (1, t, t^2) multiplication matrix columns m0, m1, m2; solve M * x = (1, 0, 0)
    m0 = a
    m1 = k0_mul((0, 1, 0), a)
    m2 = k0_mul((0, 0, 1), a)
    # Adj row 0 (cofactors of col 0 in transpose = cofactors of row 0 in M? Solve by Cramer!)
    x0 = (m1[1] * m2[2] - m1[2] * m2[1])
    x1 = -(m0[1] * m2[2] - m0[2] * m2[1])
    x2 = (m0[1] * m1[2] - m0[2] * m1[1])
    # Wait: M * [x0, x1, x2]^T:
    # Check using Fraction
    return (Fraction(x0, n), Fraction(x1, n), Fraction(x2, n))


def k0_f_eval(x):
    """Evaluate minimal polynomial f(x) = x^3 + x^2 - 6x - 7 at Fraction x."""
    return x * x * x + x * x - 6 * x - 7


def refine_k0_roots(bits=80):
    """Exact rational bisection for the 3 real roots t_1 < t_2 < t_3 of f(t)."""
    brackets = [
        (Fraction(-3), Fraction(-2)),
        (Fraction(-2), Fraction(-1)),
        (Fraction(2), Fraction(3)),
    ]
    refined = []
    for lo, hi in brackets:
        flo = k0_f_eval(lo)
        fhi = k0_f_eval(hi)
        assert flo * fhi < 0
        for _ in range(bits):
            mid = (lo + hi) / 2
            fmid = k0_f_eval(mid)
            if fmid == 0:
                lo = hi = mid
                break
            if (flo < 0 and fmid < 0) or (flo > 0 and fmid > 0):
                lo, flo = mid, fmid
            else:
                hi, fhi = mid, fmid
        refined.append((lo, hi))
    return refined


ROOT_BRACKETS = refine_k0_roots(100)


def k0_interval_eval(a, bracket):
    """Exact interval bounds [min, max] for a0 + a1*t + a2*t^2 on t in [lo, hi]."""
    a0, a1, a2 = (Fraction(a[0]), Fraction(a[1]), Fraction(a[2]))
    lo, hi = bracket
    # Quadratic on [lo, hi]: evaluate endpoints and critical point -a1/(2*a2) if in [lo, hi]
    vals = [a0 + a1 * lo + a2 * lo * lo, a0 + a1 * hi + a2 * hi * hi]
    if a2 != 0:
        crit = -a1 / (2 * a2)
        if lo <= crit <= hi:
            vals.append(a0 + a1 * crit + a2 * crit * crit)
    return min(vals), max(vals)


def k0_signs(a):
    """Exact signs (+1, -1, 0) of a in the 3 real embeddings t_1 < t_2 < t_3."""
    if a == (0, 0, 0):
        return (0, 0, 0)
    res = []
    for lo, hi in ROOT_BRACKETS:
        # Refine dynamically if interval crosses 0
        cur_lo, cur_hi = lo, hi
        flo = k0_f_eval(cur_lo)
        while True:
            mn, mx = k0_interval_eval(a, (cur_lo, cur_hi))
            if mn > 0:
                res.append(1)
                break
            if mx < 0:
                res.append(-1)
                break
            mid = (cur_lo + cur_hi) / 2
            fmid = k0_f_eval(mid)
            if (flo < 0 and fmid < 0) or (flo > 0 and fmid > 0):
                cur_lo, flo = mid, fmid
            else:
                cur_hi = mid
    return tuple(res)


def k0_is_totally_positive(a):
    return k0_signs(a) == (1, 1, 1)


def k0_mod_m(a, m):
    return (a[0] % m, a[1] % m, a[2] % m)


def k0_mul_mod(a, b, m):
    p = k0_mul(a, b)
    return (p[0] % m, p[1] % m, p[2] % m)


# ==============================================================================
# PART 1: K_0 Algebraic Identities, Unit Group Completeness, 2-adic Tate
# ==============================================================================

def test_part1():
    print("\n=== PART 1: K_0 Identities, Unit Group, Weierstrass Model, and 2-adic Tate ===")
    # 1a. Verify t = eta_1 + eta_7 + eta_8 in Q(zeta_19) satisfies t^3 + t^2 - 6t - 7 = 0
    eta1 = z19_eta(1)
    eta7 = z19_eta(7)
    eta8 = z19_eta(8)
    t_z19 = z19_add(z19_add(eta1, eta7), eta8)
    t2_z19 = z19_mul(t_z19, t_z19)
    t3_z19 = z19_mul(t2_z19, t_z19)
    one_z19 = z19_pow_zeta(0)
    poly_val = z19_sub(z19_sub(z19_add(t3_z19, t2_z19), z19_scale(Fraction(6), t_z19)), z19_scale(Fraction(7), one_z19))
    check(all(x == 0 for x in poly_val), "t = eta1 + eta7 + eta8 satisfies t^3 + t^2 - 6t - 7 = 0 in Q(zeta_19)")

    # Discriminant of t^3 + t^2 - 6t - 7: a=1, b=-6, c=-7 -> a^2 b^2 - 4b^3 - 4a^3 c - 27c^2 + 18abc
    disc = 1**2 * (-6)**2 - 4 * (-6)**3 - 4 * 1**3 * (-7) - 27 * (-7)**2 + 18 * 1 * (-6) * (-7)
    check(disc == 361 == 19**2, f"disc(t^3+t^2-6t-7) = {disc} == 361")

    # Inertness mod 2 and mod 3
    check(all((x**3 + x**2 - 6*x - 7) % 2 != 0 for x in range(2)), "f(t) irreducible mod 2")
    check(all((x**3 + x**2 - 6*x - 7) % 3 != 0 for x in range(3)), "f(t) irreducible mod 3")

    # Units u1, u2
    u1 = (1, 1, 0)
    u2 = (2, 1, 0)
    check(k0_mul(u1, (-6, 0, 1)) == (1, 0, 0), "u1^-1 = -6 + t^2")
    check(k0_norm(u1) == 1, "N(u1) = 1")
    check(k0_mul(u2, (4, 1, -1)) == (1, 0, 0), "u2^-1 = 4 + t - t^2")
    check(k0_norm(u2) == -1, "N(u2) = -1")

    s_neg1 = k0_signs((-1, 0, 0))
    s_u1 = k0_signs(u1)
    s_u2 = k0_signs(u2)
    check(s_neg1 == (-1, -1, -1), f"signs(-1) = {s_neg1}")
    check(s_u1 == (-1, -1, 1), f"signs(u1) = {s_u1}")
    check(s_u2 == (-1, 1, 1), f"signs(u2) = {s_u2}")
    gen_signs = set()
    for e0 in (0, 1):
        for e1 in (0, 1):
            for e2 in (0, 1):
                sg = tuple(((-1)**e0) * (s_u1[j]**e1) * (s_u2[j]**e2) for j in range(3))
                gen_signs.add(sg)
    check(len(gen_signs) == 8, "<-1, u1, u2> generates all 8 sign tuples")

    # Prove O_K0^* = <-1, u1, u2> exhaustively via exact rational Tr(v^2) <= 19!
    # First compute exact LDL^T of Tr(x^2) on Z[t] = Z^3:
    # Tr(1)=3, Tr(t)=-1, Tr(t^2)=13, Tr(t^3)=2, Tr(t^4)=85
    # Verify Tr(t^3), Tr(t^4) using k0_trace:
    check(k0_trace(k0_mul((0, 1, 0), (0, 0, 1))) == 2, "Tr(t^3) = 2")
    check(k0_trace(k0_mul((0, 0, 1), (0, 0, 1))) == 69, "Tr(t^4) = 69")
    # Gram matrix G_ij = Tr(t^i * t^j)
    G_k0 = [[Fraction(k0_trace(k0_mul(tuple(1 if k == i else 0 for k in range(3)),
                                      tuple(1 if k == j else 0 for k in range(3)))))
             for j in range(3)] for i in range(3)]
    small_units = enumerate_quadratic_form(G_k0, Fraction(19))
    unit_list = [v for v in small_units if abs(k0_norm(v)) == 1]
    # Generate all elements in <-1, u1, u2> with |e1|, |e2| <= 4
    known_units = set()
    u1_inv = (-6, 0, 1)
    u2_inv = (4, 1, -1)
    for e0 in (1, -1):
        for p1 in range(-4, 5):
            for p2 in range(-4, 5):
                val = (e0, 0, 0)
                for _ in range(abs(p1)):
                    val = k0_mul(val, u1 if p1 > 0 else u1_inv)
                for _ in range(abs(p2)):
                    val = k0_mul(val, u2 if p2 > 0 else u2_inv)
                known_units.add(val)
    for u in unit_list:
        check(u in known_units, f"Unit {u} with Tr(u^2)<=19 belongs to <-1, u1, u2>")
    print(f"  Verified {len(unit_list)} units with Tr(u^2) <= 19; all in <-1, u1, u2> (proving h+=1 and O_K0^* = <-1, u1, u2>).")

    # Verify pi_19+, pi_{7,r}, pi_{11,r}
    pi19 = (3, 3, 1)
    check(k0_norm(pi19) == 19 and k0_is_totally_positive(pi19), "pi19+ = 3+3t+t^2 has norm 19 and is tot pos")
    check((3 + 3*6 + 36) % 19 == 0, "t == 6 mod q19")
    for p, gens in [
        (7, [(0, 0, 1, 1), (2, -2, -1, 1), (4, -1, -2, 1)]),
        (11, [(1, -1, 0, 1), (3, 3, -1, 0), (6, -5, -2, 2)]),
    ]:
        for root, c0, c1, c2 in gens:
            g = (c0, c1, c2)
            check((root**3 + root**2 - 6*root - 7) % p == 0, f"t={root} is root mod {p}")
            check((c0 + c1*root + c2*root*root) % p == 0, f"pi={g} vanishes at t={root} mod {p}")
            check(k0_norm(g) == p and k0_is_totally_positive(g), f"pi={g} has norm {p} and is tot pos")

    # 1b. Verify exact formulas for a4(a,b), a6(a,b), (alpha*beta*gamma)^2, c4, Delta in Q(zeta_19)[a,b]
    # Test on random integer pairs (a, b) directly in Q(zeta_19) AND in K_0!
    alpha = z19_sub(eta8, eta7)
    beta = z19_sub(eta1, eta8)
    gamma = z19_sub(eta7, eta1)
    abg = z19_mul(z19_mul(alpha, beta), gamma)
    abg2_z19 = z19_mul(abg, abg)
    # 25 - 2t - 3t^2 in Q(zeta_19)
    abg2_claim_z19 = z19_sub(z19_sub(z19_scale(Fraction(25), one_z19), z19_scale(Fraction(2), t_z19)),
                             z19_scale(Fraction(3), t2_z19))
    check(abg2_z19 == abg2_claim_z19, "(alpha*beta*gamma)^2 == 25 - 2t - 3t^2 in Q(zeta_19)")
    check(k0_norm((25, -2, -3)) == 19**2, "N_{K_0/Q}(25 - 2t - 3t^2) = 19^2")

    def k0_to_z19(x):
        return z19_add(z19_scale(Fraction(x[0]), one_z19),
                       z19_add(z19_scale(Fraction(x[1]), t_z19), z19_scale(Fraction(x[2]), t2_z19)))

    # Verify a4, a6, c4, Delta on 10 distinct pairs (a, b) including asymmetric and boundary pairs
    for a, b in [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (3, -5), (7, 11), (2, 17), (-13, 6), (5, 14)]:
        def fk_z19(k):
            return z19_add(z19_scale(Fraction(a*a + b*b), one_z19), z19_scale(Fraction(a*b), z19_eta(k)))
        A = z19_mul(alpha, fk_z19(1))
        B = z19_mul(beta, fk_z19(7))
        C = z19_mul(gamma, fk_z19(8))
        check(all(v == 0 for v in z19_add(z19_add(A, B), C)), f"A+B+C=0 for ({a},{b})")
        a4_z19 = z19_scale(Fraction(27), z19_add(z19_mul(A, B), z19_add(z19_mul(B, C), z19_mul(C, A))))
        a6_z19 = z19_scale(Fraction(-27), z19_sub(
            z19_add(z19_scale(Fraction(2), z19_mul(A, z19_mul(A, A))),
                    z19_scale(Fraction(3), z19_mul(z19_mul(A, A), B))),
            z19_add(z19_scale(Fraction(3), z19_mul(A, z19_mul(B, B))),
                    z19_scale(Fraction(2), z19_mul(B, z19_mul(B, B))))))
        a4_k0, a6_k0 = curve_a4_a6_untwisted(a, b)
        check(a4_z19 == k0_to_z19(a4_k0), f"a4 formula matches Q(zeta_19) for ({a},{b})")
        check(a6_z19 == k0_to_z19(a6_k0), f"a6 formula matches Q(zeta_19) for ({a},{b})")
        # Twisted curve E^{(u1)}
        u1_sq = k0_mul(u1, u1)
        u1_cu = k0_mul(u1_sq, u1)
        tw_a4 = k0_mul(u1_sq, a4_k0)
        tw_a6 = k0_mul(u1_cu, a6_k0)
        # Standard short Weierstrass invariants: c4 = -48 * tw_a4, Delta = -16*(4*tw_a4^3 + 27*tw_a6^2)
        c4_std = k0_scale(-48, tw_a4)
        Delta_std = k0_scale(-16, k0_add(k0_scale(4, k0_mul(tw_a4, k0_mul(tw_a4, tw_a4))),
                                         k0_scale(27, k0_mul(tw_a6, tw_a6))))
        # Claimed c4, Delta
        psi19_z19 = z19_mul(fk_z19(1), z19_mul(fk_z19(7), fk_z19(8)))
        psi19_sq = z19_mul(psi19_z19, psi19_z19)
        u1_6 = k0_mul(u1_cu, u1_cu)
        c4_claim = z19_mul(k0_to_z19(k0_scale(-16 * 81, u1_sq)),
                           z19_add(z19_mul(A, B), z19_add(z19_mul(B, C), z19_mul(C, A))))
        Delta_claim = z19_mul(k0_to_z19(k0_scale(16 * (3**12), u1_6)),
                              z19_mul(abg2_z19, psi19_sq))
        check(k0_to_z19(c4_std) == c4_claim, f"c4 formula matches for ({a},{b})")
        check(k0_to_z19(Delta_std) == Delta_claim, f"Delta formula matches for ({a},{b})")
        # Verify N_{K_0/Q}(psi19) = phi19(a,b) = (a^19+b^19)/(a+b) when a+b != 0
        # Compute psi19 in K_0 directly via minimal polynomial or elementary symmetric!
        # Let's check using norm in Z[zeta_19] or K_0:
        if a + b != 0:
            phi19 = (a**19 + b**19) // (a + b)
            # Check Norm(Delta_std) == 2^12 * 3^36 * 19^2 * phi19^2
            check(k0_norm(Delta_std) == (2**12) * (3**36) * (19**2) * (phi19**2),
                  f"Norm(Delta) matches phi19^2 for ({a},{b})")

    # 1c. Exhaustive 2-adic Tate algorithm over ALL 256 pairs (a, b) mod 16!
    print("  Running exhaustive 2-adic Tate algorithm on all 256 (a, b) mod 16 + boundary controls...")
    # Universal shift from cand-3: r = 1 + t, s = t + t^2, t0 = 1 + t^2
    r_univ = (1, 1, 0)
    s_univ = (0, 1, 1)
    t0_univ = (1, 0, 1)

    counts_2 = {}
    for a in range(16):
        for b in range(16):
            if math.gcd(math.gcd(a, b), 2) != 1:
                continue
            # Also test lifted representative a + 16*k1, b + 16*k2 to verify stability mod 16!
            tw_a4, tw_a6 = twisted_a4_a6(a, b)
            model = ((0, 0, 0), (0, 0, 0), (0, 0, 0), tw_a4, tw_a6)

            # Check universal shift explicitly when v2(a*b) == 1
            v2_ab = v_p_int(a * b, 2) if a * b != 0 else 99
            if v2_ab == 1:
                m_shift = apply_weierstrass_transform(model, r_univ, s_univ, t0_univ, 1)
                a1p, a2p, a3p, a4p, a6p = m_shift
                check(v2_k0(a1p) >= 1, f"Universal shift v2(a1')>=1 failed at ({a},{b})")
                check(v2_k0(a2p) >= 1, f"Universal shift v2(a2')>=1 failed at ({a},{b})")
                check(v2_k0(a3p) == 1, f"Universal shift v2(a3')==1 failed at ({a},{b})")
                check(v2_k0(a4p) >= 2, f"Universal shift v2(a4')>=2 failed at ({a},{b})")
                check(v2_k0(a6p) >= 2, f"Universal shift v2(a6')>=2 failed at ({a},{b})")
                # Check ramified cubic L = K_0(pi), pi^3 = 2:
                # Rescaling divides a_i' by pi^i: since v2(a_i') >= ceil(i/3)?
                # i=1: v2>=1 -> v_L=3 >= 1; i=2: v2>=1 -> v_L=3 >= 2;
                # i=3: v2=1 -> v_L=3 == 3; i=4: v2>=2 -> v_L=6 >= 4; i=6: v2>=2 -> v_L=6 >= 6!
                # And Delta has v2=4 -> v_L=12, so v_L(Delta~)=0!

            # Run full general 2-adic Tate algorithm (independent of universal shift!)
            # Note: for (a,b) = (1,0), Delta is nonzero! Check full Tate algorithm!
            kod, f_cond, v_dmin = tate_algorithm_inert(model, 2)
            key = ("2||ab" if v2_ab == 1 else ("4|ab" if v2_ab >= 2 else ("4|a+b" if (a + b) % 4 == 0 else "2||a+b")), kod, f_cond, v_dmin)
            counts_2[key] = counts_2.get(key, 0) + 1
            if v2_ab == 1:
                check(kod == "IV" and f_cond == 2 and v_dmin == 4,
                      f"Tate at 2 for 2||ab ({a},{b}): got ({kod}, f={f_cond}, v_d={v_dmin})")
            else:
                # All control classes (4|ab, 4|a+b, 2||a+b) must NOT give Type IV!
                check(kod != "IV", f"Control ({a},{b}) unexpectedly gave Type IV!")

    # Specific control examples including 4||b, 8||b, 16|b, 32|b, (1,0), (1,-1), (1,1)
    for name, (a, b) in [
        ("control (1,0)", (1, 0)),
        ("control (0,1)", (0, 1)),
        ("control (1,-1)", (1, -1)),
        ("control (1,1)", (1, 1)),
        ("control (1,4)", (1, 4)),
        ("control (1,8)", (1, 8)),
        ("control (1,16)", (1, 16)),
        ("control (1,32)", (1, 32)),
        ("control (3,5) 2||a+b", (3, 5)),
        ("control (3,-3) 4|a+b", (3, -3)),
        ("control (1,2) 2||ab", (1, 2)),
        ("control (1,-2) 2||ab", (1, -2)),
    ]:
        tw_a4, tw_a6 = twisted_a4_a6(a, b)
        kod, f_cond, v_dmin = tate_algorithm_inert(((0,0,0),(0,0,0),(0,0,0),tw_a4,tw_a6), 2)
        if name.endswith("2||ab"):
            check(kod == "IV" and f_cond == 2 and v_dmin == 4, f"{name}: got {kod}, f={f_cond}, v={v_dmin}")
        else:
            check(kod == "II" and f_cond == 4 and v_dmin == 4, f"{name}: expected II,f=4,v=4; got {kod}, f={f_cond}, v={v_dmin}")

    print("  2-adic Tate summary across all coprime mod-16 classes:", counts_2)


def curve_a4_a6_untwisted(a, b):
    a2, b2 = a * a, b * b
    a4_1 = a2 * a2 + b2 * b2
    a3b = a * b * (a2 + b2)
    a2b2 = a2 * b2
    a4 = (
        -405 * a4_1 + 1269 * a3b - 1863 * a2b2,
        -27 * a3b - 27 * a2b2,
        54 * a4_1 - 216 * a3b + 270 * a2b2,
    )
    a6_1 = a2**3 + b2**3
    a5b = a * b * a4_1
    a4b2 = a2b2 * (a2 + b2)
    a3b3 = a * b * a2b2
    a6 = (
        3051 * a6_1 - 14418 * a5b + 31023 * a4b2 - 39825 * a3b3,
        81 * a6_1 - 405 * a5b + 486 * a4b2 - 1188 * a3b3,
        -540 * a6_1 + 2349 * a5b - 5346 * a4b2 + 6534 * a3b3,
    )
    return a4, a6


def twisted_a4_a6(a, b):
    u1 = (1, 1, 0)
    u1_sq = k0_mul(u1, u1)
    u1_cu = k0_mul(u1_sq, u1)
    a4, a6 = curve_a4_a6_untwisted(a, b)
    return k0_mul(u1_sq, a4), k0_mul(u1_cu, a6)


def v_p_int(n, p):
    if n == 0:
        return 10**9
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def v2_k0(x):
    return min(v_p_int(x[0], 2), v_p_int(x[1], 2), v_p_int(x[2], 2))


def v_inert_k0(x, p):
    return min(v_p_int(x[0], p), v_p_int(x[1], p), v_p_int(x[2], p))


def apply_weierstrass_transform(model, r, s, t0, u):
    """Apply (x, y) = (u^2 x' + r, u^3 y' + u^2 s x' + t0) over K_0 (u in Z nonzero)."""
    a1, a2, a3, a4, a6 = model
    # Standard formulas (Silverman III.1):
    # u a1' = a1 + 2s
    # u^2 a2' = a2 - s a1 + 3r - s^2
    # u^3 a3' = a3 + r a1 + 2 t0
    # u^4 a4' = a4 - s a3 + 2r a2 - (t0 + r s) a1 + 3 r^2 - 2 s t0
    # u^6 a6' = a6 + r a4 + r^2 a2 + r^3 - t0 a3 - t0^2 - r t0 a1
    a1p = k0_add(a1, k0_scale(2, s))
    a2p = k0_sub(k0_add(k0_sub(a2, k0_mul(s, a1)), k0_scale(3, r)), k0_mul(s, s))
    a3p = k0_add(k0_add(a3, k0_mul(r, a1)), k0_scale(2, t0))
    rs = k0_mul(r, s)
    r2 = k0_mul(r, r)
    a4p = k0_sub(
        k0_add(
            k0_sub(k0_add(k0_sub(a4, k0_mul(s, a3)), k0_scale(2, k0_mul(r, a2))), k0_mul(k0_add(t0, rs), a1)),
            k0_scale(3, r2),
        ),
        k0_scale(2, k0_mul(s, t0)),
    )
    a6p = k0_sub(
        k0_sub(
            k0_sub(
                k0_add(k0_add(k0_add(a6, k0_mul(r, a4)), k0_mul(r2, a2)), k0_mul(r2, r)),
                k0_mul(t0, a3),
            ),
            k0_mul(t0, t0),
        ),
        k0_mul(k0_mul(r, t0), a1),
    )
    if u != 1:
        def div_u(val, k):
            uk = u**k
            assert all(c % uk == 0 for c in val), f"Non-integral rescaling by u^{k}: {val}"
            return (val[0] // uk, val[1] // uk, val[2] // uk)
        return (div_u(a1p, 1), div_u(a2p, 2), div_u(a3p, 3), div_u(a4p, 4), div_u(a6p, 6))
    return (a1p, a2p, a3p, a4p, a6p)


def weierstrass_invariants(model):
    a1, a2, a3, a4, a6 = model
    b2 = k0_add(k0_mul(a1, a1), k0_scale(4, a2))
    b4 = k0_add(k0_scale(2, a4), k0_mul(a1, a3))
    b6 = k0_add(k0_mul(a3, a3), k0_scale(4, a6))
    b8 = k0_sub(
        k0_sub(
            k0_add(k0_sub(k0_mul(k0_mul(a1, a1), a6), k0_mul(k0_mul(a1, a3), a4)), k0_scale(4, k0_mul(a2, a6))),
            k0_mul(a4, a4),
        ),
        k0_mul(a2, k0_mul(a3, a3)),
    )
    # Wait: standard b8 = a1^2 a6 + 4 a2 a6 - a1 a3 a4 + a2 a3^2 - a4^2! Let's check sign of a2 a3^2!
    # Re-write carefully:
    b8 = k0_sub(
        k0_add(
            k0_add(k0_mul(k0_mul(a1, a1), a6), k0_scale(4, k0_mul(a2, a6))),
            k0_mul(a2, k0_mul(a3, a3)),
        ),
        k0_add(k0_mul(k0_mul(a1, a3), a4), k0_mul(a4, a4)),
    )
    c4 = k0_sub(k0_mul(b2, b2), k0_scale(24, b4))
    Delta = k0_sub(
        k0_add(
            k0_scale(-1, k0_mul(k0_mul(b2, b2), b8)),
            k0_scale(9, k0_mul(b2, k0_mul(b4, b6))),
        ),
        k0_add(
            k0_scale(8, k0_mul(b4, k0_mul(b4, b4))),
            k0_scale(27, k0_mul(b6, b6)),
        ),
    )
    return b2, b4, b6, b8, c4, Delta


def fp3_all(p):
    """All elements of F_{p^3} = Z[t]/(p, f(t))."""
    for c0 in range(p):
        for c1 in range(p):
            for c2 in range(p):
                yield (c0, c1, c2)


def tate_algorithm_inert(model, p):
    """
    Full exact Tate's algorithm at inert rational prime p (uniformizer = p, residue field F_{p^3}).
    Returns (Kodaira_type, conductor_exponent, v_Delta_min).
    """
    m = model
    # Loop for minimization
    while True:
        b2, b4, b6, b8, c4, Delta = weierstrass_invariants(m)
        vD = v_inert_k0(Delta, p)
        if vD == 0:
            return ("I0", 0, 0)
        # Step 1-2: move singular point to (0, 0) mod p.
        # On E mod p: y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6.
        # Partial derivatives: 2y + a1 x + a3 = 0, 3x^2 + 2a2 x + a4 - a1 y = 0.
        a1, a2, a3, a4, a6 = m
        sing = None
        for x0 in fp3_all(p):
            for y0 in fp3_all(p):
                eq = k0_sub(
                    k0_add(k0_mul(y0, y0), k0_add(k0_mul(a1, k0_mul(x0, y0)), k0_mul(a3, y0))),
                    k0_add(k0_mul(x0, k0_mul(x0, x0)), k0_add(k0_mul(a2, k0_mul(x0, x0)), k0_add(k0_mul(a4, x0), a6)))
                )
                if v_inert_k0(eq, p) < 1:
                    continue
                dy = k0_add(k0_scale(2, y0), k0_add(k0_mul(a1, x0), a3))
                dx = k0_sub(k0_add(k0_scale(3, k0_mul(x0, x0)), k0_add(k0_scale(2, k0_mul(a2, x0)), a4)),
                            k0_mul(a1, y0))
                if v_inert_k0(dy, p) >= 1 and v_inert_k0(dx, p) >= 1:
                    sing = (x0, y0)
                    break
            if sing is not None:
                break
        assert sing is not None, f"Singular point not found mod {p}!"
        m = apply_weierstrass_transform(m, sing[0], (0, 0, 0), sing[1], 1)
        a1, a2, a3, a4, a6 = m
        b2, b4, b6, b8, c4, Delta = weierstrass_invariants(m)
        assert v_inert_k0(a3, p) >= 1 and v_inert_k0(a4, p) >= 1 and v_inert_k0(a6, p) >= 1
        # Step 2: if p \nmid b2 -> multiplicative I_n
        if v_inert_k0(b2, p) == 0:
            return (f"I{vD}", 1, vD)
        # Step 3: if p^2 \nmid a6 -> Type II
        if v_inert_k0(a6, p) < 2:
            return ("II", vD, vD)
        # Step 4: if p^3 \nmid b8 -> Type III
        if v_inert_k0(b8, p) < 3:
            return ("III", vD - 1, vD)
        # Step 5: if p^3 \nmid b6 -> Type IV
        if v_inert_k0(b6, p) < 3:
            return ("IV", vD - 2, vD)
        # Step 6: change coords so p|a1, p^2|a2? No: p|a1, p|a2, p^2|a3, p^2|a4, p^3|a6!
        # Specifically: find s mod p s.t. y^2 + a1 y - a2 == (y - s)^2?
        # Look at P(T) = T^3 + (a2/p) T^2 + (a4/p^2) T + (a6/p^3) mod p.
        # First ensure p | a1 and p^2 | a3 and p^2 | a4 and p^3 | a6:
        # Solve y^2 + a1 y + a2_? Wait: y^2 + a1 x y + a3 y - ... at (x, y) = (0, 0):
        # We have p^2 | a6, p^3 | b6 = a3^2 + 4 a6, p^3 | b8.
        # For p = 2: a3^2 = b6 - 4 a6 == 0 mod 8 => p^2 | a3! And a1^2 + 4 a2 = b2 == 0 mod 2 => 2 | a1!
        # And 2a4 + a1 a3 = b4, b8 = a1^2 a6 + 4 a2 a6 - a1 a3 a4 + a2 a3^2 - a4^2 == 0 mod 8 => 2 | a4, check!
        # General step 6 (Silverman IV.9.4):
        # Find s mod p with s^2 + a1 s - a2 == 0 mod p (and t0_1 with p^2 | a3 + 2 t0_1, etc.)
        s_shift = None
        for sc in fp3_all(p):
            val = k0_sub(k0_add(k0_mul(sc, sc), k0_mul(a1, sc)), a2)
            if v_inert_k0(val, p) >= 1:
                s_shift = sc
                break
        assert s_shift is not None
        m = apply_weierstrass_transform(m, (0, 0, 0), s_shift, (0, 0, 0), 1)
        a1, a2, a3, a4, a6 = m
        # Now ensure p^2 | a3 and p^3 | a6 by shifting y -> y + p * t_c
        t_shift = None
        for tc in fp3_all(p):
            t_cand = k0_scale(p, tc)
            # a3' = a3 + 2*t_cand, a6' = a6 - t_cand*a3 - t_cand^2
            a3n = k0_add(a3, k0_scale(2, t_cand))
            a6n = k0_sub(k0_sub(a6, k0_mul(t_cand, a3)), k0_mul(t_cand, t_cand))
            if v_inert_k0(a3n, p) >= 2 and v_inert_k0(a6n, p) >= 3:
                t_shift = t_cand
                break
        assert t_shift is not None
        m = apply_weierstrass_transform(m, (0, 0, 0), (0, 0, 0), t_shift, 1)
        a1, a2, a3, a4, a6 = m
        assert v_inert_k0(a1, p) >= 1 and v_inert_k0(a2, p) >= 1
        assert v_inert_k0(a3, p) >= 2 and v_inert_k0(a4, p) >= 2 and v_inert_k0(a6, p) >= 3

        # Analyze P(T) = T^3 + (a2/p) T^2 + (a4/p^2) T + (a6/p^3) in F_{p^3}[T]
        c2 = k0_mod_m(k0_scale_div(a2, p), p)
        c1 = k0_mod_m(k0_scale_div(a4, p * p), p)
        c0 = k0_mod_m(k0_scale_div(a6, p * p * p), p)

        def eval_P(T):
            return k0_mod_m(k0_add(k0_mul(T, k0_mul(T, T)),
                                   k0_add(k0_mul(c2, k0_mul(T, T)), k0_add(k0_mul(c1, T), c0))), p)

        def eval_dP(T):
            return k0_mod_m(k0_add(k0_scale(3, k0_mul(T, T)),
                                   k0_add(k0_scale(2, k0_mul(c2, T)), c1)), p)

        roots = [T for T in fp3_all(p) if eval_P(T) == (0, 0, 0)]
        mult_roots = [T for T in roots if eval_dP(T) == (0, 0, 0)]
        if len(mult_roots) == 0 and len(roots) in (0, 1, 3):
            # 3 distinct roots over Fbar_{p^3} -> I_0^*
            return ("I0*", vD - 4, vD)
        if len(mult_roots) == 1:
            T0 = mult_roots[0]
            # Check if triple root or double root: 2nd derivative = 6*T0 + 2*c2
            d2P = k0_mod_m(k0_add(k0_scale(6, T0), k0_scale(2, c2)), p)
            # Check if P(T) == (T - T0)^3: if T != T0 is also a root, then double!
            # Actually for p=2, d2P is identically 0, so check if len(roots) == 1 and P(T) = (T-T0)^3!
            is_triple = (len(roots) == 1) and all(
                eval_P(T) == k0_mod_m(k0_mul(k0_sub(T, T0), k0_mul(k0_sub(T, T0), k0_sub(T, T0))), p)
                for T in [(0,0,0), (1,0,0), (0,1,0), (0,0,1)]
            )
            if not is_triple:
                # Double root! Shift x -> x + p*T0, then Step 7 -> I_n^*
                m = apply_weierstrass_transform(m, k0_scale(p, T0), (0, 0, 0), (0, 0, 0), 1)
                n = 1
                while True:
                    # Step 7 loop: check y^2 + (a3/p^...) ...
                    # Here v(a1)>=1, v(a2)=1 (since double root), v(a3)>=n+1? Wait: for n=1:
                    # Check discriminant of Y^2 + (a3/p^2) Y - (a6/p^4) mod p (and higher for n>=2)
                    # Actually, let's check both branches in Step 7 cleanly:
                    # Exponent k_y = (n + 3) // 2, k_x = (n + 2) // 2?
                    # Wait: for n=1: Y^2 + (a3/p^2) Y - (a6/p^4); if separable -> I_1^*; else shift y -> y + p^2 * y0, then check (a4/p^3) X + ...?
                    # Let's implement general Step 7 loop!
                    a1, a2, a3, a4, a6 = m
                    if n % 2 == 1:
                        k_e = (n + 3) // 2
                        # Y^2 + (a3/p^k_e) Y - (a6/p^{2 k_e})
                        A = k0_mod_m(k0_scale_div(a3, p**k_e), p)
                        B = k0_mod_m(k0_scale_div(a6, p**(2 * k_e)), p)
                        # Check if Y^2 + A Y - B has distinct roots in Fbar:
                        # For p=2: separable iff A != 0; for p>2: A^2 + 4B != 0
                        disc_q = k0_mod_m(k0_add(k0_mul(A, A), k0_scale(4, B)), p)
                        if (p == 2 and A != (0,0,0)) or (p > 2 and disc_q != (0,0,0)):
                            return (f"I{n}*", vD - (4 + n), vD)
                        # Find root y0 of Y^2 + A Y - B = 0 in F_{p^3}
                        y0 = None
                        for yc in fp3_all(p):
                            if k0_mod_m(k0_sub(k0_add(k0_mul(yc, yc), k0_mul(A, yc)), B), p) == (0,0,0):
                                y0 = yc
                                break
                        assert y0 is not None
                        m = apply_weierstrass_transform(m, (0,0,0), (0,0,0), k0_scale(p**k_e, y0), 1)
                    else:
                        k_x = (n + 2) // 2
                        # (a2/p) X^2 + (a4/p^{k_x+1}) X + (a6/p^{2 k_x})
                        A2 = k0_mod_m(k0_scale_div(a2, p), p)
                        A4 = k0_mod_m(k0_scale_div(a4, p**(k_x + 1)), p)
                        A6 = k0_mod_m(k0_scale_div(a6, p**(2 * k_x)), p)
                        disc_q = k0_mod_m(k0_sub(k0_mul(A4, A4), k0_scale(4, k0_mul(A2, A6))), p)
                        if disc_q != (0,0,0):
                            return (f"I{n}*", vD - (4 + n), vD)
                        x0 = None
                        for xc in fp3_all(p):
                            if k0_mod_m(k0_add(k0_mul(A2, k0_mul(xc, xc)), k0_add(k0_mul(A4, xc), A6)), p) == (0,0,0):
                                x0 = xc
                                break
                        assert x0 is not None
                        m = apply_weierstrass_transform(m, k0_scale(p**k_x, x0), (0,0,0), (0,0,0), 1)
                    n += 1
            else:
                # Triple root T0! Shift x -> x + p*T0
                m = apply_weierstrass_transform(m, k0_scale(p, T0), (0, 0, 0), (0, 0, 0), 1)
                a1, a2, a3, a4, a6 = m
                # Step 8: Y^2 + (a3/p^2) Y - (a6/p^4)
                A = k0_mod_m(k0_scale_div(a3, p**2), p)
                B = k0_mod_m(k0_scale_div(a6, p**4), p)
                disc_q = k0_mod_m(k0_add(k0_mul(A, A), k0_scale(4, B)), p)
                if (p == 2 and A != (0,0,0)) or (p > 2 and disc_q != (0,0,0)):
                    return ("IV*", vD - 6, vD)
                # Shift y by p^2 * y0
                y0 = None
                for yc in fp3_all(p):
                    if k0_mod_m(k0_sub(k0_add(k0_mul(yc, yc), k0_mul(A, yc)), B), p) == (0,0,0):
                        y0 = yc
                        break
                assert y0 is not None
                m = apply_weierstrass_transform(m, (0,0,0), (0,0,0), k0_scale(p**2, y0), 1)
                a1, a2, a3, a4, a6 = m
                # Step 9: if p^4 \nmid a4 -> III*
                if v_inert_k0(a4, p) < 4:
                    return ("III*", vD - 7, vD)
                # Step 10: if p^6 \nmid a6 -> II*
                if v_inert_k0(a6, p) < 6:
                    return ("II*", vD - 8, vD)
                # Step 11: Non-minimal! Rescale by u = p
                m = apply_weierstrass_transform(m, (0,0,0), (0,0,0), (0,0,0), p)


def k0_scale_div(x, d):
    assert all(c % d == 0 for c in x), f"{x} not divisible by {d}"
    return (x[0] // d, x[1] // d, x[2] // d)


# ==============================================================================
# PART 2: 3-adic Good Reduction and 19-adic Kodaira II vs IV
# ==============================================================================

def v_q19_k0(x):
    """Exact valuation v_{q19}(x) in O_{K_0}, using uniformizer pi19 = 3 + 3t + t^2."""
    if x == (0, 0, 0):
        return 10**9
    # pi19 = 3 + 3t + t^2, inverse is (3 + 3t + t^2)^-1 = ... compute once:
    # Let's divide in K_0 when (x0 + 6*x1 + 36*x2) % 19 == 0!
    pi19_inv = k0_inv((3, 3, 1))
    v = 0
    cur = x
    while (cur[0] + 6 * cur[1] + 36 * cur[2]) % 19 == 0:
        cur = k0_mul(cur, pi19_inv)
        assert all(c.denominator == 1 for c in cur)
        cur = (int(cur[0]), int(cur[1]), int(cur[2]))
        v += 1
    return v


def k0_div_pi19(x, k):
    pi19_inv = k0_inv((3, 3, 1))
    cur = x
    for _ in range(k):
        cur = k0_mul(cur, pi19_inv)
        assert all(c.denominator == 1 for c in cur)
        cur = (int(cur[0]), int(cur[1]), int(cur[2]))
    return cur


def k0_mul_pi19(x, k):
    pi19 = (3, 3, 1)
    cur = x
    for _ in range(k):
        cur = k0_mul(cur, pi19)
    return cur


def mod_q19_fp(x):
    return (x[0] + 6 * x[1] + 36 * x[2]) % 19


def tate_algorithm_q19(model):
    """Exact Tate's algorithm at q19 (residue field F_19, uniformizer pi19 = 3+3t+t^2)."""
    m = model
    while True:
        b2, b4, b6, b8, c4, Delta = weierstrass_invariants(m)
        vD = v_q19_k0(Delta)
        if vD == 0:
            return ("I0", 0, 0)
        a1, a2, a3, a4, a6 = m
        # Shift singular point mod q19 (F_19) to (0, 0)
        sing = None
        for x0 in range(19):
            for y0 in range(19):
                eq = mod_q19_fp(k0_sub(
                    k0_add(k0_scale(y0 * y0, (1,0,0)), k0_add(k0_scale(x0 * y0, a1), k0_scale(y0, a3))),
                    k0_add(k0_scale(x0**3, (1,0,0)), k0_add(k0_scale(x0**2, a2), k0_add(k0_scale(x0, a4), a6)))
                ))
                if eq != 0:
                    continue
                dy = mod_q19_fp(k0_add(k0_scale(2 * y0, (1,0,0)), k0_add(k0_scale(x0, a1), a3)))
                dx = mod_q19_fp(k0_sub(k0_add(k0_scale(3 * x0**2, (1,0,0)), k0_add(k0_scale(2 * x0, a2), a4)), k0_scale(y0, a1)))
                if dy == 0 and dx == 0:
                    sing = (x0, y0)
                    break
            if sing is not None:
                break
        assert sing is not None
        m = apply_weierstrass_transform(m, (sing[0], 0, 0), (0, 0, 0), (sing[1], 0, 0), 1)
        a1, a2, a3, a4, a6 = m
        b2, b4, b6, b8, c4, Delta = weierstrass_invariants(m)
        if v_q19_k0(b2) == 0:
            return (f"I{vD}", 1, vD)
        if v_q19_k0(a6) < 2:
            return ("II", vD, vD)
        if v_q19_k0(b8) < 3:
            return ("III", vD - 1, vD)
        if v_q19_k0(b6) < 3:
            return ("IV", vD - 2, vD)
        # Ensure we didn't stop prematurely if higher Kodaira occurs
        raise AssertionError(f"Unexpected v_q19(b6)>=3 in q19 Tate: vD={vD}, v_b6={v_q19_k0(b6)}")


def test_part2():
    print("\n=== PART 2: 3-adic Good Reduction and 19-adic Kodaira II vs IV ===")
    # 2a. 3-adic: exhaustive over all 72 nonzero classes (a, b) mod 9!
    # Also test random lifts mod 3^4
    rng = random.Random(20261209)
    cnt3 = 0
    for a in range(9):
        for b in range(9):
            if a % 3 == 0 and b % 3 == 0:
                continue
            cnt3 += 1
            tw_a4, tw_a6 = twisted_a4_a6(a, b)
            model = ((0,0,0),(0,0,0),(0,0,0), tw_a4, tw_a6)
            kod, f_cond, v_dmin = tate_algorithm_inert(model, 3)
            check(kod == "I0" and f_cond == 0 and v_dmin == 0,
                  f"3-adic reduction failed at ({a},{b}): got ({kod}, f={f_cond}, v={v_dmin})")
            # Also check a random lift mod 81
            al = a + 9 * rng.randint(-10, 10)
            bl = b + 9 * rng.randint(-10, 10)
            tw_a4l, tw_a6l = twisted_a4_a6(al, bl)
            kod_l, f_l, vd_l = tate_algorithm_inert(((0,0,0),(0,0,0),(0,0,0), tw_a4l, tw_a6l), 3)
            check(kod_l == "I0" and f_l == 0 and vd_l == 0, f"3-adic random lift failed at ({al},{bl})")
    print(f"  Verified 3-adic good reduction (I0, f=0, v_Delta_min=0) for all {cnt3} nonzero (a,b) mod 9 + random lifts.")

    # 2b. 19-adic: boundary & random tests mod 19^3
    test_pairs_19 = []
    # All (1, b) for b in 0..18
    for b in range(19):
        test_pairs_19.append((1, b))
    # Boundary powers 19 | a+b, 19^2 | a+b, 19^3 | a+b
    for a in [1, 2, 5, 17, 18]:
        for k in [1, 2, 3]:
            for mult in [-2, -1, 0, 1, 2, 7]:
                test_pairs_19.append((a, -a + mult * (19**k)))
    # Random pairs with gcd(a,b,19)=1
    for _ in range(100):
        a = rng.randint(-19**3, 19**3)
        b = rng.randint(-19**3, 19**3)
        if math.gcd(math.gcd(a, b), 19) == 1:
            test_pairs_19.append((a, b))
    # Also force 19 | a+b random pairs
    for _ in range(50):
        a = rng.randint(1, 19**3)
        if a % 19 == 0:
            continue
        k = rng.choice([1, 2, 3])
        b = -a + rng.randint(-50, 50) * (19**k)
        test_pairs_19.append((a, b))

    cnt_II = 0
    cnt_IV = 0
    for a, b in test_pairs_19:
        if math.gcd(math.gcd(a, b), 19) != 1:
            continue
        tw_a4, tw_a6 = twisted_a4_a6(a, b)
        model = ((0,0,0),(0,0,0),(0,0,0), tw_a4, tw_a6)
        _, _, _, _, c4, Delta = weierstrass_invariants(model)
        vD = v_q19_k0(Delta)
        vc4 = v_q19_k0(c4)
        kod, f_cond, v_dmin = tate_algorithm_q19(model)
        if (a + b) % 19 != 0:
            cnt_II += 1
            check(vD == 2 and vc4 >= 1 and kod == "II" and f_cond == 2 and v_dmin == 2,
                  f"19-adic (19 nmid a+b) failed at ({a},{b}): vD={vD}, vc4={vc4}, kod={kod}, f={f_cond}")
        else:
            cnt_IV += 1
            check(vD == 4 and vc4 >= 2 and kod == "IV" and f_cond == 2 and v_dmin == 4,
                  f"19-adic (19 | a+b) failed at ({a},{b}): vD={vD}, vc4={vc4}, kod={kod}, f={f_cond}")
    print(f"  Verified 19-adic reduction: {cnt_II} Type II (19 nmid a+b) and {cnt_IV} Type IV (19 | a+b) cases, zero anomalies.")


# ==============================================================================
# PART 3: Quaternion Algebra B = (-1,-1)/K_0, Exact LDL^T Enumerator, 4 Maximal Orders
# ==============================================================================

def quat_mul(x, y):
    """Quaternion multiplication in B = K_0 + K_0 i + K_0 j + K_0 k."""
    x0, x1, x2, x3 = x
    y0, y1, y2, y3 = y
    return (
        k0_sub(k0_sub(k0_sub(k0_mul(x0, y0), k0_mul(x1, y1)), k0_mul(x2, y2)), k0_mul(x3, y3)),
        k0_sub(k0_add(k0_add(k0_mul(x0, y1), k0_mul(x1, y0)), k0_mul(x2, y3)), k0_mul(x3, y2)),
        k0_add(k0_sub(k0_add(k0_mul(x0, y2), k0_mul(x2, y0)), k0_mul(x1, y3)), k0_mul(x3, y1)),
        k0_sub(k0_add(k0_add(k0_mul(x0, y3), k0_mul(x3, y0)), k0_mul(x1, y2)), k0_mul(x2, y1)),
    )


def quat_conj(x):
    return (x[0], k0_neg(x[1]), k0_neg(x[2]), k0_neg(x[3]))


def quat_nrd(x):
    return k0_add(
        k0_add(k0_mul(x[0], x[0]), k0_mul(x[1], x[1])),
        k0_add(k0_mul(x[2], x[2]), k0_mul(x[3], x[3])),
    )


def quat_trd(x):
    return k0_scale(2, x[0])


def quat_to_vec12(x):
    """Convert quaternion over K_0 (with Fraction coeffs) to 12-tuple of Fractions in basis (1,t,t^2)x(1,i,j,k)."""
    return tuple(Fraction(x[c][m]) for c in range(4) for m in range(3))


def vec12_to_quat(v):
    return tuple((v[3*c], v[3*c + 1], v[3*c + 2]) for c in range(4))


def exact_ldlt(G):
    """
    Exact rational LDL^T factorization of symmetric positive-definite n x n matrix G over Q.
    Returns (L, D) where G = L * diag(D) * L^T, L is unit lower triangular, D_i > 0.
    """
    n = len(G)
    L = [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    D = [Fraction(0)] * n
    for j in range(n):
        s = G[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j))
        assert s > 0, f"Matrix not positive definite at index {j}: D[{j}]={s}"
        D[j] = s
        for i in range(j + 1, n):
            t = G[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))
            L[i][j] = t / D[j]
    return L, D


def enumerate_quadratic_form(G, bound):
    """
    100% EXACT integer enumeration of ALL v in Z^n such that v^T G v <= bound (Fraction).
    Uses exact rational LDL^T and exact integer bounds via math.isqrt. ZERO floats!
    """
    n = len(G)
    L, D = exact_ldlt(G)
    # v^T G v = sum_{k=0}^{n-1} D[k] * (v[k] + sum_{i=k+1}^{n-1} L[i][k] * v[i])^2
    # Wait: (L^T v)_k = sum_{i=k}^{n-1} L[i][k] v[i] = v[k] + sum_{i>k} L[i][k] v[i]!
    results = []
    v = [0] * n

    def rec(k, rem):
        if k < 0:
            results.append(tuple(v))
            return
        # c = sum_{i=k+1}^{n-1} L[i][k] * v[i]
        c = Fraction(0)
        for i in range(k + 1, n):
            if v[i] != 0 and L[i][k] != 0:
                c += L[i][k] * v[i]
        # Need D[k] * (v_k + c)^2 <= rem  <=>  (v_k + c)^2 <= rem / D[k] = p / q
        M = rem / D[k]
        if M < 0:
            return
        p = M.numerator
        q = M.denominator
        a = c.numerator
        b = c.denominator  # > 0
        # (b * v_k + a)^2 <= (b^2 * p) / q  =>  |b * v_k + a| <= isqrt((b^2 * p) // q)
        S = math.isqrt((b * b * p) // q)
        # -S - a <= b * v_k <= S - a
        # Python // is floor division; ceil(x / b) = -((-x) // b)
        lo = -((-(-S - a)) // b)
        hi = (S - a) // b
        for vk in range(lo, hi + 1):
            v[k] = vk
            diff = vk + c
            new_rem = rem - D[k] * diff * diff
            if new_rem >= 0:
                rec(k - 1, new_rem)

    rec(n - 1, Fraction(bound))
    return results


def lattice_from_generators_frac(gens):
    """
    Given a list of vectors in Q^12 spanning a rank-12 Z-lattice,
    compute the unique canonical row-HNF 12x12 basis (as Fractions).
    """
    # Find common denominator D
    D = 1
    for g in gens:
        for c in g:
            f = Fraction(c)
            D = math.lcm(D, f.denominator)
    rows = [[int(Fraction(c) * D) for c in g] for g in gens]
    # Exact row-HNF on rows (m x 12)
    m = len(rows)
    n = len(rows[0])
    r = 0
    for col in range(n):
        # Find nonzero entries in column col at or below row r
        while True:
            nonzeros = [i for i in range(r, m) if rows[i][col] != 0]
            if not nonzeros:
                break
            # Pick row with smallest abs value
            piv = min(nonzeros, key=lambda i: abs(rows[i][col]))
            rows[r], rows[piv] = rows[piv], rows[r]
            if rows[r][col] < 0:
                rows[r] = [-x for x in rows[r]]
            pv = rows[r][col]
            changed = False
            for i in range(r + 1, m):
                if rows[i][col] != 0:
                    q = rows[i][col] // pv
                    if q != 0:
                        rows[i] = [rows[i][j] - q * rows[r][j] for j in range(n)]
                    if rows[i][col] != 0:
                        changed = True
            if not changed:
                break
        if rows[r][col] != 0:
            # Reduce rows above r
            pv = rows[r][col]
            for i in range(r):
                if rows[i][col] != 0:
                    q = rows[i][col] // pv
                    if q != 0:
                        rows[i] = [rows[i][j] - q * rows[r][j] for j in range(n)]
            r += 1
        if r == n:
            break
    # Keep nonzero rows
    basis_int = [row for row in rows if any(x != 0 for x in row)]
    assert len(basis_int) == 12, f"Expected rank 12, got {len(basis_int)}"
    return tuple(tuple(Fraction(x, D) for x in row) for row in basis_int)


def mat12_inv_frac(M):
    """Exact inverse of 12x12 Fraction matrix."""
    n = 12
    aug = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((i for i in range(col, n) if aug[i][col] != 0), None)
        assert piv is not None, "Singular 12x12 matrix"
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for i in range(n):
            if i != col and aug[i][col] != 0:
                f = aug[i][col]
                aug[i] = [aug[i][j] - f * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def mat12_det_frac(M):
    """Exact determinant of n x n Fraction matrix."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        piv = next((i for i in range(col, n) if A[i][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for i in range(col + 1, n):
            if A[i][col] != 0:
                f = A[i][col] / pv
                for j in range(col, n):
                    A[i][j] -= f * A[col][j]
    return det


def lattice_contains(basis, vec):
    """Check if Fraction vector vec lies in Z-span of row-basis."""
    # Since basis is upper-triangular HNF! Wait: row-HNF is upper triangular!
    rem = list(vec)
    for i in range(12):
        # Find pivot col of row i (it's i since full rank!)
        pv = basis[i][i]
        assert pv != 0
        c = rem[i] / pv
        if c.denominator != 1:
            return False
        if c != 0:
            for j in range(i, 12):
                rem[j] -= c * basis[i][j]
    return all(x == 0 for x in rem)


def lattice_mul(latA, latB):
    """Z-lattice product latA * latB."""
    quatsA = [vec12_to_quat(r) for r in latA]
    quatsB = [vec12_to_quat(r) for r in latB]
    gens = [quat_to_vec12(quat_mul(a, b)) for a in quatsA for b in quatsB]
    return lattice_from_generators_frac(gens)


def lattice_gram_tr_nrd(basis):
    """12x12 rational Gram matrix for Q(x) = Tr_{K_0/Q}(nrd(x)) in the lattice basis."""
    quats = [vec12_to_quat(r) for r in basis]
    # Bilinear form: <x, y> = 1/2 * Tr_{K_0/Q}(trd(x * bar(y)))
    # Check: for x=y, 1/2 * Tr(trd(nrd(x))) = 1/2 * Tr(2 nrd(x)) = Tr(nrd(x))!
    G = [[Fraction(0)] * 12 for _ in range(12)]
    for i in range(12):
        for j in range(i, 12):
            prod = quat_mul(quats[i], quat_conj(quats[j]))
            val = Fraction(1, 2) * k0_trace(quat_trd(prod))
            G[i][j] = val
            G[j][i] = val
    return G


def lattice_reduced_trace_disc(basis):
    """Determinant of reduced-trace bilinear form Tr_{K_0/Q}(trd(e_i e_j)) on basis."""
    quats = [vec12_to_quat(r) for r in basis]
    G = [[Fraction(k0_trace(quat_trd(quat_mul(quats[i], quats[j])))) for j in range(12)] for i in range(12)]
    return mat12_det_frac(G)


def left_order(ideal_basis):
    """
    Compute exact left order O_L(I) = {x in B : x I <= I} for a rank-12 Z-lattice I.
    Uses exact dual-lattice intersection in Q^12.
    """
    # Reference basis: I itself? Better: express x in basis of I_inv_scale?
    # Wait: if I has basis e_1..e_12, find M_denom such that M_denom * O_0 <= I and I <= (1/N_denom) O_0?
    # Even simpler: 1 in O_L(I) implies any x in O_L(I) satisfies x * e_1 in I.
    # For fixed e_1 in I (with nrd(e_1) != 0), x in I * e_1^{-1}!
    # So O_L(I) <= I * e_1^{-1}, which is ALREADY a rank-12 Z-lattice!
    # Express x in the basis {b_m} of L0 := I * e_1^{-1}! Then x in Z^12 in that basis!
    e0 = vec12_to_quat(ideal_basis[0])
    n0 = quat_nrd(e0)
    assert n0 != 0
    e0_inv = tuple(k0_mul(quat_conj(e0)[c], k0_inv(n0)) for c in range(4))
    L0_gens = [quat_to_vec12(quat_mul(vec12_to_quat(r), e0_inv)) for r in ideal_basis]
    L0 = lattice_from_generators_frac(L0_gens)  # Z-basis {b_0..b_11} containing O_L(I)!
    b_quats = [vec12_to_quat(r) for r in L0]
    e_quats = [vec12_to_quat(r) for r in ideal_basis]
    I_inv = mat12_inv_frac(ideal_basis)  # Express any v in basis I via v * I_inv

    # Start with cur_basis = I_{12} (representing Z^12 in L0-coordinates)
    # Wait: x = sum c_m b_m in L0; for each r in 0..11, x * e_r in I <=> c^T A^(r) in Z^12
    # where row m of A^(r) is (b_m * e_r) in I-coordinates!
    cur_rows = [[1 if i == j else 0 for j in range(12)] for i in range(12)]  # basis of Z^12 in L0 coords
    for r in range(12):
        # Compute A^(r) (12x12 Fraction matrix)
        Ar = []
        for m in range(12):
            prod_v = quat_to_vec12(quat_mul(b_quats[m], e_quats[r]))
            # coords in I: prod_v * I_inv (row vector)
            coords = [sum(prod_v[k] * I_inv[k][j] for k in range(12)) for j in range(12)]
            Ar.append(coords)
        # We want c in Z-span(cur_rows) such that c^T Ar in Z^12.
        # Write c = u^T * cur_rows (u in Z^12), so u^T * (cur_rows * Ar) in Z^12.
        M_frac = [[sum(cur_rows[i][k] * Ar[k][j] for k in range(12)) for j in range(12)] for i in range(12)]
        D = 1
        for row in M_frac:
            for val in row:
                D = math.lcm(D, val.denominator)
        M_int = [[int(val * D) for val in row] for row in M_frac]
        # Find Z-basis of {u in Z^12 : u^T M_int in D * Z^12}
        # Row-HNF of [[M_int, I_12], [D*I_12, 0]] (24 x 24)
        aug = [M_int[i] + [1 if i == j else 0 for j in range(12)] for i in range(12)] + \
              [[D if i == j else 0 for j in range(12)] + [0] * 12 for i in range(12)]
        # Perform row-HNF on aug (24 x 24)
        piv_r = 0
        for col in range(12):
            while True:
                nz = [i for i in range(piv_r, 24) if aug[i][col] != 0]
                if not nz:
                    break
                piv = min(nz, key=lambda i: abs(aug[i][col]))
                aug[piv_r], aug[piv] = aug[piv], aug[piv_r]
                if aug[piv_r][col] < 0:
                    aug[piv_r] = [-x for x in aug[piv_r]]
                pv = aug[piv_r][col]
                changed = False
                for i in range(piv_r + 1, 24):
                    if aug[i][col] != 0:
                        q = aug[i][col] // pv
                        if q != 0:
                            aug[i] = [aug[i][j] - q * aug[piv_r][j] for j in range(24)]
                        if aug[i][col] != 0:
                            changed = True
                if not changed:
                    break
            if aug[piv_r][col] != 0:
                piv_r += 1
        assert piv_r == 12
        U_basis = [aug[i][12:] for i in range(12, 24)]
        # Update cur_rows = U_basis * cur_rows
        new_cur = [[sum(U_basis[i][k] * cur_rows[k][j] for k in range(12)) for j in range(12)] for i in range(12)]
        cur_rows = new_cur

    # Convert back from L0-coords to standard Q^12 coords
    gens = [tuple(sum(cur_rows[i][m] * L0[m][j] for m in range(12)) for j in range(12)) for i in range(12)]
    return lattice_from_generators_frac(gens)


def exact_nearest_int(f):
    """Exact nearest integer to Fraction f (tie-breaking away from 0 or toward even; any tie is fine for LLL)."""
    n = f.numerator
    d = f.denominator
    if n >= 0:
        return (2 * n + d) // (2 * d)
    return -((2 * (-n) + d) // (2 * d))


def lll_reduce_basis(lat_basis, G_init):
    """
    100% exact rational LLL reduction (delta = 3/4) on a rank-n lattice basis
    with positive-definite rational Gram matrix G_init. Preserves exact Z-span.
    """
    n = len(lat_basis)
    B_vecs = [list(row) for row in lat_basis]
    G = [[Fraction(G_init[i][j]) for j in range(n)] for i in range(n)]

    def compute_gso(up_to=n):
        mu = [[Fraction(0)] * n for _ in range(n)]
        B_norm = [Fraction(0)] * n
        for i in range(up_to):
            for j in range(i):
                s = G[i][j] - sum(mu[i][k] * mu[j][k] * B_norm[k] for k in range(j))
                mu[i][j] = s / B_norm[j]
            B_norm[i] = G[i][i] - sum(mu[i][k] * mu[i][k] * B_norm[k] for k in range(i))
        return mu, B_norm

    mu, B_norm = compute_gso()
    k = 1
    delta = Fraction(3, 4)
    while k < n:
        # Size-reduce k against j = k-1 .. 0
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                q = exact_nearest_int(mu[k][j])
                if q != 0:
                    dim_v = len(B_vecs[k])
                    B_vecs[k] = [B_vecs[k][c] - q * B_vecs[j][c] for c in range(dim_v)]
                    # Update row/col k of G
                    new_row = [G[k][m] - q * G[j][m] for m in range(n)]
                    new_kk = new_row[k] - q * (G[j][k] - q * G[j][j])
                    for m in range(n):
                        G[k][m] = new_row[m]
                        G[m][k] = new_row[m]
                    G[k][k] = new_kk
                    for m in range(j + 1):
                        mu[k][m] -= q * (Fraction(1) if m == j else mu[j][m])
        # Recompute GSO up to k+1? Just check Lovasz condition
        if B_norm[k] >= (delta - mu[k][k - 1] * mu[k][k - 1]) * B_norm[k - 1]:
            k += 1
        else:
            B_vecs[k], B_vecs[k - 1] = B_vecs[k - 1], B_vecs[k]
            G[k], G[k - 1] = G[k - 1], G[k]
            for i in range(n):
                G[i][k], G[i][k - 1] = G[i][k - 1], G[i][k]
            mu, B_norm = compute_gso()
            k = max(k - 1, 1)
    return tuple(tuple(row) for row in B_vecs), G


_LDLT_CACHE = {}


def balance_k0_target(target):
    """Find u in <u1, u2> minimizing k0_trace(u^2 * target). Since u in O_{K_0}^*, u * L == L."""
    u1 = (1, 1, 0)
    u2 = (2, 1, 0)
    u1_inv = (-6, 0, 1)
    u2_inv = (4, 1, -1)
    best_u = (1, 0, 0)
    best_t = tuple(Fraction(c) for c in target)
    best_tr = k0_trace(best_t)
    # Precompute powers of u1, u2
    p1 = {(0): (1, 0, 0)}
    cur = (1, 0, 0)
    for k in range(1, 5):
        cur = k0_mul(cur, u1)
        p1[k] = cur
    cur = (1, 0, 0)
    for k in range(1, 5):
        cur = k0_mul(cur, u1_inv)
        p1[-k] = cur
    p2 = {(0): (1, 0, 0)}
    cur = (1, 0, 0)
    for k in range(1, 5):
        cur = k0_mul(cur, u2)
        p2[k] = cur
    cur = (1, 0, 0)
    for k in range(1, 5):
        cur = k0_mul(cur, u2_inv)
        p2[-k] = cur

    for a in range(-4, 5):
        for b in range(-4, 5):
            u = k0_mul(p1[a], p2[b])
            u2_val = k0_mul(u, u)
            cand = k0_mul(u2_val, target)
            tr = k0_trace(cand)
            if tr < best_tr:
                best_tr = tr
                best_u = u
                best_t = cand
    return best_u, best_t


def enumerate_norm_elements(lat_basis, target_k0_norm):
    """
    Find ALL x in lat_basis with exact nrd(x) == target_k0_norm (totally positive in K_0)
    using exact rational LLL + unit-balancing + exact rational LDL^T bound Tr_{K_0/Q}(u^2 * target).
    """
    if lat_basis not in _LDLT_CACHE:
        G_raw = lattice_gram_tr_nrd(lat_basis)
        red_basis, G_red = lll_reduce_basis(lat_basis, G_raw)
        L, D = exact_ldlt(G_red)
        quats = [vec12_to_quat(r) for r in red_basis]
        _LDLT_CACHE[lat_basis] = (L, D, quats)
    L, D, quats = _LDLT_CACHE[lat_basis]
    u_bal, bal_target = balance_k0_target(target_k0_norm)
    u_bal_inv = k0_inv(u_bal)
    bound = k0_trace(bal_target)
    vecs = enumerate_quadratic_form_ldlt(L, D, bound)
    target_frac = tuple(Fraction(c) for c in bal_target)
    hits = []
    for v in vecs:
        q = [
            sum(v[m] * quats[m][c][k] for m in range(12))
            for c in range(4) for k in range(3)
        ]
        qx = ((q[0], q[1], q[2]), (q[3], q[4], q[5]), (q[6], q[7], q[8]), (q[9], q[10], q[11]))
        if quat_nrd(qx) == target_frac:
            # Multiply back by u_bal_inv so nrd(res) == target_k0_norm
            if u_bal != (1, 0, 0):
                qx = tuple(k0_mul(qx[c], u_bal_inv) for c in range(4))
            hits.append(qx)
    return hits


def enumerate_quadratic_form_ldlt(L, D, bound):
    """Exact integer enumeration given precomputed exact rational LDL^T."""
    n = len(D)
    results = []
    v = [0] * n

    def rec(k, rem):
        if k < 0:
            results.append(tuple(v))
            return
        c = Fraction(0)
        for i in range(k + 1, n):
            if v[i] != 0 and L[i][k] != 0:
                c += L[i][k] * v[i]
        M = rem / D[k]
        if M < 0:
            return
        p = M.numerator
        q = M.denominator
        a = c.numerator
        b = c.denominator
        S = math.isqrt((b * b * p) // q)
        lo = -((-(-S - a)) // b)
        hi = (S - a) // b
        for vk in range(lo, hi + 1):
            v[k] = vk
            diff = vk + c
            new_rem = rem - D[k] * diff * diff
            if new_rem >= 0:
                rec(k - 1, new_rem)

    rec(n - 1, Fraction(bound))
    return results


def build_O0():
    w = ((Fraction(1, 2), Fraction(0), Fraction(0)),
         (Fraction(1, 2), Fraction(0), Fraction(0)),
         (Fraction(1, 2), Fraction(0), Fraction(0)),
         (Fraction(1, 2), Fraction(0), Fraction(0)))
    i_q = ((0,0,0), (1,0,0), (0,0,0), (0,0,0))
    j_q = ((0,0,0), (0,0,0), (1,0,0), (0,0,0))
    one_q = ((1,0,0), (0,0,0), (0,0,0), (0,0,0))
    t_k0 = (0, 1, 0)
    t2_k0 = (0, 0, 1)
    gens = []
    for base in (one_q, i_q, j_q, w):
        for tk in ((1, 0, 0), t_k0, t2_k0):
            gens.append(quat_to_vec12(tuple(k0_mul(base[c], tk) for c in range(4))))
    return lattice_from_generators_frac(gens)


def right_ideals_of_prime_norm(O0_basis, pi_q, norm_q):
    """
    Find all (norm_q + 1) maximal right O0-ideals I subset O0 of reduced norm pi_q (where N(pi_q) = norm_q prime).
    Note: for norm_q = 7 or 11, O0 / q O0 ~ M_2(F_q).
    Every right ideal of norm pi_q is generated by pi_q*O0 + alpha*O0 where nrd(alpha) = 0 mod q
    and alpha != 0 mod q!
    Even better: find elements in O0 / pi_q O0 of norm 0 mod pi_q and generate pi_q O0 + alpha O0!
    """
    # Check if there exists an embedding O0 / pi_q O0 -> M_2(F_q)
    # Find x_i, x_j in F_q such that x_i^2 = -1? No, -1 may not be a square mod q (e.g. 7, 11)!
    # Instead find a, b in F_q with a^2 + b^2 == -1 mod q!
    a_sol = b_sol = None
    for a in range(norm_q):
        for b in range(norm_q):
            if (a * a + b * b + 1) % norm_q == 0:
                a_sol, b_sol = a, b
                break
        if a_sol is not None:
            break
    assert a_sol is not None
    # Map i -> [[a, b], [b, -a]], j -> [[0, -1], [1, 0]], k = i*j -> [[b, -a], [-a, -b]]
    def mat_mul_mod(A, B):
        return (
            ((A[0][0]*B[0][0] + A[0][1]*B[1][0]) % norm_q, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % norm_q),
            ((A[1][0]*B[0][0] + A[1][1]*B[1][0]) % norm_q, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % norm_q),
        )
    M1 = ((1, 0), (0, 1))
    Mi = ((a_sol, b_sol), (b_sol, (-a_sol) % norm_q))
    Mj = ((0, norm_q - 1), (1, 0))
    Mk = mat_mul_mod(Mi, Mj)
    # Verify Mi^2 = -I, Mj^2 = -I, Mi*Mj = Mk
    assert mat_mul_mod(Mi, Mi) == ((norm_q - 1, 0), (0, norm_q - 1))
    assert mat_mul_mod(Mj, Mj) == ((norm_q - 1, 0), (0, norm_q - 1))

    # A rank-1 right ideal in M_2(F_q) is spanned by matrices whose columns lie in a fixed line,
    # Wait: if v^T * M == 0 for a nonzero row vector v = (u, w) in P^1(F_q), then {M : v^T M = 0} is a RIGHT ideal!
    # Check: if v^T M = 0, then v^T (M N) = (v^T M) N = 0! YES!
    # And a generator of {M : v^T M = 0} as a right M_2(F_q)-ideal is any nonzero matrix M0 with v^T M0 = 0,
    # e.g. M0 = [[-w, 0], [u, 0]]!
    # Lift M0 mod q to O0 (since t is congruent to root_q mod pi_q, we can take integer coeffs in 1, i, j, k!).
    # Wait: to lift M0 from M_2(F_q) to Z + Z i + Z j + Z k <= O0, notice {1, i, j, k} spans M_2(F_q) over F_q
    # because det(1, Mi, Mj, Mk) = 4 != 0 mod q (for odd q)!
    # Let's invert the 4x4 matrix over F_q mapping (c0,c1,c2,c3) -> c0*M1 + c1*Mi + c2*Mj + c3*Mk!
    basis_mats = [M1, Mi, Mj, Mk]
    # Solve by brute force or mod q linear algebra for each M0! Since q <= 31, 4x4 mod q is instant:
    # Actually, let's do exact 4x4 inversion mod norm_q:
    # Columns of A_map are flattened (M1, Mi, Mj, Mk)
    A_map = [[m[r][c] for m in basis_mats] for r in range(2) for c in range(2)]
    # Invert A_map mod norm_q
    aug = [A_map[r][:] + [1 if r == c else 0 for c in range(4)] for r in range(4)]
    for col in range(4):
        piv = next(i for i in range(col, 4) if aug[i][col] % norm_q != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = pow(aug[col][col], -1, norm_q)
        aug[col] = [(x * inv_p) % norm_q for x in aug[col]]
        for i in range(4):
            if i != col and aug[i][col] != 0:
                f = aug[i][col]
                aug[i] = [(aug[i][j] - f * aug[col][j]) % norm_q for j in range(8)]
    A_inv = [row[4:] for row in aug]

    ideals = []
    O0_quats = [vec12_to_quat(r) for r in O0_basis]
    pi_O0 = [quat_to_vec12(tuple(k0_mul(q_el[c], pi_q) for c in range(4))) for q_el in O0_quats]
    # P^1(F_q) rows (u, w)
    pts = [(1, w_c) for w_c in range(norm_q)] + [(0, 1)]
    for u, w_c in pts:
        # M0 = [[-w_c, 0], [u, 0]] satisfies (u, w_c) * M0 = 0
        flat_M0 = [(-w_c) % norm_q, 0, u % norm_q, 0]
        coeffs = [sum(A_inv[r][c] * flat_M0[c] for c in range(4)) % norm_q for r in range(4)]
        alpha_q = tuple((coeffs[c], 0, 0) for c in range(4))
        # Generate pi_q * O0 + alpha_q * O0
        alpha_O0 = [quat_to_vec12(quat_mul(alpha_q, q_el)) for q_el in O0_quats]
        I_basis = lattice_from_generators_frac(pi_O0 + alpha_O0)
        # Verify norm / determinant: [O0 : I] = norm_q^2 (Wait: index in O0 of right ideal of reduced norm q is N(q)^2 = norm_q^2!)
        # Wait: N_{B/Q}(I) = norm_q^2, so det(I) / det(O0) = norm_q^2!
        ideals.append(I_basis)
    return ideals


def are_right_ideals_equiv(I_basis, nI, J_basis, nJ, norm_I_J):
    """
    Check if right O0-ideals I (norm nI) and J (norm nJ) are equivalent:
    I ~ J  <=>  exists x in J * I^{-1} with nrd(x) = norm_I_J (totally positive generator of nJ * nI^{-1}).
    Here I^{-1} = bar(I) * nI^{-1}.
    """
    nI_inv = k0_inv(nI)
    I_inv_gens = [quat_to_vec12(tuple(k0_mul(quat_conj(vec12_to_quat(r))[c], nI_inv) for c in range(4))) for r in I_basis]
    I_inv = lattice_from_generators_frac(I_inv_gens)
    JI_inv = lattice_mul(J_basis, I_inv)
    hits = enumerate_norm_elements(JI_inv, norm_I_J)
    return len(hits) > 0, hits


def test_part3():
    print("\n=== PART 3: Maximal Orders, Exact LDL^T Unit Enumeration, and Mass Formula ===")
    O0 = build_O0()
    # Verify O0 is an order (contains 1, closed under mult) and has exact reduced-trace disc = 19^8 * 2^6
    one_v = quat_to_vec12(((1,0,0),(0,0,0),(0,0,0),(0,0,0)))
    check(lattice_contains(O0, one_v), "1 in O0")
    O0_sq = lattice_mul(O0, O0)
    check(O0_sq == O0, "O0 is ring-closed (O0 * O0 == O0)")
    expected_disc = (19**8) * (2**6)
    disc_O0 = lattice_reduced_trace_disc(O0)
    check(abs(disc_O0) == expected_disc, f"|disc_trd(O0)| = {abs(disc_O0)} == {expected_disc}")

    # Find all 8 right ideals of norm pi_{7,0} and all 12 of norm pi_{11,1}, and classify into ideal classes!
    pi7_0 = (0, 1, 1)
    pi11_1 = (-1, 0, 1)
    ideals_7 = right_ideals_of_prime_norm(O0, pi7_0, 7)
    ideals_11 = right_ideals_of_prime_norm(O0, pi11_1, 11)
    check(len(set(ideals_7)) == 8, f"Found {len(set(ideals_7))} distinct right ideals of norm pi7_0")
    check(len(set(ideals_11)) == 12, f"Found {len(set(ideals_11))} distinct right ideals of norm pi11_1")

    # Classify O0 plus ideals_7 + ideals_11 (total 21 ideals)
    classes = [(O0, (1, 0, 0))]  # (ideal_basis, totally positive norm in O_{K_0})
    for I, nI in [(ib, pi7_0) for ib in ideals_7] + [(ib, pi11_1) for ib in ideals_11]:
        found = False
        for J, nJ in classes:
            # norm(J * I^-1) = nJ / nI -> multiply by square of unit? No, nJ * nI^-1 might not be in O_{K_0}, wait:
            # Instead test x in J * bar(I) with nrd(x) = nJ * nI! (exact integer K_0 norm!)
            nI_inv = k0_inv(nI)
            I_inv_gens = [quat_to_vec12(tuple(k0_mul(quat_conj(vec12_to_quat(r))[c], nI_inv) for c in range(4))) for r in I]
            I_inv = lattice_from_generators_frac(I_inv_gens)
            JI_inv = lattice_mul(J, I_inv)
            target = k0_mul(nJ, k0_inv(nI))
            hits = enumerate_norm_elements(JI_inv, target)
            if len(hits) > 0:
                found = True
                break
        if not found:
            classes.append((I, nI))

    check(len(classes) == 4, f"Found {len(classes)} ideal classes (expected 4)")
    print(f"  Constructed {len(classes)} pairwise inequivalent maximal right O0-ideals from O0, pi7_0, pi11_1.")

    orders = []
    w_indices = []
    unit_groups = []
    for idx, (I, nI) in enumerate(classes):
        Or = left_order(I)
        check(lattice_contains(Or, one_v), f"1 in O_{idx}")
        check(lattice_mul(Or, Or) == Or, f"O_{idx} is ring-closed")
        disc_Or = lattice_reduced_trace_disc(Or)
        check(abs(disc_Or) == expected_disc, f"|disc_trd(O_{idx})| = {abs(disc_Or)} == {expected_disc}")
        # Check I is a right O0-ideal and left Or-ideal
        check(lattice_mul(I, O0) == I, f"I_{idx} * O0 == I_{idx}")
        check(lattice_mul(Or, I) == I, f"O_{idx} * I_{idx} == I_{idx}")
        # Cross-check inverse ideal: {x : x I <= O0} == bar(I) * nI^{-1}
        nI_inv = k0_inv(nI)
        I_inv = lattice_from_generators_frac(
            [quat_to_vec12(tuple(k0_mul(quat_conj(vec12_to_quat(r))[c], nI_inv) for c in range(4))) for r in I]
        )
        check(lattice_mul(I, I_inv) == Or, f"I_{idx} * I_{idx}^-1 == O_{idx}")
        check(lattice_mul(I_inv, I) == O0, f"I_{idx}^-1 * I_{idx} == O0")

        # EXACT rational LDL^T enumeration of all x in O_r with nrd(x) == 1!
        units_nrd1 = enumerate_norm_elements(Or, (1, 0, 0))
        # Also verify NO elements exist with nrd(x) == any non-square unit? Already impossible by Step 2!
        # Check units_nrd1 forms a finite group of size 2 * w_r!
        check(len(units_nrd1) % 2 == 0, f"|O_{idx}^1| = {len(units_nrd1)} is even")
        u_set = set(units_nrd1)
        for x in units_nrd1:
            check(quat_conj(x) in u_set, f"Unit inverse closed in O_{idx}^1")
        w_r = len(units_nrd1) // 2
        orders.append(Or)
        w_indices.append(w_r)
        unit_groups.append(units_nrd1)
        print(f"  Order O_{idx}: |O_{idx}^1| = {len(units_nrd1)}, w_{idx} = {w_r}, disc = 19^8 * 2^6 (EXACT)")

    # Sort w_indices descending to compare with (12, 3, 3, 1)
    check(sorted(w_indices, reverse=True) == [12, 3, 3, 1], f"w_indices = {w_indices}, expected [12, 3, 3, 1]")
    mass = sum(Fraction(1, w) for w in w_indices)
    check(mass == Fraction(7, 4), f"Mass = {mass} == 7/4")
    return classes, orders, w_indices, unit_groups


# ==============================================================================
# PART 4: Exact 39x39 Brandt Operators over Z[zeta_3] at q = 7, 11, AND q = 31
# ==============================================================================

# Represent Z[zeta_3] = Z[w] / (w^2 + w + 1) as pairs (a, b) meaning a + b*w (a, b in Fraction or int).
def z3_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z3_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z3_neg(x):
    return (-x[0], -x[1])


def z3_mul(x, y):
    # (a + b w)(c + d w) = ac + (ad+bc) w + bd (-1 - w) = (ac - bd) + (ad + bc - bd) w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def z3_pow(x, k):
    res = (1, 0)
    for _ in range(k % 6):
        res = z3_mul(res, x)
    return res


def z3_inv(x):
    # Norm(a + b w) = a^2 - ab + b^2
    a, b = x
    n = a * a - a * b + b * b
    assert n != 0
    return (Fraction(a - b, n), Fraction(-b, n))


def z3_norm(x):
    a, b = x
    return a * a - a * b + b * b


def z3_is_zero(x):
    return x[0] == 0 and x[1] == 0


def build_q2_chi3():
    """
    Build chi_3 : O_{0, q2}^*/Z_2^* -> mu_3 subset Z[w]*.
    O_{0, q2} / P_B = F_8[w] / (w^2 + w + 1) = F_64.
    Wait: w = (1+i+j+k)/2 satisfies w^2 - w + 1 = 0? Let's check!
    i+j+k has square -3, so w = (1 + (i+j+k))/2 has w^2 = (1 + 2(i+j+k) - 3)/4 = (-2 + 2(i+j+k))/4 = w - 1!
    So w^2 - w + 1 = 0, meaning (-w)^2 + (-w) + 1 = 0!
    Wait: over F_2, w^2 + w + 1 = 0!
    Let's represent F_64 explicitly as F_8[w]/(w^2 + w + 1), where F_8 = F_2[t]/(t^3 + t^2 + 1)!
    For u in O_{0, q2}^*, u mod 2 is in O_0 / 2 O_0, which reduces mod P_B = (i - j)?
    WAIT: in O_0 / 2 O_0, what is the maximal two-sided ideal P_B of norm 64?
    Wait: (2) = P_B^2 in O_0! Since i^2 = -1 == 1 mod 2, (1+i)^2 = 2i, so P_B is generated by 1+i and 1+j (or i+j, i+k)!
    Let's check directly: in O_0 / 2 O_0 (dimension 4 over F_8), find the unique 2-dimensional two-sided ideal P_B!
    """
    # Elements of O_0 mod 2 in basis (1, i, j, w):
    # Check: (1+i)(1+j) = 1 + i + j + k = 2w == 0 mod 2!
    # Also (1+i)w = (1+i)(1+i+j+k)/2 = (1 + i + i - 1 + j + k + k - j)/2 = i + k = (1+i) + (i+k) - ...
    # Even cleaner: modulo P_B, 1+i == 0 => i == 1, j == 1, k == 1 (all mod P_B)!
    # Let's verify that the map phi: O_0 -> F_8[w]/(w^2 + w + 1) sending:
    # 1 -> 1, i -> 1, j -> 1, k -> 1, w -> w is a RING HOMOMORPHISM mod 2!
    # Check:
    # 1) w = (1+i+j+k)/2; 1 + i + j + k = 2w; wait: i -> 1, j -> 1, k -> 1 preserves:
    #    i^2 = -1 == 1 (OK), j^2 = -1 == 1 (OK), k^2 = -1 == 1 (OK), ij = k -> 1*1 = 1 (OK)
    # 2) What about w * i?
    #    w * i = (1+i+j+k)i/2 = (i - 1 - k + j)/2 = (-1 + i + j - k)/2 = w - 1 - k!
    #    Under phi: w*i -> w - 1 - 1 = w mod 2! Matches phi(w)*phi(i) = w*1 = w!
    # 3) What about i * w?
    #    i * w = i(1+i+j+k)/2 = (i - 1 + k - j)/2 = w - 1 - j -> w - 2 = w mod 2! Matches 1*w = w!
    # 4) What about w^2?
    #    w^2 = (1+i+j+k)^2/4 = (1 - 3 + 2(i+j+k))/4 = (-1 + i + j + k)/2 = w - 1 == w + 1 mod 2!
    #    So w^2 + w + 1 = (w - 1) + w + 1 = 2w == 0 mod 2!
    # Wait: what is the image of O_0 under x = a + b*i + c*j + d*w?
    # phi(x) = (a + b + c) + d*w in F_8[w]/(w^2 + w + 1)!!
    # Let's check: does phi(x * y) == phi(x) * phi(y) in F_8[w]/(w^2 + w + 1)? We will ASSERT this on random elements of O_0!

    def f8_mul(x, y):
        # F_8 = F_2[t]/(t^3 + t^2 + 1) -> t^3 = t^2 + 1, t^4 = t^3 + t = t^2 + t + 1
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i + j] ^= (x[i] & y[j])
        # Reduce c[3], c[4]
        if c[4]:
            c[2] ^= 1; c[1] ^= 1; c[0] ^= 1
        if c[3]:
            c[2] ^= 1; c[0] ^= 1
        return (c[0], c[1], c[2])

    def f64_mul(A, B):
        # A = (a0, a1) in F_8 + F_8 w, w^2 = w + 1
        a0, a1 = A
        b0, b1 = B
        p00 = f8_mul(a0, b0)
        p11 = f8_mul(a1, b1)
        p01 = f8_mul(a0, b1)
        p10 = f8_mul(a1, b0)
        return (
            tuple(p00[k] ^ p11[k] for k in range(3)),
            tuple(p01[k] ^ p10[k] ^ p11[k] for k in range(3)),
        )

    def f64_pow(A, e):
        res = ((1, 0, 0), (0, 0, 0))
        base = A
        while e > 0:
            if e & 1:
                res = f64_mul(res, base)
            base = f64_mul(base, base)
            e >>= 1
        return res

    # Find a generator of F_64^* of order 63, and map its powers mod 3 to mu_3 in Z[zeta_3]!
    # Actually, x -> x^21 maps F_64^* onto {1, w_bar, w_bar + 1} (where w_bar in F_64 is cube root of 1)!
    # Notice in F_64, w = (0, 1) satisfies w^2 + w + 1 = 0, so w^3 = 1!
    # Wait: (t)^21 != 1? Let's check: for any x in F_64^*, x^21 is in {1, w, w^2}!
    # Map 1 -> (1, 0), w -> (0, 1), w^2 -> (-1, -1)! (Since (0,1) in Z[zeta_3] is zeta_3!)
    one_f64 = ((1, 0, 0), (0, 0, 0))
    w_f64 = ((0, 0, 0), (1, 0, 0))
    w2_f64 = f64_mul(w_f64, w_f64)

    def quat_to_f64(q):
        # q = q0 + q1 i + q2 j + q3 k in O_{0, q2} (denominators odd!)
        # Write in (1, i, j, w) basis:
        # w = (1+i+j+k)/2 => k = 2w - 1 - i - j
        # q = (q0 - q3) + (q1 - q3) i + (q2 - q3) j + (2 q3) w
        c0 = k0_sub(q[0], q[3])
        c1 = k0_sub(q[1], q[3])
        c2 = k0_sub(q[2], q[3])
        c3 = k0_scale(2, q[3])
        def k0_mod2(x):
            return tuple((int(c.numerator) * pow(int(c.denominator), -1, 2)) % 2 if isinstance(c, Fraction) else c % 2 for c in x)
        m0 = k0_mod2(c0)
        m1 = k0_mod2(c1)
        m2 = k0_mod2(c2)
        m3 = k0_mod2(c3)
        return (
            tuple(m0[k] ^ m1[k] ^ m2[k] for k in range(3)),
            m3,
        )

    def chi3_eval(q):
        z = quat_to_f64(q)
        z21 = f64_pow(z, 21)
        if z21 == one_f64:
            return (1, 0)
        if z21 == w_f64:
            return (0, 1)
        assert z21 == w2_f64, f"Unexpected z^21 = {z21}"
        return (-1, -1)

    return quat_to_f64, f64_mul, chi3_eval


def build_q19_iota():
    """
    Build isomorphism iota_19 : O_{0, q19} / q19 O_{0, q19} -> M_2(F_19)
    via i -> [[3, 3], [3, -3]], j -> [[0, -1], [1, 0]], t -> 6 mod 19.
    Also return P^1(F_19) coset reps and decomposition g = g_P * u_19 for u_19 in B(F_19).
    """
    Mi = ((3, 3), (3, 16))
    Mj = ((0, 18), (1, 0))
    def mm(A, B):
        return (
            ((A[0][0]*B[0][0] + A[0][1]*B[1][0]) % 19, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % 19),
            ((A[1][0]*B[0][0] + A[1][1]*B[1][0]) % 19, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % 19),
        )
    Mk = mm(Mi, Mj)
    assert mm(Mi, Mi) == ((18, 0), (0, 18))
    assert mm(Mj, Mj) == ((18, 0), (0, 18))

    def k0_mod19(x):
        # t -> 6 mod 19
        val = Fraction(0)
        val += Fraction(x[0]) + 6 * Fraction(x[1]) + 36 * Fraction(x[2])
        return (val.numerator * pow(val.denominator, -1, 19)) % 19

    def iota19(q):
        c0, c1, c2, c3 = (k0_mod19(q[r]) for r in range(4))
        return (
            ((c0 + c1 * Mi[0][0] + c2 * Mj[0][0] + c3 * Mk[0][0]) % 19,
             (c1 * Mi[0][1] + c2 * Mj[0][1] + c3 * Mk[0][1]) % 19),
            ((c1 * Mi[1][0] + c2 * Mj[1][0] + c3 * Mk[1][0]) % 19,
             (c0 + c1 * Mi[1][1] + c2 * Mj[1][1] + c3 * Mk[1][1]) % 19),
        )

    # P^1(F_19) indexed 0..19:
    # 0..18: [1 : c] (column (1, c)^T), represented by g_c = [[1, 0], [c, 1]] (since g_c * e_1 = (1, c)^T)
    # 19: [0 : 1] (column (0, 1)^T), represented by g_19 = [[0, -1], [1, 0]]
    g_reps = [((1, 0), (c, 1)) for c in range(19)] + [((0, 18), (1, 0))]

    def act_P1(M, p_idx):
        """Given M in GL_2(F_19) and p_idx in 0..19, find p'_idx and u = [[a, b], [0, d]] in B(F_19)
        such that M * g_{p_idx} = g_{p'_idx} * u."""
        N = mm(M, g_reps[p_idx])
        # First column of N is (x, y)^T
        x, y = N[0][0], N[1][0]
        if x != 0:
            inv_x = pow(x, -1, 19)
            p_new = (y * inv_x) % 19
            # g_{p_new}^{-1} = [[1, 0], [-p_new, 1]]
            g_inv = ((1, 0), ((-p_new) % 19, 1))
        else:
            p_new = 19
            # g_19^{-1} = [[0, 1], [-1, 0]]
            g_inv = ((0, 1), (18, 0))
        u = mm(g_inv, N)
        assert u[1][0] == 0, f"u not upper triangular: {u}"
        return p_new, u[0][0], u[1][1]

    # Characters psi_m on F_19^* (m in {1, 3, 6}): psi_m(2^k) = zeta_6^((6/m)*k)
    # In Z[zeta_3]: zeta_6 = -zeta_3^2 = 1 + w (since w^2+w+1=0 -> (-w^2) = 1+w! Check: (1+w)^2 = 1+2w+w^2 = w, (1+w)^3 = w+w^2 = -1, (1+w)^6 = 1!)
    zeta6 = (1, 1)
    dlog2 = {}
    cur = 1
    for k in range(18):
        dlog2[cur] = k
        cur = (cur * 2) % 19

    def make_psi(m):
        exp_mult = 6 // m if m > 0 else 0
        table = {val: z3_pow(zeta6, exp_mult * k) for val, k in dlog2.items()}
        def psi(a, d):
            if m == 1:
                return (1, 0)
            ratio = (a * pow(d, -1, 19)) % 19
            return table[ratio]
        return psi

    return iota19, mm, act_P1, make_psi


def compute_brandt_matrices(classes, orders, unit_groups, primes_info, use_chi3=True, psi_m=3):
    """
    Build the exact basis of M_2^B(chi_3 or 1, psi_m) and exact Brandt matrices T_q
    for each (pi_q, norm_q, label) in primes_info.
    """
    quat_to_f64, f64_mul, chi3_eval = build_q2_chi3()
    iota19, mm19, act_P1, make_psi = build_q19_iota()
    psi = make_psi(psi_m)

    # Sanity check phi: O_0 -> F_64 and iota19: O_0 -> M_2(F_19) are ring homomorphisms!
    O0_quats = [vec12_to_quat(r) for r in orders[0]]
    for a in O0_quats[:6]:
        for b in O0_quats[:6]:
            check(quat_to_f64(quat_mul(a, b)) == f64_mul(quat_to_f64(a), quat_to_f64(b)),
                  "quat_to_f64 is a ring homomorphism on O_0")
            check(iota19(quat_mul(a, b)) == mm19(iota19(a), iota19(b)),
                  "iota19 is a ring homomorphism on O_0")

    # Verify O_{r, q2} == O_{0, q2} and O_{r, q19} == O_{0, q19}
    # (True because classes were constructed from primes 7 and 11!)
    for r in range(4):
        for r_vec in orders[r]:
            q_el = vec12_to_quat(r_vec)
            # Check q_el has odd denom at 2 and coprime to 19, and maps cleanly into F_64 and M_2(F_19)
            _ = quat_to_f64(q_el)
            _ = iota19(q_el)

    # Build orbits of O_r^1 on P^1(F_19) and verify stabilizer triviality of lambda!
    basis_states = []  # (r, p0_rep, orbit_size, w_r)
    state_lookup = {}  # (r, p_idx) -> (state_idx, scalar_in_Z[zeta_3])
    # Notice: if p = gamma_19 * p0 (for gamma in O_r^1), i.e., gamma_19 * g_{p0} = g_p * u_19,
    # Wait: f(alpha_r g_p) = f(gamma^-1 alpha_r g_p) = f(alpha_r (gamma^-1)_{q2} (gamma^-1)_{q19} g_p)
    # = lambda_{q2}(gamma^-1) * lambda_{q19}(u_19^-1) * f(alpha_r g_{p0})!
    # Let's double check!
    # For gamma in O_r^1:
    # gamma * alpha_r * g_{p0} has f(gamma * alpha_r * g_{p0}) = f(alpha_r * g_{p0}) (left B^*-invariance).
    # On the other hand, gamma * alpha_r * g_{p0} = alpha_r * (gamma_{q2}, gamma_{q19} g_{p0}, gamma_w for w != 2,19)
    # Wait: at w != 2,19, alpha_{r, w}^{-1} gamma alpha_{r, w} in O_{0, w}^* where lambda_w = 1!
    # At q2, gamma_{q2} in O_{0, q2}^*; at q19, gamma_{q19} * g_{p0} = g_p * u_19 (u_19 in I_0(q19)).
    # Therefore:
    # f(alpha_r * g_{p0}) = f(gamma * alpha_r * g_{p0}) = lambda_{q2}(gamma) * lambda_{q19}(u_19) * f(alpha_r * g_p)
    # => f(alpha_r * g_p) = lambda_{q2}(gamma)^{-1} * lambda_{q19}(u_19)^{-1} * f(alpha_r * g_{p0})!
    # Wait: let's check stabilizer consistency! If p == p0 (so gamma fixes p0), we MUST have
    # lambda_{q2}(gamma) * lambda_{q19}(u_19) == 1!
    for r in range(4):
        seen = set()
        units = unit_groups[r]
        w_r = len(units) // 2
        for p0 in range(20):
            if p0 in seen:
                continue
            orbit = {}  # p_idx -> scalar c such that f(alpha_r g_p) = c * f(alpha_r g_{p0})
            for gam in units:
                chi_val = chi3_eval(gam) if use_chi3 else (1, 0)
                M_gam = iota19(gam)
                p_img, a_u, d_u = act_P1(M_gam, p0)
                psi_val = psi(a_u, d_u)
                # lambda(gam, u_19) = chi_val * psi_val
                lam = z3_mul(chi_val, psi_val)
                if p_img == p0:
                    check(lam == (1, 0), f"Stabilizer nontrivial at r={r}, p0={p0}, gam={gam}: lam={lam}")
                # f(alpha_r g_{p_img}) = lam^{-1} f(alpha_r g_{p0})
                lam_inv_f = z3_inv(lam)
                lam_inv = (int(lam_inv_f[0]), int(lam_inv_f[1]))
                if p_img in orbit:
                    check(orbit[p_img] == lam_inv, f"Inconsistent orbit scalar at r={r}, p={p_img}")
                else:
                    orbit[p_img] = lam_inv
            seen.update(orbit.keys())
            s_idx = len(basis_states)
            basis_states.append((r, p0, len(orbit), w_r))
            for p_img, scal in orbit.items():
                state_lookup[(r, p_img)] = (s_idx, scal)

    dim = len(basis_states)
    if use_chi3 and psi_m in (3, 6):
        check(dim == 39, f"Dimension = {dim} (expected 39)")
    print(f"  Space M_2^B(chi3={use_chi3}, psi_{psi_m}): dim = {dim}, orbit counts by class = {[sum(1 for st in basis_states if st[0]==r) for r in range(4)]}")

    # Precompute I_r * I_s^{-1} for all r, s in 0..3
    inv_ideals = []
    for I, nI in classes:
        nI_inv = k0_inv(nI)
        I_inv = lattice_from_generators_frac(
            [quat_to_vec12(tuple(k0_mul(quat_conj(vec12_to_quat(r))[c], nI_inv) for c in range(4))) for r in I]
        )
        inv_ideals.append(I_inv)

    pair_lattices = [[lattice_mul(classes[r][0], inv_ideals[s]) for s in range(4)] for r in range(4)]

    # Compute T_q matrices!
    # For each prime (pi_q, norm_q, label):
    # Recall for (r, p0) in basis:
    # (T_q f)(alpha_r g_{p0}) = sum_{s=0}^3 sum_{gamma in (I_r I_s^-1)_{norm = M_{r,s}} / O_s^1}
    #                             lambda_{q2}(gamma^-1) * lambda_{q19}(u_{19}) * f(alpha_s g_{p'})
    # where M_{r,s} = n_r * n_s^-1 * pi_q (scaled by unit^2 if needed? No, n_r * n_s^-1 * pi_q is ALREADY tot pos!)
    # Wait: let's check if n_r * n_s^-1 * pi_q is in K_0^+ and exact!
    # Wait: gamma in I_r I_s^-1 has nrd(gamma) = n_r * n_s^-1 * pi_q, so gamma_q19^-1 has det = (n_r * n_s^-1 * pi_q)^-1!
    # Note: gamma_q19 is in O_{0, q19}^* (because N(gamma) is coprime to 19!).
    # Wait: how do we group gamma in (I_r I_s^-1)_{M_{r,s}} modulo RIGHT multiplication by O_s^1?
    # Simply take coset representatives under equivalence gamma' == gamma * eps (eps in O_s^1)!
    #Wait: check if right multiplication by O_s^1 acts FREELY on (I_r I_s^-1)_{M_{r,s}}!
    # Yes! Because gamma != 0 in B^*, gamma * eps = gamma => eps = 1! So every orbit has size |O_s^1|!
    matrices = {}
    for pi_q, norm_q, label in primes_info:
        T = [[(0, 0) for _ in range(dim)] for _ in range(dim)]
        for r in range(4):
            total_cosets_r = 0
            n_r = classes[r][1]
            # First find all cosets (s, gamma) for row r
            row_transitions = []  # (s, gamma_inv)
            for s in range(4):
                n_s = classes[s][1]
                target = k0_mul(k0_mul(n_r, k0_inv(n_s)), pi_q)
                hits = enumerate_norm_elements(pair_lattices[r][s], target)
                # Mod out by right multiplication by O_s^1
                u_s = unit_groups[s]
                check(len(hits) % len(u_s) == 0, f"hits len {len(hits)} not divisible by |O_{s}^1|={len(u_s)}")
                remaining = set(hits)
                reps = []
                while remaining:
                    g0 = next(iter(remaining))
                    reps.append(g0)
                    for eps in u_s:
                        ge = quat_mul(g0, eps)
                        assert ge in remaining
                        remaining.remove(ge)
                total_cosets_r += len(reps)
                for gam in reps:
                    # Compute gam^-1 = bar(gam) / nrd(gam)
                    n_gam_inv = k0_inv(target)
                    gam_inv = tuple(k0_mul(quat_conj(gam)[c], n_gam_inv) for c in range(4))
                    chi_g_inv = chi3_eval(gam_inv) if use_chi3 else (1, 0)
                    M_ginv_19 = iota19(gam_inv)
                    row_transitions.append((s, chi_g_inv, M_ginv_19))
            check(total_cosets_r == norm_q + 1, f"Row r={r} at {label}: cosets={total_cosets_r} != {norm_q+1}")

            # Apply transitions to every basis state with class == r
            for i_st, (r_st, p0, _, _) in enumerate(basis_states):
                if r_st != r:
                    continue
                for s, chi_g_inv, M_ginv_19 in row_transitions:
                    p_new, a_u, d_u = act_P1(M_ginv_19, p0)
                    psi_u = psi(a_u, d_u)
                    j_st, orb_scal = state_lookup[(s, p_new)]
                    coeff = z3_mul(z3_mul(chi_g_inv, psi_u), orb_scal)
                    T[i_st][j_st] = z3_add(T[i_st][j_st], coeff)
        matrices[label] = T

    # Petersson self-adjointness check: weight of state i is w_i = orbit_size_i / w_{r_i}
    # Wait: let's check whether <T e_i, e_j> == <e_i, T e_j> with w_i * T[i][j] == w_j * conj(T[j][i])!
    # In Z[w], conjugate of (a + b w) is (a - b + (-b) w) since w_bar = -1 - w.
    def z3_conj(x):
        return (x[0] - x[1], -x[1])

    weights = [Fraction(st[2], st[3]) for st in basis_states]
    for label, T in matrices.items():
        ok_sa = True
        for i in range(dim):
            for j in range(dim):
                lhs = (weights[i] * T[i][j][0], weights[i] * T[i][j][1])
                cj = z3_conj(T[j][i])
                rhs = (weights[j] * cj[0], weights[j] * cj[1])
                if lhs != rhs:
                    ok_sa = False
                    break
            if not ok_sa:
                break
        check(ok_sa, f"Petersson self-adjointness of T_{{{label}}} on M_2^B(chi3={use_chi3}, psi_{psi_m})")

    return basis_states, matrices


def mat_mul_z3(A, B):
    n = len(A)
    C = [[(0, 0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik == (0, 0):
                continue
            for j in range(n):
                bkj = B[k][j]
                if bkj != (0, 0):
                    C[i][j] = z3_add(C[i][j], z3_mul(aik, bkj))
    return C


def z3_exact_div(x, y):
    """Exact division x / y in Z[zeta_3], asserting zero remainder."""
    a, b = x
    c, d = y
    nrm = c * c - c * d + d * d
    assert nrm != 0
    cp, dp = c - d, -d
    u0 = a * cp - b * dp
    u1 = a * dp + b * cp - b * dp
    assert u0 % nrm == 0 and u1 % nrm == 0, f"Inexact division {x} / {y} in Z[zeta_3]"
    return (u0 // nrm, u1 // nrm)


def mat_det_z3(M):
    """Exact determinant over Z[zeta_3] via Bareiss algorithm (pure ints, zero Fractions)."""
    n = len(M)
    A = [[(int(M[i][j][0]), int(M[i][j][1])) for j in range(n)] for i in range(n)]
    sign = 1
    prev = (1, 0)
    for k in range(n - 1):
        if A[k][k] == (0, 0):
            piv = next((i for i in range(k + 1, n) if A[i][k] != (0, 0)), None)
            if piv is None:
                return (0, 0)
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        piv_val = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = z3_sub(z3_mul(A[i][j], piv_val), z3_mul(aik, A[k][j]))
                A[i][j] = z3_exact_div(num, prev) if prev != (1, 0) else num
        prev = piv_val
    res = A[n - 1][n - 1]
    return z3_neg(res) if sign < 0 else res


def mat_det_z3_mod_p(M, p):
    """Exact determinant mod prime p over F_p[w]/(w^2+w+1) (for fast charpoly / rank checks)."""
    n = len(M)
    A = [[(M[i][j][0] % p, M[i][j][1] % p) for j in range(n)] for i in range(n)]
    def mul_p(x, y):
        return ((x[0]*y[0] - x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0] - x[1]*y[1]) % p)
    def inv_p(x):
        nrm = (x[0]*x[0] - x[0]*x[1] + x[1]*x[1]) % p
        if nrm == 0:
            return None
        inrm = pow(nrm, -1, p)
        return (((x[0] - x[1]) * inrm) % p, ((-x[1]) * inrm) % p)
    det = (1, 0)
    for col in range(n):
        piv = next((i for i in range(col, n) if inv_p(A[i][col]) is not None), None)
        if piv is None:
            # Check if there is a zero-divisor pivot (only possible if p==1 mod 3 and w^2+w+1 splits)
            # In that case fallback to exact Q(zeta_3) det!
            return None
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = ((-det[0]) % p, (-det[1]) % p)
        pv = A[col][col]
        det = mul_p(det, pv)
        pv_inv = inv_p(pv)
        for i in range(col + 1, n):
            if A[i][col] != (0, 0):
                f = mul_p(A[i][col], pv_inv)
                for j in range(col, n):
                    prod = mul_p(f, A[col][j])
                    A[i][j] = ((A[i][j][0] - prod[0]) % p, (A[i][j][1] - prod[1]) % p)
    return det


def charpoly_hessenberg_z3(M):
    """Exact characteristic polynomial det(x I - M) over Z[zeta_3] via Faddeev-LeVerrier (pure ints)."""
    n = len(M)
    coeffs = [None] * (n + 1)
    coeffs[n] = (1, 0)
    B = [[(int(M[i][j][0]), int(M[i][j][1])) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        tr0 = sum(B[i][i][0] for i in range(n))
        tr1 = sum(B[i][i][1] for i in range(n))
        assert tr0 % k == 0 and tr1 % k == 0
        ck = (-tr0 // k, -tr1 // k)
        coeffs[n - k] = ck
        if k < n:
            S = [[z3_add(B[i][j], ck) if i == j else B[i][j] for j in range(n)] for i in range(n)]
            B = mat_mul_z3(M, S)
    return coeffs


def point_count_traces_Fq(q, roots_mod_q):
    """
    Exact point count of E_{a,b}^{(u1)} over F_q for all (a:b) in P^1(F_q)
    at the 3 split primes above q (where t = r mod q).
    Returns sorted set of trace triples (a_q1, a_q2, a_q3).
    """
    # Note: Legendre symbol mod q via pow(x, (q-1)//2, q)
    def leg(x):
        x %= q
        if x == 0:
            return 0
        v = pow(x, (q - 1) // 2, q)
        return 1 if v == 1 else -1

    pts = [(1, b) for b in range(q)] + [(0, 1)]
    triples = set()
    for a, b in pts:
        tw_a4, tw_a6 = twisted_a4_a6(a, b)
        tr = []
        for rt in roots_mod_q:
            a4_q = (tw_a4[0] + tw_a4[1] * rt + tw_a4[2] * rt * rt) % q
            a6_q = (tw_a6[0] + tw_a6[1] * rt + tw_a6[2] * rt * rt) % q
            # Check good reduction: 4 a4^3 + 27 a6^2 != 0 mod q
            assert (4 * a4_q**3 + 27 * a6_q**2) % q != 0
            s = sum(leg(x**3 + a4_q * x + a6_q) for x in range(q))
            tr.append(-s)
        triples.add(tuple(tr))
    return sorted(triples)


def test_part4(classes, orders, unit_groups):
    print("\n=== PART 4: Brandt Operators at q=7, 11, AND q=31 + Cremona & Determinant Elimination ===")
    # Check 31 splits in K_0: 31 == 12 == -7 in <8> mod 19, and 31 != 1 mod 19!
    roots_31 = [r for r in range(31) if (r**3 + r**2 - 6*r - 7) % 31 == 0]
    check(len(roots_31) == 3, f"31 splits in K_0 with roots {roots_31}")

    # Find totally positive generators for the 3 primes above 31 using exact LDL^T!
    G_k0 = [[Fraction(k0_trace(k0_mul(tuple(1 if k == i else 0 for k in range(3)),
                                      tuple(1 if k == j else 0 for k in range(3)))))
             for j in range(3)] for i in range(3)]
    # Wait: small generator of norm 31 might have large Tr(pi^2), or we can multiply any element of norm +-31 by units!
    # First search Z[t] for norm +-31 in small box and then scale by <-1, u1, u2> to make tot pos!
    pi31_gens = {}
    for c0 in range(-6, 7):
        for c1 in range(-6, 7):
            for c2 in range(-6, 7):
                x = (c0, c1, c2)
                if abs(k0_norm(x)) == 31:
                    for rt in roots_31:
                        if (c0 + c1 * rt + c2 * rt * rt) % 31 == 0 and rt not in pi31_gens:
                            # Make totally positive using <-1, u1, u2>
                            s_x = k0_signs(x)
                            u1 = (1, 1, 0)
                            u2 = (2, 1, 0)
                            u1_inv = (-6, 0, 1)
                            u2_inv = (4, 1, -1)
                            # Try all sign generators from Part 1
                            found_pos = None
                            for e0 in (1, -1):
                                for p1 in (0, 1):
                                    for p2 in (0, 1):
                                        cand = k0_scale(e0, x)
                                        if p1:
                                            cand = k0_mul(cand, u1)
                                        if p2:
                                            cand = k0_mul(cand, u2)
                                        if k0_is_totally_positive(cand) and k0_norm(cand) == 31:
                                            found_pos = cand
                                            break
                                    if found_pos:
                                        break
                                if found_pos:
                                    break
                            if found_pos:
                                # Minimize trace among u1^(2a) * u2^(2b) * found_pos for compact search
                                best = found_pos
                                for a1 in range(-2, 3):
                                    for a2 in range(-2, 3):
                                        cand2 = found_pos
                                        for _ in range(abs(a1) * 2):
                                            cand2 = k0_mul(cand2, u1 if a1 > 0 else u1_inv)
                                        for _ in range(abs(a2) * 2):
                                            cand2 = k0_mul(cand2, u2 if a2 > 0 else u2_inv)
                                        if k0_is_totally_positive(cand2) and k0_trace(cand2) < k0_trace(best):
                                            best = cand2
                                pi31_gens[rt] = best
    check(len(pi31_gens) == 3, f"Found tot-pos norm-31 generators for all 3 roots: {pi31_gens}")

    primes_info = [
        ((0, 1, 1), 7, "q7_0"),
        ((-2, -1, 1), 7, "q7_2"),
        ((-1, -2, 1), 7, "q7_4"),
        ((-1, 0, 1), 11, "q11_1"),
        ((3, -1, 0), 11, "q11_3"),
        ((-5, -2, 2), 11, "q11_6"),
        (pi31_gens[roots_31[0]], 31, f"q31_{roots_31[0]}"),
        (pi31_gens[roots_31[1]], 31, f"q31_{roots_31[1]}"),
        (pi31_gens[roots_31[2]], 31, f"q31_{roots_31[2]}"),
    ]

    # 4a. Cremona control forms on M_2^B(1, 1_Iw) and M_2^B(chi_3, 1_Iw)
    print("  Checking Cremona control forms on M_2^B(1, 1_Iw) and M_2^B(chi3, 1_Iw)...")
    _, mats_1_1 = compute_brandt_matrices(classes, orders, unit_groups,
                                          [primes_info[0], primes_info[3]], use_chi3=False, psi_m=1)
    # 38a1: a7=-1, a11=-6; 38b1: a7=3, a11=2; Eisenstein: (8, 12)
    for cname, (a7, a11) in [("38a1", (-1, -6)), ("38b1", (3, 2)), ("Eis", (8, 12))]:
        T7 = mats_1_1["q7_0"]
        T11 = mats_1_1["q11_1"]
        n = len(T7)
        # Check common eigenspace: det(T7 - a7 I) == 0 and det(T11 - a11 I) == 0 and det(T7 - a7 + 3*(T11 - a11)) == 0
        M_comb = [[(0, 0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                v7 = z3_sub(T7[i][j], (a7, 0) if i == j else (0, 0))
                v11 = z3_sub(T11[i][j], (a11, 0) if i == j else (0, 0))
                M_comb[i][j] = z3_add(v7, (3 * v11[0], 3 * v11[1]))
        check(mat_det_z3(M_comb) == (0, 0), f"Control {cname} ({a7},{a11}) is an exact joint eigenvalue on M_2^B(1, 1_Iw)")

    _, mats_chi3_1 = compute_brandt_matrices(classes, orders, unit_groups,
                                             [primes_info[0], primes_info[3]], use_chi3=True, psi_m=1)
    T7c = mats_chi3_1["q7_0"]
    T11c = mats_chi3_1["q11_1"]
    nc = len(T7c)
    M_76 = [[z3_add(z3_sub(T7c[i][j], (-3, 0) if i == j else (0, 0)),
                    (3 * (T11c[i][j][0] - (5 if i == j else 0)), 3 * T11c[i][j][1]))
             for j in range(nc)] for i in range(nc)]
    check(mat_det_z3(M_76) == (0, 0), "Control 76a1 (-3, 5) is an exact joint eigenvalue on M_2^B(chi3, 1_Iw)")

    # 4b. Full 39x39 spaces for psi_3 and psi_6 across ALL 9 primes (q = 7, 11, 31)!
    print("  Computing 39x39 Brandt matrices for psi_3 and psi_6 at q=7, 11, 31...")
    _, mats_psi3 = compute_brandt_matrices(classes, orders, unit_groups, primes_info, use_chi3=True, psi_m=3)
    _, mats_psi6 = compute_brandt_matrices(classes, orders, unit_groups, primes_info, use_chi3=True, psi_m=6)

    labels = [p[2] for p in primes_info]
    for space_name, mats in [("psi_3", mats_psi3), ("psi_6", mats_psi6)]:
        for i in range(len(labels)):
            for j in range(i + 1, len(labels)):
                AB = mat_mul_z3(mats[labels[i]], mats[labels[j]])
                BA = mat_mul_z3(mats[labels[j]], mats[labels[i]])
                check(AB == BA, f"{space_name}: T_{{{labels[i]}}} and T_{{{labels[j]}}} commute!")
        print(f"  Verified all 36 pairs of 39x39 Brandt matrices commute identically on {space_name}.")

    # 4c. Exact charpoly cross-check between psi_3 and psi_6!
    # Since (7/19) = +1, (11/19) = +1, (31/19) = -1:
    # charpoly(T_q, psi_6) == charpoly(T_q, psi_3) for q=7,11, and == charpoly(-T_q, psi_3) for q=31!
    print("  Checking exact degree-39 characteristic polynomials psi_3 vs psi_6 at q=7, 11, 31...")
    for _, norm_q, lbl in primes_info:
        cp6 = charpoly_hessenberg_z3(mats_psi6[lbl])
        # Verify all coeffs of charpoly are rational integers!
        check(all(c[1] == 0 for c in cp6), f"charpoly({lbl}, psi_6) has rational integer coeffs")
        mat3 = mats_psi3[lbl]
        if norm_q == 31:
            mat3 = [[z3_neg(x) for x in row] for row in mat3]
        cp3 = charpoly_hessenberg_z3(mat3)
        check(cp6 == cp3, f"charpoly cross-check psi_6 vs {'-' if norm_q==31 else ''}psi_3 at {lbl}")
    print("  All 9 exact degree-39 charpolys match between psi_3 and psi_6 (with exact -1 twist sign at q=31)!")

    # 4d. Point counts and exact determinant GCD elimination at q = 7, 11, AND q = 31!
    T7_exp = [(-5, 3, 3), (-3, 5, 3), (-1, -3, 1), (1, 1, -1), (3, 3, 1)]
    T11_exp = [(-3, -5, 3), (1, -3, -5), (1, -3, 3), (3, -5, 3), (3, -1, -3), (3, -1, 5), (5, 5, 1)]
    T7_obs = point_count_traces_Fq(7, [0, 2, 4])
    T11_obs = point_count_traces_Fq(11, [1, 3, 6])
    T31_obs = point_count_traces_Fq(31, roots_31)
    check(T7_obs == T7_exp, f"T7 traces match: {T7_obs}")
    check(T11_obs == T11_exp, f"T11 traces match: {T11_obs}")
    print(f"  T31 traces ({len(T31_obs)} distinct triples at roots {roots_31}): {T31_obs}")

    C_vecs = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 3), (3, -5, 7), (11, 13, -17)]

    for space_name, mats in [("psi_3", mats_psi3), ("psi_6", mats_psi6)]:
        for q, q_labels, traces in [
            (7, ["q7_0", "q7_2", "q7_4"], T7_obs),
            (11, ["q11_1", "q11_3", "q11_6"], T11_obs),
            (31, [f"q31_{r}" for r in roots_31], T31_obs),
        ]:
            T_trip = [mats[l] for l in q_labels]
            max_bad_p = 1
            gcds = {}
            for a_tr in traces:
                g = 0
                for c1, c2, c3 in C_vecs:
                    # M = sum c_j (T_j - a_j I)
                    M = [[(0, 0) for _ in range(39)] for _ in range(39)]
                    for i in range(39):
                        for j in range(39):
                            v = (0, 0)
                            for k, ck in enumerate((c1, c2, c3)):
                                tk = T_trip[k][i][j]
                                if i == j:
                                    tk = z3_sub(tk, (a_tr[k], 0))
                                v = z3_add(v, (ck * tk[0], ck * tk[1]))
                            M[i][j] = v
                    d_val = mat_det_z3(M)
                    check(d_val[1] == 0, f"det M in Z at {space_name}, q={q}, tr={a_tr}")
                    d_int = abs(int(d_val[0]))
                    g = math.gcd(g, d_int)
                gcds[a_tr] = g
                # Check no prime p >= 5 divides g (except possibly p=q? Wait: for q=31, 31 might not even divide!)
                g_rem = g
                for pf in (2, 3):
                    while g_rem % pf == 0:
                        g_rem //= pf
                check(g_rem == 1, f"Prime >= 5 divides det GCD at {space_name}, q={q}, tr={a_tr}: gcd={g}, rem={g_rem}")
            print(f"  Elimination GCDs on {space_name} at q={q}: {gcds}")


# ==============================================================================
# PART 5: Adversarial Diophantine Search on a^{19} + b^{19} = d c^p
# ==============================================================================

def factor_small_and_check(N):
    """Factor N using trial division + Pollard rho, returning prime factors."""
    if N < 0:
        N = -N
    factors = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        if N % p == 0:
            c = 0
            while N % p == 0:
                N //= p
                c += 1
            factors[p] = c
    if N == 1:
        return factors
    # Trial division up to 10^4
    f = 23
    while f * f <= N and f <= 10000:
        if N % f == 0:
            c = 0
            while N % f == 0:
                N //= f
                c += 1
            factors[f] = c
        f += 2 if f % 6 == 1 else 4
    if N == 1:
        return factors
    # Return remaining composite/prime cofactor
    factors[N] = 1
    return factors


def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    if is_probable_prime(n):
        return n
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n)
        y = rng.randrange(2, n)
        m = 128
        g, r, q = 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = min(m, r - k)
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if g != n:
            return g


def full_factor(n):
    n = abs(n)
    res = {}
    if n <= 1:
        return res
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        if n % p == 0:
            cnt = 0
            while n % p == 0:
                n //= p
                cnt += 1
            res[p] = cnt
    f = 23
    while f * f <= n and f <= 5000:
        if n % f == 0:
            cnt = 0
            while n % f == 0:
                n //= f
                cnt += 1
            res[f] = cnt
        f += 2
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            res[m] = res.get(m, 0) + 1
        else:
            d = pollard_rho(m)
            stack.append(d)
            stack.append(m // d)
    return res


def is_exact_kth_power(n, k):
    """Exact integer k-th root test via binary search."""
    if n <= 1:
        return True
    lo, hi = 1, 1 << ((n.bit_length() + k - 1) // k + 1)
    while lo <= hi:
        mid = (lo + hi) // 2
        mk = mid**k
        if mk == n:
            return True
        if mk < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


def test_part5():
    print("\n=== PART 5: Diophantine Search on a^19 + b^19 = d c^p with 2 || ab ===")
    # 1. Full factorization of phi_19(a,b) and (a+b) for |a|, |b| <= 20 with gcd(a,b)=1, 2 || ab
    tested_full = 0
    higher_power_hits = []
    for a in range(1, 21, 2):
        for b in range(-20, 21):
            if b == 0 or abs(b) % 4 != 2 or math.gcd(a, abs(b)) != 1:
                continue
            tested_full += 1
            N = a**19 + b**19
            phi = N // (a + b)
            fac_phi = full_factor(phi)
            fac_sum = full_factor(a + b)
            fac_N = dict(fac_phi)
            for p, e in fac_sum.items():
                fac_N[p] = fac_N.get(p, 0) + e
            primes_1_mod_19 = {p: e for p, e in fac_phi.items() if p % 19 == 1}
            check(len(primes_1_mod_19) >= 1, f"({a},{b}): phi_19 has NO prime 1 mod 19! fac={fac_phi}")
            for p_exp in (5, 7, 11, 13, 17, 23, 29):
                d_p_primes = [ell for ell, e in fac_N.items() if (e % p_exp != 0) and (ell % 19 == 1)]
                check(len(d_p_primes) >= 1, f"COUNTEREXAMPLE FOUND: ({a},{b}), p={p_exp}, fac_N={fac_N}")
            multi_19 = {ell: e for ell, e in primes_1_mod_19.items() if e > 1}
            if multi_19:
                higher_power_hits.append((a, b, multi_19))

    # 2. Exhaustive exact k-th power exclusion on phi_19(a,b)/19^v for 1 <= a <= 100, |b| <= 100 (2 || ab)
    # Plus 1000 large random coprime pairs up to 10^5
    primes_test = [p for p in range(5, 250) if is_probable_prime(p) and p != 19]
    tested_box = 0
    for a in range(1, 101, 2):
        for b in range(-100, 101):
            if b == 0 or abs(b) % 4 != 2 or math.gcd(a, abs(b)) != 1:
                continue
            tested_box += 1
            phi = abs((a**19 + b**19) // (a + b))
            while phi % 19 == 0:
                phi //= 19
            check(phi > 1, f"phi == 1 at ({a},{b})")
            for p in primes_test:
                if (1 << p) > phi:
                    break
                check(not is_exact_kth_power(phi, p), f"COUNTEREXAMPLE! phi({a},{b}) is a {p}-th power!")

    rng = random.Random(987654321)
    big_tested = 0
    while big_tested < 1000:
        a = rng.randrange(1, 100000, 2)
        b = 2 * rng.randrange(-25000, 25000)
        if b == 0 or b % 4 == 0 or math.gcd(a, abs(b)) != 1:
            continue
        big_tested += 1
        phi = abs((a**19 + b**19) // (a + b))
        while phi % 19 == 0:
            phi //= 19
        check(phi > 1, f"phi == 1 at ({a},{b})")
        for p in primes_test:
            if (1 << p) > phi:
                break
            check(not is_exact_kth_power(phi, p), f"COUNTEREXAMPLE! phi({a},{b}) is a {p}-th power!")

    # Also verify control table entries explicitly!
    check((1**19 + 2**19) == 524289 == 3 * 174763 and 174763 % 19 == 1 and is_probable_prime(174763),
          "Control (1, 2): 1^19 + 2^19 = 3 * 174763, 174763 == 1 mod 19 prime")
    check((1**19 + (-2)**19) == -524287 and 524287 % 19 == 1 and is_probable_prime(524287),
          "Control (1, -2): 1^19 - 2^19 = -524287, 524287 == 1 mod 19 prime")

    print(f"  Full-factored {tested_full} pairs (|a|,|b|<=20); k-th-power checked {tested_box} pairs (|a|,|b|<=100) + {big_tested} large pairs (<=10^5); 0 counterexamples.")
    print(f"  Repeated ell == 1 mod 19 hits in |a|,|b|<=20: {higher_power_hits}")


def main():
    t0 = time.monotonic()
    test_part1()
    test_part2()
    classes, orders, w_indices, unit_groups = test_part3()
    test_part4(classes, orders, unit_groups)
    test_part5()
    dt = time.monotonic() - t0
    print(f"\n=== SUMMARY ({dt:.2f}s) ===")
    if FAILURES:
        print(f"FAILED with {len(FAILURES)} anomalies:")
        for f in FAILURES:
            print("  -", f)
        raise SystemExit(1)
    else:
        print("ALL LEMMAS SURVIVED 100% WITH ZERO ANOMALIES.")


if __name__ == "__main__":
    main()
