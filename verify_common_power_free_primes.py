"""Replay exact constants and the complete cofactor calculation modulo 16."""

from fractions import Fraction as F


def check_radical_bounds():
    weight = F(1, 3) + F(1, 4) + F(1, 33)
    assert weight == F(27, 44)
    assert max(F(1, 3) + F(2, 15), F(1, 2) + F(1, 15)) < weight
    assert F(7, 11) - weight == F(1, 44)
    assert 6**22 < 2**60

    rho = F(103, 156)
    margins = [2 * rho - F(1, p) - F(2, d) - F(2, e)
               for p, d, e in [(5, 3, 7), (7, 3, 5), (11, 3, 4)]]
    assert margins == [F(153, 910), F(101, 910), F(9, 143)]
    assert 80 * min(margins[:2]) > 8 and 210 < 2**8
    assert rho - F(7, 12) == F(1, 13) and 66**13 < 2**80 and 66**2 < 5**9
    assert (2 * rho - F(2, 3)) * F(3, 2) - F(49, 50) == F(1, 1300)
    assert 12 * 10**9 < 2**34 and 34 * 1950 < 10**9


def check_signed_cofactor():
    odds = range(1, 16, 2)
    assert {pow(a, 8, 16) for a in odds} == {1}
    assert {4 * a**2 % 16 for a in odds} == {4}
    assert [pow(3, i, 16) for i in range(5)] == [1, 3, 9, 11, 1]
    # Since p is odd, 2p alpha - 3 is 2 alpha - 3 modulo four.
    alpha_parities = {alpha for alpha in range(2)
                      if (1 + pow(3, (2 * alpha - 3) % 4, 16)) % 16 == 4}
    assert alpha_parities == {0}


if __name__ == "__main__":
    check_radical_bounds()
    check_signed_cofactor()
    print("Radical margins checked. Fourth powers outside six force even v_3(c) in the cofactor.")
