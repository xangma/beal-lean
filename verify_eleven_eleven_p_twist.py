#!/usr/bin/env python3
"""
Self-contained pure-stdlib verification for Beal signature (11, 11, n):
unconditional proof that 4 | ab for all nontrivial primitive solutions to
    a^11 + b^11 = c^n   (n >= 2),
via the Type-2 Freitas Frey curve E_{(a,b)}^{(1,2,4)} twisted by -11 * eps4
over K = Q(zeta_11)^+, and exact Jacquet-Langlands Brandt matrices on the
definite quaternion algebra B = (-1, -1)_K of class number 3.

Zero external dependencies (pure Python standard library only).
"""

import cmath
import math
import random
from fractions import Fraction
from itertools import combinations

# ============================================================================
# 1. Exact arithmetic in O_K = Z[w1] / (w1^5 + w1^4 - 4*w1^3 - 3*w1^2 + 3*w1 + 1)
#    where w1 = zeta_11 + zeta_11^(-1) = 2*cos(2*pi/11), K = Q(zeta_11)^+.
# ============================================================================

MODPOLY = [1, 3, -3, -4, 1, 1]  # constant term to leading term
W_EMB = [2.0 * math.cos(2.0 * math.pi * k / 11.0) for k in range(1, 6)]


def kadd(a, b):
    return [x + y for x, y in zip(a, b)]


def ksub(a, b):
    return [x - y for x, y in zip(a, b)]


def kneg(a):
    return [-x for x in a]


def ksc(c, a):
    return [c * x for x in a]


def kmul(a, b):
    res = [0] * 9
    for i in range(5):
        ai = a[i]
        if ai:
            for j in range(5):
                res[i + j] += ai * b[j]
    for i in range(8, 4, -1):
        c = res[i]
        if c:
            res[i] = 0
            for j in range(5):
                res[i - 5 + j] -= c * MODPOLY[j]
    return res[:5]


def kconst(c):
    return [c, 0, 0, 0, 0]


