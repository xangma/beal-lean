"""Exact checks for CubicJacobi.md. Uses no discrete logarithm oracle."""
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, lcm, prod

from verify_cubic_collisions import group, mu


def v2(n):
    return (n & -n).bit_length()-1


def capacities(b, active):
    n, top = len(b), max(b)
    order = sum(b)-1
    exponent = top-(n == 1)
    drop = (n == 1 and bool(active)) or (
        n > 1 and len(active) == 1 and b.count(top) == 1 and b[active[0]] == top
    ) or (n == 2 and b[0] == b[1] and len(active) == 2)
    return order, exponent, order-bool(active), exponent-drop


def kernel_tests():
    cases = drops = 0
    for n in range(1, 5):
        for b in combinations_with_replacement(range(1, 5), n):
            if sum(b) > 12:
                continue
            sizes = [2**i for i in b]
            diag = tuple(s//2 for s in sizes)
            for bits in product(range(2), repeat=n):
                active = [i for i in range(n) if bits[i]]
                if sum(diag[i] for i in active) % 2:
                    continue
                _, old, order, exponent = capacities(b, active)
                count, largest = 0, 1
                for v in product(*(range(s) for s in sizes)):
                    if sum(v[i] for i in active) % 2:
                        continue
                    count += 1
                    w, d = v, 1
                    while any(w) and w != diag:
                        w = tuple(2*x % s for x, s in zip(w, sizes))
                        d *= 2
                    largest = max(largest, d)
                assert count == 2**(order+1) and largest == 2**exponent
                cases += 1
                drops += exponent < old
    print('depth/character cases, exponent drops:', cases, drops)


def factors(n):
    out = {}
    for p in range(2, isqrt(n)+1):
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
    if n > 1:
        out[n] = 1
    return out


def signs(a, f):
    assert all(a % q for q in f)
    return [1 if pow(a, (q-1)//2, q) == 1 else -1 for q in f]


def chi(a, f):
    return prod(s**k for s, k in zip(signs(a, f), f.values()))


def support(limit):
    count = 0
    for h in range(3, limit+1):
        for x in range(1, (h+1)//2):
            y = h-x
            if gcd(x, y) != 1 or x*y*h % 8:
                continue
            g = h*h-x*y
            f = factors(g)
            assert g % 8 == 1
            assert all(chi(p, f) == 1 for p in factors(x*y*h))
            count += 1
    print('support sums:', count)


def split(a, b, c, u):
    x, y = a**4, b**4
    h = x+y
    g = h*h-x*y
    f = factors(g)
    assert pow(c, u, g) == h < c**u
    print(g, 'signs', [signs(z, f) for z in (a, b, c)])
    if g % 8 != 1:
        assert g == 447811 and chi(-1, f) == -1 and h % 8 == 2
        print("no descent", [chi(z, f) for z in (a, b, c)])
        return
    assert all(chi(z, f) == 1 for z in (a, b, c))
    for full in (True, False):
        depths, active = [], []
        for i, (p, k) in enumerate(f.items()):
            m = group(x, y, (a, b, c), p**k)[0]
            d = v2(p-1) if full else 1+v2(m)
            depths.append(d)
            if k % 2 and d == v2(p-1):
                active.append(i)
        print('full' if full else 'projected', depths, active, capacities(depths, active))


def modular_fourth(a, b, c, expected):
    x, y = a**5, b**7
    h = x+y
    q = h*h-x*y
    f = factors(q)
    assert f == expected and x*x > h and y*y > h
    assert gcd(a*b, c) == 1 and pow(c, 4, q) == h < c**4
    assert [chi(z, f) for z in (a, b, c)] == [1, 1, -1]
    for d in sorted(set(f) | {q}):
        roots = mu(x, y, d)
        orders = []
        for z in (a, b, c):
            n = lcm(*(p-1 for p in f))
            for p in factors(n):
                while n % p == 0 and pow(z, n//p, d) in roots:
                    n //= p
            orders.append(n)
        print(d, 'quotient orders', orders, 'exponent', lcm(*orders))
    M = lcm(*orders)
    O = prod(p-1 for p in f)//6
    W = (6 if len(f) > 1 else 1)*lcm(*((p-1)//6 for p in f))
    assert d == q and v2(M) == 2 and O % M == W % M == 0
    assert M > 560 and (W//2) % M != 0
    if len(f) == 2:
        assert O//2 == M == W == 22641228
    assert capacities([v2(p-1) for p in f], list(range(len(f))))[1::2] == (2, 1)
    seen = set()
    # Virtual third base H^(1/4). Compare fourth powers exactly.
    for v in product(range(-10, 11), range(-14, 15), range(-4, 5)):
        def size(sign):
            i, j, k = (max(0, sign*t) for t in v)
            return a**(4*i)*b**(4*j)*h**k
        if max(size(1), size(-1)) <= h**4:
            if prod(pow(z, t, q) for z, t in zip((a, b, c), v)) % q in roots:
                seen.add(v)
    axes = [(5,0,0), (0,7,0), (0,0,4)]
    assert seen == {tuple(i-j for i, j in zip(p, r)) for p in axes for r in axes}
    print(q, 'closed nonzero relations', len(seen)-1)


if __name__ == '__main__':
    kernel_tests()
    support(256)
    split(4, 5, 237026, 7)
    split(3, 5, 333213, 5)
    modular_fourth(4, 3, 254185, {8071033: 1})
    modular_fourth(3, 4, 567031979, {349: 1, 780733: 1})
