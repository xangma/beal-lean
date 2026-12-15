# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4","numpy==2.5.5","python-flint==0.9.0"]
# ///
"""Full 2-descent for the two elliptic quotients in QuarticSeptic.md."""

from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq
from verify_quartic_power import fields, generator, p, setup

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticSeptic.lean"
SLOPES = {
    (15, 0): (7, 1),
    (47, 0): (9, -1),
    (79, 0): (7, -1),
    (95, 0): (1, 0),
    (95, 3): (1, 1),
    (127, 0): (1, -1),
}
EXTRA = {
    (15, 0): ([8113, 20561], [30513, 30949]),
    (95, 0): ([32533, 6709], [6753, 18837]),
}


def bits(seq):
    return sum((int(t) % 2) << i for i, t in enumerate(seq))


def elim(y, base):
    for a in base:
        y = min(y, y ^ a)
    return y


def eliminate(lst):
    out = []
    for i, y in enumerate(lst):
        y = elim(y, out)
        if y:
            out.append(y)
            yield i, y


def basis(lst):
    return [y for _, y in eliminate(lst)]


def transpose(cols, n):
    return [bits(z >> j for z in cols) for j in range(n)]


def roots(g):
    # Bracket all roots by exact signs. Approximate roots just suggest the intervals.
    scale = 2**640
    out = []
    for z in p.polrootsreal(g, precision=900):
        n = int((z * scale).floor())
        assert g(p(n) / scale) * g(p(n + 1) / scale) < 0
        x = arb(n, 1) / scale
        assert not out or out[-1] < x
        out.append(x)
    assert len(out) == int(g.poldegree())
    return out


def values(z, xs):
    coeffs = [
        arb(fmpq(int(c.numerator()), int(c.denominator()))) for c in z.lift().Vec()
    ]

    def evaluate(x):
        v = arb(0)
        for c in coeffs:
            v = v * x + c
        return v

    return [evaluate(x) for x in xs]


def regulator(units, xs):
    assert len(units) == len(xs) - 1
    return abs(
        arb_mat([[abs(a).log() for a in values(z, xs[:-1])] for z in units]).det()
    )


def signs(z, xs):
    v = values(z, xs)
    assert all(abs(a) > 0 for a in v)
    return bits(a < 0 for a in v)


