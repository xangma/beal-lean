"""Replay the square control and finite checks in InverseTraceLine.md."""
from math import prod

p, m = 211, 7
N = 71**2
assert 17**3 + 2**7 == N and 17**3 < N < 18**3
assert pow(14, 3, p) == pow(58, 7, p) == 1
roots = [a for a in range(p) if pow(a, 3, p) == N % p]
assert roots == [21, 83, 107]
ratios = [(17 - 14*a)*pow(17-a, -1, p) % p for a in roots]
assert ratios == [122, 174, 61]
logs = {pow(58, i, p): i for i in range(m)}
assert [logs[pow(a, 30, p)] for a in ratios] == [6, 1, 0]
xs = [x for x in range(p) if pow(x, m, p) == ratios[-1]]
assert len(xs) == m
mod = p**3


def lift(x, n, target):
    for step in (p, p*p):
        x += step * ((target-x**n)//step * pow(n*x**(n-1), -1, p) % p)
    assert pow(x, n, mod) == target % mod
    return x


zeta = lift(14, 3, 1)
alpha = lift(107, 3, N)
xi = lift(58, 7, 1)
a = (17-zeta*alpha)*pow(17-alpha, -1, mod) % mod
c = pow(1-a, -1, mod)
lifts = [lift(x, m, a) for x in xs]
assert set(lifts) == {lifts[0]*pow(xi, i, mod) % mod for i in range(m)}
weights = [c*pow(1-x, m, mod) % mod for x in lifts]
assert all(w % p for w in weights)
assert sum(weights) % mod == m and prod(weights) % mod == 1
print("211: logs 6,1,0. Seven lifts, trace and norm modulo 211^3 verified.")


def depth(n):
    if not n:
        return float("inf")
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


# Synthetic zero-sum slopes, with the extra constant term appended.
slopes = [p*i for i in (1, 2, 3, 4, 5, 6, -21, 0)]
assert sum(slopes) == 0 and len(set(slopes)) == m+1
poly = [1]
for root in slopes:
    poly = [a-root*b for a, b in zip(poly+[0], [0]+poly)]
assert all(depth(a) >= j for j, a in enumerate(poly))
# Choose integer representatives with exact initial moment zero.
coeff = weights + [-sum(weights)]
moments = [sum(a*x**j for a, x in zip(coeff, slopes)) for j in range(513)]
assert moments[0] == 0 and moments[1]
# Strip off the known p^j before measuring the moment depth.
h = min(map(depth, moments[:m+1]))
d = depth(moments[1])
fact = 0
for j, moment in enumerate(moments):
    if j:
        fact += depth(j)
    val = j + depth(moment // p**j)
    if j > m:
        assert sum(a*moments[j-i] for i, a in enumerate(poly)) == 0
        assert val >= h+j-m and fact < j-m
    if j >= 2:
        assert val-fact+j*(d-1) > d+(d-1)
print("Synthetic recurrence and dominance through degree 512. Count caps", m, m*(p-1))
