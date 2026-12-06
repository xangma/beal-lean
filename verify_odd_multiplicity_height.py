"""Check the finite reciprocal calculation. No bound on the largest exponent is used."""

from fractions import Fraction
from itertools import combinations_with_replacement


def main():
    cutoff = Fraction(2, 3)
    indices = (2, 3, 5, 7, 11)
    pairs = [(a, b) for a, b in combinations_with_replacement(indices, 2) if b != 2]
    assert len(pairs) == 14
    assert max(Fraction(1, 2*a) + Fraction(1, 2*b) + Fraction(1, 2)
               for a, b in pairs) == Fraction(11, 12)

    tail_gap = cutoff - Fraction(1, 2) - 2*Fraction(1, 13)
    assert tail_gap == Fraction(1, 78)
    boundaries = []
    no_gap_pairs = []
    bounded_largest = {}
    for a, b in pairs:
        g = cutoff - Fraction(1, a) - Fraction(1, b)
        if g <= 0:
            no_gap_pairs.append((a, b))
            continue
        if 1/g >= b:
            bounded_largest[a, b] = 1/g
        # The gap g-1/c increases with c. Allow all integers c ≥ b here.
        c = max(b, g.denominator // g.numerator + 1)
        assert Fraction(1, c) < g and (c == b or g <= Fraction(1, c-1))
        boundaries.append((g - Fraction(1, c), (a, b, c)))

    assert no_gap_pairs == [(2, 3), (2, 5), (3, 3)]
    assert bounded_largest == {(2, 7): 42, (2, 11): Fraction(66, 5), (3, 5): Fraction(15, 2)}
    # Only 42 is integral, and it cannot be an odd prime label.
    assert [q for q in bounded_largest.values() if q.denominator == 1] == [42]
    assert min(boundaries) == (Fraction(1, 1806), (2, 7, 43))
    assert cutoff - Fraction(401, 602) == Fraction(1, 1806) < tail_gap
    print("14 possible bounded pairs, three height placements, hyperbolic sum ≤ 11/12")
    print("Median ≥ 13: gap ≥ 1/78. Minimum positive gap over all labels: 1/1806")
    print("Pairs with 1/a+1/b ≥ 2/3:", no_gap_pairs)
    print("Other pairs reaching 2/3 require c ≤ 42, 66/5, 15/2, respectively")


if __name__ == "__main__":
    main()