def certify(K, F, B, h, g, cubic, xs, bid, class_no=1):
    # K.bnf_get_fu supplies candidates only. Prove their index odd, then
    # compare a rigorously enclosed regulator with the smaller fields.
    D = int(p.nfdisc(h))
    assert D == int(p.nfdisc(g)) ** 3 * int(p.nfdisc(cubic))
    assert (
        F.bnfcertify() == B.bnfcertify() == 1
        and B.bnf_get_no() == 1
        and F.bnf_get_no() == class_no
        and class_no % 2 == 1
    )
    units = list(K.bnf_get_fu())
    assert all(
        abs(z.norm()) == 1 and K.nfalgtobasis(z).denominator() == 1 for z in units
    )
    test = [p.Mod(-1, h)] + units
    masks = [signs(z, xs) + (bits(K.ideallog(z, bid)) << 21) for z in test]
    for q in [3, 5, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        if len(basis(masks)) == 21:
            break
        for Q in K.idealprimedec(q):
            masks = [
                2 * m + int(K.nfhilbert(z, K.nfbasistoalg(Q[1]), Q) == -1)
                for z, m in zip(test, masks, strict=True)
            ]
    assert len(basis(masks)) == 21
    ratio = regulator(units, xs) / (
        regulator(list(B.bnf_get_fu()), roots(cubic))
        * regulator(list(F.bnf_get_fu()), roots(g)) ** 3
    )
    # The exact ratio is I h_F^3 / h_K. This proves h_K = I h_F.
    assert abs(ratio - class_no**2) * D * 2**21 < 1
    return units


def local_two(F, T, pi, d, rhs, rev, extra, embed, e, dy):
    # Obtain points near x=0 by Newton iteration and verify each local square.
    samples = []
    for i in range(1, 8):
        y = 1 + pi**i
        x = d * 0
        for _ in range(4):
            x += (y * y - rhs(x)) / (
                3 * x * x + (-12 if rev else 28) * d * x + (5 if rev else 49) * d * d
            )
            x = F.nfbasistoalg(p.Col([a.lift() for a in p.Mod(F.nfalgtobasis(x), 8)]))
        samples.append(x)
    for v in extra:
        samples.append(sum(pi**j for j in range(15) if v >> j & 1))
    assert all(rhs(x) and F.nfislocalpower(T, rhs(x), 2) for x in samples)
    db = basis([dy(embed(x) - e) for x in samples])
    assert len(db) == 7
    return db


def split_rows(K, F, embed, conj, split, e, cols):
    # All three embeddings into a single completion, with common uniformizer.
    Q = split[0]
    q = int(Q[0])
    (P,) = [P for P in F.idealprimedec(q) if P[2] == Q[2]]
    pp = embed(generator(F, P))
    assert len(split) == 3 and all(K.nfeltval(pp, U) == 1 for U in split)

    def odd(z):
        r = int(K.nfeltval(z, Q))
        return (r % 2) + 2 * int(K.nfhilbert(z / pp**r, pp, Q) == -1)

    def parts(z):
        return [z, conj(z), conj(conj(z))]

    oc = [sum(odd(t) << (2 * i) for i, t in enumerate(parts(z))) for z in cols]
    ob = []
    es = parts(e)
    for i in range(3):
        vec = [odd(es[i] - t) if i != j else 0 for j, t in enumerate(es)]
        vec[i] = vec[(i + 1) % 3] ^ vec[(i + 2) % 3]
        ob.append(sum(a << (2 * j) for j, a in enumerate(vec)))
    ob = basis(ob)
    assert len(ob) == 2
    return transpose([elim(z, ob) for z in oc], 6)


def real_rows(xs, A, e, cols, g):
    # Match each triple to its septic root by interval overlap.
    es = values(e, xs)
    vs = values(A, xs)
    ss = transpose([signs(z, xs) for z in cols], 21)
    rows = []
    for a in roots(g):
        ids = [i for i, v in enumerate(vs) if v.overlaps(a)]
        i, j, k = sorted(ids, key=lambda i: es[i])
        assert es[i] < es[j] < es[k]
        rows.append(ss[j] ^ ss[k])
    return rows


def unit_columns(g, F, cubic, B, pi, class_no=1):
    h, A, b, k = p.polcompositum(g, cubic, 1)[0]
    assert h.poldegree() == 21 and h.polisirreducible() and g(A) == cubic(b) == 0
    assert b + k * A == p.Mod(p("x"), h)
    sig = b * b - 2 + k * A

    def embed(z):
        return z.lift().subst("x", A)

    def conj(z):
        return z.lift().subst("x", sig)

    def proj(z):
        return z * conj(z)

    assert conj(A) == A and conj(b) == b * b - 2 and conj(conj(conj(b))) == b
    K = p.bnfinit(h, 1)
    (Q2,) = K.idealprimedec(2)
    ipi = embed(pi)
    assert (Q2[2], Q2[3]) == (7, 3)
    bid = K.idealstar(8, 1, 2)
    assert list(bid.bid_get_cyc()) == [2] * 22
    xs = roots(h)
    units = certify(K, F, B, h, g, cubic, xs, bid, class_no)

    def dy(z):
        r = int(K.nfeltval(z, Q2))
        assert r % 2 == 0
        return bits(K.ideallog(z / ipi**r, bid))

    candidates = list(map(proj, units))
    masks = [signs(z, xs) + (dy(z) << 21) for z in candidates]
    for q in [3, 5, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        if len(basis(masks)) == 14:
            break
        for Q in K.idealprimedec(q):
            masks = [
                2 * m + int(K.nfhilbert(z, K.nfbasistoalg(Q[1]), Q) == -1)
                for z, m in zip(candidates, masks, strict=True)
            ]
    cols0 = [candidates[i] for i, _ in eliminate(masks)]
    assert len(cols0) == 14
    return K, A, b, embed, conj, proj, xs, dy, cols0


def run(w, g, F, qs, L, M, us, cubic, B):
    (T,) = F.idealprimedec(2)
    pi = generator(F, T)
    K, A, b, embed, conj, proj, xs, dy, cols0 = unit_columns(g, F, cubic, B, pi)
    assert len(us) == (4 if w == 95 else 1)
    for ix, u in enumerate(us):
        assert u.norm() == (49 if w == 95 and ix < 2 else 1)
        if not all(
            F.nfislocalpower(Q, 2 * L / u, 2) for q in qs for Q in F.idealprimedec(q)
        ):
            continue
        assert u.norm() in (1, 49) and F.nfalgtobasis(u).denominator() == 1
        a, c = SLOPES[w, ix]
        t = L * a + M * c
        assert F.nfeltissquare(t * t.norm() / u)
        for rev in [False, True]:
            split = []
            for q in [7] + (qs if rev else []):
                for P in F.idealprimedec(q):
                    if q != 7 and P[2] % 2 == 0:
                        continue
                    above = [
                        Q
                        for Q in K.idealprimedec(q)
                        if K.nfeltval(embed(generator(F, P)), Q) > 0
                    ]
                    if len(above) > 1:
                        assert len(above) == 3 and not split
                        split = above
            cols = cols0.copy()
            if split:
                for Q in split[:2]:
                    z = generator(K, Q)
                    assert K.nfalgtobasis(z).denominator() == 1
                    cols.append(proj(z))
                assert (
                    len(
                        basis(
                            [bits(K.nfeltval(z, Q) for Q in split) for z in cols[-2:]]
                        )
                    )
                    == 2
                )
            d = u * (w if rev else 1)
            e = embed(d) * (1 / (2 + b) if rev else -7 / (2 - b))

            def rhs(x, d=d, rev=rev):
                return (
                    x**3 - 6 * d * x * x + 5 * d * d * x - d**3
                    if rev
                    else x**3 + 14 * d * x * x + 49 * d * d * x + 49 * d**3
                )

            X = (
                u * w * w * (a * a + w * c * c) / (M * a - w * L * c) ** 2
                if rev
                else -7 * u * (a * a + w * c * c) / t**2
            )
            assert (
                rhs(X) and F.nfeltissquare(rhs(X)) and not K.nfeltissquare(embed(X) - e)
            )
            rows = real_rows(xs, A, e, cols, g)
            extra = EXTRA.get((w, ix), ([], []))[rev]
            db = local_two(F, T, pi, d, rhs, rev, extra, embed, e, dy)
            rows += transpose([elim(dy(z), db) for z in cols], 22)
            if split:
                rows += split_rows(K, F, embed, conj, split, e, cols)
            n = len(cols)
            rank = len(basis(rows))
            matrix = p.Mat(
                [p.Col(col) for col in [[(z >> j) & 1 for z in rows] for j in range(n)]]
            )
            assert p.Mod(matrix, 2).matrank() == rank
            print(
                w,
                ix,
                "reverse" if rev else "direct",
                n,
                len(basis(rows[:7])),
                len(basis(rows[:29])),
                rank,
                "Selmer",
                n - rank,
                flush=True,
            )
            yield f"""theorem descent{w}_{ix}_{int(rev)} : dimension {n}
    {rows} = {n - rank} := by decide +kernel"""


def central_orders():
    curve = p.ellinit([0, 14, 0, 49, 49])
    point = [-p(7) / 4, p(7) / 8]
    assert curve.ellisoncurve(point)
    for q, n, v in [(47, 43, 1), (79, 79, 1), (19, 19, 2)]:
        X, Y = curve.ellmul(point, n)
        assert (X.valuation(q), Y.valuation(q)) == (-2 * v, -3 * v)
        print("simple place", q, "multiple", n, "parameter order", v)


def replay():
    ctx.prec = 900
    p.set_real_precision(310)
    p.setrand(1)
    cubic = p("x^3+x^2-2*x-1")
    B = p.bnfinit(cubic, 1)
    for m, w, j, c, g in fields():
        if m != 7 or w not in (15, 47, 79, 95, 127):
            continue
        _, _, _, _, L, M, pairs = setup(m, w, j, c, g)
        F = p.bnfinit(g, 1)
        qs = list(map(int, p.factor(w)[0]))
        yield from run(
            w, g, F, qs, L, M, list(dict.fromkeys(u for u, _ in pairs)), cubic, B
        )


if __name__ == "__main__":
    assert __debug__
    central_orders()
    tests = list(replay())
    assert len(tests) == 12
    assert "\n\n".join(tests) in LEAN.read_text()
