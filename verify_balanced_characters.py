"""Verify the middle-third example and its three local exponent conditions."""

from itertools import product
from math import gcd, isqrt, prod


def is_prime(p: int) -> bool:
    if p < 2 or p % 2 == 0:
        return p == 2
    return all(p % d for d in range(3, isqrt(p) + 1, 2))


def main() -> None:
    factors = [(3, 85641893455247), (7, 2808152989), (2, 13, 14153)]
    primes = [p for row in factors for p in row]
    if len(set(primes)) != len(primes):
        raise ValueError("repeated prime factor")
    for p in primes:
        if not is_prime(p):
            raise ValueError(f"composite factor {p}")
    a, b, c = map(prod, factors)
    x, y, h = a**5, b**7, c**13
    gap = h - x - y
    if not (h <= 3*x < 2*h and h <= 3*y < 2*h and 0 < 100*gap < h):
        raise ValueError("failed share or gap bound")
    if gap % (2**13 * 5 * 13**2 * 14153):
        raise ValueError("reference congruence failed")
    if gcd(a, 9) != 3 or b % 7 or c % 13:
        raise ValueError("a designated prime does not divide its base")
    if (b % 9, c % 9, a % 7, c % 7, a % 13, b % 13) != (4, 4, 2, 2, 10, 9):
        raise ValueError("unexpected character inputs")
    if any(pow(x, 3, m) != 1 for x, m in [(4, 9), (2, 7), (10**2, 13), (9**2, 13)]):
        raise ValueError("exponents do not reduce modulo three")
    solutions = []
    pairs = set()
    for r, s, u in product(range(3), repeat=3):
        conditions = [pow(b, s, 9) == pow(c, u, 9),
                      pow(a, r, 7) == pow(c, u, 7),
                      pow(a, 2*r, 13) == pow(b, 2*s, 13)]
        if all(conditions):
            solutions.append((r, s, u))
        if min(r, s, u) > 0 and conditions.count(False) == 1:
            pairs.add(conditions.index(False))
    if solutions != [(0, 0, 0)] or pairs != {0, 1, 2}:
        raise ValueError("unexpected simultaneous or pairwise character result")
    print(f"{a}, {b}, {c} are squarefree and pairwise coprime. Both shares are in the "
          "middle third. Every pair of conditions admits unit exponents modulo 3. "
          "Together they force 3 to divide all three exponents.")


if __name__ == "__main__":
    main()
