"""Exact controls for multiple phase cancellation. The weights are formal."""

from fractions import Fraction as Q
from itertools import combinations, product


def relations(phases):
    for r in product(range(-5, 6), repeat=len(phases)):
        if r[0] <= 0 or 0 in r or sum(r) or sum(map(abs, r)) > 10:
            continue
        if sum(x * k for x, k in zip(r, phases)) % 23 == 0:
            yield r


def cost(r, t):
    return sum(abs(x) * v for x, v in zip(r, t))


def profile(phases, T, X, rel, expected):
    D = [23 * t - x for t, x in zip(T, X)]
    assert all(2 * x < 19 * t for x, t in zip(X, T))
    for i, j in combinations(range(4), 2):
        assert min(D[i], D[j]) + 3 * min(X[i], X[j]) < 6 * (T[i] + T[j])
        assert min(X[i], X[j]) < T[i] + T[j]
        # If X_j is not small, bound k X_i by (5n+4) X_i
        # against the cost >= 23n T_i, n >= 2.
        assert X[j] <= T[i] or 7 * X[i] < 23 * T[i]
    costs = []
    for ids in combinations(range(4), 3):
        value = min(
            cost(r, [T[i] for i in ids]) for r in relations([phases[i] for i in ids])
        )
        assert value > min(D[i] for i in ids) + min(X[i] for i in ids)
        costs.append(value)
    assert costs == expected
    weights = list(relations(phases))
    assert rel in weights and min(sum(map(abs, r)) for r in weights) == sum(
        map(abs, rel)
    )
    assert cost(rel, T) + Q(10, 100000) < min(D) + min(X)
    print(phases, "passes previous inequalities, fails at length", sum(map(abs, rel)))


def ratios(vals):
    return [Q(v, 100) for v in vals]


profile(
    [1, 2, 6, 5],
    ratios([100, 285, 810, 1030]),
    ratios([1, 1, 7600, 1]),
    (1, -1, 1, -1),
    ratios([2635, 2470, 4990, 6835]),
)
profile(
    [1, 2, 10, 8],
    ratios([100, 285, 360, 1030]),
    ratios([1, 2690, 1, 1]),
    (2, -2, 1, -1),
    ratios([2320, 4160, 2720, 5485]),
)

# The sharp lower cost from the first four weights at lengths 8,10.
for r in product(range(-5, 6), repeat=4):
    if not sum(r) and 0 not in r and sum(map(abs, r)) in (8, 10):
        assert all(sum(map(abs, r[i:])) >= sum([4, 2, 1, 1][i:]) for i in range(4))
u, v, w = Q(5, 4), Q(17, 6), Q(85, 24)
assert u * v == w and Q(5, 2) * u + Q(5, 12) == w
assert 4 + (2 + u + w) * v > 23
assert 4 + Q(5, 12) + (2 + Q(5, 2) + w - 6) * u > 6
assert (1 + u + w + u * w - 6) * u > 5
assert (22 - Q(4, 100000)) / (1 + Q(4, 5) * (1 + 1 / v)) > Q(1056, 100)
# First error dominance for all n<=10. exp(-100)<1/101.
assert 2 * Q(1, 99) < Q(1, 10) and Q(9 * 3 * 2, 101) < 1 and Q(20, 99) < 1
print("All length 8 and 10 costs, dominance and spacing margins passed")
