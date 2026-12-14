"""Exact finite checks for two discriminants, split chords and required reductions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def row_checks(k, m, p):
    z = next(i for i in range(2, p) if pow(i, k, p) == 1
             and all(pow(i, j, p) != 1 for j in range(1, k)))
    roots = [pow(z, i, p) for i in range(k)]
    inv = pow(m, -1, p-1)
    l = pow(m, -1, k)
    count = 0
    for v in range(1, p):
        if v in roots:
            continue
        beta = [pow(v-x, inv, p) for x in roots]
        gamma = [pow(z, l*i, p)*beta[-i] % p for i in range(k)]
        for c, a, b in [(beta, v, 1), (gamma, -1, -v)]:
            assert all((pow(c[i], m, p)-a+b*roots[i]) % p == 0 for i in range(k))
            t = b*pow(a-b, -1, p) % p
            assert all((pow(c[i]*pow(c[0], -1, p), m, p)-1-(1-roots[i])*t) % p == 0
                       for i in range(k))
            assert prod((x-y)**2 for x, y in combinations(c, 2)) % p
            count += 1
    for q in range(k):
        if gcd(q, k) == 1:
            for t, i in product(range(k), repeat=2):
                assert (q*l*i-l*t-l*((q*i-t) % k)) % k == 0
    return count


def chord_checks(k, m):
    # Divide the linear coefficient by the constant term in the local ring mod pi^2.
    count = 0
    for b, u in product(range(1, k), range(k)):
        d = -u*pow(m*b**(m-1), -1, k) % k
        r = (1+(m-1)*u*pow(m*b**m, -1, k)) % k
        for i, j in combinations(range(k), 2):
            lin = sum(a*i+(m-1-a)*j for a in range(m))*d*b**(m-2)
            slope = lin*pow(m*b**(m-1), -1, k) % k
            assert (i+j-2*slope-r*(i+j)) % k == 0
            count += 1
    assert all(comb(m, j) % m == 0 and comb(m, j) % (m*m) for j in range(1, m))
    missing = set(range(k)) - {0, m % k}
    assert {(m-i) % k for i in missing} == missing
    s = min(missing)
    for j in range(s+k, m+1, k):
        assert F(comb(m, j), comb(m, s)) == F(comb(m-s, j-s), comb(j, s))
        assert j < 2**(j-s)
    return count


def configuration_checks(k, m):
    # Centering gives one representative modulo translation as m does not divide k.
    inv = pow(k, -1, m)
    free = 0
    for subset in combinations(range(m), k):
        h = sum(subset)*inv % m
        centered = {(i-h) % m for i in subset}
        if all({a*i % m for i in centered} != centered for a in range(2, m)):
            free += 1
    assert free % (m*(m-1)) == 0
    orbits = free // (m*(m-1))
    if k == 3:
        assert orbits == F(m-5, 6)-F(int(m % 3 == 1), 3)
    single = [0]*(k-1)+[1]
    assert all(sorted((b-i) % m for i in single) != single for b in range(m))
    n = m**(k-1)
    r = 8*k*n
    for s in range(n+1):
        D = (k-1)*(m-1)+(m*s*r+n-1)//n
        assert n*(1+(D-(k-1)*(m-1))//m) > s*r
        assert n*D <= m*s*r+m*k*n and D <= 2*m*r
    assert F(k, r)+F(1, 5*n*r) <= F(1, 2*n)
    return orbits


if __name__ == "__main__":
    rows = [(3, 5, 13), (4, 7, 17), (5, 7, 31), (7, 11, 29), (11, 13, 23)]
    print(sum(row_checks(*row) for row in rows), "finite-field rows")
    print(sum(chord_checks(k, m) for k, m, _ in rows if k != 4), "local chord slopes")
    pairs = [(3, m) for m in (5, 7, 11, 13, 17, 19, 23, 29, 31)] + [(4, 7), (5, 7)]
    print("Free affine orbits", {(k, m): configuration_checks(k, m) for k, m in pairs})
    print(sum(m**(k-1)+1 for k, m in pairs), "dimension checks")

    # Order-2 and order-3 subgroups intersect in the order-6 symmetry case.
    free = comb(73, 7)-73*(comb(36, 3)+comb(24, 2)-12)
    assert free == 309895*73*72
    n = 73**6
    r = 56*n
    upper = F(303, 5)
    assert sum(upper**i/factorial(i) for i in range(111)) > 2*73*n*r
    assert 100*n*n*r*r*upper < 10**52
    print("309895 free orbits at (7,73), threshold below 10^52")
