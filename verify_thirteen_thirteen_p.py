#!/usr/bin/env python3
"""Independent verification for Beal signature (13, 13, n): a^13 + b^13 = c^n.

Verifies every algebraic, local 2-adic (over Q(sqrt(13)) and its degree-8 3-torsion
extension M), 2-torsion splitting, non-CM / Goursat non-entanglement, and split/inert
Frobenius-trace claim in ThirteenThirteenP.md.

Standard library only; exits with status 0 iff every assertion passes.
"""

from fractions import Fraction
import math


# ---------------------------------------------------------------------------
# 1. Exact arithmetic in O_K = Z[alpha], alpha = (1 + sqrt(13)) / 2, alpha^2 = alpha + 3
# ---------------------------------------------------------------------------

def k_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def k_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def k_sc(c, u):
    return (c * u[0], c * u[1])


def k_mul(u, v):
    return (u[0] * v[0] + 3 * u[1] * v[1], u[0] * v[1] + u[1] * v[0] + u[1] * v[1])


def k_conj(u):
    # alpha -> 1 - alpha: u0 + u1*(1 - alpha) = (u0 + u1) - u1*alpha
    return (u[0] + u[1], -u[1])


def k_v2(u):
    if u == (0, 0):
        return 10**9
    v = 0
    a, b = u
    while a % 2 == 0 and b % 2 == 0:
        a //= 2
        b //= 2
        v += 1
    return v


# ---------------------------------------------------------------------------
# 2. Independent derivation of E_{a,b} from Z[zeta_13] (BCDF 2019, Section 7.1)
# ---------------------------------------------------------------------------

def z13_add(p, q):
    return [p[i] + q[i] for i in range(12)]


def z13_sub(p, q):
    return [p[i] - q[i] for i in range(12)]


def z13_sc(c, p):
    return [c * x for x in p]


def z13_mul(p, q):
    raw = [0] * 13
    for i in range(12):
        if p[i] == 0:
            continue
        for j in range(12):
            raw[(i + j) % 13] += p[i] * q[j]
    # Reduce mod 1 + z + ... + z^12 = 0 by subtracting raw[12] from all coords
    c12 = raw[12]
    return [raw[i] - c12 for i in range(12)]


def z13_pow_zeta(k):
    k %= 13
    if k == 12:
        return [-1] * 12
    v = [0] * 12
    v[k] = 1
    return v


def z13_to_ok(v):
    """Express an element of Z[alpha] inside Z[zeta_13] as (u0, u1) = u0 + u1*alpha."""
    # Gauss sum w = sqrt(13) = sum_{k=1}^{12} (k/13) zeta^k
    # Quadratic residues mod 13: {1, 3, 4, 9, 10, 12}
    qr = {1, 3, 4, 9, 10, 12}
    w = [0] * 12
    for k in range(1, 13):
        sgn = 1 if k in qr else -1
        w = z13_add(w, z13_sc(sgn, z13_pow_zeta(k)))
    # Check w^2 = 13
    w2 = z13_mul(w, w)
    assert w2 == [13] + [0] * 11
    # alpha = (1 + w)/2
    one = [1] + [0] * 11
    alpha_z = [(one[i] + w[i]) // 2 for i in range(12)]
    assert all((one[i] + w[i]) % 2 == 0 for i in range(12))
    # alpha_z[2] = -1 (since 2 is a non-residue and 12 is a residue, w[2] = -1 - 1 = -2)
    assert alpha_z[2] == -1
    u1 = -v[2]
    u0 = v[0] - u1 * alpha_z[0]
    recon = z13_add(z13_sc(u0, one), z13_sc(u1, alpha_z))
    assert recon == v, f"Not in Z[alpha]: {v}"
    return (u0, u1)


def verify_cyclotomic_derivation():
    # eta_k = zeta^k + zeta^{-k}
    eta1 = z13_add(z13_pow_zeta(1), z13_pow_zeta(12))
    eta3 = z13_add(z13_pow_zeta(3), z13_pow_zeta(10))
    eta4 = z13_add(z13_pow_zeta(4), z13_pow_zeta(9))
    alp = z13_sub(eta4, eta3)
    bet = z13_sub(eta1, eta4)
    gam = z13_sub(eta3, eta1)

    def A_of(a, b):
        # alp * (a^2 + eta1*ab + b^2)
        f = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta1))
        return z13_mul(alp, f)

    def B_of(a, b):
        f = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta3))
        return z13_mul(bet, f)

    def C_of(a, b):
        f = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta4))
        return z13_mul(gam, f)

    # Check A + B + C = 0 and match polynomial coefficients in Z[alpha]
    for (a, b) in [(1, 0), (1, 1), (1, -1), (2, 1), (3, -2), (5, 4)]:
        A, B, C = A_of(a, b), B_of(a, b), C_of(a, b)
        assert z13_add(z13_add(A, B), C) == [0] * 12

        a4_z = z13_sc(27, z13_add(z13_add(z13_mul(A, B), z13_mul(A, C)), z13_mul(B, C)))
        A2 = z13_mul(A, A)
        A3 = z13_mul(A2, A)
        B2 = z13_mul(B, B)
        B3 = z13_mul(B2, B)
        inner6 = z13_sub(
            z13_sub(z13_add(z13_sc(2, A3), z13_sc(3, z13_mul(A2, B))), z13_sc(3, z13_mul(A, B2))),
            z13_sc(2, B3),
        )
        a6_z = z13_sc(-27, inner6)

        assert z13_to_ok(a4_z) == a4_poly(a, b)
        assert z13_to_ok(a6_z) == a6_poly(a, b)

        # Verify Delta = 2^4 * 3^12 * 13 * psi_13(a,b)^2 and phi_13 = psi_13 * psi_13^sigma
        f1 = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta1))
        f3 = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta3))
        f4 = z13_add(z13_sc(a * a + b * b, [1] + [0] * 11), z13_sc(a * b, eta4))
        psi_ok = z13_to_ok(z13_mul(z13_mul(f1, f3), f4))
        phi_val = (a**13 + b**13) // (a + b) if a + b != 0 else 13 * a**12
        nm_psi = k_mul(psi_ok, k_conj(psi_ok))
        assert nm_psi == (phi_val, 0)
        disc_ok = short_disc(a4_poly(a, b), a6_poly(a, b))
        expected_disc = k_sc(16 * (3**12) * 13, k_mul(psi_ok, psi_ok))
        assert disc_ok == expected_disc


