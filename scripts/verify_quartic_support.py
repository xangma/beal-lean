# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Force a prime beyond 17 in the nine fields, independently of the exponent.

Use --cross-check to compare every split set with the opposite affine chart.
"""

from math import gcd, lcm
from pathlib import Path

import numpy as np
from verify_quartic_power import (
    coeffs,
    evalmod,
    fields,
    generator,
    p,
    projections,
    setup,
)

SPLIT = {
    (5, 7): [491, 2591, 3571, 3851, 5881],
    (5, 31): [311, 12401, 13331, 23251],
    (5, 71): [12071, 12781, 18461, 39761],
    (5, 111): [2221, 20129, 35521, 43291],
    (7, 15): [6761, 6971, 7561],
    (7, 47): [10529, 26321],
    (7, 79): [18803, 25439],
    (7, 95): [1217, 4789, 7867],
    (7, 127): [90679, 96013, 106681],
}


def support(nf, m, w, r):
    limit = 23 if (m, w) == (5, 7) else 17
    places = []
    for q in range(3, max(limit, w) + 1, 2):
        if not p.isprime(q) or (q > limit and w % q):
            continue
        primes = nf.idealprimedec(q)
        types = sorted((int(Q[2]), int(Q[3])) for Q in primes)
        if w % q == 0:
            assert types[0] == (1, 1) and all(e == 2 for e, _ in types[1:])
        if q == m:
            assert (
                types in ([(m, 1)], [(1, 1), (m - 1, 1)]) and gcd(r, m * (m - 1)) == 1
            )
        for Q in primes:
            if Q[2] == 1 and Q[3] == 1:
                places.append((q, generator(nf, Q)))
    return places


def digits(nf, m, r, places, units, C):
    # Projection to the ramified factors of O_F / r, in the integral basis.
    P = r ** lcm(m * (m - 1), *(int(Q[3]) for Q in nf.idealprimedec(r)))
    assert (P - 1) % (m * (r - 1)) == 0

    def vec(x):
        return [int(p.Mod(y, r).lift()) for y in nf.nfalgtobasis(x)]

    def red(x):
        return nf.nfbasistoalg(p.Col(vec(x)))

    def modpow(x, h):
        a, v = red(x), red(1)
        while h:
            if h % 2:
                v = red(v * a)
            h //= 2
            a = red(a * a)
        return v

    (pi,) = [x for q, x in places if q == r]
    mask = modpow(pi, r * (P - 1))
    assert red(mask**2) == mask
    for Q in nf.idealprimedec(r):
        assert nf.nfeltval(mask - int(Q[2] == 2), Q) >= Q[2]

    def digit(x):
        v = red((1 - modpow(x, P - 1)) * mask)
        assert red(v * v) == 0
        return vec(v)

    assert not any(digit(m))
    return (
        np.array([digit(x) for x in units]),
        np.array([digit(x) for _, x in places]),
        np.array(digit(C)),
    )


def local(info, r, places):
    m, _, g, units, _, _, _ = info
    for q, S in projections(info, r):
        assert q > 17 and all(q != l for l, _ in places)
        roots = list(map(int, g.polrootsmod(q)))
        b = int(p.znprimroot(q))
        logs = {pow(b, i, q): i % r for i in range(q - 1)}

        def ev(x, q=q, roots=roots, logs=logs):
            return [logs[evalmod(coeffs(x, q), t, q)] for t in roots]

        mat = p.Mod(p.Mat([p.Col(ev(e)) for e in units] + [p.Col([1] * m)]), r)
        D = []
        for _, x in places:
            col = p.Col(ev(x))
            coords = mat**-1 * col
            assert mat * coords == p.Mod(col, r)
            D.append(list(map(int, coords.lift()))[:-1])
        yield q, S, np.array(D)


def right_inverse(mat, r):
    # Use independent columns, then verify the full right inverse identity.
    k, n = mat.shape
    a = p.Mod(p.Mat([p.Col(v.tolist()) for v in mat.T]), r)
    indices = [int(i) - 1 for i in a.matindexrank()[1]]
    assert len(indices) == k
    square = p.Mat([a[i] for i in indices])
    inv = np.zeros((n, k), dtype=np.int64)
    inv[indices] = np.array((square**-1).lift().python())
    assert np.array_equal(mat @ inv % r, np.eye(k, dtype=np.int64))
    return inv


def matrix_proof(m, w, r, mat, inv):
    """Bind the two concrete Lean matrices to this field calculation."""
    name = f"m{m}w{w}"

    def table(label, rows):
        a, b = rows.shape
        body = ",\n    ".join(str(row.tolist()) for row in rows)
        return f"def {label}_{name} := table {r} {a} {b}\n   [{body}]\n"

    return (
        table("M", mat)
        + table("J", inv)
        + f"theorem check_{name} : M_{name} * J_{name} = 1 := by\n"
        + "  apply Matrix.ext\n"
        + "  simp only [Matrix.mul_apply, Matrix.one_apply]\n"
        + "  decide +kernel\n"
    )


def run(m, w, j, c, g):
    m, w, g, units, L, M, pairs = setup(m, w, j, c, g)
    nf = p.bnfinit(g, 1)
    (two,) = nf.idealprimedec(2)
    C = generator(nf, two) ** 2
    # An arbitrary valuation at m is already handled by the support columns.
    candidates = [(u, C) for u in dict.fromkeys(u for u, _ in pairs)]
    assert candidates and all(pair in pairs for pair in candidates)
    info = (m, w, g, units, L, M, candidates)
    r = max(q for q in range(3, w + 1, 2) if w % q == 0 and p.isprime(q))
    places = support(nf, m, w, r)
    assert 1 <= len(places) <= 7 and r <= 127
    nu, nq, nc = digits(nf, m, r, places, units, C)
    stream = local(info, r, places)
    q1, S1, D1 = next(stream)
    q2, S2, D2 = next(stream)
    primes = SPLIT[m, w]
    assert [q1, q2] == primes[:2]
    mat = np.hstack([nq - D1 @ nu, D2 - D1]) % r
    inv = right_inverse(mat, r)
    survivors = []
    for A, B in zip(S1, S2, strict=True):
        a, b = np.array(sorted(A)), np.array(sorted(B))
        assert len(a) and len(b)
        batches = []
        for start in range(0, len(a), 40):
            x = np.repeat(a[start : start + 40], len(b), axis=0)
            z = np.tile(b, (len(x) // len(b), 1))
            target = np.hstack([-nc - x @ nu, z - x]) % r
            y = target @ inv % r
            valid = np.all(y @ mat % r == target, axis=1)
            y = y[valid]
            n = (x[valid] - y @ D1) % r
            assert not np.any((n @ nu + y @ nq + nc) % r)
            assert np.array_equal((n + y @ D2) % r, z[valid])
            batches.append(np.hstack([n, y]))
        survivors.append(np.vstack(batches))
    counts = [sum(map(len, survivors))]
    for expected in primes[2:]:
        q, S, D = next(stream)
        assert q == expected
        assert all(S)
        for i, ss in enumerate(survivors):
            if len(ss):
                v = (ss[:, : m - 1] + ss[:, m - 1 :] @ D) % r
                survivors[i] = ss[[tuple(x) in S[i] for x in v]]
        counts.append(sum(map(len, survivors)))
    print(m, w, r, [q for q, _ in places], len(candidates), counts, flush=True)
    assert counts[-1] == 0
    if (m, w) == (5, 7):
        assert counts == [764, 55, 4, 0]
    return matrix_proof(m, w, r, mat, inv)


if __name__ == "__main__":
    p.setrand(1)
    proofs = []
    pending = set(SPLIT)
    for m, w, j, c, g in fields():
        if (m, w) in pending:
            proofs.append(run(m, w, j, c, g))
            pending.remove((m, w))
    assert not pending
    path = Path(__file__).resolve().parents[1] / "lean/QuarticMatrices.lean"
    assert "\n".join(proofs) in path.read_text()
    print("All nine matrix pairs agree with the Lean file.")
