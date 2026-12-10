# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "python-flint==0.8.0"]
# ///
"""Verify the level-(135) Hilbert Hecke comparison for A^3+B^5=C^p.

Run `uv run --script verify_level135.py`. The computation uses integer, rational
and finite-field arithmetic and retains all matrices in memory.
"""

from collections import defaultdict
from functools import cache, reduce
from itertools import product
from math import comb, gcd, isqrt

import numpy as np
from flint import fmpq_mat, fmpz, fmpz_mat, fmpz_poly, nmod_mat, nmod_poly


# Coordinates are the doubled coefficients of 1,i,j,k in Z[phi], phi²=phi+1.
def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def prod(x, y):
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def half(x):
    assert x[0] % 2 == 0 and x[1] % 2 == 0
    return (x[0] // 2, x[1] // 2)


def mulq(x, y):
    ar, ai, aj, ak = x
    br, bi, bj, bk = y
    return tuple(
        map(
            half,
            (
                sub(sub(sub(prod(ar, br), prod(ai, bi)), prod(aj, bj)), prod(ak, bk)),
                add(add(prod(ar, bi), prod(ai, br)), sub(prod(aj, bk), prod(ak, bj))),
                add(add(prod(ar, bj), prod(aj, br)), sub(prod(ak, bi), prod(ai, bk))),
                add(add(prod(ar, bk), prod(ak, br)), sub(prod(ai, bj), prod(aj, bi))),
            ),
        )
    )


def res(x):
    return ((x[0] & 1), (x[1] & 1))


# The O-lattice basis contains the Lipschitz order, (1+i+j+k)/2 and (i+phi j+phi' k)/2
rs = [(0, 0), (1, 0), (0, 1), (1, 1)]
halfclasses = {
    tuple(res(add(a, prod(b, c))) for c in ((0, 0), (1, 0), (0, 1), (1, -1)))
    for a, b in product(rs, rs)
}


@cache
def normshell(t):
    # Sum of the squares of four doubled coordinates is 4t. For z=a+bφ,
    # 2 Tr(z²)=(2a+b)²+5b², so these bounds contain every possible coordinate.
    trace = 2 * t[0] + t[1]
    bmax = isqrt((8 * trace) // 5)
    amax = (isqrt(8 * trace) + bmax) // 2
    coords = [
        (a, b)
        for b in range(-bmax, bmax + 1)
        for a in range(-amax, amax + 1)
        if (2 * a + b) ** 2 + 5 * b * b <= 8 * trace
    ]
    halfsum = defaultdict(list)
    for a, b in product(coords, repeat=2):
        s0 = add(prod(a, a), prod(b, b))
        halfsum[s0].append((a, b))
    n = (4 * t[0], 4 * t[1])
    sols = []
    for s0, ls in halfsum.items():
        for y, z in product(ls, halfsum.get(sub(n, s0), [])):
            e = y + z
            if tuple(map(res, e)) in halfclasses:
                sols.append(e)
    return sols


# The four columns 1, j, e=(1+i+j+k)/2, f=(i+phi*j+(1-phi)*k)/2
# have determinant a unit divided by four, so this order has unit reduced
# discriminant. Check multiplication on the O-basis in doubled coordinates.
zero, one, two = (0, 0), (1, 0), (2, 0)
icosian_basis = (
    (two, zero, zero, zero),
    (zero, zero, two, zero),
    (one, one, one, one),
    (zero, one, (0, 1), (1, -1)),
)
for left, right in product(icosian_basis, repeat=2):
    assert tuple(map(res, mulq(left, right))) in halfclasses

units = normshell((1, 0))
assert len(units) == 120


@cache
def qreps(t):
    shell = set(normshell(t))
    N = t[0] ** 2 + t[0] * t[1] - t[1] ** 2
    assert len(shell) == 120 * (N + 1), (t, N, len(shell))
    result = []
    while shell:
        x = min(shell)
        orbit = {mulq(u, x) for u in units}
        assert len(orbit) == 120 and orbit <= shell
        shell -= orbit
        result.append(x)
    return result


def generator(ell):
    if ell == 2 or ell % 5 in (2, 3):
        return (ell, 0)
    for b in range(1, ell):
        for a in range(-b, ell + 1):
            if a * a + a * b - b * b == ell and 2 * a + b > 0:
                return (a, b)
    raise ValueError(ell)


def conjugate(x):
    return (x[0] + x[1], -x[1])


class Local:
    def __init__(self, m, field5=False):
        self.m = m
        self.field5 = field5
        if m == 1:
            self.xs = np.array([0])
            return
        size = 5 if field5 else m * m
        vals = np.arange(size)
        a, b = vals % m, vals // m

        def encode(row, brow):
            return (row % m) + m * (brow % m) if not field5 else (row + 3 * brow) % 5

        self.encode = encode
        self.add = encode(a[:, None] + a, b[:, None] + b)
        self.mul = encode(
            a[:, None] * a + b[:, None] * b,
            a[:, None] * b + b[:, None] * a + b[:, None] * b,
        )
        self.inv = np.full(size, -1)
        rows, cols = np.where(self.mul == 1)
        self.inv[rows] = cols
        nonunit = np.where(self.inv < 0)[0]
        self.xs = np.concatenate((vals, np.ones(len(nonunit), dtype=int)))
        self.ys = np.concatenate((np.ones(size, dtype=int), nonunit))
        self.extra = np.full(size, -1000)
        self.extra[nonunit] = np.arange(size, size + len(nonunit))

    def perm(self, z):
        m = self.m
        if m == 1:
            return np.array([0])
        # Multiplying matrix by 2 leaves its projective action unchanged.
        if m % 3 == 0:
            u, v = 1, 5
        else:
            u, v = 2, 0
        r, i, j, k = (np.array(a) for a in z)
        entries = tuple(
            self.encode(*x)
            for x in (
                r + u * j + v * k,
                i + v * j - u * k,
                -i + v * j - u * k,
                r - u * j - v * k,
            )
        )
        a, b, c, d = entries
        xx = self.add[self.mul[a, self.xs], self.mul[b, self.ys]]
        yy = self.add[self.mul[c, self.xs], self.mul[d, self.ys]]
        good = self.inv[yy] >= 0
        result = np.where(
            good, self.mul[xx, self.inv[yy]], self.extra[self.mul[yy, self.inv[xx]]]
        )
        assert min(result) >= 0 and len(set(result)) == len(result)
        return result


class Brandt:
    def __init__(self, i=3, j=2):
        self.i = i
        self.j = j
        self.l3 = Local(3**i)
        self.l5 = Local(5 if j else 1, field5=j == 1)
        d5 = len(self.l5.xs)
        size = len(self.l3.xs) * d5
        orbit = np.full(size, -1)
        reps = []
        moves = [(self.l3.perm(u), self.l5.perm(u)) for u in units]
        for x in range(size):
            if orbit[x] != -1:
                continue
            a, b = divmod(x, d5)
            pts = np.array([p[a] * d5 + q[b] for p, q in moves])
            orbit[pts] = len(reps)
            reps.append(x)
        assert min(orbit) >= 0
        self.d5 = d5
        self.orbit = orbit
        self.reps = np.array(reps)
        self.dim = len(reps)

    def hecke(self, t):
        a, b = self.reps // self.d5, self.reps % self.d5
        d = self.dim
        M = np.zeros((d, d), dtype=np.int64)
        idx = np.arange(d)
        for z in qreps(t):
            p, q = self.l3.perm(z), self.l5.perm(z)
            M[idx, self.orbit[p[a] * self.d5 + q[b]]] += 1
        return M

    def tensor(self, ell):
        t = generator(ell)
        G = [t] if not t[1] else [t, conjugate(t)]
        return [self.hecke(tt) for tt in G]


@cache
def level135():
    return Brandt(3, 2)


def ix(L, x, y):
    good = L.inv[y] >= 0
    ans = np.where(good, L.mul[x, L.inv[y]], L.extra[L.mul[y, L.inv[x]]])
    assert np.min(ans) >= 0
    return ans


def raw(L, z, x, y):
    u, v = (1, 5) if L.m % 3 == 0 else (2, 0)
    r, i, j, k = (np.array(a) for a in z)
    a, b, c, d = [
        L.encode(*a)
        for a in (
            r + u * j + v * k,
            i + v * j - u * k,
            -i + v * j - u * k,
            r - u * j - v * k,
        )
    ]
    return L.add[L.mul[a, x], L.mul[b, y]], L.add[L.mul[c, x], L.mul[d, y]]


def oldcols():
    """Return the two weighted degeneracy pushforwards at each level prime."""
    source = level135()
    d = source.dim
    xr = source.reps // source.d5
    yr = source.reps % source.d5
    out = []
    for char, t, target in [(3, (3, 0), Brandt(2, 2)), (5, (2, 1), Brandt(3, 1))]:
        upper = source.l3 if char == 3 else source.l5
        lower = target.l3 if char == 3 else target.l5
        idv = xr if char == 3 else yr

        def reduce_coordinate(z):
            return lower.encode(z % upper.m, z // upper.m)

        def divide(z):
            a, b = z % upper.m, z // upper.m
            if char == 3:
                assert np.all(a % 3 == 0) and np.all(b % 3 == 0)
                return lower.encode(a // 3, b // 3)
            assert np.all((3 * a - b) % 5 == 0) and np.all((2 * b - a) % 5 == 0)
            return lower.encode((3 * a - b) // 5, (2 * b - a) // 5)

        c0 = ix(
            lower, reduce_coordinate(upper.xs[idv]), reduce_coordinate(upper.ys[idv])
        )
        source0 = c0 * target.d5 + yr if char == 3 else xr * target.d5 + c0
        cs = [target.orbit[source0]]
        cc = np.full(d, -1)
        for z in qreps(t):
            X, Y = raw(upper, z, upper.xs[idv], upper.ys[idv])
            mask = (upper.inv[X] < 0) & (upper.inv[Y] < 0)
            if not np.any(mask):
                continue
            assert np.all(cc[mask] == -1)
            vv = ix(lower, divide(X[mask]), divide(Y[mask]))
            if char == 3:
                q = vv * target.d5 + source.l5.perm(z)[yr[mask]]
            else:
                q = source.l3.perm(z)[xr[mask]] * target.d5 + vv
            cc[mask] = target.orbit[q]
        assert min(cc) >= 0
        cs.append(cc)
        for c in cs:
            U = np.zeros((d, target.dim), dtype=np.int64)
            U[np.arange(d), c] = 1
            out.append(U)
    weights = np.bincount(source.orbit)
    return np.column_stack(out).T * weights


def fibre_traces(ell):
    """Return a point counter for the smooth Frey fibres over F_l and F_l²."""
    x = np.arange(ell, dtype=np.int64)
    chi = np.full(ell, -1, dtype=np.int64)
    chi[0] = 0
    chi[x[1:] ** 2 % ell] = 1
    D = next(i for i in range(2, ell) if chi[i] < 0)
    xs, ys = np.meshgrid(x, x)
    u, v = xs.flatten(), ys.flatten()
    x3 = u * (u * u + 3 * D * v * v) % ell
    y3 = v * (3 * u * u + D * v * v) % ell
    x6 = (x3 * x3 + D * y3 * y3) % ell
    y6 = 2 * x3 * y3 % ell

    def traces(a, b):
        t1 = int(-1 - chi[(x**6 + 10 * b * x**3 + 12 * a * x + 5 * b * b) % ell].sum())
        e = (x6 + 10 * b * x3 + 12 * a * u + 5 * b * b) % ell
        f = (y6 + 10 * b * y3 + 12 * a * v) % ell
        t2 = int(-1 - chi[(e * e - D * f * f) % ell].sum())
        return t1, t2

    return traces


@cache
def reductions(ell):
    traces = fibre_traces(ell)
    pairs = {(a, b) for a, b in product(range(ell), repeat=2) if (a**3 + b**5) % ell}
    test = set()
    while pairs:
        a, b = next(iter(pairs))
        orbit = {
            (a * pow(r, 5, ell) % ell, b * pow(r, 3, ell) % ell) for r in range(1, ell)
        }
        assert orbit <= pairs
        pairs -= orbit
        t1, t2 = traces(a, b)
        if ell % 5 in (1, 4):
            assert (t1 * t1 - t2) % 2 == 0
            data = (t1, (t1 * t1 - t2) // 2 - 2 * ell)
            test.add(data)
            if (0, 1) in orbit and ell in (19, 31):
                assert data == {19: (4, -41), 31: (-8, -29)}[ell]
        else:
            assert t2 % 2 == 0
            test.add((t2 // 2,))
    if ell % 5 in (1, 4):
        for a, b in product([ell + 1, -ell - 1], repeat=2):
            test.add((a + b, a * b))
    else:
        test.update([(ell * ell + 1,), (-ell * ell - 1,)])
    return sorted(test)


@cache
def operators(ell):
    return tuple(level135().tensor(ell))


def npmat(m):
    return np.array(m.tolist(), dtype=np.int64)


def mm(x, p):
    return nmod_mat(np.asarray(x, dtype=np.int64).tolist(), p)


def null(A):
    Z, k = A.nullspace()
    return npmat(Z)[:, :k]


def basisdata(V, p):
    R, rank = mm(V.T, p).rref()
    assert rank == V.shape[1]
    rows = np.argmax(npmat(R) != 0, axis=1)
    return rows, mm(V[rows], p).inv()


def compressed(H, V, p, rows, W):
    # Integer intermediates fit int64 at the stated levels and primes.
    new = (H @ V) % p
    op = W * mm(new[rows], p)
    assert np.array_equal(new, (V @ npmat(op)) % p)
    return op


def equiv(H, a, p):
    return null(H - mm(np.eye(H.nrows(), dtype=np.int64) * int(a), p))


def filterspace(V, p, ell):
    if V.shape[1] == 0 or p == ell:
        return V
    U, W = basisdata(V, p)
    Ts = [compressed(H, V, p, U, W) for H in operators(ell)]
    if len(Ts) == 1:
        (H,) = Ts
        A = [equiv(H, a, p) for (a,) in sorted({(k % p,) for (k,) in reductions(ell)})]
    else:
        S = Ts[0] + Ts[1]
        P = Ts[0] * Ts[1]
        rows = sorted({(a % p, b % p) for a, b in reductions(ell)})
        A = []
        for s in sorted({a for a, b in rows}):
            Vs = equiv(S, s, p)
            if not Vs.shape[1]:
                continue
            ix, WW = basisdata(Vs, p)
            L = compressed(npmat(P), Vs, p, ix, WW)
            for a, b in rows:
                if a != s:
                    continue
                Vb = equiv(L, b, p)
                if Vb.shape[1]:
                    A.append((Vs @ Vb) % p)
    A = [J for J in A if J.shape[1]]
    if A:
        return (V @ np.column_stack(A)) % p
    return V[:, :0]


def char2new():
    n = fmpz_poly([1])
    d = n
    for i in (1, 2, 3):
        for j in (0, 1, 2):
            H = Brandt(i, j).hecke((2, 0))
            m = fmpz_mat(H.tolist()).charpoly()
            e = (1, -2, 1)[i - 1] * (1, -2, 1)[j]
            if e > 0:
                n *= m**e
            else:
                d *= m ** (-e)
    C, r = divmod(n, d)
    assert not r
    assert C.degree() == 203
    return C


def strip(poly, t):
    x = fmpz_poly([-t, 1])
    k = 0
    while poly(t) == 0:
        poly, r = divmod(poly, x)
        assert not r
        k += 1
    return k, abs(int(poly(t)))


def Qnls(matrix):
    Z, k = matrix.nullspace()
    if k == 0:
        return None
    rows = Z.tolist()
    cols = []
    for j in range(k):
        c = [int(row[j]) for row in rows]
        d = reduce(gcd, c)
        cols.append([a // d for a in c])
    return fmpz_mat(list(map(list, zip(*cols))))


def tosmall(H, V):
    a = V.transpose().rref()
    R, den, rank = a
    rows = [next(i for i, c in enumerate(r) if c) for r in R.tolist()[:rank]]
    M = fmpq_mat([V.tolist()[i] for i in rows])
    A = fmpz_mat([H.tolist()[i] for i in rows]) * V
    U = M.solve(fmpq_mat(A))
    assert fmpq_mat(H) * fmpq_mat(V) == fmpq_mat(V) * U
    return U


def identity(n):
    return fmpq_mat(np.eye(n, dtype=np.int64).tolist())


def integral_charpoly(matrix):
    coeff = matrix.charpoly().coeffs()
    assert all(x.denominator == 1 for x in coeff)
    return fmpz_poly([int(x) for x in coeff])


def large_primes(n):
    return {int(p) for p, _ in fmpz(n).factor() if p >= 11}


def exact_packets(t, oldchecks):
    """Collect rational eigenspaces and all possibly congruent prime exponents."""
    (H,) = operators(2)
    V = Qnls(
        fmpz_mat(
            np.vstack([oldchecks, H - t * np.eye(len(H), dtype=np.int64)]).tolist()
        )
    )
    packets = [V] if V else []
    exceptions = set()
    dims = [sum(w.ncols() for w in packets)]
    for ell in (11, 19):
        Ha, Hb = (fmpz_mat(a.tolist()) for a in operators(ell))
        new = []
        for V in packets:
            S = tosmall(Ha + Hb, V)
            P = tosmall(Ha * Hb, V)
            sp, pp = integral_charpoly(S), integral_charpoly(P)
            for s, d in reductions(ell):
                mult_s, n_s = strip(sp, s)
                mult_d, n_d = strip(pp, d)
                if not mult_d:
                    # A differing S eigenvalue could satisfy the trace AND determinant
                    # congruences only at prime divisors common to these two evaluations.
                    n_s = gcd(n_s, n_d)
                exceptions.update(large_primes(n_s))
                if not mult_s:
                    continue
                Vs = Qnls((S - s * identity(S.nrows())).numer_denom()[0])
                numer, denom = P.numer_denom()
                Psub = tosmall(numer, Vs) / denom
                mult_dp, n_dp = strip(integral_charpoly(Psub), d)
                exceptions.update(large_primes(n_dp))
                if mult_dp:
                    Vd = Qnls((Psub - d * identity(Psub.nrows())).numer_denom()[0])
                    new.append(V * Vs * Vd)
        packets = new
        dims.append(sum(w.ncols() for w in packets))
    return dims, exceptions


def check_nonsplit_pairs_at_eleven():
    """Branch cycles on Frobenius-conjugate pairs of lines over F_121."""
    squares = {a * a % 11 for a in range(11)}
    pairs = {
        (s, n)
        for s, n in product(range(11), repeat=2)
        if (s * s - 4 * n) % 11 not in squares
    }
    assert len(pairs) == 55

    def permutation(a, b, c, d):
        perm = {}
        for s, n in pairs:
            inverse = pow((c * c * n + c * d * s + d * d) % 11, -1, 11)
            new_sum = (2 * a * c * n + (a * d + b * c) * s + 2 * b * d) * inverse % 11
            new_norm = (a * a * n + a * b * s + b * b) * inverse % 11
            perm[s, n] = (new_sum, new_norm)
        assert set(perm.values()) == pairs
        return perm

    def cycles(perm):
        unseen = set(pairs)
        count = 0
        while unseen:
            point = next(iter(unseen))
            while point in unseen:
                unseen.remove(point)
                point = perm[point]
            count += 1
        return count

    for u in (3, 7):
        at_zero = permutation(0, -1, 1, u)
        at_one = permutation(1, -1 - u, 0, 1)
        composed = {v: at_zero[at_one[v]] for v in pairs}
        assert [cycles(g) for g in (at_zero, at_one, composed)] == [11, 5, 19]
        orbit = {min(pairs)}
        while (
            grown := orbit | {g[v] for g in (at_zero, at_one) for v in orbit}
        ) != orbit:
            orbit = grown
        assert orbit == pairs


def check_exponent_at_c():
    """Test both required toric signs against the CM Hasse–Witt matrix."""
    count = 0
    for p in range(7, 5001, 2):
        if not fmpz(p).is_prime():
            continue
        h = nmod_poly([5, 10, 1], p) ** ((p - 1) // 2)
        a, b, c, d = (
            int(h[k // 3]) if k % 3 == 0 else 0
            for k in (p - 1, p - 2, 2 * p - 1, 2 * p - 2)
        )
        trace, determinant = a + d, a * d - b * c
        sign = 1 if p % 5 in (1, 4) else -1
        # Frobenius squared has two +1 eigenvalues at split p, two -1 at inert p.
        squared = ((trace**2 - 2 * determinant) % p, determinant**2 % p)
        assert squared != (2 * sign % p, 1), p
        if p == 107:
            assert (b, c, squared) == (53, 105, (2, 1))
        count += 1
    assert count == 666
    print("Signed CM Frobenius comparison passed at all 666 primes from 7 to 5000.")


def check_divisors_of_b():
    for ell in range(7, 278, 2):
        if ell % 5 not in (2, 3) or not fmpz(ell).is_prime():
            continue
        traces = fibre_traces(ell)
        assert traces(1, 0)[1] == 0
        doubled = traces(0, 1)[1]
        assert doubled % 2 == 0
        u = doubled // 2
        assert u % 3 == 2
        if ell % 15 in (7, 13):
            assert u in (-ell, 2 * ell)
        else:
            disc = 4 * ell**2 - u**2
            assert u != 0 and u % 2 == 0 and disc == 15 * isqrt(disc // 15)**2
        if ell == 83:
            assert u == -154
    for p in range(11, 998, 2):
        if not fmpz(p).is_prime():
            continue
        n = (p - 1) // 2
        entries = []
        for degree in (p - 1, p - 2, 2 * p - 1, 2 * p - 2):
            k, remainder = divmod(degree - n, 5)
            entry = 0
            if not remainder and 0 <= k <= n:
                entry = comb(n, k) * pow(12, n - k, p) % p
            entries.append(entry)
        a, b, c, d = entries
        rank = 2 if (a * d - b * c) % p else int(any(entries))
        assert rank == (2, 1, 1, 0)[p % 5 - 1]
        cm_rank = 2 if pow(-15, n, p) == 1 else 0
        assert (rank == cm_rank) == (p % 15 in (1, 14))
    print("Verified the two boundary traces at inert primes through 277 and the ranks through 997.")


def verify():
    oldchecks = oldcols()
    assert level135().dim == 406 and fmpz_mat(oldchecks.tolist()).rank() == 203
    print("Quaternion functions 406, cuspidal new dimension 203", flush=True)
    cp = char2new()
    exceptions = {11, 19}  # auxiliary primes used in the characteristic-zero stage
    for t in (-5, 5, 0, -1):
        count, z = strip(cp, t)
        E = large_primes(z)
        exceptions.update(E)
        print(
            "T2 trace, exact multiplicity, further exponents",
            t,
            count,
            sorted(E),
            flush=True,
        )
    for t, expected in [(0, [18, 1, 0]), (-1, [6, 2, 2])]:
        dims, E = exact_packets(t, oldchecks)
        assert dims == expected
        exceptions.update(E)
        print("Rational trace comparison", t, dims, sorted(E), flush=True)
    assert exceptions == {11, 17, 19, 31, 37, 43, 61, 107, 167}
    (H2,) = operators(2)
    for p in sorted(exceptions):
        dims = []
        for t in (-5, 5, 0, -1):
            V = null(
                mm(np.vstack([oldchecks, H2 - t * np.eye(len(H2), dtype=np.int64)]), p)
            )
            for ell in (11, 19, 29, 7, 31):
                V = filterspace(V, p, ell)
            dims.append(V.shape[1])
            if t == -1:
                assert V.shape[1] == 2
                # One good split prime separates both genuine boundary eigencharacters,
                # with discriminant 180. Each survives at every coefficient prime p>=11.
                ell = 31 if p == 19 else 19
                H = operators(ell)[0]
                rows, W = basisdata(V, p)
                polynomial = compressed(H, V, p, rows, W).charpoly()
                expected = [-29, 8, 1] if ell == 31 else [-41, -4, 1]
                assert [int(a) for a in polynomial.coeffs()] == [
                    a % p for a in expected
                ]
        assert dims == [0, 0, 0, 2]
        print("Residual dimensions", p, dims, flush=True)
    check_exponent_at_c()
    check_divisors_of_b()
    check_nonsplit_pairs_at_eleven()
    print("All comparisons passed.", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to verify all assertions")
    verify()
