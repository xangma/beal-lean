# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Second descent and rank-one logarithm test for the W=7 and 111 curves."""

from math import prod
from pathlib import Path

from verify_quartic_descent import SAMPLES, sieve
from verify_quartic_power import fields, generator, p, setup, signature_rows

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticChabauty.lean"

# Primitive tangent h A + k B - 2 w, in the PARI integral basis.
TANGENTS = {
    7: [
        ([1, 0, 3, 0, 0], [30, -5, 5, 15, -15]),
        ([-7, 0, -3, 3, 2], [2, 6, 3, 0, 2]),
        ([6, 5, -6, -3, 0], [43, 25, 14, 7, 13]),
    ],
    111: [
        ([87, -40, 21, 10, 2], [-47, -22, -1, -20, -6]),
        ([56, -16, -13, 5, -9], [-127, 28, 39, 30, -36]),
        ([241, 12, -43, -49, 51], [1055, 366, 149, -217, -150]),
    ],
}


def samples(nf, Q, D, d, h, k):
    """Return an element with the same Hilbert symbols against units as the tangent."""
    q, e = int(Q[0]), int(Q[2])
    pi = generator(nf, Q)
    one = p.Mod(1, d.mod())

    def val(x):
        return int(nf.nfeltval(x, Q)) if x else 10**6

    def trials():
        yield one, 0
        yield 0, one
        if q == 2:
            for i in range(1, 2048):
                yield sum(pi**j for j in range(11) if i >> j & 1), one
        else:
            alpha = p.Mod(p("x"), d.mod())
            for i in range(q):
                for j in range(q):
                    if i + j:
                        yield i + j * alpha, one
                        yield (i + j * alpha) * pi, one

    for a, b in trials():
        A, B = a * a, D * b * b
        R = d * A**2 + 5 * A * B + 5 / d * B**2
        if not R or not nf.nfislocalpower(Q, R, 2):
            continue
        assert val(R) % 2 == 0
        s = val(R) // 2
        if q != 2:
            # One choice of sign has this exact valuation.
            return pi ** min(val(h * A + k * B), s)
        z = 0
        for i in range(s, 16 + s):
            if val(z * z - R) < min(2 * (i + 1), e + i + s + 1):
                z += pi**i
        ell = min([h * A + k * B + 2 * z, h * A + k * B - 2 * z], key=val)
        assert z and ell and val(z) == s
        assert val(z * z - R) > 2 * s + 2 * e
        assert val(z * z - R) > val(ell) + s + 2 * e
        return ell
    raise AssertionError((Q, d))


def pairing(w, g, nf, D, ds, places):
    result = []
    sign_rows = []
    for d, (hv, kv) in zip(ds, TANGENTS[w], strict=True):
        h, k = [nf.nfbasistoalg(p.Col(v)) for v in (hv, kv)]
        assert nf.idealadd(nf.idealadd(h, k), 2) == nf.idealhnf(1)
        # Conic point whose polar gives the displayed form.
        theta = h - 2 * d * k / 5
        A, B = (h - 5 * theta) / (2 * d), theta
        assert d * A**2 + 5 * A * B + 5 / d * B**2 == 1
        assert 2 * d * A + 5 * B == h and 5 * A + 10 / d * B == k
        signs = signature_rows(g, ds + [d, h, k - 5 * h / (2 * d), D], 5)
        assert all(not (row & 7 and row >> 6) for row in signs)
        real = [
            (-1)
            ** sum(
                (row >> i & 1) * (row >> (5 if row >> 3 & 1 else 4) & 1)
                for row in signs
            )
            for i in range(3)
        ]
        local = [real]
        for Q in places:
            if all(nf.nfislocalpower(Q, v, 2) for v in ds):
                continue
            # All three d are sampled at every retained place, including
            # witnesses for the testing classes on the other two rows.
            ell = samples(nf, Q, D, d, h, k)
            local.append([int(nf.nfhilbert(ell, v, Q)) for v in ds])
        result.append([prod(col) for col in zip(*local, strict=True)])
        sign_rows.append(
            [sum(1 << i for i, x in enumerate(row) if x < 0) for row in local]
        )
        print(
            w,
            "negative symbols by place (bit masks)",
            sign_rows[-1],
        )
    print(w, "products", result)
    assert result == [[1, -1, -1], [-1, 1, -1], [-1, -1, 1]]
    return sign_rows


def descent(w, g, nf, units, u):
    (two,) = nf.idealprimedec(2)
    primes = [q for q in range(3, w + 1, 2) if w % q == 0 and p.isprime(q)]
    over = [Q for q in primes + [5] for Q in nf.idealprimedec(q)]
    assert [int(Q[2]) for Q in over if Q[0] == 5] == [5]
    cols = (
        [p.Mod(-1, g)]
        + units
        + [generator(nf, two)]
        + [generator(nf, Q) for Q in over if Q[2] % 2]
    )
    signs = [1 + 2 * z for z in signature_rows(g, cols[1:] + [u], 5)]
    left, right = SAMPLES[w, 0]
    assert sieve(nf, w, u, cols, signs, over, two, -10, left)[1] == 4
    rows, n = sieve(nf, w, u, cols, signs, over, two, 5, right)
    masks = [
        i
        for i in range(1 << len(cols))
        if all((i & r).bit_count() % 2 == 0 for r in rows)
    ]
    assert len(masks) == n == 8

    def elt(i):
        return prod((v for j, v in enumerate(cols) if i >> j & 1), start=p.Mod(1, g))

    ids = [i for i in masks if 0 < i < 32]
    assert len(ids) == 3
    ds = list(map(elt, ids))
    print(w, "unit masks", ids)
    assert all(len(nf.bnfisunit(v)) == 5 for v in ds)
    assert all(nf.nfeltissquare(elt(i)) == int(i == 0) for i in masks)
    assert all(
        any(nf.nfeltissquare(elt(i) / (c * v)) for c in [1, 5] for v in [1] + ds)
        for i in masks
    )
    (torsion,) = [i for i in masks if nf.nfeltissquare(elt(i) / 5)]
    bits = pairing(w, g, nf, w * u, ds, [two] + over)
    entries = ",".join(f"({i},{z})" for i, z in zip(ids, bits, strict=True)).replace(
        " ", ""
    )
    cert = f"""theorem second{w} :
    remaining {len(cols)} {str(rows).replace(" ", "")} {torsion}
      [{entries}] = [0,{torsion}] := by
  decide +kernel"""
    assert cert in LEAN.read_text()
    return max(primes)


