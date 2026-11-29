"""Check the 11-smooth square-summand exclusion against Bennett–Siksek's table."""

import argparse
import hashlib
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import re
from urllib.request import urlopen


TABLE = (
    "https://raw.githubusercontent.com/samirsiksek/lebnag/"
    "e8b1dab1f30487b0c38eee94b297bd88c821924f/lebesgue_nagell_solutions.txt"
)
SHA256 = "20be2359ca6f16965b2e3b61fe944d0efd9efee67d26a72cb7586bf31a93a822"
COUNTS = {3: 755, 4: 385, 5: 11, 6: 51, 7: 5, 8: 17, 9: 1, 10: 4,
          12: 4, 13: 1, 14: 4, 15: 1, 26: 1}
# For each x remaining after the gap test, a prime of multiplicity one in x.
WITNESSES = {7: 7, 10: 2, 13: 13, 46: 2, 2681: 7, 3419: 13, 9324: 7,
             36599: 36599, 39151: 17, 57707: 13, 1549034: 2}


def verify(data: bytes) -> None:
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("table digest does not match the pinned release")
    rows = re.findall(r"^\s*\[\s*(\d+(?:,\s*\d+){7})\s*\]", data.decode(), re.M)
    triples = set()
    survivors = []
    for row in rows:
        n, x, y, *valuations = map(int, row.split(","))
        gap = prod(p**v for p, v in zip((2, 3, 5, 7, 11), valuations))
        if min(x, y) < 1 or n < 3 or gcd(x, y) != 1 or x*x + gap != y**n:
            raise ValueError(f"invalid equation in row {row}")
        triples.add((n, x, y))
        if gcd(*valuations) >= 3:
            survivors.append(x)
            p = WITNESSES[x]
            if p < 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                raise ValueError(f"nonprime witness {p}")
            if x % p or x % (p*p) == 0:
                raise ValueError(f"{p} does not have multiplicity one in {x}")
    if len(rows) != 1240 or Counter(n for n, _, _ in triples) != COUNTS:
        raise ValueError("distinct triples do not exhaust Theorem 2 by exponent")
    if len(survivors) != 12 or set(survivors) != set(WITNESSES):
        raise ValueError("unexpected list of roots after the gap test")
    print("1240 distinct triples verified; 12 power gaps; "
          "every remaining square root has a prime of multiplicity one.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", nargs="?", type=Path, help="offline copy of the pinned table")
    args = parser.parse_args()
    if args.table is None:
        with urlopen(TABLE, timeout=30) as response:
            verify(response.read())
    else:
        verify(args.table.read_bytes())
