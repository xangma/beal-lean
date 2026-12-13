"""Direct local powers versus the Eisenstein formulas and quotient tests."""
from itertools import combinations_with_replacement, product
from math import gcd, lcm, prod

from verify_cubic_collisions import mu
from verify_cubic_jacobi import factors, chi as jacobi


def character(x, y):
    g = x*x+x*y+y*y
    f = factors(g)
    t = x*pow(y, -1, g) % g

    def symbol(z):
        ans = 0
        for q, a in f.items():
            if q == 3:
                continue
            roots = [pow(t, i, q) for i in range(3)]
            assert len(set(roots)) == 3
            ans += a*roots.index(pow(z, (q-1)//3, q))
        return ans % 3

    return g, f, t, symbol


def primary(x, y, d):
    a, b = (x, -y) if not d else ((2*x+y)//3, (x-y)//3)
    for k in range(3):
        if b % 3 == 0:
            assert a % 3
            return k, b if a % 3 == 2 else -b
        a, b = -b, a-b
    raise AssertionError


def check(limit):
    counts = [0, 0]
    for h in range(3, limit+1):
        for x in range(1, h):
            y = h-x
            if gcd(x, y) != 1:
                continue
            g, f, t, symbol = character(x, y)
            d = f.get(3, 0)
            counts[d] += 1
            k, b = primary(x, y, d)
            Q = (g//3**d-1)//3 % 3
            assert symbol(t) == Q and symbol(3) == (-b//3) % 3
            for term, offset in [(x, 1), (y, 0), (h, 2)]:
                coeff = (k+d+offset) % 3
                for p in factors(term):
                    if p != 3:
                        assert symbol(p) == coeff*((p*p-1)//3) % 3
                if d or x*y*h % 27 == 0:
                    assert symbol(term) == coeff*Q % 3
                    if term % 3 == 0:
                        assert coeff == symbol(3) == 0
    print('primitive ordered sums by depth at 3:', counts)


def kernels():
    cases = drops = 0
    for n in range(1, 5):
        for b in combinations_with_replacement(range(1, 4), n):
            if sum(b) > 7:
                continue
            sizes = [3**k for k in b]
            t = tuple(s//3 for s in sizes)
            for c in product(range(3), repeat=n):
                def value(v):
                    return sum(x*y for x, y in zip(c, v)) % 3
                if value(t):
                    continue
                top = max(b)
                active = [i for i in range(n) if c[i]]
                drop = bool(active) and (n == 1 or
                    (len(active) == 1 and b.count(top) == 1 and b[active[0]] == top)
                    or (n == 2 and b[0] == b[1] and sum(c) % 3 == 0))
                count, largest = 0, 1
                diag = {tuple(j*x for x in t) for j in range(3)}
                for v in product(*(range(s) for s in sizes)):
                    if value(v):
                        continue
                    count += 1
                    w, order = v, 1
                    while w not in diag:
                        w = tuple(3*x % s for x, s in zip(w, sizes))
                        order *= 3
                    largest = max(order, largest)
                assert count == 3**(sum(b)-bool(active))
                assert largest == 3**(top-(n == 1)-drop)
                cases += 1
                drops += drop
    print('kernel cases, drops:', cases, drops)


def control(a, r, s, c, twist):
    x, h = a**r, c**3
    y = h-x
    g, f, t, symbol = character(x, y)
    assert all(k == 1 for k in f.values())
    phi = prod(q-1 for q in f)
    b = pow(y, pow(s, -1, phi), g)
    assert b**s > y and pow(b, s, g) == y
    roots = mu(x, y, g)
    z = 1 + g//7*((t-1)*pow(g//7, -1, 7) % 7)
    print('input', x, y, h, f, 'Q', symbol(t))
    for C in ([c, c*z % g] if twist else [c]):
        assert pow(C, 3, g) == h
        orders = []
        for w in (a, b, C):
            assert jacobi(w, f) == 1
            n = phi
            for p in factors(phi):
                while n % p == 0 and pow(w, n//p, g) in roots:
                    n //= p
            orders.append(n)
        print('bases', a, b, C, 'symbols', [symbol(w) for w in (a,b,C)],
              'orders', orders, 'E', lcm(*orders))


if __name__ == '__main__':
    check(192)
    kernels()
    control(2, 4, 13, 5, False)
    control(3, 5, 7, 8, True)
    control(10, 4, 11, 33, True)
    for x, y in [(256, 625), (81, 625)]:
        g, f, t, symbol = character(x, y)
        print('prior control', g, 'Q', symbol(t))
