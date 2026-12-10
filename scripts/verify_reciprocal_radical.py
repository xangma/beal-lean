"""Exact arithmetic in ReciprocalRadical.md. No equation search or external data."""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import isqrt, lcm


# Chen–Siksek, Theorem 1 (I)–(IV), for a prime exponent.
CHEN_SIKSEK = {
    5: {2, 3},
    78: {17, 61},
    106: {51, 103, 105},
    1296: {
        43, 49, 61, 79, 97, 151, 157, 169, 187, 205, 259, 265, 277, 295, 313,
        367, 373, 385, 403, 421, 475, 481, 493, 511, 529, 583, 589, 601, 619, 637,
        691, 697, 709, 727, 745, 799, 805, 817, 835, 853, 907, 913, 925, 943, 961,
        1015, 1021, 1033, 1051, 1069, 1123, 1129, 1141, 1159, 1177, 1231, 1237,
        1249, 1267, 1285,
    },
}


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def sigma(labels):
    return sum(Fraction(1, label) for label in labels)


def main():
    # For a largest label >= 29 and at most one cube, (3,4,29) bounds
    # every triple termwise. This covers even the stronger conditional cutoff.
    cutoff = Fraction(103, 165)
    assert sigma((3, 4, 29)) < cutoff
    labels = [n for n in range(3, 29) if n == 4 or prime(n)]
    finite = {t for t in combinations_with_replacement(labels, 3) if t[:2] != (3, 3)}
    small = {(3, 4, 4), (3, 4, 5), (3, 4, 7), (3, 5, 5), (4, 4, 4), (4, 4, 5)}
    isolated = {(3, 5, 7), (3, 4, 11)}
    limit = Fraction(103, 156)
    assert {t for t in finite if sigma(t) > limit} == small | isolated
    assert {t for t in finite if sigma(t) == limit} == {(3, 4, 13)}
    assert sigma((3, 5, 7)) == Fraction(71, 105)
    assert sigma((3, 4, 11)) == Fraction(89, 132)

    # Exact low-label implications if the named primary inputs apply.
    above = {(4, 5, 5), (4, 4, 7)} | {(3, 4, k) for k in (13, 17, 19, 23)}
    assert {t for t in finite if sigma(t) > cutoff} == small | isolated | above
    assert {t for t in finite if sigma(t) == cutoff} == {(3, 5, 11)}
    assert all(isqrt(x) ** 2 != x for x in (3, 71, 2213459, 15312283, 21063928))

    # Allowed prime labels, without deciding a single two-cube equation.
    assert lcm(3, *CHEN_SIKSEK) == 4_464_720
    assert all(1 not in residues for residues in CHEN_SIKSEK.values())
    first = 1_000_000_009
    allowed = [
        q for q in range(10**9 + 1, first + 1)
        if prime(q) and q % 3 == 1
        and all(q % m not in residues for m, residues in CHEN_SIKSEK.items())
    ]
    assert allowed == [first]
    assert limit < Fraction(2, 3) < sigma((3, 3, first)) < sigma((3, 4, 11))
    assert Fraction(2, 3) - limit == Fraction(1, 156)
    assert Fraction(2, 3) - cutoff == Fraction(7, 165)
    assert 1 / (1 - Fraction(3, 2) * limit) == 104
    assert 1 / (1 - Fraction(3, 2) * cutoff) == Fraction(110, 7)
    print(f"Published tests: first passing two-cube label {first}.")
    print("Complement: 103/156. Additional conditional inputs: 103/165.")


if __name__ == "__main__":
    main()
