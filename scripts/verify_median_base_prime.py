"""Exact controls for the signed normalizations in MedianBasePrime.md."""

from fractions import Fraction
from math import gcd, prod


def factor(n):
    factors = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor += 1
    if n > 1:
        factors[n] = 1
    return factors


def check_sum(bases_and_labels, observed):
    terms = [base**label for base, label in bases_and_labels]
    height = terms[2]
    assert sum(terms[:2]) == height and gcd(*terms[:2]) == 1
    supports = [factor(base) for base, _ in bases_and_labels]
    i, j, k = sorted(range(3), key=lambda index: max(supports[index]))
    median = max(supports[j])
    base, exponent = bases_and_labels[k]
    target = terms[k]
    assert exponent >= 3 and median < max(supports[k])
    signs = (1, 1, -1)
    for smooth, other in [(i, j), (j, i)]:
        value, output = terms[smooth], terms[other]
        root, label = bases_and_labels[smooth]
        multiplicities = {p: label * v for p, v in supports[smooth].items()}
        remainder = prod(p ** (v % exponent) for p, v in multiplicities.items())
        quotient = prod(p ** (v // exponent) for p, v in multiplicities.items())
        # Compare primewise division with division of the actual smooth label.
        representations = [(remainder, quotient),
                           (root ** (label % exponent), root ** (label // exponent))]
        sign_target, sign_smooth = -signs[other] * signs[k], -signs[other] * signs[smooth]
        observed['signs'].add((sign_target, sign_smooth))
        for coefficient, t in representations:
            ratio = Fraction(t, base)
            assert gcd(t, base) == gcd(coefficient * target, output) == 1
            assert coefficient * t**exponent == value
            assert sign_target * target + sign_smooth * coefficient * t**exponent == output
            assert ratio**exponent * coefficient == Fraction(value, target) != 1
            assert max(ratio.numerator, ratio.denominator) ** exponent <= height
        if output**2 < height:
            observed['cases'].add('real')
            ratio = Fraction(value, target)
            assert 1 - min(ratio, 1 / ratio) == Fraction(output, height)
        else:
            observed['cases'].add('finite')
            diff = Fraction(value, target)**2 - 1
            for q, v in supports[other].items():
                depth = v * bases_and_labels[other][1]
                assert diff.numerator and diff.numerator % q**depth == 0
                assert diff.denominator % q and q <= median
                if q == 2 or exponent % q == 0:
                    observed['finite primes'].add(q)


def main():
    controls = [((3, 5), (10, 2), (7, 3)), ((5, 3), (3, 1), (2, 7)),
                ((3, 7), (10, 1), (13, 3)), ((7, 2), (28512, 1), (13, 4))]
    observed = {key: set() for key in ('signs', 'cases', 'finite primes')}
    for equality in controls:
        check_sum(equality, observed)
    assert observed == {'signs': {(1, 1), (1, -1), (-1, 1)},
                        'cases': {'real', 'finite'}, 'finite primes': {2, 3}}
    print('4 primitive sums, 8 orientations, 16 regroupings; all 3 signs, real and finite cases, primes 2 and 3.')

    # Independent, prescribed powers on disjoint supports; no third power assumed.
    m = 7
    for label in (5, 11):
        for b in range(m):
            v = (pow(label, -1, m) * b) % m or m
            assert all(label * (v + extra * m) % m == b for extra in (0, 1, 2))
    assert Fraction(103, 156) - Fraction(1, 3) == Fraction(17, 52)
    print('All 7 remainders for each of labels 5 and 11; radical-exception margin 17/52.')


if __name__ == '__main__':
    main()
