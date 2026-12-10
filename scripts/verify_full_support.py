"""Filter von Känel and Matschke's two complete rational S-unit tables.

Run with Python 3. An optional directory supplies the original text files offline.
"""

import argparse
import hashlib
import math
import re
from itertools import combinations_with_replacement
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve


SOURCE = (
    "https://raw.githubusercontent.com/bmatschke/solving-classical-diophantine-equations/"
    "97034f286c52b8e64f82bf00816a561aa01e26cd/s-unit-equation/"
)
LIMIT = 10**7
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
SMOOTH_NAME = "solutions_" + "_".join(map(str, PRIMES)) + ".txt"
TABLES = (
    ("solutions_uptoRadical_10000000.txt", 432408,
     "c28a87a2015c987d6665647117094cab4e9072a7d23301c5d89f892d3d2b2fb3"),
    (SMOOTH_NAME, 1663449,
     "80f3cd4e2535285f9a5c5811d9646b60523f7caef6fb0506202af761a743da98"),
)
ROW = re.compile(rb"(\d+): (\d+) \+ (\d+) = (\d+) \([\d.]+\)")


def prime_support(n):
    """Trial division for the small factors in the published examples."""
    primes = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            primes.add(d)
            n //= d
        d += 1
    if n > 1:
        primes.add(n)
    return primes


def verify_height_inputs():
    # A largest exponent of at least 105 gives sum <= 2/3 + 1/105.
    reduced = [n for n in range(3, 105) if n == 4 or prime_support(n) == {n}]
    above = {
        (r, s, u) for r, s, u in combinations_with_replacement(reduced, 3)
        if 105 * (s * u + r * u + r * s) > 71 * r * s * u
    }
    known = {(3, 3, n) for n in reduced}
    known.update({(3, 4, 4), (3, 4, 5), (3, 4, 7), (3, 5, 5), (4, 4, 4), (4, 4, 5)})
    if above != known:
        raise ValueError("The small-signature list does not exhaust the reciprocal bound")

    # In each of Sikora's ten equalities, n² has a prime valuation exactly two.
    for n, p in ((3, 3), (7, 7), (13, 13), (71, 71), (122, 2),
                 (1549034, 2), (2213459, 479), (15312283, 7),
                 (21063928, 79), (30042907, 109)):
        if prime_support(p) != {p} or n % p or n % (p * p) == 0:
            raise ValueError(f"Incorrect multiplicity witness for {n}²")

    # Rubin's triple meets all four necessary height and support conditions.
    x = 5**22 * 79 * 45949
    y = 3**2 * 13**18 * 61**3
    h = 2**23 * 17**4 * 251**2 * 1733**3
    primes = (2, 3, 5, 13, 17, 61, 79, 251, 1733, 45949)
    r = math.prod(primes)
    if not all(prime_support(p) == {p} for p in primes):
        raise ValueError("Incorrect prime support for Rubin's triple")
    if not (x + y == h and math.gcd(x, y) == 1 and h >= 2**80
            and r > LIMIT and max(primes) >= 59 and r**105 < h**71
            and h**6 > 2**96 * r**7 and x % 79**2 != 0):
        raise ValueError("Rubin's triple fails its exact checks")

    # Cohn's doubling applied to Nitaj's primitive cube-full triple.
    a, b, c = 2**3 * 3**5 * 73**3, 271**3, 919**3
    u, v = 271 * (a + c), 919 * (a - b)
    h = a * (b + c)**3
    support = {2, 3, 73, 271, 919}
    for n in (a + c, a - b, b + c):
        support.update(prime_support(n))
    r = math.prod(support)
    if not (a + b == c and u**3 + v**3 == h and math.gcd(u, v) == 1
            and h >= 2**80 and h**6 <= 2**96 * r**7
            and h % 2**7 == 2**6 and h % 3**5 == 0 and h % 3**6 != 0):
        raise ValueError("The doubled cube-full triple fails its exact checks")
    print(f"Verified {len(above)} small signatures, ten square-term witnesses and both height comparisons.")


