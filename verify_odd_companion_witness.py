"""Exact constants for OddCompanionWitness.md. No solutions or labels are searched."""

from fractions import Fraction


def check_height_margins():
    # After bounding the moving labels, the denominators below give s in C*H^s.
    rows = (
        ("three distinct large primes", (5, 7, 11), 6, 4, Fraction(51, 770)),
        ("repeated large prime", (5, 5, 7), 210, Fraction(25, 8), Fraction(17, 175)),
        ("cube and two large primes", (3, 5, 7), 210, Fraction(5, 2), Fraction(13, 105)),
        ("fourth and two large primes", (2, 5, 7), 210, 2, Fraction(11, 70)),
        ("cube, fourth and large prime", (3, 2, 11, 11), 66, Fraction(11, 6), Fraction(5, 66)),
    )
    for name, indices, constant, kappa, expected_gap in rows:
        sigma = sum(Fraction(1, index) for index in indices)
        gap = Fraction(2) / kappa - sigma
        assert gap == expected_gap
        assert constant**gap.denominator < 2 ** (80 * gap.numerator)
        print(f"{name}: R² < {constant} H^({sigma}), H > R^({kappa})")

    # log2(8*p)/p decreases from p=128; Chen--Siksek gives p>10^9.
    assert 8 * 128 == 2**10 and Fraction(10, 128) < Fraction(2, 15)
    assert Fraction(2, 3) + Fraction(2, 15) == Fraction(4, 5)
    print("two cubes: H > R^(5/2)")


def check_mixed_thresholds():
    # For fixed small p the equality threshold in q is 1/(2/3 - 1/j - 1/p).
    two_thirds = Fraction(2, 3)
    assert 1 / (two_thirds - Fraction(1, 3) - Fraction(1, 5)) == Fraction(15, 2)
    assert Fraction(1, 3) + Fraction(2, 7) < two_thirds
    assert two_thirds - Fraction(1, 2) - Fraction(1, 5) < 0
    assert 1 / (two_thirds - Fraction(1, 2) - Fraction(1, 7)) == 42
    assert 1 / (two_thirds - Fraction(1, 2) - Fraction(1, 11)) == Fraction(66, 5)
    assert Fraction(1, 2) + Fraction(2, 13) < two_thirds

    # With g>=1/1806 the value 2^(t*g) already exceeds 6*t² from this point.
    t = 65536
    assert t > 35 * 1806 and 2**35 > 6 * t**2
    assert t > 4 * 1806  # derivative uses log(2)>1/2
    print("positive-gap mixed rows: any cubic-range failure has log2(H) < 65536")

    # A cube with p>=5, or a fourth with p>=7, leaves at least 1/42 before 1/q.
    assert two_thirds - Fraction(1, 3) - Fraction(1, 5) > Fraction(1, 42)
    assert two_thirds - Fraction(1, 2) - Fraction(1, 7) == Fraction(1, 42)
    t = 1024
    assert t * (Fraction(1, 42) - Fraction(1, t)) > 23 and 2**23 > 6*t**2
    print("largest label >= 1024: failure requires (3,3), (3,4) or (4,5) as the two smallest")


if __name__ == "__main__":
    check_height_margins()
    check_mixed_thresholds()
