"""Exact controls for projected configurations and the restricted trace estimate."""
from itertools import product
from math import isqrt


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def root(k, q):
    return next(i for i in range(2, q) if pow(i, k, q) == 1)


def lift(a, m, target, q):
    """Simple lift from q to q^2."""
    assert (target-a**m) % q == 0
    return a+q*((target-a**m)//q*pow(m*a**(m-1), -1, q) % q)


def fibres(k, m, q):
    assert prime(q) and (q-1) % (k*m) == 0
    z = lift(root(k, q), k, 1, q)
    xi = lift(root(m, q), m, 1, q)
    mod = q*q
    branches = []
    for i in range(1, k):
        target = (1-q*pow(z, i, mod))*pow(1-q, -1, mod) % mod
        choices = [lift(pow(xi, j, q), m, target, q) for j in range(m)]
        assert len(set(choices)) == m
        assert all(pow(a, m, mod) == target for a in choices)
        assert sum(a % q == 1 for a in choices) == 1
        assert (choices[0]-1) % mod
        assert all(choices[j] == choices[0]*pow(xi, j, mod) % mod for j in range(m))
        branches.append(choices)
    lists = {tuple(a % q for a in xs) for xs in product(*branches)}
    assert len(lists) == m**(k-1)
    return len(lists)


def trace(m, q):
    # F0 arbitrary nonzero. F1 = F0*x^m and C = F0/(F0-F1).
    xi = root(m, q)
    count = 0
    for x in range(1, q):
        if pow(x, m, q) == 1:
            continue
        f0 = (2*x+1) % q or 1
        f1 = f0*pow(x, m, q) % q
        ratios = []
        for i in (1, -1):
            p = pow(1-x*pow(xi, i, q), -1, q)
            u = (p**m-(p-1)**m) % q
            v = pow(p, m, q)*pow(f0, -1, q) % q
            assert u == (f0-f1)*v % q
            ratios.append((u, v))
        (u, v), (a, b) = ratios
        assert u*b % q == a*v % q != 0
        count += 1
    return count


def normalize(xs, m):
    scale = pow(next(i for i in xs if i), -1, m)
    return tuple(x*scale % m for x in xs)


def lines(k, m):
    # At 5 use the signed interchange, at 7 use coordinates 1,2,4.
    t = (k-1)//2
    points = set()
    for i in range(t):
        points.update((0,)*i+(1,)+a for a in product(range(m), repeat=t-1-i))
    assert len(points) == (m**t-1)//(m-1)
    free = fixed = 0
    while points:
        a = next(iter(points))
        orbit = set()
        for _ in range(t):
            orbit.add(a)
            a = normalize((a[1], -a[0]) if k == 5 else a[1:]+a[:1], m)
        assert len(orbit) in (1, t)
        fixed += len(orbit) == 1
        free += len(orbit) == t
        points.difference_update(orbit)
    assert fixed <= t
    if (k, m) == (7, 73):
        assert (free, fixed) == (1800, 3)
    return free, fixed


def proper_projection():
    # Synthetic rank-two relation space on three odd coordinates.
    m = 13
    def image(a):
        return ((a[0]-a[2]) % m, (a[1]-a[2]) % m)
    counts = {}
    for a in product(range(m), repeat=3):
        v = image(a)
        counts[v] = counts.get(v, 0)+1
        assert image(tuple((x+1) % m for x in a)) == v
        assert image(a[1:]+a[:1]) == ((v[1]-v[0]) % m, -v[0] % m)
    assert len(counts) == m*m and set(counts.values()) == {m}
    return sum(counts.values())


def margins():
    for k in range(5, 502):
        if prime(k):
            t = (k-1)//2
            assert (2*k)**2*k**t < 32**t*k**(2*t-2)
            if k in (5, 7):
                assert (2*k)**2*k**t < 4*32**t
    assert 2*32+6*32+10+32 <= 300
    assert 8+128*40+300+1 < 2**13
    assert 12800 <= 7**5 and max(8*680, 3*2**13) < 2**15
    assert max(2**15*2*27, 2**12*2*81) <= 2**21


if __name__ == "__main__":
    fields = [(3, 5, 31), (3, 7, 211), (5, 7, 71)]
    print(sum(fibres(*row) for row in fields), "local lists")
    print(sum(trace(m, q) for _, m, q in fields), "trace quotient identities")
    print(proper_projection(), "synthetic projection inputs")
    for k, m in ((5, 7), (5, 13), (7, 11), (7, 13), (7, 73)):
        print(k, m, "free and fixed projective orbits", lines(k, m))
    margins()
    print("Class and height margins passed")
