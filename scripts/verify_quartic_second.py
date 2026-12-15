# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5", "python-flint==0.9.0"]
# ///
"""Septic central directions, rank-three tests at 15 and 95 and Fisher pairings."""

import json
from math import lcm, prod
from pathlib import Path

import numpy as np
from flint import ctx
from verify_quartic_septic import (
    EXTRA,
    SLOPES,
    bits,
    elim,
    fields,
    generator,
    local_two,
    p,
    real_rows,
    roots,
    setup,
    signs,
    split_rows,
)

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data/quartic_second.json").read_text())
DIRECTIONS = json.loads((ROOT / "data/quartic_directions.json").read_text())
LEAN = ROOT / "lean/QuarticSecond.lean"


def sqrt_in(g, v):
    # Use a lower-priority variable for the coefficient field.
    y = p("y")
    f = p.nffactor(g.subst("x", y), p("x^2") - v.lift().subst("x", y))
    assert f[0, 0].poldegree() == 1
    z = p.Mod(f[0, 0].polcoef(0).lift().subst("y", p("x")), g)
    assert z * z == v
    return z


def direct(d, x):
    return x**3 + 14 * d * x * x + 49 * d**2 * x + 49 * d**3


def point_cert(w, i, g, x, y, u):
    den = lcm(*(int(p.denominator(v.lift(), 1)) for v in (x, y, u)))
    a, b, d = (v.lift() * den for v in (x, y, u))
    h = (den * b**2 - direct(d, a)) // g
    return f"""theorem point{w}_{i} {{F : Type*}} [Field F] (x : F) (hg : {g} = 0) :
    let X := {a}
    let Y := {b}
    let D := {d}
    {den}*Y^2 = direct D X := by
  dsimp only
  unfold direct
  linear_combination ({h}) * hg"""


def jet_cert(w, i, q, c, z, y, row):
    """Check the first-order residue by working modulo a square-zero variable."""
    den = lcm(*(int(p.denominator(v.lift(), 1)) for v in (z, y)))
    assert den % q
    Z, Y = (den * v.lift() for v in (z, y))
    r = p.Polrev(row)
    a, b = p.divrem(Z.deriv() - r * Y, c)
    b = b / q
    assert p.denominator(b, 1) == 1
    # Group the higher terms by powers of the infinitesimal.
    coeffs = []
    v = Z.deriv()
    for k in range(2, 7):
        v = v.deriv() / k
        coeffs.append(f"({v})*t^{k - 2}")
    tail = "+".join(coeffs)
    return f"""theorem jet{w}_{i} {{R : Type*}} [CommRing R] (x t : R)
    (hc : {c} = 0) (hp : ({q} : R) = 0) (ht : t^2 = 0) :
    let Z := fun x : R => {Z}
    let Y := {Y}
    Z (x+t) - Z x = t*Y*({r}) := by
  dsimp only
  linear_combination t*({a})*hc + t*({b})*hp + ({tail})*ht"""


def rank_three(w, F, g, u, x0):
    t = p("x")
    if w == 15:
        q, l, c = 5, 1, t**3 + 2 * t * t + 2 * t + 2
        extra = [
            (121, [43049, -619, -358, 14792, -1276, 18619, -6879]),
            (289, [47913, 3799, 10004, 5214, 14614, 5085, 9922]),
        ]
        rows = [[2, 4, 0], [4, 3, 2], [0, 3, 1]]
    else:
        q, l, c = 19, 11, t**3 + 4 * t * t + 6 * t + 12
        extra = [
            (2, [4223, 247, -1309, -612, -428, 1255, -823]),
            (2, [26252, -4977, -13212, -14430, -18526, 6352, -4950]),
        ]
        rows = [[12, 18, 11], [0, 16, 12], [17, 9, 18]]
    pts = [x0] + [F.nfbasistoalg(p.Col(v)) / d for d, v in extra]
    (Q,) = [Q for Q in F.idealprimedec(q) if Q[2] == 2]
    assert (p.poldisc(g) / p.nfdisc(g)) % q and Q[3] == 3
    assert p.Mod(g, q) == p.Mod((t + l) * c**2, q) and p.Mod(c, q).polisirreducible()
    assert F.nfeltval(p.Mod(c, g), Q) > 0
    for i, (x, row) in enumerate(zip(pts, rows, strict=True)):
        y = sqrt_in(g, direct(u, x))
        z = x / u
        assert not F.nfeltval(y, Q) and p.denominator(z.lift(), 1) % q
        assert (
            F.nfeltval(p.Mod(z.lift().deriv(), g) / y - p.Mod(p.Polrev(row), g), Q) > 0
        )
        assert point_cert(w, i, g, x, y, u) in LEAN.read_text()
        assert jet_cert(w, i, q, c, z, y, row) in LEAN.read_text()
    det = int(p.Mat([p.Col(r) for r in rows]).matdet()) % q
    assert det
    print(w, "direct", rows, "determinant mod", q, "=", det)


