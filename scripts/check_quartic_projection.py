"""Independent finite-field check for verify_quartic_power.py --cross-check.

Use the opposite affine chart, direct quadratic residues, power-residue
symbols and row reduction after eliminating the last coordinate.
"""

import numpy as np
from cypari2 import Pari

p = Pari()


def power(values, n, q):
    out = np.ones_like(values)
    while n:
        if n % 2:
            out = out * values % q
        values = values * values % q
        n //= 2
    return out


def inverse(rows, a):
    n = len(rows)
    table = [
        list(map(int, r)) + [int(i == j) for j in range(n)] for i, r in enumerate(rows)
    ]
    for j in range(n):
        k = next(i for i in range(j, n) if table[i][j] % a)
        table[j], table[k] = table[k], table[j]
        scalar = pow(table[j][j], -1, a)
        table[j] = [v * scalar % a for v in table[j]]
        for i in range(n):
            if i != j:
                table[i] = [
                    (t - table[i][j] * u) % a for t, u in zip(table[i], table[j])
                ]
    return np.array([r[n:] for r in table], dtype=np.int64)


def direct_sets(info, a, q, roots):
    _m, w, _, units, b, h, candidates = info

    def values(x):
        return np.array(
            [int(p.Mod(x.lift()(r), q).lift()) for r in roots], dtype=np.int64
        )

    L, R = values(b), values(h)
    # A generator of the image of the (q-1)/a power map.
    exponent = (q - 1) // a
    z = next(t for i in range(2, q) if (t := pow(i, exponent, q)) != 1)
    index = np.full(q, -1, dtype=np.int64)
    for i in range(a):
        index[pow(z, i, q)] = i

    def character(v):
        c = index[power(v, exponent, q)]
        assert np.all((c == -1) == (v == 0))
        return c

    chars = np.array([character(values(e)) for e in units]).T
    matrix = inverse((chars[:-1] - chars[-1]) % a, a)
    vectors = [set() for _ in candidates]
    tests = [
        (power(values(e), (q - 1) // 2, q), character(values(base)))
        for e, base in candidates
    ]
    # Tabulate the Euler signs directly from the nonzero squares. This
    # avoids repeated modular exponentiation for millions of directions.
    squares = np.arange(1, (q + 1) // 2, dtype=np.int64)
    quadratic = np.full(q, q - 1, dtype=np.int64)
    quadratic[0] = 0
    quadratic[squares * squares % q] = 1
    for start in range(0, q + 1, 65536):
        x = np.arange(start, min(q + 1, start + 65536), dtype=np.int64)[:, None]
        # (x:1), then (1:0)
        t = (x * L + R) % q
        norm = x * x + w
        if x[-1, 0] == q:
            t[-1] = L
            norm[-1] = 1
        signs = quadratic[t]
        for allowed, (square, base) in zip(vectors, tests):
            test = signs * square % q
            good = (~np.any(test == 1, axis=1)) | (~np.any(test == q - 1, axis=1))
            H = (4 * norm[good] - t[good] ** 2) % q
            raw = character(H) - base
            output = []
            for i in np.nonzero(np.any(H == 0, axis=1))[0]:
                extra = np.tile(raw[i], (a, 1))
                extra[:, H[i] == 0] = np.arange(a)[:, None]
                output.append(extra)
            if output:
                raw = np.vstack([raw] + output)
            projected = (raw[:, :-1] - raw[:, [-1]]) @ matrix.T % a
            allowed.update(map(tuple, projected.tolist()))
    return vectors