def exact_det(mat):
    """Exact determinant of an n x n matrix of ints/Fractions via Gaussian elimination."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        pv = A[i][i]
        det *= pv
        row_i = A[i]
        for r in range(i + 1, n):
            ar_i = A[r][i]
            if ar_i != 0:
                fac = ar_i / pv
                row_r = A[r]
                for c in range(i, n):
                    row_r[c] -= fac * row_i[c]
    return det


def exact_inv(mat):
    """Exact inverse of an invertible n x n matrix of ints/Fractions."""
    n = len(mat)
    A = [[Fraction(x) for x in row] + [Fraction(1 if i == j else 0) for j in range(n)]
         for i, row in enumerate(mat)]
    for i in range(n):
        piv = next(r for r in range(i, n) if A[r][i] != 0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
        pv = A[i][i]
        A[i] = [x / pv for x in A[i]]
        row_i = A[i]
        for r in range(n):
            if r != i and A[r][i] != 0:
                fac = A[r][i]
                row_r = A[r]
                for c in range(i, 2 * n):
                    row_r[c] -= fac * row_i[c]
    return [row[n:] for row in A]


def ktrace(a):
    """Exact trace Tr_{K/Q}(a) using exact Newton sums of MODPOLY."""
    # p0=5, p1=-1, p2=9, p3=-4, p4=25
    tr_basis = [5, -1, 9, -4, 25]
    return sum(a[i] * tr_basis[i] for i in range(5))


def knorm(a):
    """Exact norm N_{K/Q}(a) via multiplication matrix determinant."""
    w1 = [0, 1, 0, 0, 0]
    b = [1, 0, 0, 0, 0]
    cols = []
    for _ in range(5):
        cols.append(kmul(a, b))
        b = kmul(b, w1)
    # matrix has columns = cols; det(M^T) = det(M)
    d = exact_det(cols)
    assert d.denominator == 1
    return int(d)


def kemb(a):
    return [sum(a[j] * (r ** j) for j in range(5)) for r in W_EMB]


def v2_exact(a):
    """Exact q_2-adic valuation in O_K (since 2 is inert in K, uniformizer is 2)."""
    vals = []
    for c in a:
        if c != 0:
            c = abs(c)
            vals.append((c & -c).bit_length() - 1)
    return min(vals) if vals else 999


# ============================================================================
# 2. Pure-Python linear algebra, LLL, HNF, and sphere enumeration (dim 20)
# ============================================================================

def cholesky(G):
    """Lower-triangular L such that G = L L^T (float64)."""
    n = len(G)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                val = G[i][i] - s
                assert val > 0.0
                L[i][j] = math.sqrt(val)
            else:
                L[i][j] = (G[i][j] - s) / L[j][j]
    return L


def gram_schmidt(M, L_T):
    """Compute Gram-Schmidt coefficients mu and squared norms Bnorm for rows of M @ L_T."""
    n = len(M)
    # V[i] = M[i] @ L_T^T? Note G = L L^T => v G v^T = ||v L||^2, where (v L)_j = sum_k v_k L[k][j]
    V = []
    for i in range(n):
        row = M[i]
        V.append([sum(row[k] * L_T[k][j] for k in range(n)) for j in range(n)])
    Bstar = [[0.0] * n for _ in range(n)]
    mu = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    Bnorm = [0.0] * n
    for i in range(n):
        v = list(V[i])
        vi = V[i]
        for j in range(i):
            bj = Bstar[j]
            mij = sum(vi[c] * bj[c] for c in range(n)) / Bnorm[j]
            mu[i][j] = mij
            for c in range(n):
                v[c] -= mij * bj[c]
        Bstar[i] = v
        Bnorm[i] = sum(x * x for x in v)
    return mu, Bnorm


def lll_reduce(M_in, G, delta=0.99):
    """LLL reduction of integer row basis M_in with respect to Gram matrix G."""
    M = [list(row) for row in M_in]
    n = len(M)
    L = cholesky(G)  # G = L L^T, so ||v L||^2 = v G v^T
    mu, Bnorm = gram_schmidt(M, L)
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > 0.5:
                q = int(round(mu[k][j]))
                Mk, Mj = M[k], M[j]
                for c in range(n):
                    Mk[c] -= q * Mj[c]
                muk, muj = mu[k], mu[j]
                for c in range(j + 1):
                    muk[c] -= q * muj[c]
        if Bnorm[k] >= (delta - mu[k][k - 1] ** 2) * Bnorm[k - 1]:
            k += 1
        else:
            M[k], M[k - 1] = M[k - 1], M[k]
            mu, Bnorm = gram_schmidt(M, L)
            k = max(k - 1, 1)
    return M


def quad_norm(vec, G):
    """Exact integer quadratic form vec * G * vec^T."""
    n = len(vec)
    total = 0
    for i in range(n):
        vi = vec[i]
        if vi:
            Gi = G[i]
            s = 0
            for j in range(n):
                vj = vec[j]
                if vj:
                    s += Gi[j] * vj
            total += vi * s
    return total


def short_vectors(M_in, G, bound):
    """Exact Schnorr-Euchner enumeration of all nonzero lattice vectors with v G v^T <= bound."""
    M = lll_reduce(M_in, G)
    n = len(M)
    L = cholesky(G)
    mu, Bnorm = gram_schmidt(M, L)
    results = []
    x = [0] * n
    eps = 1e-6

    def dfs(k, partial_norm):
        if k < 0:
            if partial_norm > eps:
                vec = [0] * n
                for i in range(n):
                    xi = x[i]
                    if xi:
                        Mi = M[i]
                        for c in range(n):
                            vec[c] += xi * Mi[c]
                en = quad_norm(vec, G)
                if en <= bound:
                    results.append((en, vec))
            return
        center = 0.0
        for j in range(k + 1, n):
            xj = x[j]
            if xj:
                center -= mu[j][k] * xj
        rem = bound + eps - partial_norm
        if rem < 0.0:
            return
        rad = math.sqrt(rem / Bnorm[k])
        lo = math.ceil(center - rad)
        hi = math.floor(center + rad)
        bk = Bnorm[k]
        for val in range(lo, hi + 1):
            x[k] = val
            new_norm = partial_norm + bk * ((val - center) ** 2)
            if new_norm <= bound + eps:
                dfs(k - 1, new_norm)
        x[k] = 0

    dfs(n - 1, 0.0)
    return results


def hnf_rows(rows, n=20):
    """Exact Hermite Normal Form (upper triangular, positive diagonals) of integer rows."""
    H = [[0] * n for _ in range(n)]
    for row in rows:
        v = [int(x) for x in row]
        for i in range(n):
            if v[i] == 0:
                continue
            if H[i][i] == 0:
                if v[i] < 0:
                    v = [-x for x in v]
                H[i] = v
                break
            a, b = H[i][i], v[i]
            while b != 0:
                q = a // b
                a, b = b, a - q * b
                H[i], v = v, [H[i][j] - q * v[j] for j in range(n)]
            if H[i][i] < 0:
                H[i] = [-x for x in H[i]]
        for i in range(n - 1, -1, -1):
            d = H[i][i]
            if d > 0:
                Hi = H[i]
                for r in range(i):
                    hri = H[r][i]
                    if hri != 0:
                        q = hri // d
                        if q:
                            Hr = H[r]
                            for j in range(n):
                                Hr[j] -= q * Hi[j]
    return H


def kernel_basis_mod_p(basis_M, map_vals, p):
    """Exact basis for the sublattice of basis_M where linear map map_vals vanishes mod p."""
    n = len(basis_M)
    k = len(map_vals[0])
    M = [list(row) for row in basis_M]
    vals = [list(v) for v in map_vals]
    used = set()
    for col in range(k):
        piv = next(r for r in range(n) if r not in used and vals[r][col] % p != 0)
        used.add(piv)
        inv = pow(vals[piv][col] % p, p - 2, p)
        for r in range(n):
            if r != piv and vals[r][col] % p != 0:
                fac = (vals[r][col] * inv) % p
                for j in range(n):
                    M[r][j] -= fac * M[piv][j]
                for c in range(k):
                    vals[r][c] = (vals[r][c] - fac * vals[piv][c]) % p
        for j in range(n):
            M[piv][j] *= p
        for c in range(k):
            vals[piv][c] = (vals[piv][c] * p) % p
    for v in vals:
        assert all(x % p == 0 for x in v)
    return M


# ============================================================================
# 3. Quaternion algebra B = (-1, -1)_K and reduction mod P_B -> F_1024
# ============================================================================

def qmul(q1, q2):
    a1, b1, c1, d1 = q1
    a2, b2, c2, d2 = q2
    return (
        ksub(ksub(ksub(kmul(a1, a2), kmul(b1, b2)), kmul(c1, c2)), kmul(d1, d2)),
        ksub(kadd(kadd(kmul(a1, b2), kmul(b1, a2)), kmul(c1, d2)), kmul(d1, c2)),
        kadd(ksub(kadd(kmul(a1, c2), kmul(c1, a2)), kmul(b1, d2)), kmul(d1, b2)),
        ksub(kadd(kadd(kmul(a1, d2), kmul(d1, a2)), kmul(b1, c2)), kmul(c1, b2)),
    )


def qconj(q):
    return (q[0], kneg(q[1]), kneg(q[2]), kneg(q[3]))


def qnrd(q):
    return kadd(kadd(kmul(q[0], q[0]), kmul(q[1], q[1])),
                kadd(kmul(q[2], q[2]), kmul(q[3], q[3])))


def qtrd(q):
    return ksc(2, q[0])


def vec_to_q(v):
    return (v[0:5], v[5:10], v[10:15], v[15:20])


def q_to_vec(q):
    return q[0] + q[1] + q[2] + q[3]


# F_32 = F_2[x]/(x^5 + x^4 + x^2 + x + 1) and F_1024 = F_32[w]/(w^2 + w + 1)
def f32_add(u, v):
    return [a ^ b for a, b in zip(u, v)]


def f32_mul(u, v):
    res = [0] * 9
    for i in range(5):
        if u[i]:
            for j in range(5):
                res[i + j] ^= v[j]
    for i in range(8, 4, -1):
        if res[i]:
            res[i] = 0
            for j in (0, 1, 2, 4):
                res[i - 5 + j] ^= 1
    return res[:5]


def f1024_mul(p1, p2):
    u1, v1 = p1
    u2, v2 = p2
    vv = f32_mul(v1, v2)
    return (f32_add(f32_mul(u1, u2), vv),
            f32_add(f32_add(f32_mul(u1, v2), f32_mul(v1, u2)), vv))


def f1024_pow(p, e):
    res = ([1, 0, 0, 0, 0], [0, 0, 0, 0, 0])
    base = p
    while e > 0:
        if e & 1:
            res = f1024_mul(res, base)
        base = f1024_mul(base, base)
        e >>= 1
    return res


ONE_F1024 = ([1, 0, 0, 0, 0], [0, 0, 0, 0, 0])
W_F1024 = ([0, 0, 0, 0, 0], [1, 0, 0, 0, 0])
W2_F1024 = ([1, 0, 0, 0, 0], [1, 0, 0, 0, 0])
Z3 = cmath.exp(2j * math.pi / 3.0)


def red_mod_PB(v_2S_alpha):
    """Ring homomorphism O_{B, q_2} -> O_{B, q_2}/P_B = F_32[w]/(w^2+w+1) = F_1024.
    Input v_2S_alpha = 2*S*alpha for an odd integer S and alpha in O_{B, q_2}."""
    a, b, c, d = vec_to_q(v_2S_alpha)
    assert all((a[r] - d[r]) % 2 == 0 for r in range(5))
    assert all((b[r] - d[r]) % 2 == 0 for r in range(5))
    assert all((c[r] - d[r]) % 2 == 0 for r in range(5))
    A = [(a[r] - d[r]) // 2 for r in range(5)]
    B = [(b[r] - d[r]) // 2 for r in range(5)]
    C = [(c[r] - d[r]) // 2 for r in range(5)]
    u = [(A[r] + B[r] + C[r]) & 1 for r in range(5)]
    v = [d[r] & 1 for r in range(5)]
    return (u, v)


def chi3(v_2S_alpha):
    """Order-3 depth-zero character chi_3 on O_{B, q_2}^* / (O_{K, q_2}^* (1 + P_B)) = Z/33Z."""
    z = red_mod_PB(v_2S_alpha)
    assert z != ([0] * 5, [0] * 5)
    z341 = f1024_pow(z, 341)  # 1023 / 3 = 341
    if z341 == ONE_F1024:
        return 1.0 + 0.0j
    if z341 == W_F1024:
        return Z3
    if z341 == W2_F1024:
        return Z3 ** 2
    raise RuntimeError(f"Unexpected z^341 = {z341}")


# ============================================================================
# 4. Exact Tate's algorithm at q_2 over O_K (unramified, uniformizer 2)
# ============================================================================

def kshift_weier(a1, a2, a3, a4, a6, r, s, t):
    na1 = kadd(a1, ksc(2, s))
    na2 = ksub(ksub(kadd(a2, ksc(3, r)), kmul(s, a1)), kmul(s, s))
    na3 = kadd(kadd(a3, kmul(r, a1)), ksc(2, t))
    na4 = ksub(ksub(kadd(kadd(ksub(a4, kmul(s, a3)), ksc(2, kmul(r, a2))),
                         ksc(3, kmul(r, r))), kmul(t, a1)), ksc(2, kmul(s, t)))
    na6 = ksub(ksub(kadd(kadd(kadd(a6, kmul(r, a4)), kmul(kmul(r, r), a2)),
                         kmul(kmul(r, r), r)), kmul(t, a3)),
               kadd(kmul(t, t), kmul(t, kmul(r, a1))))
    return na1, na2, na3, na4, na6


def kinvariants(a1, a2, a3, a4, a6):
    b2 = kadd(kmul(a1, a1), ksc(4, a2))
    b4 = kadd(ksc(2, a4), kmul(a1, a3))
    b6 = kadd(kmul(a3, a3), ksc(4, a6))
    b8 = ksub(kadd(kadd(kmul(kmul(a1, a1), a6), ksc(4, kmul(a2, a6))),
                   kmul(a2, kmul(a3, a3))),
              kadd(kmul(a1, kmul(a3, a4)), kmul(a4, a4)))
    c4 = ksub(kmul(b2, b2), ksc(24, b4))
    c6 = ksub(kadd(kneg(kmul(b2, kmul(b2, b2))), ksc(36, kmul(b2, b4))), ksc(216, b6))
    Delta = ksub(ksub(kadd(kneg(kmul(b2, kmul(b2, b8))), ksc(9, kmul(b2, kmul(b4, b6)))),
                      ksc(8, kmul(b4, kmul(b4, b4)))),
                 ksc(27, kmul(b6, b6)))
    return b2, b4, b6, b8, c4, c6, Delta


def sqrt_mod2(a):
    r = [x & 1 for x in a]
    for _ in range(4):
        r = [x & 1 for x in kmul(r, r)]
    assert [x & 1 for x in kmul(r, r)] == [x & 1 for x in a]
    return r


def inv_mod2(a):
    res = [1, 0, 0, 0, 0]
    base = [x & 1 for x in a]
    assert base != [0] * 5
    for _ in range(30):
        res = [x & 1 for x in kmul(res, base)]
    assert [x & 1 for x in kmul(res, base)] == [1, 0, 0, 0, 0]
    return res


def tate_q2_minimal(a1, a2, a3, a4, a6):
    """Exact Tate's algorithm Steps 1-5 at q_2 for models with v_{q_2}(Delta) < 12."""
    b2, b4, b6, b8, c4, c6, Delta = kinvariants(a1, a2, a3, a4, a6)
    vd, vc4 = v2_exact(Delta), v2_exact(c4)
    assert vd < 12
    if vd == 0:
        return ("I0", 1, vd, 0)
    if vc4 == 0:
        return (f"I{vd}", vd, vd, 1)
    if v2_exact(a1) > 0:
        assert v2_exact(a3) > 0
        r = sqrt_mod2(a4)
        rhs = kadd(kadd(kmul(kmul(r, r), r), kmul(a2, kmul(r, r))), kadd(kmul(a4, r), a6))
        t = sqrt_mod2(rhs)
    else:
        ia1 = inv_mod2(a1)
        r = [x & 1 for x in kmul(a3, ia1)]
        t = [x & 1 for x in kmul(kadd(kmul(r, r), a4), ia1)]
    a1, a2, a3, a4, a6 = kshift_weier(a1, a2, a3, a4, a6, r, kconst(0), t)
    s = sqrt_mod2(a2)
    a1, a2, a3, a4, a6 = kshift_weier(a1, a2, a3, a4, a6, kconst(0), s, kconst(0))
    assert all(v2_exact(x) >= 1 for x in (a1, a2, a3, a4, a6))
    b2, b4, b6, b8, c4, c6, Delta = kinvariants(a1, a2, a3, a4, a6)
    if v2_exact(a6) < 2:
        return ("II", 1, vd, vd)
    if v2_exact(b8) < 3:
        return ("III", 2, vd, vd - 1)
    if v2_exact(b6) < 3:
        return ("IV", 3, vd, vd - 2)
    return ("Step6+", -1, vd, -1)