C0, C1, C2 = (-189, 27), (459, -216), (-810, 216)
D0, D1, D2, D3 = (837, -270), (-4455, 1539), (9396, -4050), (-12744, 4779)


def a4_poly(a, b):
    return k_add(k_add(k_sc(a**4 + b**4, C0), k_sc(a**3 * b + a * b**3, C1)), k_sc(a**2 * b**2, C2))


def a6_poly(a, b):
    return k_add(
        k_add(k_sc(a**6 + b**6, D0), k_sc(a**5 * b + a * b**5, D1)),
        k_add(k_sc(a**4 * b**2 + a**2 * b**4, D2), k_sc(a**3 * b**3, D3)),
    )


def short_disc(A, B):
    return k_sc(-16, k_add(k_sc(4, k_mul(k_mul(A, A), A)), k_sc(27, k_mul(B, B))))


def short_c4(A):
    return k_sc(-48, A)


def verify_specializations():
    # Express u0 + u1*alpha in w = 2*alpha - 1 => (2*u0 + u1)/2 + (u1/2)*w
    specs = {
        "E_{1,-1}": ((1, -1), (-3510, 702), (67743, -16497), (146432, -13312)),
        "E_{1,0}": ((1, 0), (-351, 27), (1404, -270), (6656, -1280)),
        "E_{1,1}": ((1, 1), (-702, -162), (-3159, -783), (13312, -3072)),
    }
    for name, ((a, b), a4w2, a6w2, jw) in specs.items():
        A, B = a4_poly(a, b), a6_poly(a, b)
        assert (2 * A[0] + A[1], A[1]) == a4w2, f"{name} a4 mismatch"
        assert (2 * B[0] + B[1], B[1]) == a6w2, f"{name} a6 mismatch"
        c4 = short_c4(A)
        c4_3 = k_mul(k_mul(c4, c4), c4)
        D = short_disc(A, B)
        # j = jw[0] + jw[1]*w = (jw[0] - jw[1]) + 2*jw[1]*alpha
        j_ok = (jw[0] - jw[1], 2 * jw[1])
        assert c4_3 == k_mul(j_ok, D), f"{name} j-invariant mismatch"


# ---------------------------------------------------------------------------
# 3. Exhaustive mod-8 Tate classification at inert prime 2 of Z[alpha]
# ---------------------------------------------------------------------------

