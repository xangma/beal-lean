# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""The perfect-power test for the remaining quartic trace fields."""

import json
import sys
from math import isqrt

import numpy as np
from verify_quartic_trace_units import DATA, check, fields, p, signature_rows

CASES = {5: [7, 15, 31, 55, 71, 95, 111], 7: [7, 15, 47, 79, 95, 119, 127]}


def generator(nf, P):
    u = nf.nfbasistoalg(nf.bnfisprincipal(P)[1])
    assert nf.nfeltval(u, P) == 1 and abs(u.norm()) == int(P[0]) ** int(P[3])
    return u


def setup(m, w, j, c, g):
    for d in range(1, 1 + isqrt(2 ** (j + 2) // w), 2):
        a0 = isqrt(2 ** (j + 2) - w * d * d)
        if a0 * a0 + w * d * d == 2 ** (j + 2):
            break
    else:
        raise AssertionError
    if w % m == 0:
        assert d % m and a0 % m
        print("ramified", m, w, j, a0, d)
        return
    assert w % m and j % m
    old = check(m, w, j, c, g, json.loads(DATA.read_text())[f"{m}-{w}"])[1]
    assert old
    nf = p.bnfinit(g, 1)
    assert nf.bnfcertify() == 1 and nf.bnf_get_no() == 1
    units = list(nf.bnf_get_fu())
    assert len(units) == m - 1
    two = generator(nf, nf.idealprimedec(2)[0])
    prime = nf.idealprimedec(m)
    special = len(prime) == 2
    if special:
        Q, R = sorted(prime, key=lambda r: int(r[2]))
        assert (Q[2], Q[3], R[2], R[3]) == (1, 1, m - 1, 1)
        u, v = generator(nf, Q), generator(nf, R)
    else:
        assert len(prime) == 1
    T = p.Mod(p("x"), g) / 2**c
    k = pow(j, -1, m)
    a, b = 2, T
    for _ in range(1, k):
        a, b = b, T * b - a

    def U(n):
        x, y = p(0), p(1)
        for _ in range(n):
            x, y = y, T * y - x
        return x

    h = -w * a0 * d * U(k) / 2**j / U(m)
    assert h * h == -w * (b * b - 4)
    indices = sorted(
        range(m), key=lambda i: min(4 * i + 1, 4 * m - 4 * i - 1), reverse=True
    )
    candidates = []
    for _, div, s in old:
        assert not div or special
        signbase = u * v if div else p.Mod(p(1), g)
        rows = signature_rows(g, units + ([signbase] if div else []), m)
        for mask in range(1 << m):
            target = [m < 4 * ((k * i + s) % m) < 3 * m for i in indices]
            factors = (mask % (1 << (m - 1))) + (div << (m - 1))
            signs = [
                (mask >> (m - 1)) ^ ((row & factors).bit_count() & 1) for row in rows
            ]
            if signs != target:
                continue
            unit = signbase * (-1 if mask >> (m - 1) else 1)
            for l, e in enumerate(units):
                if mask >> l & 1:
                    unit *= e
            candidates.append((unit, two**2))
            if special and not div:
                candidates.append((unit, (two * v / u) ** 2))
    assert candidates
    return (m, w, g, units, b, h, candidates)


def coeffs(x, q):
    return [int(p.Mod(t, q).lift()) for t in x.lift().Vec()]


def evalmod(coeff, x, q):
    s = 0
    for c in coeff:
        s = (s * x + c) % q
    return s


def primes(m, w, g, a, limit=3000000):
    for q in range(2 * a + 1, limit, 2 * a):
        if q % m not in (1, m - 1) or not p.isprime(q) or w % q == 0:
            continue
        if (pow(-w, (q - 1) // 2, q) == 1) != (q % m == 1):
            continue
        roots = list(map(int, g.polrootsmod(q)))
        if len(roots) == m:
            yield q, roots


def projections(info, a, limit=3000000, *, diagnostics=None):
    m, w, g, units, b, h, candidates = info
    assert a <= 499 and limit <= 3000000 and m <= 7 and w <= 127
    for q, roots in primes(m, w, g, a, limit):
        assert q != m and len(set(roots)) == m and all(g(r) % q == 0 for r in roots)

        def ev(e, q=q, roots=roots):
            cc = coeffs(e, q)
            return [evalmod(cc, r, q) for r in roots]

        if any(
            int(p.denominator(e.lift(), 1)) % q == 0
            for e in units + [b, h] + [v for row in candidates for v in row]
        ):
            continue
        L, R = ev(b), ev(h)
        cg = int(p.znprimroot(q))
        # Double the list of powers by a modular multiplication. All
        # products are below q^2, with q < 3 million.
        powers = np.empty(q - 1, dtype=np.int64)
        powers[0] = 1
        n = 1
        while n < q - 1:
            r = min(n, q - 1 - n)
            powers[n : n + r] = powers[:r] * pow(cg, n, q) % q
            n *= 2
        logs = np.full(q, -1, dtype=np.int64)
        logs[powers] = np.arange(q - 1)
        assert logs[0] == -1 and logs[1:].min() == 0
        assert np.all(powers[:-1] * cg % q == powers[1:]) and powers[-1] * cg % q == 1
        assert all(all(ev(e)) for e in units)
        M = [[int(logs[x]) % a for x in ev(e)] for e in units] + [[1] * m]
        mat = p.Mod(p.Mat([p.Col(r) for r in M]), a)
        if not mat.matdet():
            continue
        inv = (mat**-1).lift()
        rows = [[int(inv[i, j]) for j in range(m)] for i in range(m - 1)]
        inv = np.array(rows, dtype=np.int64)
        assert np.array_equal(inv @ np.array(M).T % a, np.eye(m - 1, m, dtype=np.int64))
        groups = []
        for u, base in candidates:
            assert all(ev(u)) and all(ev(base))
            groups.append((logs[ev(u)] % 2, logs[ev(base)] % a, set()))
        counts = [{"points": 0, "h_zero": 0, "trace_zero": 0} for _ in groups]
        for start in range(0, q + 1, 32768):
            x = np.arange(start, min(q + 1, start + 32768), dtype=np.int64)[:, None]
            # (1:x) followed by (0:1).
            t = (L + x * R) % q
            disc = 4 * (1 + w * x * x)
            if x[-1, 0] == q:
                t[-1] = R
                disc[-1] = 4 * w
            vals = (disc - t * t) % q
            assert np.all((vals == 0).sum(axis=1) <= 1)
            parity = logs[t] % 2
            for (sq, mult, allowed), count in zip(groups, counts):
                ok = np.all((parity == sq) | (t == 0), axis=1) | np.all(
                    (parity != sq) | (t == 0), axis=1
                )
                v = vals[ok]
                if diagnostics is not None:
                    count["points"] += len(v)
                    count["h_zero"] += int((v == 0).sum())
                    count["trace_zero"] += int((t[ok] == 0).sum())
                co = ((logs[v] - mult) % a) @ inv.T % a
                allowed.update(map(tuple, co.tolist()))
                # A zero has unknown unit part. Include all a possibilities.
                for idx, col in zip(*np.nonzero(v == 0)):
                    line = (co[idx] + np.arange(a)[:, None] * inv[:, col]) % a
                    allowed.update(map(tuple, line.tolist()))
        if "--cross-check" in sys.argv:
            from check_quartic_projection import direct_sets

            assert direct_sets(info, a, q, roots) == [r[2] for r in groups], (
                m,
                w,
                a,
                q,
            )
        if diagnostics is not None:
            diagnostics.append(counts)
        yield q, [r[2] for r in groups]


def solve(info, a):
    S = None
    used = []
    for q, V in projections(info, a):
        used.append(q)
        if S is None:
            S = V
        else:
            S = [s & v for s, v in zip(S, V)]
        if not any(S):
            return used
        if len(used) >= 12:
            break
    raise AssertionError(
        (info[:2], a, used, sum(map(len, S)) if S is not None else None)
    )


if __name__ == "__main__":
    p.setrand(1)
    totals = []
    pairs = []
    for m, w, j, c, g in fields():
        if w not in CASES.get(m, []):
            continue
        pairs.append((m, w))
        info = setup(m, w, j, c, g)
        if not info:
            continue
        cases = {a: solve(info, a) for a in range(5, 200) if p.isprime(a) and a != m}
        totals.extend(cases.values())
        print(
            m,
            w,
            len(info[-1]),
            len(cases),
            sum(map(len, cases.values())),
            max(map(max, cases.values())),
            flush=True,
        )

    assert len(pairs) == 14 and len(totals) == 387
    print(
        "Distinct-exponent cases, projections, largest prime, directions:",
        len(totals),
        sum(map(len, totals)),
        max(map(max, totals)),
        sum(q + 1 for primes_used in totals for q in primes_used),
    )
