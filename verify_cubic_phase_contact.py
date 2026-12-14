"""Exact jet ranks in Q(zeta_3) and the relaxed square control."""
from math import comb, gcd

# Pairs denote a+b*zeta. Lambda=1+zeta has order six.
powers = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def jet(i, j, m, n):
    # m^n n! [T^n] (1+T)^(i/m) (1+lambda*T)^(j/m)
    def falling(a):
        out = [1]
        for k in range(n):
            out.append(out[-1]*(a-k*m))
        return out
    x, z = falling(i), falling(j)
    a = b = 0
    for k in range(n+1):
        c = comb(n, k)*x[n-k]*z[k]
        r, s = powers[k % 6]
        a += c*r
        b += c*s
    return a, b


def maximum(m, degree):
    basis = [(i, j) for j in range(min(m, degree+1))
             for i in range(degree-j+1)]
    pivots = {}
    for n in range(m*degree+1):
        row = [jet(i, j, m, n) for i, j in basis]
        for k, val in enumerate(row):
            if val == (0, 0):
                continue
            if k not in pivots:
                pivots[k] = row
                break
            old = pivots[k]
            for l in range(k, len(row)):
                a, b = mul(row[l], old[k])
                c, d = mul(old[l], val)
                row[l] = a-c, b-d
            pivot = next((v for v in row if v != (0, 0)), (1, 0))
            a, b = pivot
            row[:] = [mul(v, (a-b, -b)) for v in row]
            g = gcd(*(v for pair in row for v in pair))
            if g > 1:
                row[:] = [(a//g, b//g) for a, b in row]
        if len(pivots) == len(basis):
            return n
    raise AssertionError("jet map failed to separate the basis")


for m, expected in [(5, [2, 5, 9, 14, 19, 24, 29]),
                    (7, [2, 5, 9, 14, 20, 27, 34])]:
    values = [maximum(m, d) for d in range(1, 8)]
    assert values == expected
    print("m =", m, "single-phase maxima", values)

p = 211
assert 17**3 + 2**7 == 71**2 and pow(14, 3, p) == pow(58, 7, p) == 1
logs = {pow(58, i, p): i for i in range(7)}
pairs = []
for a in (21, 83, 107):
    assert pow(a, 3, p) == 71**2 % p
    pairs.append(tuple(logs[pow((17-a*z)*pow(17-a, -1, p), 30, p)]
                       for z in (14, 196)))
assert pairs == [(6, 0), (1, 1), (0, 6)]
print("square control log pairs", pairs)