def shift_short(A, B, r, s, t):
    a1 = k_sc(2, s)
    a2 = k_sub(k_sc(3, r), k_mul(s, s))
    a3 = k_sc(2, t)
    a4p = k_sub(k_add(A, k_sc(3, k_mul(r, r))), k_sc(2, k_mul(s, t)))
    a6p = k_sub(k_add(k_add(B, k_mul(r, A)), k_mul(k_mul(r, r), r)), k_mul(t, t))
    b2 = k_add(k_mul(a1, a1), k_sc(4, a2))
    b4 = k_add(k_sc(2, a4p), k_mul(a1, a3))
    b6 = k_add(k_mul(a3, a3), k_sc(4, a6p))
    b8 = k_sub(
        k_add(
            k_sub(k_add(k_mul(k_mul(a1, a1), a6p), k_sc(4, k_mul(a2, a6p))), k_mul(k_mul(a1, a3), a4p)),
            k_mul(a2, k_mul(a3, a3)),
        ),
        k_mul(a4p, a4p),
    )
    return (a1, a2, a3, a4p, a6p), (b2, b4, b6, b8)


def verify_exhaustive_mod8_tate():
    counts = {"2||a+b": 0, "4|a+b": 0, "2||ab": 0, "4|ab": 0}
    for a in range(8):
        for b in range(8):
            if a % 2 == 0 and b % 2 == 0:
                continue
            A = a4_poly(a, b)
            B = a6_poly(a, b)
            Bm = k_sc(-1, B)
            assert k_v2(short_disc(A, B)) == 4
            assert k_v2(short_disc(A, Bm)) == 4

            if (a + b) % 4 == 2:
                counts["2||a+b"] += 1
                # E_{a,b}: Type II (v_2(N) = 4) via (0, 0, 1+alpha)
                aa, bb = shift_short(A, B, (0, 0), (0, 0), (1, 1))
                assert [k_v2(z) for z in aa] == [10**9, 10**9, 1, 1, 1]
                # E_{a,b}^{(-1)}: Type III (v_2(N) = 3) via (0, 0, 1+alpha)
                aa, bb = shift_short(A, Bm, (0, 0), (0, 0), (1, 1))
                assert k_v2(aa[2]) == 1 and k_v2(aa[3]) == 1 and k_v2(aa[4]) >= 2 and k_v2(bb[3]) == 2
            elif (a + b) % 4 == 0:
                counts["4|a+b"] += 1
                # E_{a,b}: Type III (v_2(N) = 3) via (0, 0, 1+alpha)
                aa, bb = shift_short(A, B, (0, 0), (0, 0), (1, 1))
                assert k_v2(aa[2]) == 1 and k_v2(aa[3]) == 1 and k_v2(aa[4]) >= 2 and k_v2(bb[3]) == 2
                # E_{a,b}^{(-1)}: Type II (v_2(N) = 4) via (0, 0, 1+alpha)
                aa, bb = shift_short(A, Bm, (0, 0), (0, 0), (1, 1))
                assert k_v2(aa[2]) == 1 and k_v2(aa[3]) == 1 and k_v2(aa[4]) == 1
            elif (a * b) % 4 == 2:
                counts["2||ab"] += 1
                # E_{a,b}: Type II (v_2(N) = 4) via (alpha, 1+alpha, 1)
                aa, bb = shift_short(A, B, (0, 1), (1, 1), (1, 0))
                assert k_v2(aa[0]) == 1 and k_v2(aa[1]) == 2 and k_v2(aa[2]) == 1
                assert k_v2(aa[3]) >= 2 and k_v2(aa[4]) == 1
                # E_{a,b}^{(-1)}: Type IV (v_2(N) = 2) via uniform shift (alpha, 1+alpha, 1)
                aa, bb = shift_short(A, Bm, (0, 1), (1, 1), (1, 0))
                assert k_v2(aa[0]) == 1 and k_v2(aa[1]) == 2 and k_v2(aa[2]) == 1
                assert k_v2(aa[3]) >= 2 and k_v2(aa[4]) >= 2
                assert k_v2(bb[0]) == 2 and k_v2(bb[2]) == 2 and k_v2(bb[3]) >= 3
            else:
                assert (a * b) % 4 == 0
                counts["4|ab"] += 1
                # E_{a,b}: Type III (v_2(N) = 3) via (alpha, 1+alpha, 1)
                aa, bb = shift_short(A, B, (0, 1), (1, 1), (1, 0))
                assert k_v2(aa[0]) == 1 and k_v2(aa[1]) == 2 and k_v2(aa[2]) == 1
                assert k_v2(aa[3]) == 1 and k_v2(aa[4]) >= 2 and k_v2(bb[3]) == 2
                # E_{a,b}^{(-1)}: Type II (v_2(N) = 4) via (alpha, 1+alpha, 1)
                aa, bb = shift_short(A, Bm, (0, 1), (1, 1), (1, 0))
                assert k_v2(aa[0]) == 1 and k_v2(aa[1]) == 2 and k_v2(aa[2]) == 1
                assert k_v2(aa[3]) == 1 and k_v2(aa[4]) == 1
    assert sum(counts.values()) == 48
    return counts


