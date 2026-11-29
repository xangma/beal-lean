"""Verify the joint size comparison and the 11-smooth square-summand exclusion."""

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


def proth_prime(k: int, m: int, witness: int) -> int:
    p = k * 2**m + 1
    if not (0 < k < 2**m and k % 2 and pow(witness, (p-1)//2, p) == p-1):
        raise ValueError("invalid Proth certificate")
    return p


def verify_joint_comparison() -> None:
    cofactor = 45034088543
    if any(cofactor % d == 0 for d in range(2, isqrt(cofactor) + 1)):
        raise ValueError("composite cofactor")
    a = cofactor * proth_prime(4113170499435313195605227187561, 104, 5)
    b = proth_prime(4216477888161921417073488404400766279158721, 144, 3)
    c = 2 * proth_prime(673, 520, 3)
    modulus = 2**32 * 3 * 5 * 7 * 11 * 13
    pairs = [(cofactor, a // cofactor), (a, b), (a, c), (b, c)]
    if any(gcd(x, y) != 1 for x, y in pairs):
        raise ValueError("bases fail squarefreeness or primitivity")
    if (pow(a, 11, modulus) + pow(b, 13, modulus) - pow(c, 5, modulus)) % modulus:
        raise ValueError("local control fails")
    bits = max(a, b, c).bit_length()
    scale = 2**40
    # U*d/log(2) < 4*6500*bits^3/scale, since log(2) < 1.
    margin = (4 * 6500 * bits**3 + scale - 1) // scale
    for x, k, n in [(a, 11, 5), (b, 13, 7)]:
        h = c**n
        if not h <= scale * (h - x**k) <= 2*h:
            raise ValueError("candidate share misses the certified interval")
        if x <= 2**(margin + 40*n) or margin >= n:
            raise ValueError("exponent comparison is inconclusive")
    print(f"Squarefree bases pass modulus {modulus}; denominators force 35 | u; "
          "both forced shares exceed one half.")


def verify_table(data: bytes) -> None:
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
    verify_joint_comparison()
    if args.table is None:
        with urlopen(TABLE, timeout=30) as response:
            verify_table(response.read())
    else:
        verify_table(args.table.read_bytes())
