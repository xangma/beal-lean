"""Exact identities, signed controls and a symbolic two-power difference."""

from fractions import Fraction
from math import factorial, gcd, isqrt, lcm, prod

from verify_median_base_prime import factor


def split_power(value, degree):
    factors = factor(value)
    return (prod(q ** (v % degree) for q, v in factors.items()),
            prod(q ** (v // degree) for q, v in factors.items()))


def check_symbolic_units():
    # Polynomial coefficients are a+b*zeta, with zeta²+zeta+1=0.
    def add(x, y):
        return x[0] + y[0], x[1] + y[1]

    def multiply(x, y):
        a, b = x
        c, d = y
        return a * c - b * d, a * d + b * c - b * d

    one, zero = (1, 0), (0, 0)
    for roots in [[one, (-1, 0)], [one, (0, 1), (-1, -1)]]:
        polynomial = [one]
        for a, b in roots:
            shifted = [zero] + [multiply(t, (-a, -b)) for t in polynomial]
            polynomial = [add(x, y) for x, y in zip(polynomial + [zero], shifted)]
        assert polynomial == [one] + [zero] * (len(roots) - 1) + [(-1, 0)]
        # The T coefficient in (1-T) - xi^(-1)(1-xi*T) vanishes.
        assert add((-1, 0), multiply(roots[-1], roots[1])) == zero


def check_constant_bookkeeping():
    assert sum(Fraction(5, 4)**i / factorial(i) for i in range(3)) > 3
    assert sum(Fraction(6)**i / factorial(i) for i in range(6)) > 43 * 3 + 7
    assert 3**7 >= 1728
    assert 2 * 21 * 8 + 6 + 41 + 2 + 1 == 386 < 400
    print('Rational Taylor bounds at Q=3 and the 386Q allowance for C=400 verified.')


def check_charts():
    sums = [(9, 16, 25), (3, 125, 128), (243, 100, 343), (49, 28512, 28561), (22, 3, 25)]
    fields, signs, residues = set(), set(), set()
    for left, right, height in sums:
        terms = (left, right, -height)
        assert sum(terms) == 0 and gcd(left, right) == 1
        supports = [factor(abs(t)) for t in terms]
        i, j, k = sorted(range(3), key=lambda h: max(supports[h]))
        median = max(supports[j])
        n = abs(terms[k])
        above = {q: v for q, v in supports[k].items() if q > median}
        e2 = prod(q for q, v in above.items() if v % 2)
        e3 = prod(q for q, v in above.items() if v % 3)
        assert gcd(e2, e3) == prod(q for q, v in above.items() if gcd(6, v) == 1)
        residues.update(v % 6 for v in above.values())
        for smooth, other in [(i, j), (j, i)]:
            z0, zi, zj = terms[k], terms[smooth], terms[other]
            c0, x = split_power(n, 3)
            ci, y = split_power(abs(zi), 3)
            sign_n = 1 if z0 * zj < 0 else -1
            sign_i = 1 if zi * zj < 0 else -1
            signs.add((sign_n, sign_i))
            assert sign_n * c0 * x**3 + sign_i * ci * y**3 == abs(zj)
            assert gcd(x, y) == gcd(c0 * ci, abs(zj)) == 1
            assert prod(q ** (v % 3) for q, v in above.items()) <= e3**2
            square = Fraction(-z0, zi)
            constant = Fraction(-zj, 4 * zi)
            assert (1 - square) / 4 == constant != 0
            allowed = {2} | supports[i].keys() | supports[j].keys()
            assert factor(abs(constant.numerator * constant.denominator)).keys() <= allowed
            d = (1 if square > 0 else -1) * split_power(n, 2)[0] * split_power(abs(zi), 2)[0]
            scale_squared = square / d
            scale = Fraction(isqrt(scale_squared.numerator), isqrt(scale_squared.denominator))
            assert scale**2 * d == square
            if d == 1:
                u, v = (1 - scale) / 2, (1 + scale) / 2
                assert u + v == 1 and u * v == constant
                for unit in (u, v):
                    assert factor(abs(unit.numerator * unit.denominator)).keys() <= allowed
            fields.add('rational' if d == 1 else 'real quadratic' if d > 0 else 'imaginary quadratic')
            disc = d if d % 4 == 1 else 4 * d
            assert prod(q for q in factor(abs(disc)) if q > median) == e2
            assert 2 * max(abs(z0), abs(zi)) >= height
    assert len(fields) == len(signs) == 3 and {1, 2, 3, 4} <= residues
    print('2 symbolic unit factorizations; 10 signed charts, all 3 coefficient signs and all 3 quadratic field cases.')


def check_inertia():
    for v in range(6):
        subgroup = {v * i % 6 for i in range(6)}
        for d in (1, 2, 3, 6):
            assert len({i % d for i in subgroup}) == d // gcd(d, v)
    for v in (2, 4):
        assert {(3 * i + v * j) % 6 for i in range(2) for j in range(3)} == set(range(6))
    print('All 6 depth residues in each of 4 cyclic quotients; both mixed inertia pairs generate C6.')


def check_depths():
    a, b, m = 3**7, 2**5, 11
    classes = {11: 3 * m, 7: 2 * m, 5: 6}
    t0 = lcm(*(q * (q - 1) for q in classes))
    depths = {}
    t = t0
    for q, residue in classes.items():
        c = 0
        while pow(a, t0, q ** (c + 1)) == pow(b, t0, q ** (c + 1)):
            c += 1
        d = c + (residue - c) % (6 * m)
        depths[q] = d
        t *= q ** (d - c)
    modulus = prod(q**2 for q in classes)
    v = 0
    for q, d in depths.items():
        local = q ** (d + 2)
        difference = (pow(a, t, local) - pow(b, t, local)) % local
        unit, remainder = divmod(difference, q**d)
        assert remainder == 0 and unit % q
        previous = modulus // q**2
        v += previous * pow(previous * unit, -1, q**2)
    v %= modulus
    assert gcd(v, modulus) == 1
    for q, d in depths.items():
        local = q ** (d + 2)
        assert (pow(a, t * v, local) - pow(b, t * v, local)) % local == q**d
    assert depths == {11: 33, 7: 22, 5: 6}
    assert depths[5] % m and depths[5] % 6 == 0
    print(f'Difference (3^7)^k-(2^5)^k at k={t*v}: depths 33 at 11, 22 at 7, 6 at 5; all unit parts are 1 mod q².')


if __name__ == '__main__':
    check_symbolic_units()
    check_constant_bookkeeping()
    check_charts()
    check_inertia()
    check_depths()
