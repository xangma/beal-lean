"""Small exact checks of the universal contact and Wronskian identities."""

from itertools import combinations, product
from math import comb, factorial, isqrt, lcm, prod

P = 8388607
assert all(277 % j for j in range(2, isqrt(277) + 1))
roots = [a for a in range(277) if (a**3 - P) % 277 == 0]
assert roots == [6, 129, 142]
assert [pow(a + 1, 12, 277) for a in roots] == [236, 175, 236]
print("Nonpower witness at 277 verified")


def check(n):
    D = 23 * n + 3
    nodes = [23 * l + s for l in range(n + 1) for s in range(4)]
    d = {i: prod(i - j for j in nodes if j != i) for i in nodes}
    common = lcm(*d.values())
    coeff = {i: common // d[i] for i in nodes}
    bound = lcm(*range(1, D + 1)) ** 4
    assert bound <= 2 ** (16 * D) and all(bound % v == 0 for v in coeff.values())
    for k in range(4 * n + 4):
        term = sum(coeff[i] * comb(i, k) for i in nodes)
        assert term == (0 if k < 4 * n + 3 else common // factorial(k))

    # Multilinearity in four columns. A selection of row exponents i_s
    # contributes the divided-derivative Vandermonde times X^(sum i_s - 6).
    # After dividing out g_0^(4n) the remaining power of B is 4n-sum(l_s).
    w = [0] * (4 * n + 1)
    for ls in product(range(n + 1), repeat=4):
        indices = [23 * l + s for s, l in enumerate(ls)]
        vand = prod(j - i for i, j in combinations(indices, 2))
        assert vand % 12 == 0
        w[sum(ls)] += (vand // 12) * prod(coeff[i] for i in indices)
    assert w[-1] and w == [w[-1] * (-1) ** i * comb(4 * n, i) for i in range(4 * n + 1)]


for n in range(1, 11):
    check(n)
print("Ten exact contact, coefficient and divided Wronskian checks (n=1..10)")

assert 204 + 204**2 < 2**16 and 1 + 41 * (204 + 204**2) < 2**21
assert (7 * 10**7) ** 2 * 2**23 < 2**76
assert 39 < 145000 // 2 and 54 + 4 < 145000 // 2
assert 1200 < 2 * 145000
# Affine margins after subtracting 2n at the endpoints of the R interval.
for slope, constant in [(6 - 2, -3), (17 - 2, -43)]:
    assert slope > 0 and 3 * slope + constant >= 0
assert 70 * 5314 * (201 - 131) > 72 * 100000
print("Uniform exponent margins and centered phase comparison verified")
