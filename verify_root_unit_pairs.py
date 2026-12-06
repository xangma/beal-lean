"""Exact unit membership on the candidate indices proved in RootUnitPairs.md."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def in_group(value, bases):
    """Divide by whole, pairwise coprime generators, including all prime multiplicities."""
    if not value:
        return False
    for part in (abs(value.numerator), value.denominator):
        for base in bases:
            while part % base == 0:
                part //= base
        if part != 1:
            return False
    return True


def orbit(v):
    return {v, 1 - v, 1 / v, 1 / (1 - v), (v - 1) / v, v / (v - 1)}


def check_control(a, r, b, s, expected_direct, expected_closed):
    height = a**r + b**s
    bases, labels = (a, b, height), (r, s, 1)
    assert all(gcd(x, y) == 1 for x, y in combinations(bases, 2))
    seed = orbit(Fraction(a**r, height))
    assert len(seed) == 6
    direct = {Fraction(-1)} if in_group(Fraction(2), bases) else set()

    for i, j in combinations(range(3), 2):
        d = gcd(labels[i], labels[j])
        ratio = Fraction(bases[i] ** (labels[i] // d), bases[j] ** (labels[j] // d))
        # Index one also covers a unit numerator; index two covers the dyadic exception.
        indices = {1, 2, d, 2*d}
        if d % 2 == 0:
            indices.add(d // 2)
        for n in indices:
            power = ratio**n
            for v in (power, -power, 1 / power, -1 / power):
                assert in_group(v, bases)
                if in_group(1 - v, bases):
                    direct.add(v)

    assert seed <= direct
    closed = set().union(*(orbit(v) for v in direct))
    assert all(in_group(v, bases) and in_group(1 - v, bases) for v in closed)
    assert (len(direct), len(closed)) == (expected_direct, expected_closed)
    return bases, direct, closed


def main():
    for r, s in ((7, 7), (7, 11)):
        bases, _, _ = check_control(5, r, 7, s, 6, 6)
        assert bases[2] % 8 == 4
        if r == s:
            _, _, height = bases
            assert height == 901668 and height % 12 == height % 29 == 0
            residue = 7 * pow(5, -1, 29) % 29
            assert min(k for k in range(1, 15) if pow(residue, k, 29) == 1) == 14
            assert not in_group(Fraction(12), bases)
            assert not in_group(Fraction(height // 12), bases)
    print("5^7+7^7 and 5^7+7^11: six tested pairs each. Order 14 at 29 excludes the lower factor 12.")

    bases, direct, closed = check_control(2, 7, 3, 7, 9, 15)
    assert bases[2] == 2315 and bases[2] % 25 == 15
    assert {Fraction(-1), Fraction(3, 2), Fraction(2, 3)} <= direct
    assert closed == orbit(Fraction(2**7, 2315)) | orbit(Fraction(2, 3)) | orbit(Fraction(-1))
    print("2^7+3^7: nine direct pairs, fifteen after rearrangement; the third term has depth one at 5.")


if __name__ == "__main__":
    main()