def split_reference(F, g, u, x0):
    # At 127 the three ramified residues are in three separate copies of F_127.
    q = 127
    t = p("x")
    y = sqrt_in(g, direct(u, x0))
    z = x0 / u
    c = (t - 5) * (t - 48) * (t - 72)
    assert (p.poldisc(g) / p.nfdisc(g)) % q
    assert p.Mod(g, q) == p.Mod((t - 4) * c**2, q)
    rows = {5: 62, 48: 17, 72: 32}
    found = {}
    for Q in F.idealprimedec(q):
        if Q[2] == 2:
            assert Q[3] == 1 and not F.nfeltval(y, Q)
            found[int(str(F.nfmodpr(p.Mod(t, g), Q)))] = int(
                str(F.nfmodpr(p.Mod(z.lift().deriv(), g) / y, Q))
            )
    assert rows == found
    row = p.Mod(
        p.Mat([p.Col([i**j for i in rows]) for j in range(3)]), q
    ) ** -1 * p.Col(list(rows.values()))
    assert point_cert(127, 0, g, x0, y, u) in LEAN.read_text()
    assert jet_cert(127, 0, q, c, z, y, list(row.lift())) in LEAN.read_text()
    print("127 direct reference", rows)


def reverse(d, x):
    return x**3 - 6 * d * x * x + 5 * d * d * x - d**3


def cubic_data(g, d, rev):
    h, A, b, k = p.polcompositum(g, p("x^3+x^2-2*x-1"), 1)[0]
    assert h.poldegree() == 21 and h.polisirreducible() and g(A) == 0
    K = p.nfinit(h)

    def embed(v):
        return v.lift().subst("x", A)

    e = embed(d) / (2 + b) if rev else -7 * embed(d) / (2 - b)
    assert (reverse if rev else direct)(embed(d), e) == 0
    # Coordinates in the basis xi^j e^i.
    T = (
        p.Mat(
            [p.Col((A**j * e**i).lift().Vecrev(21)) for i in range(3) for j in range(7)]
        )
        ** -1
    )

    def co(v):
        col = T * p.Col(v.lift().Vecrev(21))
        return p.Mod(p.Polrev(list(col)[14:]), g)

    def conj(v):
        return v.lift().subst("x", b**2 - 2 + k * A)

    assert conj(A) == A and conj(e) != e and conj(conj(conj(e))) == e
    return h, K, A, e, embed, co, conj


def check_local(F, K, g, h, A, d, e, embed, conj, zs, rev):
    # Check all three classes in the complete local images from QuarticSeptic.
    assert not any(real_rows(roots(h), A, e, zs, g))
    (Q,) = K.idealprimedec(2)
    (P,) = F.idealprimedec(2)
    pi = generator(F, P)
    bid = K.idealstar(8, 1, 2)

    def dy(v):
        n = int(K.nfeltval(v, Q))
        assert n % 2 == 0
        return bits(K.ideallog(v / embed(pi) ** n, bid))

    extra = EXTRA[15, 0][1] if rev and d.norm() == 15**7 else []
    db = local_two(
        F,
        P,
        pi,
        d,
        lambda x: (reverse if rev else direct)(d, x),
        rev,
        extra,
        embed,
        e,
        dy,
    )
    assert all(elim(dy(z), db) == 0 for z in zs)
    split = [R for R in K.idealprimedec(7) if R[2] == 6]
    if rev and d.norm() == 127**7:
        assert not split
        split = [R for R in K.idealprimedec(127) if R[2] == 1]
        assert len(split) == 3
    if split:
        assert not any(split_rows(K, F, embed, conj, split, e, zs))
    for z in zs:
        assert all(int(v) % 2 == 0 or R in split for R, v in zip(*K.idealfactor(z)))


