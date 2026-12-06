"""Finite arithmetic used in SquareBranchCubeRadical.md. Completeness uses the cited theorems."""

from fractions import Fraction
from math import gcd

from cypari import pari


def check_repeated_cubes():
    curve = pari.ellinit([0, 0, 0, 0, 1])
    descent = curve.ellrankinit()
    fields = descent[2]
    assert [str(field[0]) for field in fields] == ["x + 1", "x^2 - x + 1"]
    assert all(pari.bnfinit(field[0]).bnfcertify() == 1 for field in fields)
    assert tuple(map(int, descent.ellrank()[:2])) == (0, 0)
    order, invariants, generators = curve.elltors()
    assert order == 6 and list(invariants) == [6]
    points = {tuple(map(int, curve.ellmul(generators[0], k))) for k in range(6)}
    assert points == {(0,), (-1, 0), (0, 1), (0, -1), (2, 3), (2, -3)}
    print("y²=x³+1: certified descent fields, rank 0, six rational points")


def check_seventh_power_list():
    # Nonzero entries of Poonen–Schaefer–Stoll, Theorem 1.1, up to sign of x.
    # The last column is the lower base of two fifth powers bracketing |x|.
    rows = [
        (3, -2, 1, 1),
        (71, -17, 2, 2),
        (2213459, 1414, 65, 18),
        (15312283, 9262, 113, 27),
        (21063928, -76271, 17, 29),
    ]
    for x, y, z, lo in rows:
        assert x**2 + y**3 == z**7 and gcd(x, y) == 1
        assert lo**5 < x < (lo + 1)**5
    print("All five nonzero signed (2,3,7) rows miss a fifth-power square root")


def check_fifth_power_comparison():
    # Bennett–Chen–Dahmen–Yazdani §3.2, equation (5), n=5.
    prime = 31
    fifths = {pow(t, 5, prime) for t in range(1, prime)}
    squares = {t*t % prime for t in range(1, prime)}

    def character(value):
        value %= prime
        if value == 0:
            return 0
        return 1 if value in squares else -1

    traces = set()
    for a in fifths:
        for b in fifths:
            for c in range(prime):
                if (a + 8*b - c**3) % prime == 0:
                    # Y²+(3cX+a)Y=X³ has 1+character(discriminant) ordinates.
                    trace = -sum(character((3*c*x+a)**2+4*x**3) for x in range(prime))
                    traces.add(trace)
    assert traces == {-7, -4, 2, 8}
    space = pari.mfinit([54, 2], 0)
    target_traces = [int(f.mfcoef(prime)) for f in space.mfeigenbasis()]
    assert space.mfdim() == 2 and target_traces == [5, 5]
    possibilities = traces | {-(prime + 1), prime + 1}
    assert {t % 5 for t in possibilities}.isdisjoint(t % 5 for t in target_traces)
    print("Characteristic five at 31: good traces", sorted(traces),
          "or ±32, level-54 newform traces", target_traces)


if __name__ == "__main__":
    print("PARI", pari.version())
    check_repeated_cubes()
    check_seventh_power_list()
    check_fifth_power_comparison()
    assert sum(Fraction(1, p) for p in (3, 5, 7)) == Fraction(71, 105)
    assert sum(Fraction(1, p) for p in (3, 5, 11)) == Fraction(2, 3) - Fraction(7, 165)
    assert 6**165 < (2**80)**7
    print("Reciprocal sums 71/105 and 103/165; 6^165 < (2^80)^7")
