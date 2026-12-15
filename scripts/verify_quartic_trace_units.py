# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4"]
# ///
"""Check explicit unit witnesses for QuarticTraceUnits.md, without a class group oracle."""

import json
import sys
from functools import cache
from math import isqrt
from pathlib import Path

from cypari2 import Pari

p = Pari()
p.allocatemem(256000000, silent=True)
DATA = Path(__file__).resolve().parents[1] / "data/quartic_trace_units.json"


def class_number(w):
    # Primitive reduced positive binary forms, discriminant -w fundamental.
    count = 0
    for a in range(1, isqrt(w // 3) + 1):
        for b in range(-a, a + 1):
            c, rem = divmod(b * b + w, 4 * a)
            if not rem and c >= a and (b >= 0 or (abs(b) < a < c)):
                count += 1
    return count


def trace_polynomial(m, j, a):
    c = (j + m - 1) // m
    x, z = p("x"), 2 ** (2 * c)
    f, g = p(2), x
    for _ in range(1, m):
        f, g = g, x * g - z * f
    g -= (a * a - 2 ** (j + 1)) * 2 ** (m * c - j)
    return c, g


def fields():
    for m in (5, 7, 11, 13, 17):
        for w in range(7, 64 if m == 17 else 128, 8):
            if any(w % (i * i) == 0 for i in range(2, isqrt(w) + 1)):
                continue
            j = class_number(w)
            if j % m == 0:
                continue
            for d in range(1, 1 + isqrt(2 ** (j + 2) // w), 2):
                a = isqrt(2 ** (j + 2) - d * d * w)
                if a * a + d * d * w == 2 ** (j + 2):
                    break
            else:
                raise AssertionError(w)
            c, g = trace_polynomial(m, j, a)
            yield m, w, j, c, g


def signature_rows(g, units, m):
    # Real approximations only suggest disjoint intervals. Certify by rational
    # sign changes for all m roots and Sturm counts for each unit polynomial.
    p.set_real_precision(70)
    scale = 2**160
    rows = []
    last = None
    for root in p.polrootsreal(g, precision=256):
        lo = (root * scale).floor() / scale
        hi = lo + p(1) / scale
        assert (last is None or last < lo) and g(lo) * g(hi) < 0
        last = hi
        row = 0
        for i, unit in enumerate(units):
            f = unit.lift()
            assert f(lo) and f(hi) and not p.polsturm(f, [lo, hi])
            if f(lo) < 0:
                row |= 1 << i
        rows.append(row)
    assert len(rows) == m
    return rows


def dyadic_root(nf, g, m, j, c, prime):
    # Start at a uniformizer, then Newton-lift the unit correction modulo 16.
    e = pow(-j, -1, m)
    pi = p.Mod(p("x"), g) ** e / 2 ** (((m * c - j) * e - 1) // m)
    assert nf.nfeltval(pi, prime) == 1
    for _ in range((2 * m).bit_length()):
        pi *= 1 - (pi**m / 2 - 1) / m
        coords = p.Mod(nf.nfalgtobasis(pi), 16)
        pi = nf.nfbasistoalg(p.Col([x.lift() for x in coords]))
        if nf.nfeltval(pi**m / 2 - 1, prime) > 2 * m:
            return pi
    raise AssertionError("insufficient dyadic precision")


def symbols(nf, units, value, prime):
    row = 0
    for i, unit in enumerate(units):
        symbol = nf.nfhilbert(value, unit, prime)
        assert symbol in (-1, 1)
        if symbol == -1:
            row |= 1 << i
    return row


def local_units(nf, pi, m, units):
    # The coordinates in powers of pi agree with those in powers of B
    # modulo B^(2m+1), where B^m = 2 in the dyadic field.
    matrix = p.Mat([nf.nfalgtobasis(pi**i) for i in range(m)])
    assert matrix.matdet() % 2
    inverse = p.Mod(matrix**-1, 8)
    return [
        p.Mod(p.Polrev((inverse * nf.nfalgtobasis(u)).lift()), p("x") ** m - 2)
        for u in units
    ]


def reduce_unit(u, m, pivots):
    for depth in range(1, 2 * m + 1):
        q, i = divmod(depth, m)
        if (int((u - 1).lift().polcoef(i)) >> q) & 1:
            if depth not in pivots:
                return depth, u
            u *= pivots[depth]
    return None, u


@cache
def norm_pivots(m, z):
    # For alpha^2 + a alpha + b = 0 the norm of 1 + y alpha
    # is 1 - ay + by^2. Exhibit an index-two group of norms.
    x = p("x")
    B = p.Mod(x, x**m - 2)
    if z == 4:
        a, b = 2 + B, B
    else:
        assert z in (2, 6)
        a, b = B ** ((m + 3) // 2), (-B if z == 2 else B)
    pivots = {}
    for i in range(2 * m + 1):
        y = B**i
        for norm in (1 - a * y + b * y**2, (1 + B * y) ** 2):
            depth, reduced = reduce_unit(norm, m, pivots)
            if depth is not None:
                pivots[depth] = reduced
    assert len(pivots) == 2 * m - 1
    return pivots


def dyadic_symbols(m, z, local):
    if z == 0:
        return 0
    pivots = norm_pivots(m, z)
    return sum(
        1 << i for i, u in enumerate(local) if reduce_unit(u, m, pivots)[0] is not None
    )


def check(m, w, j, c, g, certificates):
    assert g.polisirreducible()
    nf = p.nfinit(g)
    units = [p.Mod(p.Pol(row[1:]) / row[0], g) for row in certificates]
    for u in units:
        f = u.charpoly()
        assert f.Vec().denominator() == 1 and abs(f(0)) == 1
    rows = signature_rows(g, units, m)
    indices = sorted(
        range(m), key=lambda i: min(4 * i + 1, 4 * m - 4 * i - 1), reverse=True
    )
    real = []
    for shift in range(m):
        row = 0
        for i, signs in zip(indices, rows):
            if m < 4 * ((pow(j, -1, m) * i + shift) % m) < 3 * m:
                row ^= signs
        real.append(row)

    (dyad,) = nf.idealprimedec(2)
    assert (dyad[2], dyad[3]) == (m, 1)
    pi = dyadic_root(nf, g, m, j, c, dyad)
    local = local_units(nf, pi, m, units)
    odd = [0]
    primes = nf.idealprimedec(m)
    if w % m and sorted((int(q[2]), int(q[3])) for q in primes) == [(1, 1), (m - 1, 1)]:
        row = 0
        for q in primes:
            uniformizer = nf.nfbasistoalg(q[1])
            assert nf.nfeltval(uniformizer, q) == 1
            row ^= symbols(nf, units, uniformizer, q)
        odd.append(row)
    survivors = []
    for z in (0, 2, 4, 6):
        dyadic = dyadic_symbols(m, z, local)
        if "--pari-check" in sys.argv:
            assert dyadic == symbols(nf, units, 1 + z / pi**2, dyad)
        for div, correction in enumerate(odd):
            for shift, row in enumerate(real):
                if row == dyadic ^ correction:
                    survivors.append((z, div, shift))
    return len(real) * 4 * len(odd), survivors


def main():
    data = json.loads(DATA.read_text())
    # Complete list of surviving Z mod 8 sets, including the three
    # relaxed controls 1+31=2^5, 1+127=2^7 and 3^4+47=2^7.
    expected = {
        5: {
            7: {2},
            15: {0, 2},
            31: {2},
            55: {0, 6},
            71: {2},
            87: {0, 6},
            95: {0, 4},
            111: {4},
        },
        7: {7: {6}, 15: {4}, 47: {2}, 79: {2}, 87: {2}, 95: {0, 6}, 119: {6}, 127: {2}},
    }
    total = excluded = patterns = remaining = unit_count = 0
    for m, w, j, c, g in fields():
        units = data.pop(f"{m}-{w}")
        tested, survivors = check(m, w, j, c, g, units)
        assert {s[0] for s in survivors} == expected.get(m, {}).get(w, set())
        if survivors:
            print(m, w, tested, survivors, flush=True)
        total += 1
        excluded += not survivors
        patterns += tested
        remaining += len(survivors)
        unit_count += len(units)
    assert not data
    assert (total, excluded, patterns, remaining, unit_count) == (61, 45, 2696, 21, 566)
    print(
        f"{excluded}/{total} fields excluded using {unit_count} units, "
        f"{remaining}/{patterns} local patterns remain"
    )


if __name__ == "__main__":
    main()
