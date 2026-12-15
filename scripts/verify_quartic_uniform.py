# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4","numpy==2.5.5","python-flint==0.9.0"]
# ///
"""Replay the divided difference tests in QuarticUniform.md."""

from math import isqrt, prod
from pathlib import Path

from flint import ctx
from verify_quartic_power import generator
from verify_quartic_septic import basis, real_rows, transpose, unit_columns
from verify_quartic_trace_units import (
    check,
    class_number,
    dyadic_root,
    p,
    signature_rows,
    trace_polynomial,
)

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticUniform.lean"


def twists(w, j, c, g, F, units, allowed):
    assert F.bnfcertify() == 1 and F.bnf_get_no() == (7 if w == 479 else 1)
    (P,) = F.idealprimedec(2)
    pi = dyadic_root(F, g, 7, j, c, P)
    T = p.Mod(p("x"), g) / 2**c
    k = pow(j, -1, 7)
    prev, L = 2, T
    for _ in range(1, k):
        prev, L = L, T * L - prev
    ids = sorted(range(7), key=lambda i: min(4 * i + 1, 27 - 4 * i), reverse=True)
    assert len(units) == 6
    for z, div, shift in allowed:
        base = prod(generator(F, Q) for Q in F.idealprimedec(7)) if div else p.Mod(1, g)
        target = [7 < 4 * ((k * i + shift) % 7) < 21 for i in ids]
        rows = signature_rows(g, units + ([base] if div else []), 7)
        for mask in range(128):
            if target != [
                bool((mask >> 6) ^ ((row & (64 + mask % 64)).bit_count() % 2))
                for row in rows
            ]:
                continue
            u = (
                (-1) ** (mask >> 6)
                * base
                * prod(v for i, v in enumerate(units) if mask >> i & 1)
            )
            if not F.nfislocalpower(P, u * (1 + z / pi**2), 2):
                continue
            if all(
                F.nfislocalpower(Q, 2 * L / u, 2)
                for q in p.factor(w)[0]
                for Q in F.idealprimedec(q)
            ):
                assert (
                    not div and u.norm() == 1 and F.nfalgtobasis(u).denominator() == 1
                )
                yield z, u, pi


def matrices(w, g, F, kept):
    p.set_real_precision(310)
    p.setrand(1)
    cubic = p("x^3+x^2-2*x-1")
    B = p.bnfinit(cubic, 1)
    K, A, b, embed, conj, _, xs, dy, cols = unit_columns(
        g, F, cubic, B, kept[0][2], int(F.bnf_get_no())
    )
    assert len(K.idealprimedec(7)) == 1
    root = -7 / (2 - b)
    for z, u, pi in kept:
        e = embed(u) * root
        real = real_rows(xs, A, e, cols, g)

        def terminal(r):
            a = 1 - root * embed(r)
            return conj(a) * conj(conj(a))

        targets = [terminal(pi**10)]
        if w == 199:
            targets.append(-7 * embed(u) - e)
        if w == 479:
            targets.append(terminal(pi**6 * (1 + z / pi**2)))
        # Append local targets with zero entries in the seven real rows.
        rows = real + transpose([dy(v) for v in cols + targets], 22)
        tests = []
        for n in range(14, 15 + len(targets)):
            cut = [v % (1 << n) for v in rows]
            rank = len(basis(cut))
            mat = p.Mat([p.Col([(v >> j) & 1 for v in cut]) for j in range(n)])
            assert p.Mod(mat, 2).matrank() == rank
            tests.append(n - rank)
        print(w, z, tests, flush=True)
        assert tests == ({199: [1, 1, 1], 479: [0, 1, 1]}.get(w, [0, 0]))
        yield f"""theorem row{w}_{z} : nullities {len(targets)}
    {rows} = {tests} := by decide +kernel"""


def replay():
    ctx.prec = 900
    survivors = []
    counts = [0] * 4
    for w in range(135, 512, 8):
        if not p.issquarefree(w):
            continue
        j = class_number(w)
        if j % 7 == 0:
            assert w >= 2 ** (j // 7 + 2)
            counts[0] += 1
            continue
        for d in range(1, 1 + isqrt(2 ** (j + 2) // w), 2):
            a = isqrt(2 ** (j + 2) - d * d * w)
            if a * a + d * d * w == 2 ** (j + 2):
                break
        else:
            raise AssertionError(w)
        if w % 7 == 0:
            assert d % 7 and a % 7
            counts[1] += 1
            continue
        c, g = trace_polynomial(7, j, a)
        p.setrand(1)
        p.set_real_precision(310)
        F = p.bnfinit(g, 1)
        units = list(F.bnf_get_fu())
        cert = []
        for v in units:
            D = int(p.denominator(v.lift(), 1))
            cert.append([D] + list(map(int, (D * v.lift()).Vec())))
        allowed = check(7, w, j, c, g, cert)[1]
        if not allowed:
            counts[2] += 1
            continue
        kept = list(twists(w, j, c, g, F, units, allowed))
        if not kept:
            counts[3] += 1
            continue
        survivors.extend((w, z) for z, _, _ in kept)
        yield from matrices(w, g, F, kept)
    print("eliminated", counts, "remaining", survivors)
    assert survivors == [
        (183, 2),
        (199, 0),
        (311, 4),
        (367, 2),
        (367, 6),
        (383, 6),
        (439, 4),
        (479, 2),
    ]
    assert sum(1 + (w == 479) for w, _ in survivors) == 9


if __name__ == "__main__":
    assert __debug__
    tests = list(replay())
    assert "\n\n".join(tests) in LEAN.read_text()