def verify_three_power_inputs():
    # The even power occurs as a summand and then as the largest term.
    for a, m, b, n, k in ((17, 3, 71, 2, 7), (7, 3, 13, 2, 9)):
        alpha = a if a % 4 == 1 else -a
        beta = b if b % 4 == 1 else -b
        if abs(alpha**m - beta**n) != 2**k:
            raise ValueError("Signed odd powers do not recover the even term")

    # Three actual powers satisfying the fixed congruence, with a positive gap.
    a, b, q = 384736270591, 488487679, 769
    if not all(prime_support(p) == {p} for p in (a, b, q)):
        raise ValueError("Incorrect prime in the (3,4,11) example")
    h = (2 * q)**11
    r = 2 * q * a * b
    gap = h - a**3 - b**4
    if not (len({a, b, q}) == 3 and a % 12 == b % 12 == 7
            and gap % 3840 == 0 and 0 < 10000 * gap < h
            and gap % q**11 != 0 and h >= 2**80 and r > LIMIT
            and r**105 < h**71 and h**6 > 2**96 * r**7):
        raise ValueError("The (3,4,11) example fails its exact checks")
    # A (3,4,17) instance meets the full 2-part and the first power of q.
    factors_a = (5, 89, 229, 7621, 10453, 12967, 9540907249)
    factors_b = (19, 23, 29, 25247, 45161, 12322823)
    q = 30319
    factors = factors_a + factors_b + (2, q)
    a, b = math.prod(factors_a), math.prod(factors_b)
    h = (2 * q)**17
    xy = a**3 + b**4
    if not (len(set(factors)) == len(factors)
            and all(prime_support(p) == {p} for p in factors)
            and 0 < 250 * (h - xy) < h and (h - xy) % 84 == 0
            and math.gcd(xy, h) == 2**17 * q and xy % 2**18 == 2**17):
        raise ValueError("The growing-prime example fails its exact checks")

    # One lower residue fails to lift; the square-modulus boundary has one lift.
    for r, s, u, c, z, wanted_a, wanted_b, wanted_det, lifts in (
        (3, 4, 11, 5, 284, 289, 54, 304, []),
        (3, 7, 2, 71, 49, 17, 2, 0, [1256]),
    ):
        m, n = c**((u + 1) // 2), c**(u // 2)
        a, b = -z**s % m, z**r % m
        ea, eb = (z**s + a) // m, (z**r - b) // m
        determinant = (r * z**(r - 1) * ea - s * z**(s - 1) * eb) % n
        unit_factor = pow(z, (r - 1) * (s - 1), n)
        if not ((a, b, determinant) == (wanted_a, wanted_b, wanted_det)
                and max(a**r, b**s) < m * n
                and (a**r + b**s) % (m * n) == m * (unit_factor * determinant % n)):
            raise ValueError("Incorrect full-modulus lifting invariant")
        actual = [y for y in range(z, m * n, m)
                  if -pow(y, s, m * n) % (m * n) == a and pow(y, r, m * n) == b]
        if actual != lifts:
            raise ValueError("The full-modulus lifts differ from the certificate")
    # A cubical modulus with two noninvertible derivatives and coprime bases.
    first = {t for t in range(6) if -pow(5 + 36 * t, 4, 216) % 216 == 23}
    second = {t for t in range(6) if pow(5 + 36 * t, 3, 216) == 17}
    if first != {0, 3} or second != {1, 3, 5} or min(23**3, 17**4) <= 216:
        raise ValueError("Incorrect lift at the composite cube")
    print("Verified both signed-power placements, both near equalities and all three full-modulus lift tests.")


def verify(directory, download):
    squarefree = bytearray(b"\x01") * (LIMIT + 1)
    for d in range(2, math.isqrt(LIMIT) + 1):
        square = d * d
        squarefree[square::square] = bytes(LIMIT // square)

    primorial = math.prod(PRIMES)
    overlap = 0
    for name, count, expected_hash in TABLES:
        path = directory / name
        if download:
            urlretrieve(SOURCE + name, path)
        small_support = name == SMOOTH_NAME
        digest = hashlib.sha256()
        previous = (0, 0, 0)
        seen = 0
        with path.open("rb") as source:
            for line in source:
                digest.update(line)
                if line.startswith(b"#"):
                    continue
                match = ROW.fullmatch(line.rstrip())
                if not match:
                    raise ValueError(f"Malformed row in {name} after {seen} triples")
                rad, x, y, h = map(int, match.groups())
                if not (0 < x <= y and x + y == h and math.gcd(x, y) == 1):
                    raise ValueError(f"Invalid triple {(x, y, h)}")
                key = (rad, x, y)
                if key <= previous or rad < 2:
                    raise ValueError(f"Invalid radical or ordering at {key}")
                previous = key
                if small_support:
                    if primorial % rad:
                        raise ValueError(f"Radical outside the first sixteen primes: {rad}")
                    overlap += rad <= LIMIT
                elif rad > LIMIT or not squarefree[rad]:
                    raise ValueError(f"Invalid squarefree divisor {rad}")
                product = x * y * h
                if product % rad or pow(rad, product.bit_length(), product):
                    raise ValueError(f"Incorrect radical at {key}")
                if product % rad**3 == 0:
                    raise ValueError(f"No prime of multiplicity one or two certified at {key}")
                seen += 1
        if seen != count or digest.hexdigest() != expected_hash:
            raise ValueError(f"Table count or SHA-256 mismatch for {name}")
        print(f"{seen:,} ordered triples in {name}, zero cube-full products.")
    if overlap != 50626:
        raise ValueError(f"Unexpected intersection size {overlap}")
    print(f"{sum(t[1] for t in TABLES) - overlap:,} distinct triples across both tables.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path)
    args = parser.parse_args()
    verify_height_inputs()
    verify_three_power_inputs()
    if args.directory is None:
        with TemporaryDirectory() as temp_dir:
            verify(Path(temp_dir), download=True)
    else:
        verify(args.directory, download=False)
