"""Check the two Nitaj doublings and, optionally, de Smit's archived quality table."""

import argparse
import hashlib
from fractions import Fraction
from html import unescape
from math import gcd, isqrt, prod
from pathlib import Path

from verify_full_support import prime_support


# Complete factorizations of |b+c|, |a+c| and |a-b| at successive inputs.
FACTORS = (
    ((2, 5, 7, 17, 307, 2179), (53, 107, 270217), (2267, 324811)),
    ((2, 11, 37, 83, 349, 11087, 20742949, 34909129, 1258641829),
     (10669213, 91216755503, 710409209429289493),
     (3889, 1053004213, 10991151037, 10066971028897)),
)
TABLE_HASH = "71c1e8057c32f46ead771392c7fd73c0bd10eeec91c33e5f57a809f6dc68b619"


def certify_prime(p):
    """Produce a unit of order p-1, using exact trial factors of p-1."""
    if p == 2:
        return
    divisors = prime_support(p - 1)
    for g in range(2, min(p, 128)):
        if pow(g, p - 1, p) == 1 and all(
            pow(g, (p - 1) // q, p) != 1 for q in divisors
        ):
            return
    raise ValueError(f"No full-order primality witness for {p}")


def add_points(p, q):
    """Chord or tangent on y²=x³−34992 for the nontorsion multiples used here."""
    x, y = p
    u, v = q
    slope = 3*x*x / (2*y) if p == q else (v-y) / (u-x)
    result_x = slope*slope - x-u
    return result_x, slope*(x-result_x) - y


def good_denominator(point):
    denominator = point[0].denominator
    d = isqrt(denominator)
    assert d*d == denominator
    while (common := gcd(d, 6)) > 1:
        d //= common
    return d


def verify_doublings():
    u, v, w = 919, -271, 438
    seed = Fraction(108*w, u+v), Fraction(324*(u-v), u+v)
    assert seed == (73, 595) and seed[1]**2 == seed[0]**3 - 34992
    multiple = add_points(seed, add_points(seed, seed))
    support = {2, 3, 73, 271, 919}
    for p in support:
        certify_prime(p)
    for stage, row in enumerate(FACTORS, 1):
        a, b, c = 9*w**3, -v**3, u**3
        forms = (b+c, -(a+c), a-b)
        assert a+b == c and all(prod(fs) == abs(f) for fs, f in zip(row, forms))
        factors = [p for fs in row for p in fs]
        for p in factors:
            certify_prime(p)
        assert len(factors) == len(set(factors)) and support.intersection(factors) == {2}
        old_height = max(abs(a), abs(b), abs(c))
        old_radical = prod(support)
        w, v, u = w*forms[0], v*forms[1], u*forms[2]
        coords = sorted((abs(9*w**3), abs(v**3), abs(u**3)))
        x, y, height = coords
        assert 9*w**3-v**3 == u**3 and x+y == height and gcd(x, y) == 1
        support.update(factors)
        radical = prod(support)
        assert radical == old_radical * prod(factors) // 2
        xyz = x*y*height
        assert xyz % radical**3 == 0
        for p in support:
            while xyz % p == 0:
                xyz //= p
        assert xyz == 1
        assert 9*w**3 % 3**6 != 0 and 9*w**3 % 3**5 == 0
        assert w % 73 == 0 and w % 73**2 != 0
        assert height >= 2**80 and height**6 <= 2**96 * radical**7
        simple = prod(factors) // 2
        assert height >= old_height**4 and 2**192 * simple**7 >= old_height**13
        doubled = add_points(multiple, multiple)
        assert good_denominator(doubled) == good_denominator(multiple) * simple
        multiple = doubled
        margin = (2**96 * radical**7 // height**6).bit_length() - 1
        assert (height.bit_length(), radical.bit_length(), margin) == (
            (119, 116, 193) if stage == 1 else (474, 470, 541)
        )
        print(f"Doubling {stage}: H has {height.bit_length()} bits, R has "
              f"{radical.bit_length()} bits, 2^{margin} <= 2^96 R^7 / H^6 < 2^{margin+1}.")


def table_factorization(cell):
    """Read the factors in the archived HTML, with zero for its one 'BIG' entry."""
    text = unescape(cell.replace("<sup>", "^").replace("</sup>", " "))
    factors = []
    for token in text.replace("\u200b", " ").replace("·", " ").split():
        p, _, exponent = token.partition("^")
        factors.append((0 if p == "BIG" else int(p), int(exponent or 1)))
    return factors


def verify_table(path):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == TABLE_HASH
    rows = above = 0
    for line in data.decode("ascii").splitlines():
        marker = '<td class="abcnum">'
        if not line.startswith("<tr>") or line.count(marker) < 3:
            continue
        cells = [table_factorization(cell) for cell in line.split(marker)[-3:]]
        a, b, c = (prod(p**v for p, v in factors) for factors in cells)
        a, b, c = a or c-b, b or c-a, c or a+b
        assert 0 < a <= b and a+b == c and gcd(a, b) == 1
        rows += 1
        if c >= 2**80:
            above += 1
            assert any(
                1 < p <= 10**7 and n % p == 0 and n % p**3 != 0 and prime_support(p) == {p}
                for n, factors in zip((a, b, c), cells) for p, _ in factors
            )
    assert (rows, above) == (241, 21)
    print(f"All {above} of the {rows} archived triples above the cutoff fail the multiplicity test.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quality-table", type=Path, help="path to the archived abc-quality.html")
    args = parser.parse_args()
    verify_doublings()
    if args.quality_table:
        verify_table(args.quality_table)