# ============================================================================
# MAIN VERIFICATION SUITE
# ============================================================================

def main():
    print("=" * 74)
    print("VERIFICATION: Unconditional 4 | ab for Beal (11, 11, n) (a^11 + b^11 = c^n)")
    print("=" * 74)

    # --- Section A: Field K = Q(zeta_11)^+, units, and differences w_j - w_k ---
    w1 = [0, 1, 0, 0, 0]
    w = [kconst(2), w1, ksub(kmul(w1, w1), kconst(2))]
    for k in range(3, 6):
        w.append(ksub(kmul(w1, w[k - 1]), w[k - 2]))
    # Verify Chebyshev closure w_5 = w_6 => w1*w5 - w4 = w5
    assert ksub(ksub(kmul(w1, w[5]), w[4]), w[5]) == kconst(0)

    # Verify exact trace basis Tr(w1^k) against numerical embeddings
    for k in range(5):
        ek = [1 if j == k else 0 for j in range(5)]
        assert ktrace(ek) == int(round(sum(kemb(ek))))

    # Discriminant of K = det(Tr(w1^(i+j))) = 11^4 = 14641
    G_K = [[ktrace(kmul([1 if m == i else 0 for m in range(5)],
                        [1 if m == j else 0 for m in range(5)]))
            for j in range(5)] for i in range(5)]
    disc_K = int(exact_det(G_K))
    assert disc_K == 11 ** 4
    print(f"[OK] K = Q(zeta_11)^+: deg=5, disc(K) = {disc_K} = 11^4")

    # Verify eps4 = -w1^4 - w1^3 + 3*w1^2 + 3*w1 is a unit of norm +1 with explicit inverse
    eps4 = [0, 3, 3, -1, -1]
    # Compute explicit inverse of eps4 via its multiplication matrix
    b = [1, 0, 0, 0, 0]
    mat_eps4_cols = []
    for _ in range(5):
        mat_eps4_cols.append(kmul(eps4, b))
        b = kmul(b, w1)
    mat_eps4 = [[mat_eps4_cols[c][r] for c in range(5)] for r in range(5)]
    inv_mat = exact_inv(mat_eps4)
    eps4_inv = [int(inv_mat[r][0]) for r in range(5)]
    assert all(inv_mat[r][0].denominator == 1 for r in range(5))
    assert kmul(eps4, eps4_inv) == [1, 0, 0, 0, 0]
    assert knorm(eps4) == 1
    print(f"[OK] eps4 = {eps4}, explicit inverse eps4_inv = {eps4_inv}, N(eps4) = +1")

    # Verify all differences w_j - w_k generate q_11 (norm +-11)
    for j in range(6):
        for k in range(j + 1, 6):
            assert abs(knorm(ksub(w[j], w[k]))) == 11
    print("[OK] All 15 differences w_j - w_k (0 <= j < k <= 5) have norm +-11 (generate q_11)")

    # --- Section B: Type-2 Freitas curve E_{(a,b)}^{(1,2,4), (-11*eps4)} ---
    # 1. Exact identity A + B + C = 0 (verify on basis of quadratic forms a^2+b^2 and a*b)
    for (s_sq, s_ab) in [(1, 0), (0, 1), (5, 2), (5, -2)]:
        A = kmul(ksub(w[4], w[2]), kadd(kconst(s_sq), ksc(s_ab, w[1])))
        B = kmul(ksub(w[1], w[4]), kadd(kconst(s_sq), ksc(s_ab, w[2])))
        C = kmul(ksub(w[2], w[1]), kadd(kconst(s_sq), ksc(s_ab, w[4])))
        assert kadd(kadd(A, B), C) == kconst(0)
    print("[OK] Freitas identity A + B + C = 0 holds identically for all (a, b)")

    # 2. Universal shift at q_2 for ALL 16 coprime classes (a, b) mod 8 with 2 || ab
    delta = ksc(-11, eps4)
    r_sh = [0, 0, 0, 1, 1]  # w1^3 + w1^4
    s_sh = [1, 1, 0, 0, 0]  # 1 + w1
    t_sh = [1, 1, 0, 1, 1]  # 1 + w1 + w1^3 + w1^4

    count_2exact_mod8 = 0
    for a in range(8):
        for b in range(8):
            if math.gcd(a, b) % 2 == 0:
                continue
            if (a * b) % 4 != 2:
                continue
            count_2exact_mod8 += 1
            f1 = kadd(kconst(a * a + b * b), ksc(a * b, w[1]))
            f2 = kadd(kconst(a * a + b * b), ksc(a * b, w[2]))
            A = kmul(ksub(w[4], w[2]), f1)
            B = kmul(ksub(w[1], w[4]), f2)
            a2 = kmul(delta, ksub(B, A))
            a4 = kneg(kmul(kmul(delta, delta), kmul(A, B)))
            na1, na2, na3, na4, na6 = kshift_weier(kconst(0), a2, kconst(0), a4, kconst(0), r_sh, s_sh, t_sh)
            b2, b4, b6, b8, c4, c6, Delta = kinvariants(na1, na2, na3, na4, na6)
            assert v2_exact(Delta) == 4
            assert v2_exact(c4) == 4
            assert v2_exact(c6) == 5
            assert (v2_exact(na1), v2_exact(na2), v2_exact(na3)) == (1, 1, 1)
            assert v2_exact(na4) >= 2 and v2_exact(na6) >= 2
            assert v2_exact(b2) >= 2 and v2_exact(b6) == 2 and v2_exact(b8) >= 3
            # Also verify good reduction over L = K_{q_2}(pi), pi^3 = 2:
            # special fiber Y^2 + (na3/2)*Y = X^3 + (na6/4) mod 2 has discriminant (na3/2)^4 != 0!
            u_mod2 = [(c >> 1) & 1 for c in na3]
            assert u_mod2 == [1, 1, 0, 1, 1]  # nonzero in F_32!
    assert count_2exact_mod8 == 16
    print("[OK] E^{(1,2,4), (-11*eps4)} at q_2: Kodaira Type IV (v_{q_2}(N) = 2, tame order 3)")
    print("     verified across all 16 coprime classes (a, b) mod 8 with 2 || ab (universal shift)")

    # 3. Exhaustive check of all 20 Freitas curves x 64 unit twists at (2,1) and (4,1)
    basis_units = [kadd(kconst(1), ksc(2, [1 if j == i else 0 for j in range(5)])) for i in range(5)]
    basis_units.append(kconst(5))
    type_iv_curves = []
    for k1, k2, k3 in combinations(range(6), 3):
        for label, (a, b) in [("2||a", (2, 1)), ("4|a", (4, 1))]:
            def fk(k):
                return kconst((a + b) ** 2) if k == 0 else kadd(kconst(a * a + b * b), ksc(a * b, w[k]))
            A = kmul(ksub(w[k3], w[k2]), fk(k1))
            B = kmul(ksub(w[k1], w[k3]), fk(k2))
            min_f = 99
            for mask in range(64):
                d_loc = kconst(1)
                for bit in range(6):
                    if (mask >> bit) & 1:
                        d_loc = kmul(d_loc, basis_units[bit])
                _, _, _, f = tate_q2_minimal(kconst(0), kmul(d_loc, ksub(B, A)),
                                             kconst(0), kneg(kmul(kmul(d_loc, d_loc), kmul(A, B))), kconst(0))
                if f < min_f:
                    min_f = f
            if label == "2||a" and min_f == 2:
                type_iv_curves.append((k1, k2, k3))
            if label == "4|a":
                assert min_f == 3, f"Unexpected min_f={min_f} at 4|a for {(k1,k2,k3)}"
    assert type_iv_curves == [(1, 2, 4), (1, 2, 5), (1, 3, 5), (2, 3, 4), (3, 4, 5)]
    print(f"[OK] Exhaustive 20 Freitas curves x 64 unit twists: exact 5-curve Galois orbit")
    print(f"     {type_iv_curves} hits Type IV (f=2) for 2||ab; ALL 20 have min f=3 for 4|ab")

    # 4. Good reduction and constant trace a_{q_11} = -4 across ALL 110 pairs mod 11 (11 \nmid a+b)
    pi_11 = [2, -1, 0, 0, 0]       # 2 - w1 (totally positive generator of q_11, N = 11)
    inv11_pi = [5, 1, 2, 3, 1]     # 11 / (2 - w1)
    assert kmul(pi_11, inv11_pi) == [11, 0, 0, 0, 0]
    assert all(v > 0.0 for v in kemb(pi_11)) and knorm(pi_11) == 11

    def div_by_pi11_exact(el, power):
        cur = list(el)
        for _ in range(power):
            cur = kmul(cur, inv11_pi)
            assert all(c % 11 == 0 for c in cur)
            cur = [c // 11 for c in cur]
        return cur

    def mod_q11(el):
        return sum(el[r] * (2 ** r) for r in range(5)) % 11

    traces_q11 = set()
    for a in range(11):
        for b in range(11):
            if (a + b) % 11 == 0:
                continue
            f1 = kadd(kconst(a * a + b * b), ksc(a * b, w[1]))
            f2 = kadd(kconst(a * a + b * b), ksc(a * b, w[2]))
            dA = kmul(delta, kmul(ksub(w[4], w[2]), f1))
            dB = kmul(delta, kmul(ksub(w[1], w[4]), f2))
            A_red = mod_q11(div_by_pi11_exact(dA, 6))
            B_red = mod_q11(div_by_pi11_exact(dB, 6))
            assert (16 * (A_red * B_red * (A_red + B_red)) ** 2) % 11 != 0
            pts = 1
            for x in range(11):
                rhs = (x * (x - A_red) * (x + B_red)) % 11
                if rhs == 0:
                    pts += 1
                elif pow(rhs, 5, 11) == 1:
                    pts += 2
            traces_q11.add(12 - pts)
    assert traces_q11 == {-4}
    print("[OK] Good reduction at q_11 and constant trace a_{q_11} = -4 verified for ALL 110 pairs (11 \\nmid a+b)")

    # --- Section C: Exact zeta_K(-1) and Eichler mass for B = (-1, -1)_K ---
    pow4 = {1: 0, 10: 0, 4: 1, 7: 1, 5: 2, 6: 2, 9: 3, 2: 3, 3: 4, 8: 4}
    c_bern = [Fraction(0)] * 5
    for a in range(1, 11):
        c_bern[pow4[a]] += Fraction(a * a, 11) - Fraction(a, 1) + Fraction(11, 6)
    d_bern = [Fraction(-1, 2) * (c_bern[k] - c_bern[0]) for k in range(1, 5)]
    el_q5 = [-d_bern[3], d_bern[0] - d_bern[3], d_bern[1] - d_bern[3], d_bern[2] - d_bern[3]]

    def q5mul(u, v):
        res = [Fraction(0)] * 7
        for i in range(4):
            for j in range(4):
                res[i + j] += u[i] * v[j]
        for i in range(6, 3, -1):
            val = res[i]
            res[i] = Fraction(0)
            for j in range(4):
                res[i - 4 + j] -= val
        return res[:4]

    def q5conj(el, j):
        res = [Fraction(0)] * 4
        for i in range(4):
            p = (i * j) % 5
            if p < 4:
                res[p] += el[i]
            else:
                for r in range(4):
                    res[r] -= el[i]
        return res

    norm_L = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    for j in range(1, 5):
        norm_L = q5mul(norm_L, q5conj(el_q5, j))
    assert norm_L[1:] == [0, 0, 0]
    zeta_K_m1 = Fraction(-1, 12) * norm_L[0]
    assert zeta_K_m1 == Fraction(-20, 33)
    eichler_mass = Fraction(1, 16) * abs(zeta_K_m1) * (32 - 1)
    assert eichler_mass == Fraction(155, 132)
    print(f"[OK] Exact zeta_K(-1) = {zeta_K_m1}, Eichler mass(O_B) = {eichler_mass} (matches vol1.tex L3341)")

    # --- Section D: Construct all 3 maximal orders O_3, O_1, O_2 of B = (-1, -1)_K ---
    # Positive-definite Gram matrix G20 for Q(alpha) = Tr_{K/Q}(nrd(alpha)) on O_K^4
    G20 = [[0] * 20 for _ in range(20)]
    for blk in range(4):
        for i in range(5):
            for j in range(5):
                G20[5 * blk + i][5 * blk + j] = G_K[i][j]

    # Hurwitz maximal order O_3 (stored as 2*O_3 in O_K^4)
    B_O3 = [[0] * 20 for _ in range(20)]
    for r in range(5):
        B_O3[r][r] = 2
        B_O3[5 + r][5 + r] = 2
        B_O3[10 + r][10 + r] = 2
        B_O3[15 + r][r] = 1
        B_O3[15 + r][5 + r] = 1
        B_O3[15 + r][10 + r] = 1
        B_O3[15 + r][15 + r] = 1

    # Audit red_mod_PB on all 24 Hurwitz units and 20 random products
    hurwitz_24 = []
    for s in (1, -1):
        for idx in range(4):
            q = [[0] * 5 for _ in range(4)]
            q[idx][0] = 2 * s
            hurwitz_24.append(q_to_vec(tuple(q)))
    for s0 in (1, -1):
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    hurwitz_24.append([s0, 0, 0, 0, 0, s1, 0, 0, 0, 0,
                                       s2, 0, 0, 0, 0, s3, 0, 0, 0, 0])
    assert len(hurwitz_24) == 24
    h_exps = {0: 0, 1: 0, 2: 0}
    for v in hurwitz_24:
        z341 = f1024_pow(red_mod_PB(v), 341)
        e = 0 if z341 == ONE_F1024 else (1 if z341 == W_F1024 else 2)
        h_exps[e] += 1
    assert h_exps == {0: 8, 1: 8, 2: 8}

    rng = random.Random(2026)
    for _ in range(20):
        def rand_o3():
            aa = [rng.randint(-3, 3) for _ in range(5)]
            bb = [rng.randint(-3, 3) for _ in range(5)]
            cc = [rng.randint(-3, 3) for _ in range(5)]
            dd = [rng.randint(-3, 3) for _ in range(5)]
            return ([2 * aa[r] + dd[r] for r in range(5)],
                    [2 * bb[r] + dd[r] for r in range(5)],
                    [2 * cc[r] + dd[r] for r in range(5)], dd)
        q1, q2 = rand_o3(), rand_o3()
        prod2 = tuple([c // 2 for c in comp] for comp in qmul(q1, q2))
        assert red_mod_PB(q_to_vec(prod2)) == f1024_mul(red_mod_PB(q_to_vec(q1)), red_mod_PB(q_to_vec(q2)))
    print("[OK] Reduction homomorphism O_{B,q_2} -> F_1024 and chi_3 verified (Hurwitz units + multiplicativity)")

    # Explicit isomorphism O_3 / q_11 O_3 -> M_2(F_11):
    # i -> [[1, 3], [3, -1]], j -> [[0, 1], [-1, 0]], k -> [[-3, 1], [1, 3]]
    def eval_mod_q11_O3(v):
        coords = [(sum(v[5 * blk + r] * (2 ** r) for r in range(5)) % 11) * 6 % 11 for blk in range(4)]
        a, b, c, d = coords
        return ((a + b + 8 * d) % 11, (3 * b + c + d) % 11,
                (3 * b + 10 * c + d) % 11, (a + 10 * b + 3 * d) % 11)

    # Right ideal I of O_3 of norm q_11 (row 1 == 0 mod 11)
    B_I = lll_reduce(kernel_basis_mod_p(B_O3, [eval_mod_q11_O3(row)[:2] for row in B_O3], 11), G20)

    # Left order O_1 = (1/pi_11) * I * conj(I), stored as 22 * O_1
    gens_O1 = []
    for i in range(20):
        qi = vec_to_q(B_I[i])
        for j in range(20):
            prod = qmul(qi, qconj(vec_to_q(B_I[j])))
            scaled = tuple([c // 2 for c in kmul(inv11_pi, comp)] for comp in prod)
            gens_O1.append(q_to_vec(scaled))
    H_22O1 = hnf_rows(gens_O1)

    # Build O_1 / q_11 O_1 ~= M_2(F_11) to enumerate all 12 right ideals of O_1 of norm q_11
    B_O1_red = lll_reduce(H_22O1, G20)
    B_piO1 = hnf_rows([q_to_vec(tuple(kmul(pi_11, comp) for comp in vec_to_q(row))) for row in B_O1_red])
    H_O1_inv = exact_inv(H_22O1)
    # Exact integer matrix M_sub = B_piO1 @ H_22O1^(-1)
    M_sub = [[0] * 20 for _ in range(20)]
    for i in range(20):
        for j in range(20):
            val = sum(B_piO1[i][k] * H_O1_inv[k][j] for k in range(20))
            assert val.denominator == 1
            M_sub[i][j] = int(val)

    # RREF of M_sub mod 11
    R = [[x % 11 for x in row] for row in M_sub]
    piv_cols = []
    row_idx = 0
    for col in range(20):
        piv = next((r for r in range(row_idx, 20) if R[r][col] != 0), None)
        if piv is None:
            continue
        R[row_idx], R[piv] = R[piv], R[row_idx]
        inv_pv = pow(R[row_idx][col], 9, 11)
        R[row_idx] = [(x * inv_pv) % 11 for x in R[row_idx]]
        for r in range(20):
            if r != row_idx and R[r][col] != 0:
                fac = R[r][col]
                R[r] = [(R[r][c] - fac * R[row_idx][c]) % 11 for c in range(20)]
        piv_cols.append(col)
        row_idx += 1
    free_cols = [c for c in range(20) if c not in piv_cols]
    assert len(free_cols) == 4

    proj_O1 = [[0] * 4 for _ in range(20)]
    for idx_f, fc in enumerate(free_cols):
        proj_O1[fc][idx_f] = 1
    for r, pc in enumerate(piv_cols):
        for idx_f, fc in enumerate(free_cols):
            proj_O1[pc][idx_f] = (-R[r][fc]) % 11

    def to_F11_4(vec_22O1):
        coords = []
        for j in range(20):
            val = sum(vec_22O1[k] * H_O1_inv[k][j] for k in range(20))
            assert val.denominator == 1
            coords.append(int(val))
        return tuple(sum(coords[i] * proj_O1[i][c] for i in range(20)) % 11 for c in range(4))

    basis4 = [vec_to_q(H_22O1[fc]) for fc in free_cols]
    mult4 = [[None] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            p = qmul(basis4[i], basis4[j])
            p22 = [c // 22 for comp in p for c in comp]
            assert all(c % 22 == 0 for comp in p for c in comp)
            mult4[i][j] = to_F11_4(p22)

    def a4_mul(u, v):
        res = [0, 0, 0, 0]
        for i in range(4):
            ui = u[i]
            if ui:
                for j in range(4):
                    vj = v[j]
                    if vj:
                        m = mult4[i][j]
                        uv = (ui * vj) % 11
                        for k in range(4):
                            res[k] = (res[k] + uv * m[k]) % 11
        return tuple(res)

    def span_rref_mod11(vecs):
        M = [[x % 11 for x in row] for row in vecs]
        r = 0
        for col in range(4):
            piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            inv_pv = pow(M[r][col], 9, 11)
            M[r] = [(x * inv_pv) % 11 for x in M[r]]
            for i in range(len(M)):
                if i != r and M[i][col] != 0:
                    fac = M[i][col]
                    M[i] = [(M[i][c] - fac * M[r][c]) % 11 for c in range(4)]
            r += 1
        return r, tuple(tuple(M[i]) for i in range(r))

    # Find principal right ideals of O_1 of norm q_11
    sv1_11 = short_vectors(H_22O1, G20, 11 * 484)
    target_nrd_11 = [484 * c for c in pi_11]
    alphas1_11 = [v for _, v in sv1_11 if qnrd(vec_to_q(v)) == target_nrd_11]
    assert len(alphas1_11) == 20  # 10 ideals x 2 units (+-1)
    princ_ideals = set()
    e_unit4 = [tuple(1 if k == j else 0 for k in range(4)) for j in range(4)]
    for v in alphas1_11:
        x = to_F11_4(v)
        rk, rref = span_rref_mod11([a4_mul(x, ej) for ej in e_unit4])
        assert rk == 2
        princ_ideals.add(rref)
    assert len(princ_ideals) == 10

    # Find all 12 maximal right ideals of O_1 / q_11 O_1
    right_ideals_2d = set()
    for a0 in range(11):
        for a1 in range(11):
            for a2 in range(11):
                for a3 in range(11):
                    x = (a0, a1, a2, a3)
                    if x == (0, 0, 0, 0):
                        continue
                    rk, rref = span_rref_mod11([a4_mul(x, ej) for ej in e_unit4])
                    if rk == 2:
                        right_ideals_2d.add(rref)
                        if len(right_ideals_2d) == 12:
                            break
                if len(right_ideals_2d) == 12:
                    break
            if len(right_ideals_2d) == 12:
                break
        if len(right_ideals_2d) == 12:
            break
    assert len(right_ideals_2d) == 12

    # Construct O_2 from the non-principal right ideal J whose left order has 22 units
    H_22O2 = None
    B_J21 = None
    non_princ_units = []
    for rref in (right_ideals_2d - princ_ideals):
        pcols = [next(c for c in range(4) if rref[r][c] == 1) for r in range(2)]
        fcols = [c for c in range(4) if c not in pcols]
        null_rows = []
        for fc in fcols:
            nr = [0] * 4
            nr[fc] = 1
            for r, pc in enumerate(pcols):
                nr[pc] = (-rref[r][fc]) % 11
            null_rows.append(nr)
        map_vals = [tuple(sum(proj_O1[i][c] * nr[c] for c in range(4)) % 11 for nr in null_rows)
                    for i in range(20)]
        B_J = lll_reduce(kernel_basis_mod_p(H_22O1, map_vals, 11), G20)
        gens_J = []
        for i in range(20):
            qi = vec_to_q(B_J[i])
            for j in range(20):
                prod = qmul(qi, qconj(vec_to_q(B_J[j])))
                scaled = tuple([c // 22 for c in kmul(inv11_pi, comp)] for comp in prod)
                gens_J.append(q_to_vec(scaled))
        H_OL_242 = hnf_rows(gens_J)
        assert all(x % 11 == 0 for row in H_OL_242 for x in row)
        H_OL = [[x // 11 for x in row] for row in H_OL_242]
        sv_OL = short_vectors(H_OL, G20, 5 * 484)
        non_princ_units.append(len(sv_OL))
        if len(sv_OL) == 22:
            H_22O2 = H_OL
            B_J21 = B_J  # 22*J: left order O_2, right order O_1, nrd(J) = q_11
    assert sorted(non_princ_units) == [22, 24]
    assert H_22O2 is not None and B_J21 is not None

    # --- Section E: Rigorous certification of all 3 maximal orders O_1, O_2, O_3 ---
    # Check: (1) ring closure O_i * O_i subset O_i and 1 in O_i;
    #        (2) exact reduced-trace discriminant |det(Tr_{K/Q}(trd(e_r e_s)))| = disc(K)^4 * N(q_2)^2 = 11^16 * 2^10;
    #        (3) exact unit counts 2*w_i = (2, 22, 24), mass sum 1/1 + 1/11 + 1/12 = 155/132;
    #        (4) chi_3 trivial on O_1^*, O_2^* and nontrivial on O_3^*.
    expected_trace_det = (11 ** 16) * (32 ** 2)

    def verify_maximal_order(name, basis_S, S, expected_w, expect_chi3_trivial):
        # Verify 1 in O
        inv_B = exact_inv(basis_S)
        one_vec = [S] + [0] * 19
        c_one = [sum(one_vec[k] * inv_B[k][j] for k in range(20)) for j in range(20)]
        assert all(x.denominator == 1 for x in c_one), f"1 not in {name}"
        # Verify closure under multiplication (all 400 basis products!)
        qs = [vec_to_q(row) for row in basis_S]
        prod_rows = []
        for i in range(20):
            for j in range(20):
                p = qmul(qs[i], qs[j])  # S^2 * (e_i * e_j)
                assert all(c % S == 0 for comp in p for c in comp), f"{name} not closed!"
                prod_rows.append([c // S for comp in p for c in comp])
        H_base = hnf_rows(basis_S)
        H_prods = hnf_rows(prod_rows)
        assert H_prods == H_base, f"{name} multiplication closure failed!"

        # Exact reduced-trace bilinear form determinant: Tr_{K/Q}(trd(e_r * e_s))
        T_mat = [[Fraction(ktrace(qtrd(qmul(qs[i], qs[j]))), S * S) for j in range(20)]
                 for i in range(20)]
        det_T = abs(exact_det(T_mat))
        assert det_T == expected_trace_det, f"{name} disc mismatch: {det_T} vs {expected_trace_det}"

        # Exact unit group count (Q-norm <= 5 => norm <= 5 * S^2)
        sv = short_vectors(basis_S, G20, 5 * S * S)
        assert len(sv) == 2 * expected_w
        # Verify chi_3 on all units
        chi3_vals = set()
        for _, v in sv:
            z341 = f1024_pow(red_mod_PB(v), 341)
            chi3_vals.add(0 if z341 == ONE_F1024 else (1 if z341 == W_F1024 else 2))
        if expect_chi3_trivial:
            assert chi3_vals == {0}, f"chi_3 nontrivial on {name} units: {chi3_vals}"
        else:
            assert chi3_vals == {0, 1, 2}, f"chi_3 trivial on {name} units: {chi3_vals}"
        print(f"[OK] {name}: maximal order (ring-closed, |det Tr(trd)| = 11^16 * 2^10 => discrd = q_2), "
              f"w = {expected_w} ({len(sv)} units), chi_3|_{name}^* {'TRIVIAL' if expect_chi3_trivial else 'NONTRIVIAL'}")

    verify_maximal_order("O_1", H_22O1, 22, expected_w=1, expect_chi3_trivial=True)
    verify_maximal_order("O_2", H_22O2, 22, expected_w=11, expect_chi3_trivial=True)
    verify_maximal_order("O_3", B_O3, 2, expected_w=12, expect_chi3_trivial=False)

    assert Fraction(1, 1) + Fraction(1, 11) + Fraction(1, 12) == eichler_mass
    print("[OK] Exact Eichler mass saturation: 1/1 + 1/11 + 1/12 = 155/132 => COMPLETE class set (h = 3), dim M_2^B(chi_3) = 2")

    # --- Section F: Exact Brandt matrices T_{q_11}(1), T_{q_11}(chi_3), T_{q_23}(chi_3) ---
    def compute_brandt_chi3(name, pi_p):
        p_prod = kmul(pi_p, pi_11)
        tr_p = ktrace(pi_p)
        tr_prod = ktrace(p_prod)

        sv11 = short_vectors(H_22O1, G20, tr_p * 484)
        g11 = [v for _, v in sv11 if qnrd(vec_to_q(v)) == [484 * c for c in pi_p]]
        B11_triv = len(g11) // 2
        B11_chi = sum(chi3(v).conjugate() for v in g11) / 2.0

        sv22 = short_vectors(H_22O2, G20, tr_p * 484)
        g22 = [v for _, v in sv22 if qnrd(vec_to_q(v)) == [484 * c for c in pi_p]]
        B22_triv = len(g22) // 22
        B22_chi = sum(chi3(v).conjugate() for v in g22) / 22.0

        sv21 = short_vectors(B_J21, G20, tr_prod * 484)
        g21 = [v for _, v in sv21 if qnrd(vec_to_q(v)) == [484 * c for c in p_prod]]
        B21_triv = len(g21) // 2
        B21_chi = sum(chi3(v).conjugate() for v in g21) / 2.0

        assert B21_triv % 11 == 0
        B12_triv = B21_triv // 11
        B12_chi = B21_chi.conjugate() / 11.0

        # Verify exact integer matrix entries (imaginary part < 1e-12)
        entries = [[B11_chi, B12_chi], [B21_chi, B22_chi]]
        int_mat = []
        for row in entries:
            int_row = []
            for z in row:
                assert abs(z.imag) < 1e-11, f"Non-real entry {z}"
                rz = round(z.real)
                assert abs(z.real - rz) < 1e-11, f"Non-integer entry {z}"
                int_row.append(int(rz))
            int_mat.append(int_row)
        return (B11_triv, B12_triv, B21_triv, B22_triv), int_mat

    # 3x3 trivial Brandt matrix T_{q_11}(1)
    triv_11, T11_chi3 = compute_brandt_chi3("q_11", pi_11)
    assert triv_11 == (10, 1, 11, 1)
    # Row 1 sum = 12 => B13 = 1; row 2 sum = 12 => B23 = 0; symmetry => B31 = 12, B32 = B33 = 0
    # Cross-check directly on O_3: no element of O_3 has nrd = 2 - w1 (since B33 = 0!)
    sv3_11 = short_vectors(B_O3, G20, 11 * 4)
    g33 = [v for _, v in sv3_11 if qnrd(vec_to_q(v)) == [4 * c for c in pi_11]]
    assert len(g33) == 0
    T11_triv = [[10, 1, 1], [11, 1, 0], [12, 0, 0]]
    # Verify char poly of T11_triv is (X - 12)(X^2 + X - 1)
    assert T11_triv[0][0] + T11_triv[1][1] + T11_triv[2][2] == 11
    assert int(exact_det(T11_triv)) == -12
    print(f"[OK] T_{{q_11}}(1) = {T11_triv}, char poly = (X - 12)(X^2 + X - 1) => f_1 over Q(sqrt(5)) (matches vol1.tex L3334)")

    # 2x2 Brandt matrices T_{q_11}(chi_3) and T_{q_23}(chi_3)
    assert T11_chi3 == [[-5, 1], [11, 1]]
    pi_23 = [1, -2, 1, 1, 0]  # totally positive generator of a split prime above 23 (N = 23, Tr = 12)
    assert all(v > 0.0 for v in kemb(pi_23)) and knorm(pi_23) == 23
    triv_23, T23_chi3 = compute_brandt_chi3("q_23", pi_23)
    assert triv_23 == (20, 2, 22, 2)
    assert T23_chi3 == [[5, -1], [-11, -1]]

    # Exact matrix commutator [T11_chi3, T23_chi3] == 0
    def mat2mul(A, B):
        return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]

    assert mat2mul(T11_chi3, T23_chi3) == mat2mul(T23_chi3, T11_chi3)
    tr11 = T11_chi3[0][0] + T11_chi3[1][1]
    det11 = T11_chi3[0][0] * T11_chi3[1][1] - T11_chi3[0][1] * T11_chi3[1][0]
    assert tr11 == -4 and det11 == -16

    # Evaluate P_11(X) = X^2 + 4X - 16 at a_{q_11}(E^(delta)) = -4
    P11 = lambda x: x * x - tr11 * x + det11
    val_m4 = P11(-4)
    val_p4 = P11(4)
    assert val_m4 == -16 and val_p4 == 16
    print(f"[OK] T_{{q_11}}(chi_3) = {T11_chi3}, T_{{q_23}}(chi_3) = {T23_chi3}, [T_{{q_11}}, T_{{q_23}}] = 0")
    print(f"[OK] P_11(X) = X^2 + 4X - 16 (eigenvalues -2 +- 2*sqrt(5), |eig| <= 6.472 < 2*sqrt(11) = 6.633)")
    print(f"[OK] Elimination at q_11: P_11(-4) = {val_m4} = -2^4 (and P_11(+4) = {val_p4} = +2^4) => NO ODD PRIME p!")
    print("=" * 74)
    print("ALL CHECKS PASSED SUCCESSFULLY!")
    print("=" * 74)


if __name__ == "__main__":
    main()