def vector(xs):
    return "⟨" + ",".join(map(str, xs)) + "⟩"


def point_cert(w, g, G, D):
    e = 4 if w == 7 else 15
    x, y, d = (v.lift() * e for v in [*G, D])
    cofactor = (e * y**2 - x * (x**2 - 10 * d * x + 5 * d**2)) // g
    return f"""theorem point{w} {{F : Type*}} [Field F] (x : F) (hg : {g} = 0) :
    let X := {x}
    let Y := {y}
    let D := {d}
    {e}*Y^2 = X*(X^2-10*D*X+5*D^2) := by
  dsimp only
  linear_combination ({cofactor}) * hg"""


def logarithms(w, g, nf, u, L, M, q):
    (Q,) = [Q for Q in nf.idealprimedec(q) if Q[2] == 2]
    assert Q[3] == 2 and int(p.nfinit(g)[3]) % q
    pi = generator(nf, Q)
    z, n, Y = (
        (p(-1), 30, p("-1827/2*x^4-2632*x^3+10766*x^2+31052*x+15484"))
        if w == 7
        else (
            p(-3) / 5,
            82,
            p("-9208190*x^4+73506494*x^3+149663964*x^2-1194481804*x-2246082780"),
        )
    )
    D = w * u / pi**2
    t, K = L + M * z, M - w * L * z
    X = 5 * u * (K / (pi * t)) ** 2
    Y = p.Mod(Y, g) / pi**3
    assert Y**2 == X * (X**2 - 10 * D * X + 5 * D**2)
    J = -40 * u * w * K / (pi**2 * t**3)
    H = -w * L / K - 3 * M / t - (3 * X**2 - 20 * D * X + 5 * D**2) * J / (2 * Y**2)
    A = J**2 / (4 * Y**2 * q)
    assert [nf.nfeltval(x, Q) for x in [L, M, D, t, K, X, Y, J, H, A]] == [
        0,
        1,
        0,
        0,
        1,
        0,
        0,
        1,
        1,
        0,
    ]
    # Independent exact multiplication on the original (unscaled) curve.
    E = p.ellinit([0, -10 * w * u, 0, 5 * (w * u) ** 2, 0], nf)
    G = [X * pi**2, Y * pi**3]
    assert E.ellisoncurve(G)
    assert point_cert(w, g, G, w * u) in LEAN.read_text()
    s = E.ellmul(G, n)
    assert len(s) == 2
    inv = pi**2 / s[0]
    assert nf.nfeltval(inv, Q) == 2
    B = A * q / inv
    C = B * H
    # Obtain the power basis at Q by lifting the degree-four factor.
    f = next(h.lift() for h in p.factorpadic(g, q, 2)[0] if h.poldegree() == 4)
    assert all(int(a) % q**2 == 0 for a in (g % f).Vec())
    assert nf.nfeltval(p.Mod(f, g), Q) >= 4

    def coeff(a, e=1):
        # Make the representative integral before converting to the local factor.
        I = nf.idealpow(Q, 2 * e)
        den = nf.idealnumden(a)[1]
        integral = a * nf.nfbasistoalg(nf.idealaddtoone(I, den)[1])
        pol = nf.nfbasistoalg(nf.nfeltreduce(integral, I)).lift()
        assert int(p.denominator(pol, 1)) % q
        assert nf.nfeltval(a - p.Mod(pol, g), Q) >= 2 * e
        return [int(p.Mod((pol % f).polcoef(i), q**e).lift()) for i in range(4)]

    red = [vector(coeff(p.Mod(p("x"), g) ** i, 2)) for i in (4, 5, 6)]
    a, b, c, d, bb, cc = [
        vector(coeff(v, e)) for v, e in [(D, 2), (X, 2), (A, 1), (H, 1), (B, 1), (C, 1)]
    ]
    bits = ",".join("true" if i == "1" else "false" for i in bin(n)[3:])
    print(w, "n", n, "B, BH", bb, cc)
    return f"""theorem local{w} : verify
    ⟨{q}, {", ".join(red)}⟩
    {a} {b} {c} {d}
    {bb} {cc} [{bits}] = true := by
  decide +kernel"""


def main():
    p.setrand(1)
    seen = []
    for m, w, j, c, g in fields():
        if m != 5 or w not in TANGENTS:
            continue
        _, _, _, units, L, M, pairs = setup(m, w, j, c, g)
        nf = p.bnfinit(g, 1)
        assert nf.bnfcertify() == 1 and nf.bnf_get_no() == 1
        (u,) = {u for u, _ in pairs}
        assert u.norm() == 1 and len(nf.bnfisunit(u)) == 5
        q = descent(w, g, nf, units, u)
        assert logarithms(w, g, nf, u, L, M, q) in LEAN.read_text()
        seen.append(w)
    assert seen == [7, 111]


if __name__ == "__main__":
    assert __debug__
    main()
