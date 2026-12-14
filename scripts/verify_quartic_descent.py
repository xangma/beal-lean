# /// script
# requires-python = ">=3.12"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Replay the two isogeny tests for each quintic trace curve."""

from math import gcd, isqrt
from pathlib import Path

from verify_quartic_power import fields, generator, p, setup, signature_rows

LEAN = Path(__file__).resolve().parents[1] / "lean/QuarticDescent.lean"
# A single additional dyadic point per side when required.
SAMPLES = {
    (7, 0): ((10, 123), (0, 133)),
    (31, 0): (None, (0, 133)),
    (71, 0): ((4, 385), (0, 21)),
    (71, 1): ((2, 21), (0, 385)),
    (111, 0): ((2, 465), (0, 245)),
}


# Rank, prime, disk count and point bound reported in the proof.
EXPECTED = {
    (7, 0): (3, 7, 2, 6),
    (31, 0): (4, 31, 4, 12),
    (71, 0): (3, 71, 0, 0),
    (71, 1): (3, 71, 4, 8),
    (111, 0): (3, 37, 2, 6),
}


def sieve(nf, w, u, columns, signs, over, two, c, sample):
    D = w * u
    a, b = c * D, 5 * D**2
    aa, bb = -2 * a, a**2 - 4 * b
    n = len(columns)
    # Keep the original test rows, dropping dependent tests.
    rows = []
    candidates = list(range(1 << n))

    def add(mask):
        keep = [i for i in candidates if (i & mask).bit_count() % 2 == 0]
        if len(keep) < len(candidates):
            rows.append(mask)
            candidates[:] = keep

    def test(Q, x):
        add(sum(1 << i for i, e in enumerate(columns) if nf.nfhilbert(e, x, Q) == -1))

    def point(Q, x):
        rhs = x * (x**2 + aa * x + bb)
        if rhs and nf.nfislocalpower(Q, rhs, 2):
            test(Q, x)
            return True
        return False

    for row in signs:
        if bool(row >> n) == (c == 5):
            add(row % (1 << n))
    for Q in over:
        test(Q, bb)
        if Q[2] == 1 and Q[0] != 5:
            for k in range(1, 5 * int(Q[0])):
                point(Q, k * D)
    test(two, bb)
    if sample:
        k, i = sample
        pi = columns[5]
        x = pi**k * sum(pi**z for z in range(i.bit_length()) if (i >> z) & 1)
        assert point(two, x)
    assert len(candidates) == 1 << (n - len(rows))
    return rows, len(candidates)


def norm_checks(pairs):
    # Only existence is needed. Verify the solution in the original field.
    x, y = p("x"), p("y")
    for g, u in pairs:
        ext = p.rnfisnorminit(g.subst(x, y), x**2 - 5, 1)
        v, rem = p.rnfisnorm(ext, u.lift().subst(x, y))
        assert rem == 1
        a, b = (p.Mod(v.lift().polcoef(i).lift().subst(y, x), g) for i in (0, 1))
        assert a**2 - 5 * b**2 == u


def replay():
    p.setrand(1)
    seen = []
    norms = []
    for m, w, j, c, g in fields():
        if m != 5 or (w, 0) not in SAMPLES:
            continue
        _, _, _, units, L, M, pairs = setup(m, w, j, c, g)
        nf = p.bnfinit(g, 1)
        assert nf.bnfcertify() == 1 and nf.bnf_get_no() == 1
        (two,) = nf.idealprimedec(2)
        primes = [q for q in range(3, w + 1, 2) if w % q == 0 and p.isprime(q)]
        over = [Q for q in primes + [5] for Q in nf.idealprimedec(q)]
        assert [int(Q[2]) for Q in over if Q[0] == 5] == [5]
        columns = (
            [p.Mod(p(-1), g)]
            + units
            + [generator(nf, two)]
            + [generator(nf, Q) for Q in over if Q[2] % 2]
        )
        assert len(columns) <= 9 and w * L**2 + M**2 == 4 * w
        for idx, u in enumerate(dict.fromkeys(u for u, _ in pairs)):
            assert u.norm() == 1 and len(nf.bnfisunit(u)) == 5
            seen.append((w, idx))
            norms.append((g, u))
            signs = [1 + 2 * z for z in signature_rows(g, columns[1:] + [u], 5)]
            assert len(signs) == 5
            sides = [
                sieve(nf, w, u, columns, signs, over, two, a, sample)
                for a, sample in zip((-10, 5), SAMPLES[w, idx], strict=True)
            ]
            (r, h), (s, k) = sides
            rank = (h * k).bit_length() - 3
            assert h * k == 2 ** (rank + 2)
            q = max(primes)
            qs = nf.idealprimedec(q)
            assert all(nf.nfeltval(L, Q) == 0 for Q in qs)
            local = all(nf.nfislocalpower(Q, 2 * L / u, 2) for Q in qs)
            discs = 2 ** (len(qs) - 1) if local else 0
            assert rank < 5 and q > (3 if rank <= 3 else 8) + 3
            cap = discs + (4 if rank <= 3 else 8) if local else 0
            assert (rank, q, discs, cap) == EXPECTED[w, idx]
            print(
                w,
                idx,
                "images <=",
                h,
                k,
                "rank <=",
                rank,
                "prime",
                q,
                "discs <=",
                discs,
                "points <=",
                cap,
            )
            yield f"""theorem check_w{w}u{idx} :
    sizes {len(columns)} {r} {s} = ({h}, {k}) := by
  decide +kernel
"""
    assert seen == list(SAMPLES) == list(EXPECTED)
    norm_checks(norms)


def centres():
    for m, w, j, _, _ in fields():
        if m != 5 or (w, 0) not in SAMPLES:
            continue
        q = max(q for q in range(3, w + 1, 2) if w % q == 0 and p.isprime(q))
        for d in range(1, 1 + isqrt(2 ** (j + 2) // w), 2):
            a = isqrt(2 ** (j + 2) - w * d * d)
            if a * a + w * d * d == 2 ** (j + 2):
                break
        else:
            raise AssertionError
        # numerator of lambda^k = ((a+d*s)^2/2^(j+2))^k
        c, b = 1, 0
        for _ in range(2 * pow(j, -1, 5)):
            c, b = c * a - w * b * d, b * a + c * d
        h = gcd(c, b)
        assert h & (h - 1) == 0
        if c < 0:
            h = -h
        c, b = c // h, b // h
        assert c > 0 and c % q
        inv = pow(5 * c, -1, q)
        z = 0
        for i in range(251):
            val = b * (1 - 10 * w * z**2 + 5 * w * w * z**4) + c * (
                5 * z - 10 * w * z**3 + w * w * z**5
            )
            assert val % q**i == 0
            z -= ((val // q**i * inv) % q) * q**i
            z %= q ** (i + 1)
        assert 0 <= z < q**251
        print("centre", w, q, c, b, z % q**3)
        yield f"""def centre{w} : ℕ :=
  {z}

theorem unique{w} (z : ZMod ({q}^251)) (hz : imag {w} {c} ({b}) z = 0) :
    z = centre{w} := by
  apply unique_centre (n := 251) hz
  · decide +kernel
  · decide +kernel
  · apply unit_product (a := 5) (b := {c})
    decide +kernel
"""


if __name__ == "__main__":
    assert __debug__
    block = "\n".join(replay())
    assert block in LEAN.read_text()
    assert "\n".join(centres()) in LEAN.read_text()
