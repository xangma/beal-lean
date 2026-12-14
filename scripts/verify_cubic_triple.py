"""Exact finite checks for the three-phase argument in CubicTriple.md."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


def relations(k):
    for x in range(-5, 6):
        for y in range(1, 6):
            r = (-x - y, x, y)
            if (x + k * y) % 23 == 0 and sum(map(abs, r)) <= 10:
                assert all(r) and not sum(r) and max(map(abs, r)) <= 5
                yield r


def cost(r, t):
    return sum(abs(x) * y for x, y in zip(r, t))


ones = (1, 1, 1)
lengths = {k: min(cost(r, ones) for r in relations(k)) for k in range(2, 23)}
assert Counter(lengths.values()) == {4: 3, 6: 6, 8: 6, 10: 6}
assert {k for k, v in lengths.items() if v == 4} == {2, 12, 22}
print(
    "Shortest relation lengths across the 21 normalized phase ratios",
    Counter(lengths.values()),
)

# exp(x) <= 1/(1-x). D > 10, hence exp(-D) < 1/100.
logfactor = Q(20, 23) * Q(100, 99)
assert logfactor / (1 - logfactor / 100) < 1
assert Q(20, 99) < 1
# Strictly positive derivative of the real coordinate of the logarithm:
# real part of (1-zeta)(1+conj(zeta)*t) equals (3/2)(1-t).
assert Q(3, 2) * (1 - Q(1, 100)) > 0

# Check incompatibility of B <= 5.27 with each case of the proof.
epsilon = Q(1, 100000)
B = Q(527, 100)
A1 = Q(4, 5) * B
A2 = Q(2, 5) * (B - Q(5, 12) + epsilon)
assert Q(63, 2) - 3 * A1 - epsilon > 1 + A1 + 2 * B + 10 * epsilon
assert Q(27, 2) > 1 + A2 + 2 * B + 10 * epsilon
print("Log estimate and both arithmetic-progression margins passed")

# Normalized real weights only, with no common ideal gain.
T = (Q(1), Q(7, 5), Q(4))
X = (Q(47, 5), Q(1, 20), Q(1, 20))
D = [23 * t - x for t, x in zip(T, X)]
for i, j in combinations(range(3), 2):
    assert X[i] < Q(19, 2) * T[i] and X[j] < Q(19, 2) * T[j]
    assert min(D[i], D[j]) + 3 * min(X[i], X[j]) < 6 * (T[i] + T[j])
    assert min(X[i], X[j]) < T[i] + T[j]
    assert X[j] < T[i]  # Also below all finite interpolation costs.
gain = min(D) + min(X)
assert gain == Q(273, 20)
assert min(cost(r, T) for r in relations(2)) == Q(39, 5) < gain - 10 * epsilon
assert min(cost(r, T) for r in relations(7)) == Q(99, 5) > gain
print("Pair-compatible weight control separates phase ratios 2 and 7")
