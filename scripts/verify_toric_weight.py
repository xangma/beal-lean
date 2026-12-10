"""List primes forced into the even base by the all-coefficient Weil trace test."""

from argparse import ArgumentParser
from math import gcd, isqrt

from verify_euler_periods import prime
from verify_outside_power_primes import residue_degree


def trace_obstruction(q, p):
    """There is no integer in the Weil interval congruent to q+1 modulo p."""
    residue = (q + 1) % p
    return min(residue, p - residue) ** 2 > 4 * q


def two_part(n):
    """Largest power of two dividing a positive integer."""
    return n & -n


def forced_places(d, e, p, limit):
    """Yield (r, norm, residue) for r up to limit satisfying (4)."""
    if len({d, e, p}) != 3 or min(d, e) < 7 or p < 5 or not all(prime(i) for i in (d, e, p)):
        raise ValueError("use distinct primes d,e >= 7 and p >= 5")
    if limit < 0:
        raise ValueError("the search limit must be nonnegative")
    # Once 16 Q >= p² even the most distant residue is in the Weil interval.
    for r in range(3, min(limit, (p * p - 1) // 16) + 1, 2):
        if r in (d, e, p) or not prime(r):
            continue
        q = r
        while 16 * q < p * p:
            if q % d in (1, d - 1) and q % e in (1, e - 1):
                if trace_obstruction(q, p):
                    yield r, q, (q + 1) % p
                break
            q *= r


def self_test():
    # Directly enumerate all integral traces in the Weil interval.
    tested = 0
    for p in range(5, 128):
        if prime(p):
            for q in range(2, 401):
                bound = isqrt(4 * q)
                possible = {(s % p) for s in range(-bound, bound + 1)}
                assert trace_obstruction(q, p) == ((q + 1) % p not in possible)
                tested += 1
    print(f"{tested} exact Weil-interval comparisons passed")

    # Independently compute the full residue degree, including degrees whose
    # norm is too large for the obstruction. Check both ends of the search.
    for d, e, p in [(7, 11, 311), (13, 17, 307), (7, 19, 43)]:
        for limit in [2, 200, 1500]:
            expected = []
            for r in range(3, limit + 1, 2):
                if r in (d, e, p) or not prime(r):
                    continue
                f, _ = residue_degree(d, e, r)
                q = r**f
                if trace_obstruction(q, p):
                    assert q % p != 1
                    expected.append((r, q, (q + 1) % p))
            assert list(forced_places(d, e, p, limit)) == expected
    print("Full residue degrees matched all nine prime-list checks")

    # Enumerate all pairs of unit residues mod de and mod p. The minus sign
    # at the assigned cusp requires -1 at p without any splitting assumption.
    tested = 0
    for j, other in [(17, 7), (7, 17), (41, 11), (13, 17)]:
        for p in (19, 29, 31, 37):
            cap = max(two_part(p - 1), two_part(other - 1) // 2)
            index = max(1, two_part(j - 1) // cap)
            for x in range(1, j * other):
                if gcd(x, j * other) != 1:
                    continue
                f, _ = residue_degree(j, other, x)
                for y in range(1, p):
                    if pow(x, f, j) == j - 1 and pow(y, f, p) != p - 1:
                        continue
                    assert pow(x, (j - 1) // index, j) == 1
                    tested += 1
            # Transfer from the assigned base to the other via the equality.
            for a in range(1, j):
                if pow(a, (j - 1) // index, j) != 1:
                    continue
                for c in range(1, j):
                    if (pow(a, j, j) + pow(c, other, j)) % j == 0:
                        assert pow(c, (j - 1) // index, j) == 1
    print(f"{tested} signed local residue pairs verified the subgroup bound")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("arguments", type=int, nargs="*", help="d e p limit, or omit for self-test")
    args = parser.parse_args()
    if not args.arguments:
        self_test()
    elif len(args.arguments) == 4:
        try:
            for place, norm, residue in forced_places(*args.arguments):
                print(f"r={place}  Q={norm}  (Q+1) mod p={residue}")
        except ValueError as exc:
            parser.error(str(exc))
    else:
        parser.error("supply d e p limit")