def invariants(f):
    a, b, c, d, e = f
    return (
        12 * a * e - 3 * b * d + c * c,
        72 * a * c * e - 27 * a * d * d - 27 * b * b * e + 9 * b * c * d - 2 * c**3,
    )


def quartic(F, z, e, embed, co, I, J):
    # Parametrise [e²](z v²)=0 by lines through v=1.
    t, r, s, l = [co(z * e**i) for i in range(1, 5)]
    assert t and not co(z)
    v = [
        embed(r) - 2 * embed(t) * e,
        2 * embed(s) - 2 * embed(r) * e - 2 * embed(t) * e**2,
        embed(l) - 2 * embed(r) * e**2,
    ]
    f = []
    for n in range(5):
        x = z * sum(
            a * b for j, a in enumerate(v) for k, b in enumerate(v) if j + k == n
        )
        assert not co(x)
        f.append(-co(e * x))
    i, j = invariants(f)
    scale = j * I / (i * J)
    assert scale and F.nfeltissquare(scale)
    f = [a / scale for a in f]
    assert f[0] and invariants(f) == (I, J)
    return f, v


def fisher(f, phi, i, embed):
    a, b, c, d, e = map(embed, f)
    h = [
        3 * b * b - 8 * a * c,
        4 * (b * c - 6 * a * d),
        2 * (2 * c * c - 24 * a * e - 3 * b * d),
        4 * (c * d - 6 * b * e),
        3 * d * d - 8 * c * e,
    ]
    G = [(4 * phi * x + y) / 3 for x, y in zip([a, b, c, d, e], h, strict=True)]
    H = [G[0], G[1] / 2, G[2] / 6 + 2 * (embed(i) - phi**2) / 9]
    for n in range(5):
        assert (
            sum(x * y for j, x in enumerate(H) for k, y in enumerate(H) if j + k == n)
            == G[0] * G[n]
        )
    return H


def evaluate(f, x, y):
    return sum(z * x ** (len(f) - 1 - i) * y**i for i, z in enumerate(f))