# ---------------------------------------------------------------------------
# 4. Exact local Tate verification over M_{q'} (degree-8 3-torsion field of E_{1,-1})
# ---------------------------------------------------------------------------

class KQ:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        if not isinstance(o, KQ):
            o = KQ(o)
        return KQ(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        if not isinstance(o, KQ):
            o = KQ(o)
        return KQ(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return KQ(-self.a, -self.b)

    def __mul__(self, o):
        if not isinstance(o, KQ):
            o = KQ(o)
        return KQ(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a + self.b * o.b)

    def inv(self):
        n = self.a * self.a + self.a * self.b - 3 * self.b * self.b
        return KQ((self.a + self.b) / n, -self.b / n)

    def __truediv__(self, o):
        if not isinstance(o, KQ):
            o = KQ(o)
        return self * o.inv()

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def v2(self):
        if self.is_zero():
            return 10**9

        def v2f(f):
            if f == 0:
                return 10**9
            n, d = abs(f.numerator), f.denominator
            return (n & -n).bit_length() - (d & -d).bit_length()

        return min(v2f(self.a), v2f(self.b))


def verify_base_change_to_M():
    A_m = KQ(-2106, 702)
    B_m = KQ(42120, -16497)
    p2 = A_m * 2
    p1 = B_m * 4
    p0 = -(A_m * A_m) / 3
    B0 = B_m - KQ(1, 1) * KQ(1, 1)
    T_LIN = KQ(-2, -2)
    T_CON = [B0, A_m, KQ(0), KQ(1)]

    def add4(u, v):
        return [u[i] + v[i] for i in range(4)]

    def sub4(u, v):
        return [u[i] - v[i] for i in range(4)]

    def sc4(c, u):
        return [c * u[i] for i in range(4)]

    def mul4(u, v):
        res = [KQ(0)] * 7
        for i in range(4):
            for j in range(4):
                res[i + j] = res[i + j] + u[i] * v[j]
        for deg in range(6, 3, -1):
            c = res[deg]
            res[deg] = KQ(0)
            res[deg - 2] = res[deg - 2] - c * p2
            res[deg - 3] = res[deg - 3] - c * p1
            res[deg - 4] = res[deg - 4] - c * p0
        return res[:4]

    class MElem:
        __slots__ = ("u", "v")

        def __init__(self, u, v=None):
            if isinstance(u, KQ):
                self.u = [u, KQ(0), KQ(0), KQ(0)]
                self.v = [KQ(0)] * 4
            elif isinstance(u, int):
                self.u = [KQ(u), KQ(0), KQ(0), KQ(0)]
                self.v = [KQ(0)] * 4
            else:
                self.u = u
                self.v = v if v is not None else [KQ(0)] * 4

        def __add__(self, o):
            if not isinstance(o, MElem):
                o = MElem(o)
            return MElem(add4(self.u, o.u), add4(self.v, o.v))

        def __sub__(self, o):
            if not isinstance(o, MElem):
                o = MElem(o)
            return MElem(sub4(self.u, o.u), sub4(self.v, o.v))

        def __neg__(self):
            return MElem([-c for c in self.u], [-c for c in self.v])

        def __mul__(self, o):
            if not isinstance(o, MElem):
                o = MElem(o)
            uu = mul4(self.u, o.u)
            vv = mul4(self.v, o.v)
            uv = add4(mul4(self.u, o.v), mul4(self.v, o.u))
            return MElem(add4(uu, mul4(vv, T_CON)), add4(uv, sc4(T_LIN, vv)))

        def norm_to_K(self):
            n1 = sub4(
                add4(mul4(self.u, self.u), sc4(T_LIN, mul4(self.u, self.v))),
                mul4(T_CON, mul4(self.v, self.v)),
            )
            basis = [[KQ(1 if i == j else 0) for i in range(4)] for j in range(4)]
            cols = [mul4(n1, b) for b in basis]
            mat = [[cols[c][r] for c in range(4)] for r in range(4)]
            det = KQ(1)
            for i in range(4):
                piv = next((r for r in range(i, 4) if not mat[r][i].is_zero()), None)
                if piv is None:
                    return KQ(0)
                if piv != i:
                    mat[i], mat[piv] = mat[piv], mat[i]
                    det = -det
                det = det * mat[i][i]
                invp = mat[i][i].inv()
                for r in range(i + 1, 4):
                    if not mat[r][i].is_zero():
                        fac = mat[r][i] * invp
                        for c in range(i, 4):
                            mat[r][c] = mat[r][c] - fac * mat[i][c]
            return det

        def inv(self):
            n1 = sub4(
                add4(mul4(self.u, self.u), sc4(T_LIN, mul4(self.u, self.v))),
                mul4(T_CON, mul4(self.v, self.v)),
            )
            basis = [[KQ(1 if i == j else 0) for i in range(4)] for j in range(4)]
            cols = [mul4(n1, b) for b in basis]
            mat = [[cols[c][r] for c in range(4)] + [KQ(1 if r == 0 else 0)] for r in range(4)]
            for i in range(4):
                piv = next(r for r in range(i, 4) if not mat[r][i].is_zero())
                mat[i], mat[piv] = mat[piv], mat[i]
                invp = mat[i][i].inv()
                for c in range(i, 5):
                    mat[i][c] = mat[i][c] * invp
                for r in range(4):
                    if r != i and not mat[r][i].is_zero():
                        fac = mat[r][i]
                        for c in range(i, 5):
                            mat[r][c] = mat[r][c] - fac * mat[i][c]
            n1_inv = [mat[r][4] for r in range(4)]
            return MElem(mul4(add4(self.u, sc4(T_LIN, self.v)), n1_inv), mul4([-c for c in self.v], n1_inv))

        def __truediv__(self, o):
            if not isinstance(o, MElem):
                o = MElem(o)
            return self * o.inv()

        def val(self):
            return self.norm_to_K().v2()

    x = MElem([KQ(0), KQ(1), KQ(0), KQ(0)])
    t = MElem([KQ(0)] * 4, [KQ(1), KQ(0), KQ(0), KQ(0)])
    pi = MElem(2) / t
    # Certifies M_{q'}/K_2 is totally ramified of degree 8 (gcd(7,8) = 1) with uniformizer pi = 2/t
    assert MElem(2).val() == 8
    assert x.val() == 4
    assert t.val() == 7
    assert pi.val() == 1

    F4 = [KQ(0), KQ(1), KQ(0, 1), KQ(1, 1)]

    def res(z):
        for c in F4:
            if (z - MElem(c)).val() > 0:
                return c
        raise AssertionError("Non-integral residue")

    def transform(a1, a2, a3, a4, a6, u, r, s, tsh):
        a1p = (a1 + MElem(2) * s) / u
        a2p = (a2 - s * a1 + MElem(3) * r - s * s) / (u * u)
        a3p = (a3 + r * a1 + MElem(2) * tsh) / (u * u * u)
        a4p = (a4 - s * a3 + MElem(2) * r * a2 - (tsh + r * s) * a1 + MElem(3) * r * r - MElem(2) * s * tsh) / (u**4 if False else u * u * u * u)
        u6 = u * u * u * u * u * u
        a6p = (a6 + r * a4 + r * r * a2 + r * r * r - tsh * a3 - tsh * tsh - r * tsh * a1) / u6
        return a1p, a2p, a3p, a4p, a6p

    def disc(a1, a2, a3, a4, a6):
        b2 = a1 * a1 + MElem(4) * a2
        b4 = MElem(2) * a4 + a1 * a3
        b6 = a3 * a3 + MElem(4) * a6
        b8 = a1 * a1 * a6 + MElem(4) * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
        return -b2 * b2 * b8 - MElem(8) * b4 * b4 * b4 - MElem(27) * b6 * b6 + MElem(9) * b2 * b4 * b6

    def classify(A_val, B_val):
        a1, a2, a3, a4, a6 = MElem(0), MElem(0), MElem(0), MElem(A_val), MElem(B_val)
        U, R, S, T = MElem(1), MElem(0), MElem(0), MElem(0)

        def apply(u, r, s, tsh):
            nonlocal a1, a2, a3, a4, a6, U, R, S, T
            R = R + U * U * r
            T = T + U * U * U * tsh + S * U * U * r
            S = S + U * s
            U = U * u
            a1, a2, a3, a4, a6 = transform(a1, a2, a3, a4, a6, u, r, s, tsh)

        for _ in range(4):
            for r0 in F4:
                for t0 in F4:
                    c1, c2, c3, c4, c6 = transform(a1, a2, a3, a4, a6, MElem(1), MElem(r0), MElem(0), MElem(t0))
                    if c3.val() >= 1 and c4.val() >= 1 and c6.val() >= 1:
                        apply(MElem(1), MElem(r0), MElem(0), MElem(t0))
                        break
                else:
                    continue
                break
            for s0 in F4:
                c1, c2, c3, c4, c6 = transform(a1, a2, a3, a4, a6, MElem(1), MElem(0), MElem(s0), MElem(0))
                if c1.val() >= 1 and c2.val() >= 1:
                    apply(MElem(1), MElem(0), MElem(s0), MElem(0))
                    break
            for r1 in F4:
                for t1 in F4:
                    c1, c2, c3, c4, c6 = transform(a1, a2, a3, a4, a6, MElem(1), MElem(r1) * pi, MElem(0), MElem(t1) * pi)
                    if c3.val() >= 2 and c4.val() >= 2 and c6.val() >= 3:
                        apply(MElem(1), MElem(r1) * pi, MElem(0), MElem(t1) * pi)
                        break
                else:
                    continue
                break
            c2r = res(a2 / pi)
            c4r = res(a4 / (pi * pi))
            c6r = res(a6 / (pi * pi * pi))
            sq4 = next(r for r in F4 if (r * r - c4r).v2() > 0)
            P_at_sq4 = sq4 * sq4 * sq4 + c2r * sq4 * sq4 + c4r * sq4 + c6r
            if P_at_sq4.v2() == 0:
                vD = disc(a1, a2, a3, a4, a6).val()
                return ("I0*", vD, vD - 4, [z.val() for z in (a1, a2, a3, a4, a6)], (U, R, S, T))
            apply(MElem(1), MElem(sq4) * pi, MElem(0), MElem(0))
            assert a2.val() >= 2
            c3r = res(a3 / (pi * pi))
            c6r4 = res(a6 / (pi * pi * pi * pi))
            if c3r.v2() == 0:
                vD = disc(a1, a2, a3, a4, a6).val()
                return ("IV*", vD, vD - 6, [z.val() for z in (a1, a2, a3, a4, a6)], (U, R, S, T))
            sq6 = next(r for r in F4 if (r * r - c6r4).v2() > 0)
            apply(MElem(1), MElem(0), MElem(0), MElem(sq6) * pi * pi)
            if a4.val() < 4:
                vD = disc(a1, a2, a3, a4, a6).val()
                return ("III*", vD, vD - 7, [z.val() for z in (a1, a2, a3, a4, a6)], (U, R, S, T))
            if a6.val() < 6:
                vD = disc(a1, a2, a3, a4, a6).val()
                return ("II*", vD, vD - 8, [z.val() for z in (a1, a2, a3, a4, a6)], (U, R, S, T))
            apply(pi, MElem(0), MElem(0), MElem(0))
        raise AssertionError("Tate did not terminate")

    k_m, vD_m, vN_m, vals_m, tr_m = classify(A_m, B_m)
    assert k_m == "IV*" and vD_m == 8 and vN_m == 2 and vals_m == [8, 8, 2, 3, 7]
    U_m, R_m, S_m, T_m = tr_m
    assert [z.val() for z in (U_m, R_m, S_m, T_m)] == [2, 4, 2, 0]

    # Check directly that (U_m, R_m, S_m, T_m) puts E_{1,3} and E_{1,31} (4 | a+b and 32 | a+b) into Type IV*!
    for (a, b) in [(1, 3), (1, 31)]:
        A_ab = KQ(*a4_poly(a, b))
        B_ab = KQ(*a6_poly(a, b))
        a1, a2, a3, a4, a6 = transform(MElem(0), MElem(0), MElem(0), MElem(A_ab), MElem(B_ab), U_m, R_m, S_m, T_m)
        assert a1.val() >= 1 and a2.val() >= 2 and a3.val() == 2 and a4.val() >= 3 and a6.val() >= 4
        assert disc(a1, a2, a3, a4, a6).val() == 8

    k_0, vD_0, vN_0, vals_0, _ = classify(KQ(-189, 27), KQ(837, -270))
    assert k_0 == "I0*" and vD_0 == 8 and vN_0 == 4 and vals_0 == [6, 6, 2, 2, 3]


# ---------------------------------------------------------------------------
# 5. Frobenius traces, 2-torsion splitting at p == 1 mod 13, Goursat & density checks
# ---------------------------------------------------------------------------

def is_prime(n):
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


def tonelli_shanks(n, p):
    n %= p
    if n == 0:
        return 0
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, tmp = 1, (t * t) % p
        while tmp != 1:
            tmp = (tmp * tmp) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return r


def ap_fp(A_mod, B_mod, p):
    # y^2 = x^3 + A x + B over F_p
    leg = [0] * p
    for x in range(1, p):
        leg[x] = 1 if pow(x, (p - 1) // 2, p) == 1 else -1
    s = 0
    for x in range(p):
        rhs = (x * x * x + A_mod * x + B_mod) % p
        s += leg[rhs]
    return -s


def ap_split_pair(A_ok, B_ok, p):
    # Returns (a_{p1}, a_{p2}) for the two roots of alpha^2 - alpha - 3 = 0 mod p
    s13 = tonelli_shanks(13, p)
    inv2 = (p + 1) // 2
    r1 = ((1 + s13) * inv2) % p
    r2 = ((1 - s13) * inv2) % p
    # Canonical ordering: r1 < r2
    if r1 > r2:
        r1, r2 = r2, r1
    t1 = ap_fp((A_ok[0] + A_ok[1] * r1) % p, (B_ok[0] + B_ok[1] * r1) % p, p)
    t2 = ap_fp((A_ok[0] + A_ok[1] * r2) % p, (B_ok[0] + B_ok[1] * r2) % p, p)
    return (t1, t2)


def ap_inert(A_ok, B_ok, p):
    a0, a1 = A_ok[0] % p, A_ok[1] % p
    b0, b1 = B_ok[0] % p, B_ok[1] % p
    leg = [0] * p
    for x in range(1, p):
        leg[x] = 1 if pow(x, (p - 1) // 2, p) == 1 else -1
    cnt = 1
    for x0 in range(p):
        x0_2 = (x0 * x0) % p
        for x1 in range(p):
            x1_2 = (x1 * x1) % p
            s0 = (x0_2 + 3 * x1_2) % p
            s1 = (2 * x0 * x1 + x1_2) % p
            c0 = (s0 * x0 + 3 * s1 * x1) % p
            c1 = (s0 * x1 + s1 * x0 + s1 * x1) % p
            ax0 = (a0 * x0 + 3 * a1 * x1) % p
            ax1 = (a0 * x1 + a1 * x0 + a1 * x1) % p
            r0 = (c0 + ax0 + b0) % p
            r1 = (c1 + ax1 + b1) % p
            if r0 == 0 and r1 == 0:
                cnt += 1
            else:
                nm = (r0 * r0 + r0 * r1 - 3 * r1 * r1) % p
                if leg[nm] == 1:
                    cnt += 2
    return p * p + 1 - cnt


def verify_goursat_and_traces():
    Am, Bm = a4_poly(1, -1), a6_poly(1, -1)
    A0, B0 = a4_poly(1, 0), a6_poly(1, 0)
    A1, B1 = a4_poly(1, 1), a6_poly(1, 1)

    # 1. Non-CM witness at q = 17 and pairwise Goursat non-entanglement at q in {17, 23, 29}
    traces = {}
    for q in (17, 23, 29):
        tm1, tm2 = ap_split_pair(Am, Bm, q)
        t01, t02 = ap_split_pair(A0, B0, q)
        traces[q] = (tm1, tm2, t01, t02)
    # Check non-CM at q = 17: 4*17 - a^2 yields distinct primes 67 vs 59 for E_{1,-1} and 67 vs 43 for E_{1,0}
    assert set(traces[17][:2]) == {1, -3}
    assert set(traces[17][2:]) == {-1, -5}
    assert {4 * 17 - t * t for t in traces[17][:2]} == {67, 59}
    assert {4 * 17 - t * t for t in traces[17][2:]} == {67, 43}

    # Check all 6 pairwise gcds across q in {17, 23, 29} equal 8 (indivisible by any prime l >= 5)
    pair_gcds = []
    for i in range(4):
        for j in range(i + 1, 4):
            g = 0
            for q in (17, 23, 29):
                g = math.gcd(g, abs(traces[q][i] ** 2 - traces[q][j] ** 2))
            pair_gcds.append(g)
            assert g == 8, f"Unexpected gcd {g} for pair ({i},{j})"

    # 2. Check small inert primes p = 5, 7, 11, 19 (including BDF 2025 benchmark at p=19)
    assert ap_inert(Am, Bm, 19) == 25
    assert ap_inert(A0, B0, 19) == -9
    assert ap_inert(A1, B1, 19) == 3
    for p in (5, 7, 11):
        dm0 = ap_inert(Am, Bm, p) - ap_inert(A0, B0, p)
        assert dm0 % p != 0, f"Unexpected inert collision at p={p}"

    # 3. Exhaustive GL_2(F_l) determinant-trace fiber bound verification for l in {3, 5, 7}
    for l in (3, 5, 7):
        counts_dt = {}
        for a in range(l):
            for b in range(l):
                for c in range(l):
                    for d in range(l):
                        det = (a * d - b * c) % l
                        if det == 0:
                            continue
                        tr = (a + d) % l
                        counts_dt[(det, tr)] = counts_dt.get((det, tr), 0) + 1
        assert max(counts_dt.values()) == l * l + l
        assert sum(counts_dt.values()) == (l - 1) * l * (l * l - 1)

    # 4. Scan ALL split primes in [17, 10000] (and 2-torsion splitting on all p == 1 mod 13)
    split_total = 0
    split_full_collisions = 0
    split_single_collisions = 0
    mod13_primes = 0
    for p in range(17, 10001):
        if not is_prime(p):
            continue
        if pow(13, (p - 1) // 2, p) != 1:
            continue
        split_total += 1
        tm1, tm2 = ap_split_pair(Am, Bm, p)
        t01, t02 = ap_split_pair(A0, B0, p)
        if p % 13 == 1:
            mod13_primes += 1
            assert (p + 1 - t01) % 4 == 0 and (p + 1 - t02) % 4 == 0
            assert t01 % 2 == 0 and t02 % 2 == 0
        if tm1 == t01 and tm2 == t02:
            split_full_collisions += 1
        if tm1 == t01 or tm2 == t02:
            split_single_collisions += 1
    assert split_total == 609
    assert mod13_primes == 99
    assert split_full_collisions == 0

    # 5. Scan ALL inert primes in [17, 200]
    inert_total = 0
    inert_collisions = 0
    for p in range(17, 201):
        if not is_prime(p):
            continue
        if pow(13, (p - 1) // 2, p) != p - 1:
            continue
        inert_total += 1
        if (ap_inert(Am, Bm, p) - ap_inert(A0, B0, p)) % p == 0:
            inert_collisions += 1
    assert inert_total == 20
    assert inert_collisions == 0

    return {
        "traces_17_23_29": traces,
        "pair_gcds": pair_gcds,
        "split_total": split_total,
        "split_full_collisions": split_full_collisions,
        "split_single_collisions": split_single_collisions,
        "mod13_primes": mod13_primes,
        "inert_total": inert_total,
        "inert_collisions": inert_collisions,
    }


def main():
    verify_cyclotomic_derivation()
    verify_specializations()
    mod8_counts = verify_exhaustive_mod8_tate()
    verify_base_change_to_M()
    stats = verify_goursat_and_traces()
    print("ALL (13, 13, n) VERIFICATIONS PASSED:")
    print(f"  mod-8 coprime classes verified: {mod8_counts} (total 48)")
    print("  M_{q'} base change verified: E_{1,-1} -> IV* (v(N)=2), E_{1,0} -> I0* (v(N)=4)")
    print(f"  q in {{17,23,29}} split traces: {stats['traces_17_23_29']}")
    print(f"  all 6 pairwise Goursat gcds: {stats['pair_gcds']}")
    print(f"  p == 1 (mod 13) in [17, 10000]: {stats['mod13_primes']}/{stats['mod13_primes']} have 4 | #E_{{1,0}}(F_p) at both split primes")
    print(f"  split primes in [17, 10000]: {stats['split_full_collisions']}/{stats['split_total']} full collisions ({stats['split_single_collisions']} single-prime matches)")
    print(f"  inert primes in [17, 200] (+ {{5,7,11}}): {stats['inert_collisions']}/{stats['inert_total']} collisions (and 0/3 for 5,7,11)")


if __name__ == "__main__":
    main()
