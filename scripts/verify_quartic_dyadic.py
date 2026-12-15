# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5", "python-flint==0.9.0"]
# ///
"""The dyadic data for the direct septic curve at 127."""

from math import lcm, prod
from pathlib import Path

from flint import ctx
from verify_quartic_second import (
    CERTS,
    check_local,
    cubic_data,
    direct,
    fields,
    p,
    setup,
    sqrt_in,
)

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticDyadic.lean"


def replay():
    ctx.prec = 900
    p.set_real_precision(310)
    p.setrand(1)
    m, w, j, c, g = next(t for t in fields() if t[:2] == (7, 127))
    assert (j, c) == (5, 1)
    _, _, _, _, L, M, pairs = setup(m, w, j, c, g)
    (u,) = list(dict.fromkeys(u for u, _ in pairs))
    T = M - L
    F = p.bnfinit(g, 1)
    (P,) = F.idealprimedec(2)
    assert (P[2], P[3]) == (7, 1)
    X = p.Mod(p("x"), g)
    pi = X**4 / 2
    assert u.norm() == 1 and F.nfeltissquare(-T / u)
    x0 = -7 * u * 128 / T**2
    y0 = sqrt_in(g, direct(u, x0))
    h, K, A, e, embed, co, conj = cubic_data(g, u, False)
    (Q,) = K.idealprimedec(2)
    assert (Q[2], Q[3]) == (7, 3)
    assert (
        K.nfeltval(e, Q) == K.nfeltval(conj(e), Q) == K.nfeltval(conj(conj(e)), Q) == 0
    )
    assert p.Mod(p("x^3+x+1"), 2).polisirreducible()
    assert (X**7 - 28 * X**5 + 224 * X**3 - 448 * X + 252) == 0
    assert (
        L == X**3 / 8 - 3 * X / 2
        and T == -4 * X**4 - 8 * X**3 + 64 * X**2 + 96 * X - 128
    )
    # Independent coordinate and norm checks of the orders. The residue of e
    # has degree three. Distinct powers of X have distinct orders modulo 7.
    table = []

    def order(label, z, d, ext=False):
        if ext:
            assert K.nfeltval(z, Q) == d and p.valuation(z.norm(), 2) == 3 * d
            # [e^2] projects the quadratic term. Strip it, then repeat on e times the remainder.
            C = co(z)
            B = co(e * (z - embed(C) * e**2))
            A0 = co(e**2 * (z - embed(C) * e**2 - embed(B) * e))
            assert z == embed(A0) + embed(B) * e + embed(C) * e**2
            coeff = [A0, B, C]
        else:
            assert F.nfeltval(z, P) == d and p.valuation(z.norm(), 2) == d
            coeff = [z]
        cs = [a for b in coeff for a in b.lift().Vecrev(7)]
        den = lcm(*(int(t.denominator()) for t in cs))
        shift = 7 * int(p.valuation(den, 2))
        ns = [int(t * den) for t in cs]
        assert (
            min(
                7 * int(p.valuation(n, 2)) + 2 * (i % 7) - shift
                for i, n in enumerate(ns)
                if n
            )
            == d
        )
        # Discard only bits whose contribution has order strictly above d.
        mod = 2 ** ((d + shift) // 7 + 1)
        row = ",".join(str(n % mod) for n in ns)
        table.append(f"    exactOrder [{row}] {shift} ({d}) = true")
        print(label, d)

    order("xi", X, 2)
    order("pi", pi, 1)
    order("L", L, -15)
    order("T", T, 22)
    order("u", u, 0)
    order("U-1", u / (1 + pi**2) ** 2 - 1, 5)
    order("offset", 1 + 128 * L / T - (1 + pi**6) ** 2, 13)
    order("x0", x0, 5)
    order("y0", y0, 0)

    def decode(line):
        den, *poly = line
        return embed(p.Mod(p.Polrev(poly) / den, g))

    zs = [embed(x0) - e] + [decode(a) - e * decode(b) for a, b in CERTS["127"][:2]]
    for z in zs:
        norm = z * conj(z) * conj(conj(z))
        assert norm and K.nfeltissquare(norm)
    check_local(F, K, g, h, A, u, e, embed, conj, zs, False)
    # Masks give coefficients in 1,e,e^2, low bit first.
    normalized = []
    emb_pi = embed(pi)
    for z, (n, masks, d) in zip(
        zs,
        [(0, [6, 0, 6], 5), (6, [6, 7, 7, 0, 6], 9), (2, [7, 0, 6, 7], 7)],
        strict=True,
    ):
        f = sum(
            emb_pi**i * sum(e**j for j in range(3) if mask >> j & 1)
            for i, mask in enumerate(masks)
        )
        assert K.nfeltval(z, Q) == n and K.nfeltval(f, Q) == 0
        error = z / embed(pi) ** n - f * f
        order(f"class of order {n}, normalized difference", error, d, True)
        r = z / (embed(pi) ** (n // 2) * f) ** 2
        assert K.nfeltval(r - 1, Q) == d
        normalized.append(r)
    for mask in range(1, 8):
        z = prod(t for i, t in enumerate(normalized) if mask >> i & 1)
        assert K.nfeltval(z - 1, Q) == min(
            d for i, d in enumerate([5, 9, 7]) if mask >> i & 1
        )
        assert not K.nfislocalpower(Q, z, 2)
    assert " ∧\n".join(table) in LEAN.read_text()
    print("All seven nonidentity products excluded at depth 10.")


if __name__ == "__main__":
    assert __debug__
    replay()
