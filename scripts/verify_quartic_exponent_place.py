# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Test the power condition at the exponent itself in the quartic trace fields."""

from collections import Counter
from math import lcm

import numpy as np
from verify_quartic_power import CASES, fields, p, projections, setup


def test(info, ell, sets):
    m, w, g, units, original_L, original_M, pairs = info
    assert m in (5, 7) and len(units) == m - 1
    assert 211 <= ell <= 499 and g.poldisc() % ell and w % ell
    factors = p.factormod(g, ell)[0]
    power = ell ** lcm(*(f.poldegree() for f in factors))
    modulus = p.Mod(g, ell**2)

    def reduce(x):
        return p.Mod(p.Mod(x.lift(), ell**2), modulus)

    def coords(x, div=1):
        f = x.lift().lift()
        row = np.array([int(f.polcoef(i)) for i in range(m)], dtype=np.int64)
        assert np.all(row % div == 0)
        return row // div % ell

    def square_ok(u, i):
        # K = M + i L corresponds to (1 : -i/W), K = L to (0 : 1).
        t = original_M if i == ell else original_L - i * original_M / w
        ratio = (t / u).lift()
        signs = set()
        for factor in factors:
            degree = factor.poldegree()
            x = p.Mod(ratio, factor)
            if x == 0:
                continue
            sign = x ** ((ell**degree - 1) // 2)
            assert sign == 1 or sign == -1
            if degree % 2:
                signs.add(int(sign == 1))
            elif sign != 1:
                return False
        return len(signs) <= 1

    L, M = reduce(original_L), reduce(original_M)

    def log(e):
        return coords(reduce(e) ** (power - 1) - 1, ell)

    def logcols(e):
        return [coords(z * (p.Polrev(log(e).tolist()))) for z in (M, L)]

    U = np.array([log(e) for e in units] + [[1] + [0] * (m - 1)])
    rank = int(p.Mod(p.Mat([p.Col(v.tolist()) for v in U]), ell).matrank())
    ucols = np.array([logcols(e) for e in units])
    plane = p.Mat([p.Col(coords(z).tolist()) for z in (M, L)])
    ker = p.Mod(plane.mattranspose(), ell).matker().lift()
    assert ker.ncols() == m - 2
    Q = np.array([[int(ker[i, j]) for j in range(m - 2)] for i in range(m)])
    forms = [M + i * L for i in range(ell)] + [L]
    delta = np.array([coords(z**power - z, ell) for z in forms])
    target = 2 * delta @ Q % ell
    proj = np.arange(ell + 1)[:, None] * np.array([0, 1]) + [1, 0]
    proj[-1] = [0, 1]
    assert p.Mod(plane, ell).matrank() == 2
    survivors = []
    filtered = []
    assert len(pairs) == len(sets)
    for (u, base), values in zip(pairs, sets):
        n = np.array(list(values), dtype=np.int64)
        assert n.shape[1] == m - 1
        # Columns of n are the unknown global unit exponents.
        left = (n @ ucols[:, 0, :] + logcols(base)[0]) % ell @ Q % ell
        right = (n @ ucols[:, 1, :] + logcols(base)[1]) % ell @ Q % ell
        found = set()
        with_square = set()
        for start in range(0, len(n), 2048):
            sl = slice(start, start + 2048)
            a, b = left[sl], right[sl]
            # Filter by the first quotient coordinate before checking the rest.
            diff = (
                a[:, 0, None] * proj[:, 0] + b[:, 0, None] * proj[:, 1] - target[:, 0]
            )
            i, j = np.nonzero(diff % ell == 0)
            keep = np.all(
                (a[i] * proj[j, 0, None] + b[i] * proj[j, 1, None] - target[j]) % ell
                == 0,
                axis=1,
            )
            found.update(map(tuple, n[start + i[keep]].tolist()))
            for row, direction in zip(i[keep], j[keep]):
                if square_ok(u, int(direction)):
                    with_square.add(tuple(n[start + row].tolist()))
        survivors.append(found)
        filtered.append(with_square)
    return rank, survivors, filtered


def main():
    p.setrand(1)
    total = Counter()
    for m, w, j, c, g in fields():
        if w not in CASES.get(m, []) or w % m == 0:
            continue
        info = setup(m, w, j, c, g)
        if w == 2**m - 1:
            assert len(info[-1]) == 1 and j == m - 2
            _, base = info[-1][0]
            assert (info[4] - info[5]) ** 2 == 2 ** (m - 1) * base
        counts = Counter()
        for a in range(211, 500):
            if not p.isprime(a):
                continue
            need_square = True
            for i, (q, S) in enumerate(projections(info, a), 1):
                rank, V, T = test(info, a, S)
                if (m, w) == (5, 31) and a in (251, 379):
                    # The fixed direction (W:1) produces the zero vector.
                    u = info[-1][0][0]
                    ratio = ((w * info[4] + info[5]) / u).lift()
                    signs = {
                        int(p.kronecker(p.Mod(ratio(r), q).lift(), q))
                        for r in g.polrootsmod(q)
                    } - {0}
                    assert (len(signs) == 1) == (i <= 2)
                    assert ((0,) * (m - 1) in S[0]) == (i <= 2)
                if need_square and not any(T):
                    counts[f"square_{i}"] += 1
                    need_square = False
                if i == 1:
                    counts["cases"] += 1
                    counts["full"] += int(rank == m)
                    counts["input"] += sum(map(len, S))
                    counts["left"] += sum(map(len, V))
                    counts["after_square"] += sum(map(len, T))
                if not any(V):
                    counts[i] += 1
                    break
                print("Retry", m, w, a, q, rank, V, T, flush=True)
                assert i < 12
        print(m, w, counts, flush=True)
        total.update(counts)
    print(total)
    assert total["cases"] == total["full"] == 441
    assert [total[i] for i in (1, 2, 3)] == [418, 20, 3]
    assert [total[f"square_{i}"] for i in (1, 2, 3)] == [428, 12, 1]
    assert (total["input"], total["left"], total["after_square"]) == (2592688, 25, 13)


if __name__ == "__main__":
    main()