def local_pairing(w, F, g, f, ga, c):
    # Explicit points for the nontrivial first argument at each place of interest.
    xs = roots(g)
    arg = (-1674, 10000) if w == "127-reverse" else (1, 0)
    assert signs(c, xs) & signs(evaluate(f, *arg), xs) == 0
    real = signs(c, xs) & signs(evaluate(ga, *arg), xs)

    # Include all primes over 2,3,5,7, over denominators and the supports
    # of the first argument and of the content of the quadratic.
    primes = {2, 3, 5, 7, 19 if w in (95, "95-reverse") else 127}
    for z in f + ga:
        primes.update(map(int, p.factor(F.nfalgtobasis(z).denominator())[0]))
    content = F.idealadd(F.idealadd(ga[0], ga[1]), ga[2])
    for ideal in (c, content):
        primes.update(int(Q[0]) for Q in F.idealfactor(ideal)[0])

    def check(q, Q):
        if q == 2:

            def sq(x):
                return bool(F.nfislocalpower(Q, x, 2))
        else:
            pi = F.nfbasistoalg(Q[1])
            assert F.nfeltval(pi, Q) == 1

            def sq(x):
                return F.nfeltval(x, Q) % 2 == 0 and F.nfhilbert(x, pi, Q) == 1

        if sq(c):
            return 1
        if q == 2:
            pi = generator(F, Q)
            mask = {95: 832, 127: 2726, "95-reverse": 64, "127-reverse": 166}[w]
            v = sum(pi**i for i in range(15) if mask >> i & 1)
            samples = [(1, v) if w in (127, "127-reverse") else (v, 1)]
        else:
            samples = [(1, 0)] + [(i, 1) for i in range(11)]
            if w == "127-reverse" and q in (7, 127):
                samples += (
                    [(3 + generator(F, Q), 1)] if q == 7 else [(127, 1), (254, 1)]
                )
            if w == "95-reverse" and q in (7, 19):
                t = generator(F, Q)
                samples.append((6 + 5 * t if q == 7 else 11 * t, 1))
        for x, y in samples:
            rad = evaluate(f, x, y)
            val = evaluate(ga, x, y)
            if rad and val and sq(rad):
                return int(F.nfhilbert(c, val, Q))
        raise AssertionError((q, Q))

    minus = []
    for q in sorted(primes):
        for j, Q in enumerate(F.idealprimedec(q)):
            if (
                q not in (2, 3, 5, 7, 19, 127)
                and F.nfeltval(c, Q) == 0
                and min(F.nfeltval(v, Q) for v in ga) == 0
                and min(F.nfeltval(v, Q) for v in f) >= 0
            ):
                continue
            h = check(q, Q)

            assert abs(h) == 1
            if h < 0:
                minus.append((q, j))
    expected = {
        95: (0, [2, 13, 29, 1693, 14897, 71993]),
        "95-reverse": (8, [2, 13, 15300767, 1165124042377]),
        127: (33, [2, 61, 113, 2713]),
        "127-reverse": (2, [2, 7, 41, 461, 16937, 2326283, 539434053561277513]),
    }
    mask, primes_minus = expected[w]
    assert real == mask and minus == [
        (q, 2 if w == "127-reverse" and q in (41, 461) else 0) for q in primes_minus
    ]
    print(w, "negative symbols, real mask", real, "finite", minus)

    assert (-1) ** (len(minus) + real.bit_count()) == (-1 if w == "95-reverse" else 1)


