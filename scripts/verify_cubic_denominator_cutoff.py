# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Short determinant certificates for dyadic denominator bands."""

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

from itertools import pairwise

from flint import acb, arb, ctx, fmpq, fmpz


def reduce_pair(x, y, bits):
    """Suggest a unimodular reduction using leading bits. Verified separately."""
    shift = max(0, max(x.bit_length(), y.bit_length()) - 2 * bits - 64)
    x, y = x >> shift, y >> shift
    if bits <= 192:
        a, b, c, d = 1, 0, 0, 1
        x, y = int(x), int(y)
        stop = max(abs(x), abs(y)) >> bits
        while y and abs(y) > stop:
            t, r = divmod(x, y)
            x, y = y, r
            a, b, c, d = c, d, a - t * c, b - t * d
        return a, b, c, d
    k = bits // 2
    a, b, c, d = reduce_pair(x, y, k)
    e, f, g, h = reduce_pair(a * x + b * y, c * x + d * y, bits - k)
    return e * a + f * c, e * b + f * d, g * a + h * c, g * b + h * d


def projections():
    t = arb(8388607).root(3)
    zeta = acb(-1, arb(3).sqrt()) / 2
    y0 = 1 / (1 + t).root(23)
    base = 1 / (1 + zeta * t).root(23)
    s, c = arb.sin_cos_pi_fmpq(fmpq(2, 23))
    step = acb(c, s)
    y = base
    for _ in range(23):
        # A1/A0 + A2/A0 by inverse Fourier transformation
        den = y0 + 2 * y.real
        assert abs(den) > fmpq(1, 2500)
        yield (
            (y0 + 2 * (zeta.conjugate() * y).real) / t
            + (y0 + 2 * (zeta * y).real) / (t * t)
        ) / den
        y *= step


BANDS = [(30, 180), (180, 1600), (1600, 15500), (15500, 145000)]
assert BANDS[0][0] == 30 and BANDS[-1][1] == 145000
assert all(a < b for a, b in BANDS)
assert all(b == c for (_, b), (c, _) in pairwise(BANDS))
assert 8000 * 2**30 < 10**13
assert (14 * 10**7) ** 2 * 2**23 < 2**78
assert 2**10 > 10**3 and 3 * (23 * (145000 - 1) // 10) > 10**6

ctx.prec = 302000
sizes = [[] for _ in BANDS]
for k, value in enumerate(projections()):
    # Only the proposal uses the midpoint. Test the residual on the full ball.
    v = value.mid().fmpq()
    for (lo, hi), lengths in zip(BANDS, sizes):
        a, b, c, d = reduce_pair(v.p, v.q, hi + hi // 30 + 64)
        a, b = fmpz(a), fmpz(b)
        assert abs(a * d - b * c) == 1
        assert 2**hi < abs(a) < 2 ** (21 * lo // 2 - 42), (k, lo, abs(a).bit_length())
        assert abs(a * value + b) < arb(2) ** (-hi - 2), (k, lo)
        lengths.append(abs(a).bit_length())

for band, lengths in zip(BANDS, sizes):
    assert len(lengths) == 23
    print(band, "23 certificates, multiplier bit lengths", min(lengths), max(lengths))
