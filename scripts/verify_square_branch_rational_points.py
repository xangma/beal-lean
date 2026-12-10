"""Certify D(Q) for y² = 27 − 2x⁶. Run with sage -python, optionally
supplying a local copy of the pinned Bianchi–Padurariu .sage file.
"""

from hashlib import sha256
from pathlib import Path
import ssl
import sys
from urllib.request import urlopen

import sage.all as sa
from sage.repl.preparse import preparse_file


REVISION = "209117b1647f1114e10abb99c720bf911eb10e6f"
DIGEST = "0ffc203aea0c27de5d55419931c406bad1f8590a82a5f0f9c64ea5dd5388220b"
URL = f"https://raw.githubusercontent.com/bianchifrancesca/QC_bielliptic/{REVISION}/qc_g2_bielliptic.sage"
REPRESENTATIVES = {1: (0, 2, 2), 2: (3, 5, 2), 4: (0, 4, 2)}


def check_height_series():
    if len(sys.argv) == 2:
        source = Path(sys.argv[1]).read_bytes()
    else:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
        with urlopen(URL, context=context, timeout=30) as response:
            source = response.read()
    assert sha256(source).hexdigest() == DIGEST
    source = source.decode()
    # Sage 10.9 already gives the true weighted-projective points at infinity.
    old = "        D.remove(Hp(0,1,0))"
    assert source.count(old) == 1
    source = source.replace(old, "        assert all(P[2] != 0 for P in D)")
    # Compute the authors' height series on every disk, then certify the roots
    # from its reduction. No p-adic root finder or rational recognition is used.
    assert source.count("    D = Dnew\n") == 1
    source = source.replace("    D = Dnew\n", "")
    marker = "        rho_list.append(rho)"
    assert source.count(marker) == 1
    source = source[:source.index(marker)] + (
        "        check_disk(P, xx, rho - Omega[0], alpha1, alpha2, m1, m2)\n"
    )
    disks, roots = set(), set()
    polynomials = sa.PolynomialRing(sa.GF(7), "t")
    t = polynomials.gen()

    def check_disk(point, x_series, series, alpha1, alpha2, m1, m2):
        x0, y0 = map(int, point[:2])
        assert (x0, y0) not in disks
        disks.add((x0, y0))
        length = series.prec()
        assert (length, m1, m2) == (22, 13, 7)
        assert x_series[0] == x0 and x_series[1] == 1
        assert all(x_series[j] == 0 for j in range(2, length))
        epsilon = min(alpha1.valuation(), alpha2.valuation(),
                      -2 * m1.valuation(7), -2 * m2.valuation(7))
        assert epsilon == -2
        # Proposition 3.12 and Lemma 3.13: every omitted coefficient is 0 mod 7^18.
        assert length - sa.ZZ(length).exact_log(7) - sa.ZZ(length-1).exact_log(7) + epsilon == 18
        coefficients = [series[j] for j in range(length)]
        finite_precision = 16 if x0 == 6 else 18
        assert all(c.valuation() >= 0 and c.precision_absolute() >= finite_precision
                   for c in coefficients)
        polynomial = polynomials([sa.ZZ(c) % 7 for c in coefficients])
        if x0 in REPRESENTATIVES:
            expected = polynomials(list(REPRESENTATIVES[x0]))
        else:
            expected = polynomials(list(REPRESENTATIVES[7-x0]))(-1-t)
        assert polynomial == expected
        simple_roots = [j for j in range(7) if polynomial(j) == 0]
        assert len(simple_roots) == 2 and all(polynomial.derivative()(j) for j in simple_roots)
        for j in simple_roots:
            x = x0 + 7*j
            lifts = [y for y in range(y0, 49, 7) if (y*y + 2*x**6 - 27) % 49 == 0]
            assert len(lifts) == 1
            roots.add((x, lifts[0]))

    namespace = dict(vars(sa), check_disk=check_disk)
    exec(compile(preparse_file(source), "qc_g2_bielliptic.sage", "exec"), namespace)
    x = sa.PolynomialRing(sa.QQ, "x").gen()
    namespace["quadratic_chabauty_bielliptic"](
        27-2*x**6, sa.ZZ(7), sa.ZZ(22), Omega=[sa.Qp(7, 22)(2).log()])
    assert disks == {(x, y) for x in range(1, 7) for y in (2, 5)}
    assert len(roots) == 24
    reduced = sorted((x, y) for x, y in roots if x % 7 in REPRESENTATIVES and y % 7 == 2)
    assert len(reduced) == 6
    print("12 disks, 24 simple zeros, 6 sign orbits. Reduced series:", REPRESENTATIVES)
    return reduced


def local_index_table(generator, period):
    """Affine multiples modulo 49 using exact rational elliptic arithmetic."""
    table = {}
    for i in range(1, period):
        point = i*generator
        if point[0].valuation(7) >= 0:
            key = tuple(int(c % 49) for c in point.xy())
            assert key not in table
            table[key] = i
    return table


def maps_mod(x, y, modulus):
    return ((-2*x*x % modulus, -2*y % modulus),
            (3*pow(x, -2, modulus) % modulus, y*pow(x, -3, modulus) % modulus))


def check_sieve(roots):
    e1, e2 = (sa.EllipticCurve(sa.QQ, [0, d]) for d in (108, -2))
    g1, g2 = e1(6, 18), e2(3, 5)
    for curve, generator, order, depth in ((e1, g1, 13, 1), (e2, g2, 7, 2)):
        reduction = curve.change_ring(sa.GF(7))
        assert reduction.cardinality() == reduction(generator).order() == order
        formal_point = order*generator
        assert (-formal_point[0]/formal_point[1]).valuation(7) == depth
    tables = (local_index_table(g1, 91), local_index_table(g2, 7))

    curves = [curve.change_ring(sa.GF(31)) for curve in (e1, e2)]
    logs = []
    for curve, generator in zip(curves, (g1, g2)):
        base = 4*curve(generator)
        assert curve.cardinality() == 28 and base.order() == 7
        logs.append({i*base: i for i in range(7)})
    assert all(not sa.GF(31)(a).is_square() for a in (27, -2))
    image = set()
    count = 0
    for x in range(1, 31):
        for y in range(31):
            if (y*y + 2*x**6 - 27) % 31 == 0:
                points = maps_mod(x, y, 31)
                image.add(tuple(log[4*curve(*point)] for curve, point, log in zip(curves, points, logs)))
                count += 1
    assert count == 24
    assert image == {((s*i) % 7, (t*j) % 7) for s in (-1, 1) for t in (-1, 1)
                     for i, j in ((1, 3), (2, 2), (3, 1))}
    survivors = []
    for x, y in roots:
        i, j = (table.get(point) for table, point in zip(tables, maps_mod(x, y, 49)))
        assert i is not None
        survives = j is not None and (i % 7, j % 7) in image
        print(f"(x,y) mod 49 = {(x,y)}, indices = {(i,j)}, survives = {survives}")
        if survives:
            survivors.append((x, y))
    assert survivors == [(1, 44)] and 44 == -5 % 49
    assert 5**4 + 6**3 == 29**2 and sa.ZZ(29).is_prime()
    print("The surviving simple zero is (1,-5); all four sign choices give companion 29.")


if __name__ == "__main__":
    print(sa.version(), "upstream", REVISION)
    check_sieve(check_height_series())