def search(F, f, directions, decode):
    """Sieve the ternary combinations of 14 fixed directions up to sign."""
    vectors = [(decode(x), decode(y)) for x, y in directions]
    assert len(vectors) == 14
    assert p.Mat(
        [p.Col(list(F.nfalgtobasis(x)) + list(F.nfalgtobasis(y))) for x, y in vectors]
    ).matdet()
    # The centred ternary label of the zero vector lies halfway through.
    # Negating all digits reverses the order, so one half suffices.
    labels = np.arange(3**14 // 2, dtype=np.int64)
    half = np.arange(3**7)[:, None] // (3 ** np.arange(7)) % 3 - 1
    for q in range(11, 500):
        if len(labels) < 8:
            break
        if not p.isprime(q):
            continue
        for Q in F.idealprimedec(q):
            if Q[3] != 1 or any(
                F.nfeltval(v, Q) < 0 for v in f + [z for r in vectors for z in r]
            ):
                continue

            def red(z, Q=Q):
                return int(str(F.nfmodpr(z, Q)))

            vals = np.array([[red(x), red(y)] for x, y in vectors], dtype=np.int64)
            left, right = half @ vals[:7], half @ vals[7:]
            x, y = ((left[labels % 3**7] + right[labels // 3**7]) % q).T
            a, b, c, d, e = map(red, f)
            sq = np.zeros(q, dtype=bool)
            sq[np.arange(q) ** 2 % q] = True
            # Each term is below 500^5 and the sum fits in signed int64.
            labels = labels[
                sq[
                    (
                        a * x**4
                        + b * x**3 * y
                        + c * x * x * y * y
                        + d * x * y**3
                        + e * y**4
                    )
                    % q
                ]
            ]
    for label in labels:
        coeff = [int(label) // 3**j % 3 - 1 for j in range(14)]
        x, y = [
            sum(m * v for m, v in zip(coeff, col, strict=True)) for col in zip(*vectors)
        ]
        assert not F.nfeltissquare(evaluate(f, x, y)), (label, x, y)


def second(w, g, F, d, x0):
    rev = isinstance(w, str)
    h, K, A, e, embed, co, conj = cubic_data(g, d, rev)

    def decode(line):
        den, *poly = line
        return p.Mod(p.Polrev(poly) / den, g)

    zs = [embed(decode(m)) - e * embed(decode(k)) for m, k in CERTS[str(w)]]
    for z in zs:
        norm = z * conj(z) * conj(conj(z))
        assert norm and K.nfeltissquare(norm)
    ref = embed(x0) - e
    if w == "15-reverse":
        assert len(zs) == 2 and K.nfeltissquare(zs[0] * zs[1] * ref)
        base = [zs[0], ref]
    else:
        assert len(zs) == 3
        base = [zs[0], zs[1], ref]
    assert all(
        not K.nfeltissquare(prod(v for j, v in enumerate(base) if i >> j & 1))
        for i in range(1, 2 ** len(base))
    )
    check_local(F, K, g, h, A, d, e, embed, conj, zs, rev)
    a, b, c = (-6 * d, 5 * d**2, -(d**3)) if rev else (14 * d, 49 * d**2, 49 * d**3)
    I, J = a * a - 3 * b, 9 * a * b - 27 * c - 2 * a**3
    phi = -3 * e - embed(a)
    assert phi**3 - 3 * embed(I) * phi + embed(J) == 0
    fs, vs = zip(*[quartic(F, z, e, embed, co, I, J) for z in zs])
    H = [fisher(f, phi, I, embed) for f in fs]
    assert all(K.nfeltissquare(v[0] / z) for v, z in zip(H, zs, strict=True))
    if str(w) in DIRECTIONS:
        for f, rows in zip(fs, DIRECTIONS[str(w)], strict=True):
            search(F, f, rows, decode)
        print(w, len(fs), "covers,", 3**14 // 2, "ternary vectors each, no points")
    if w == "15-reverse":
        return
    m = sqrt_in(h, prod(v[0] for v in H))
    ga = [co(H[1][0] * H[2][0] * v / m) / 9 for v in H[0]]
    assert all(ga)
    # Cross-check the conic expression, including all three factors.
    ms = sqrt_in(h, prod(zs))
    ga2 = [co(v * vs[1][0] * vs[2][0] * ms) for v in vs[0]]
    ratio = ga[0] / ga2[0]
    assert all(ga[i] == ratio * ga2[i] for i in range(3))
    local_pairing(w, F, g, fs[0], ga, fs[1][0])


def replay():
    ctx.prec = 900
    p.set_real_precision(310)
    p.setrand(1)
    E = p.ellinit([0, 14, 0, 49, 49])
    for q, n, v in [(5, 7, 1), (19, 19, 2), (127, 120, 1)]:
        x, y = E.ellmul([-p(7) / 4, p(7) / 8], n)
        assert (x.valuation(q), y.valuation(q)) == (-2 * v, -3 * v)
    assert E.ellap(5) == -1 and E.ellap(19) == 1 and E.ellap(127) == 8
    assert set(DIRECTIONS) == {"15-reverse", "127", "127-reverse"}
    visited = []
    for m, w, j, c, g in fields():
        if m != 7 or w not in (15, 95, 127):
            continue
        visited.append(w)
        _, _, _, _, L, M, pairs = setup(m, w, j, c, g)
        F = p.bnfinit(g, 1)
        ix = 3 if w == 95 else 0
        u = list(dict.fromkeys(u for u, _ in pairs))[ix]
        assert u.norm() == 1
        a, b = SLOPES[w, ix]
        x0 = -7 * u * (a * a + w * b * b) / (L * a + M * b) ** 2
        assert F.nfeltissquare(direct(u, x0))
        if w != 127:
            rank_three(w, F, g, u, x0)
        else:
            split_reference(F, g, u, x0)
        if w != 15:
            second(w, g, F, u, x0)
        xr = u * w * w * (a * a + w * b * b) / (M * a - w * L * b) ** 2
        assert F.nfeltissquare(reverse(w * u, xr))
        second(f"{w}-reverse", g, F, w * u, xr)

    assert sorted(visited) == [15, 95, 127]


if __name__ == "__main__":
    assert __debug__
    replay()
