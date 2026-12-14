# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4"]
# ///
"""Exact controls and four prime-supported witnesses in QuarticTraceSupport.md."""

import json
from itertools import combinations
from math import isqrt

from verify_quartic_trace_units import (
    DATA,
    check,
    class_number,
    dyadic_root,
    fields,
    p,
    signature_rows,
)

# q, denominator, polynomial coefficients in descending order, surviving residues
WITNESSES = {
    (5, 55): (11, 3, [-1, -2, 9, 7], {0}),
    (5, 87): (3, 104, [1, -6, -36, 144, 136], set()),
    (5, 95): (19, 78, [-51, -368, 1454, 10578, 9890], {0}),
    (7, 87): (3, 13, [-15, -54, 191, 664, -460, -1615, -279], set()),
}


def class_obstruction():
    excluded = []
    for m in (5, 7, 11, 13, 17):
        for w in range(7, 64 if m == 17 else 128, 8):
            if any(w % i**2 == 0 for i in range(2, isqrt(w) + 1)):
                continue
            h = class_number(w)
            if h % m == 0:
                assert w > 2 ** (h // m + 2) - 1
                excluded.append((m, w, h))
    assert excluded == [
        (5, 47, 5),
        (5, 79, 5),
        (5, 103, 5),
        (5, 119, 10),
        (5, 127, 5),
        (7, 71, 7),
    ]
    print("Class obstruction", excluded)


def sign_controls():
    n = 0
    for m in range(5, 200, 2):
        if not p.isprime(m):
            continue
        n += 1
        blocks = [
            {i for i in range(m) if m < 4 * ((i + s) % m) < 3 * m} for s in range(m)
        ]
        assert len(blocks[0]) % 2 == 0
        for s in range(m):
            assert len(blocks[0] & blocks[s]) % 2 == min(s, m - s) % 2
        extremal = [blocks[2 * i] for i in range(m // 4 + 1)]
        assert all(len(a & b) % 2 == 0 for a, b in combinations(extremal, 2))
        if m <= 17:
            for bits in range(1 << (m - 1)):
                inds = [0] + [i for i in range(1, m) if bits & (1 << (i - 1))]
                if any(
                    len(blocks[a] & blocks[b]) % 2 for a, b in combinations(inds, 2)
                ):
                    continue
                half = [i * pow(2, -1, m) % m for i in inds]
                assert any(all((b - a) % m <= m // 4 for b in half) for a in half)
    print(
        "Sign controls for",
        n,
        "prime degrees; all subsets up to translation through 17",
    )


def prime_test(m, w, j, c, g, units):
    q, den, coeffs, expected = WITNESSES[m, w]
    assert w % q == 0 and q != m
    _, old = check(m, w, j, c, g, units)
    assert old and all(not div for _, div, _ in old)
    nf = p.nfinit(g)
    e = p.Mod(p.Pol(coeffs) / den, g)
    assert e.charpoly().Vec().denominator() == 1
    (prime,) = [Q for Q in nf.idealprimedec(q) if nf.nfeltval(e, Q)]
    assert nf.nfeltval(e, prime) == 1 and abs(e.norm()) == q ** int(prime[3])

    k = pow(j, -1, m)
    T = p.Mod(p("x"), g) / 2**c
    a, b = 2, T
    for _ in range(1, k):
        a, b = b, T * b - a
    assert nf.nfeltval(2 * b, prime) == 0
    residue = nf.nfmodpr(2 * b, prime) ** ((q ** int(prime[3]) - 1) // 2)
    odd = 1 if residue == 1 else -1
    assert residue == odd and nf.nfhilbert(2 * b, e, prime) == odd

    rows = signature_rows(g, [e], m)
    indices = sorted(
        range(m), key=lambda i: min(4 * i + 1, 4 * m - 4 * i - 1), reverse=True
    )
    (dyad,) = nf.idealprimedec(2)
    pi = dyadic_root(nf, g, m, j, c, dyad)
    kept = set()
    for z, _, s in old:
        real = (-1) ** sum(
            r for r, i in zip(rows, indices) if m < 4 * ((k * i + s) % m) < 3 * m
        )
        dyadic = int(nf.nfhilbert(1 + z / pi**2, e, dyad))
        print(m, w, "(Z mod 8, shift)", (z, s), "symbols", (real, dyadic, odd))
        if real * dyadic * odd == 1:
            kept.add(z)
    assert kept == expected


if __name__ == "__main__":
    class_obstruction()
    sign_controls()
    data = json.loads(DATA.read_text())
    seen = set()
    for m, w, j, c, g in fields():
        if (m, w) in WITNESSES:
            prime_test(m, w, j, c, g, data[f"{m}-{w}"])
            seen.add((m, w))
    assert seen == WITNESSES.keys()
