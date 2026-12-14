"""Exact checks for the finite-place comparison across cubic phases."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, lcm, prod

mu = Q(19, 2)
cost = Q(1001, 1000)


def interval(e, n, s):
    D = 23 * n + s
    k = (e + 1) * (n - 1) + s + 1
    return cost * D / (mu - e), (mu * k - cost * D) / e


cases = [(3, 2, 3), (4, 2, 3), (4, 2, 4), (3, 3, 3), (4, 3, 4), (4, 4, 3)]
cases += [(3, n, 3) for n in range(5, 8)]
end = Q(849, 100)
for case in cases:
    left, right = interval(*case)
    assert left < end < right
    end = right
# Both endpoints are affine in n on the tail.
a, b, c = [interval(*case) for case in cases[-3:]]
assert c[1] - b[1] > c[0] - b[0] > 0
assert b[1] - c[0] > a[1] - b[0] > 0
assert 47 * 178481 == 8388607 and 8388607 % 23
assert Q(144999 * 69, 100) > 100000 and 25 < (cost - 1) * 100000
assert mu - 1 - Q(3, 100000) > Q(849, 100)
assert all(len({a * t % 23 for t in range(23)}) == 23 for a in (1, -2, 2, -1))
print("Overlapping forbidden intervals cover R >= 8.49, with increasing tail overlap")


def check(e, n, s):
    D = 23 * n + s
    k = (e + 1) * (n - 1) + s + 1
    lengths = [range(n + int(b <= s)) for b in range(e + 1)]
    nodes = [23 * l + b for b, block in enumerate(lengths) for l in block]
    d = {i: prod(i - j for j in nodes if i != j) for i in nodes}
    scale = lcm(*d.values())
    weight = {i: scale // d[i] for i in nodes}
    bound = lcm(*range(1, D + 1)) ** (e + 1)
    assert bound <= 2 ** (20 * D) and all(bound % w == 0 for w in weight.values())
    for t in range(k + e + 1):
        assert sum(weight[i] * comb(i, t) for i in nodes) == (
            0 if t < k + e else scale // factorial(t)
        )
    # Strip g_0^k g_1^((e+1)n-k), retaining B^(k-sum(ls)).
    wr = [0] * (k + 1)
    divisor = prod(factorial(i) for i in range(e + 1))
    for ls in product(*lengths):
        indices = [23 * l + b for b, l in enumerate(ls)]
        vand = prod(j - i for i, j in combinations(indices, 2))
        assert vand % divisor == 0
        wr[sum(ls)] += vand // divisor * prod(weight[i] for i in indices)
    assert wr[k] and wr == [wr[k] * (-1) ** (k - i) * comb(k, i) for i in range(k + 1)]


for case in cases:
    check(*case)
print("Nine exact interpolation, coefficient and Wronskian checks passed")
