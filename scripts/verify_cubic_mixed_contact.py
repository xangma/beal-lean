"""Exact margins and polynomial dimension identities for mixed contact."""

from fractions import Fraction as Q
from itertools import product


def check_quadratic(f):
    # Interpolation grid for degree at most two in each variable.
    for point in product(range(3), repeat=f.__code__.co_argcount):
        assert f(*point) == 0


def box(M, N, d, e):
    return (
        (M + 1) * (N + 1)
        - (M - d + 1) * (N - e + 1)
        - (M - d + 2) * (N - e + 1)
        + (M - 2 * d + 2) * (N - 2 * e + 1)
        - (2 * d - 1) * e
    )


def local(b, c):
    return (b + c) * (b + c + 1) - b * (b + 1) - c * (c + 1) - 2 * b * c


check_quadratic(box)
check_quadratic(local)
print("Box and local dimension identities verified")

target, split = Q(999, 1000), Q(297, 1000)
g = target - split
for x in (split, target):
    # 4 sqrt((target-x)*22x) > 23 - 2(target-x+22x).
    rhs = 23 - 2 * (target - x + 22 * x)
    assert rhs < 0 or 16 * (target - x) * 22 * x > rhs**2
assert 44 * target > 23
m = Q(23, 5)
small = Q(2001, 1000)
eps = Q(3, 100000)
assert small > 2 + eps
assert (1 + eps / 2) / 23 < Q(44, 1000)
margins = [
    23 * target * (target - m / 23) - m * m / 2,
    23 * g * (g - m / 46) - m * small / 2,
    23 * g * (g - Q(44, 1000)) - m * m / 2,
]
assert min(margins) > 0
print("All three polar margins positive:", *(str(v) for v in margins))
