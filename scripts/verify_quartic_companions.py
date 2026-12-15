# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5", "python-flint==0.9.0"]
# ///
"""Common dyadic images for four square classes and the two septic basis comparisons."""

from math import prod
from pathlib import Path

from verify_quartic_second import (
    CERTS, SLOPES, bits, ctx, cubic_data, direct, fields, p, reverse, second, setup,
)
from verify_quartic_septic import basis

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticCompanions.lean"
SAMPLES = {
    0: ([1, 97, 117, 257, 353, 513, 1829], [37, 53, 101, 129, 481, 641, 805]),
    2: ([96, 372, 804, 1056, 1584, 1648, 1828],) * 2,
    4: ([33, 64, 65, 289, 321, 373, 629], [64, 161, 193, 293, 309, 357, 417]),
    6: ([32, 52, 612, 1120, 1636, 2336, 3188],) * 2,
}


def local():
    g = p("x^7-2")
    F = p.nfinit(g)
    pi = p.Mod(p("x"), g)
    _, K, _, e, embed, _, _ = cubic_data(g, pi**0, False)
    b = 2 + 7 / e
    assert b**3 + b**2 - 2*b - 1 == 0
    f = 1 / (2 + b)
    (Q,) = K.idealprimedec(2)
    (P,) = F.idealprimedec(2)
    assert (P[2], P[3], Q[2], Q[3]) == (7, 1, 7, 3)
    bid = K.idealstar(8, 1, 2)
    rows = []
    for z, (left, right) in SAMPLES.items():
        u = 1 + z / pi**2
        pair = []
        for d, fun, root, masks in ((u, direct, e, left), (-u, reverse, f, right)):
            classes = []
            for mask in masks:
                x = sum(pi**i for i in range(15) if (mask >> i) & 1)
                assert fun(d, x) and F.nfislocalpower(P, fun(d, x), 2)
                val = embed(x) - embed(d) * root
                n = int(K.nfeltval(val, Q))
                assert n % 2 == 0
                classes.append(bits(K.ideallog(val / embed(pi)**n, bid)))
            assert len(basis(classes)) == 7
            pair.append(classes)
        loss = int(z in (0, 4))
        assert len(basis(pair[0] + pair[1])) == 7 + loss
        print("dyadic residue", z, "intersection dimension", 7 - loss)
        rows.append(f"theorem local{z} : localCheck {pair[0]} {pair[1]} {loss} := by decide +kernel")
    return "\n\n".join(rows)


def compare(w, j, c, g):
    _, _, _, _, L, M, pairs = setup(7, w, j, c, g)
    ix = 3 if w == 95 else 0
    u = list(dict.fromkeys(u for u, _ in pairs))[ix]
    F = p.bnfinit(g, 1)
    h, K, _, e, embed, _, _ = cubic_data(g, u, False)
    b = 2 + 7 * embed(u) / e
    assert b**3 + b**2 - 2*b - 1 == 0
    f = w * embed(u) / (2 + b)
    a, d = SLOPES[w, ix]
    t = L*a + M*d
    assert u.norm() == 1 and F.nfeltissquare(t*t.norm()/u)
    assert t.norm() == (4**7 * 1058 if w == 95 else 2**22)
    x = -7*u*(a*a+w*d*d)/t**2
    y = u*w*w*(a*a+w*d*d)/(M*a-w*L*d)**2
    assert F.nfeltissquare(direct(u, x)) and F.nfeltissquare(reverse(w*u, y))

    def decode(line):
        den, *poly = line
        return embed(p.Mod(p.Polrev(poly) / den, g))

    def span(key, root, x0):
        generators = [decode(m)-root*decode(k) for m, k in CERTS[key][:2]]
        generators.append(embed(x0)-root)
        values = [prod((elt for i, elt in enumerate(generators) if mask >> i & 1),
                       start=p.Mod(1, h)) for mask in range(8)]
        assert all(not K.nfeltissquare(v) for v in values[1:])
        return values

    left = span(str(w), e, x)
    right = span(f"{w}-reverse", f, y)
    matches = [(i, j) for i, z in enumerate(left) for j, t in enumerate(right)
               if K.nfeltissquare(z*t)]
    assert matches == [(i, i) for i in (range(8) if w == 95 else [0, 1, 4, 5])]
    print(w, "matched masks", matches)
    if w == 95:
        second(w, g, F, u, x)
        second("95-reverse", g, F, w*u, y)


def replay():
    ctx.prec = 900
    p.set_real_precision(310)
    p.setrand(1)
    rows = local()
    assert rows in LEAN.read_text()
    tested = []
    for m, w, j, c, g in fields():
        if m == 7 and w in (95, 127):
            compare(w, j, c, g)
            tested.append(w)
    assert sorted(tested) == [95, 127]


if __name__ == "__main__":
    assert __debug__
    replay()
