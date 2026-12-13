"""Exact margins for FreyQuotientSize.md, with no search for equalities."""
from fractions import Fraction as F

from verify_reciprocal_radical import main as partition


def main():
    partition()
    q = 1_000_000_009
    K = F(17*q, 2*(q+1))
    assert F(15,2) < K < F(17,2) < F(60,7) < F(630,71)
    assert F(17,3)-2*K/3*(1+F(1,q)) == 0
    assert (q-1)*(1-K/q) > 100
    for k, floor in [(F(17,2),-2), (F(7),F(220,3))]:
        worst = min(8-2*k,k-4,-4)
        assert 80*(6-k*F(71,105))-8+worst > floor
        assert 80*(5-k*(F(1,3)+F(1,11)))-4+worst > floor
        assert 100-4+worst > floor
        assert 80*(5-k*F(7,12))+11-k-4 >= floor
    assert 2**20 * 3**15 * F(15,16)**18 > 2**42
    assert 3**4 * F(15,16)**3 > 2**6
    assert [96+t-2 for t in (8-14,7-4,-4)] == [88,97,90]
    assert 80*19 > 1440 and F(220,3) > 73
    print("Checked both lower bounds, K =", K, "and the conditional cutoff.")


if __name__ == "__main__":
    main()
