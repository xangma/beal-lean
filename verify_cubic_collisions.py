"""Exact finite checks of the short lattice, simplex and CRT controls."""
from math import gcd, lcm


def mu(x, y, d):
    t = x * pow(y, -1, d) % d
    return {sign * pow(t, i, d) % d for sign in (-1, 1) for i in range(3)}


def collisions(limit):
    count = 0
    for h in range(3, limit + 1):
        for x in range(1, h // 2 + 1):
            y = h - x
            if gcd(x, y) != 1:
                continue
            g = h*h - x*y
            roots = mu(x, y, g)
            assert len(roots) == 6
            pairs = {(a, b) for b in range(1, h) if gcd(b, g) == 1
                     for z in roots if 0 < (a := z*b % g) < b}
            assert pairs == {(x, y)}
            count += 1
    print(count, 'primitive sums')


def group(x, y, bases, d):
    roots = mu(x, y, d)
    group_set = roots.copy()
    orders = []
    for base in bases:
        powers = [1]
        z = base % d
        while z not in roots:
            powers.append(z)
            z = z*base % d
        orders.append(len(powers))
        group_set = {a*b % d for a in group_set for b in powers}
    return len(group_set)//len(roots), lcm(*orders), orders


def control(a, b, c, u, factors):
    x, y = a**4, b**4
    h = x+y
    g = h*h-x*y
    assert gcd(x, y) == 1 and pow(c, u, g) == h and c**u != h
    rem = g
    for d in factors:
        assert rem % d == 0 and gcd(d, rem//d) == 1
        rem //= d
    assert rem == 1
    roots = mu(x, y, g)
    def key(v):
        return min(v*z % g for z in roots)
    short = [a**i*b**j for i in range(h.bit_length()) for j in range(h.bit_length())
             if a**i*b**j < h]
    assert len(set(map(key, short))) == len(short)-1
    simplex = [a**i*b**j*c**k for i in range(5) for j in range(5) for k in range(u)
               if (i+j)*u+4*k <= 4*u]
    assert len(set(map(key, simplex))) == len(simplex)-1
    print('G, short classes, simplex classes:', g, len(short)-1, len(simplex)-1)
    for d in [*factors, g]:
        print(d, group(x, y, (a, b, c), d))
    if 49 in factors:
        print(7, group(x, y, (a, b, c), 7))


if __name__ == '__main__':
    collisions(256)
    control(4, 5, 237026, 7, [3, 7, 13, 37, 61])
    control(3, 5, 333213, 5, [49, 13, 19, 37])
