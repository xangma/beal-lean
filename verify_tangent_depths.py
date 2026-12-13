"""Finite checks for TangentDepths.md using exact integer arithmetic."""
from itertools import permutations, product
from math import gcd, prod


def crt(values, moduli):
    modulus = prod(moduli)
    return sum(v * (modulus // m) * pow(modulus // m, -1, m)
               for v, m in zip(values, moduli, strict=True)) % modulus


def depth(x, p):
    assert x
    d = 0
    while x % p == 0:
        x //= p
        d += 1
    return d


def check_scale(r, s, u):
    labels = r, s, u
    I, J, F = (crt(row, labels) for row in
               [(-1, 0, 0), (0, -1, 0), (1, 1, 0)])
    data = []
    for p in (3, 5, 7, 11, 13, 17, 19):
        c = min(depth(t, p) for t in (r-s, u-s, r-u))
        a, b = (r-s)//p**c, (u-s)//p**c
        if a*b*(a-b) % p:
            gap = (1, 2, 100)[len(data) % 3]
            mod = p**(gap+1)
            data.append((p, c+gap, mod, b*pow(a, -1, mod)+p**gap))
    mods = [row[2] for row in data]
    M = crt([row[3] for row in data], mods)
    S = 1 + prod(mods)
    V = S-M
    bases = []
    for e, powers in zip(labels, [(I+1,J,F-1), (I,J+1,F-1), (I,J,F)], strict=True):
        assert all(t % e == 0 for t in powers)
        bases.append(prod(x**(t//e) for x, t in zip((M,V,S), powers, strict=True)))
    A, B, C = bases
    X, Y, H = A**r, B**s, C**u
    assert X+Y == H and gcd(X,Y) == (H//S)*gcd(M,V) > 1
    K = (r-u)*X+(s-u)*Y
    for p, d, _, _ in data:
        assert A*B*C % p and depth(K, p) == d
    return len(data)


def check_content(k, l, Z):
    g = gcd(k, Z**(l-1))
    q = 1 if g == 1 else (2 if k == 4 else k)
    assert Z % q == 0 and q**l % g == 0
    assert (abs(l-k)*Z**l//g) % ((Z//q)**l) == 0
    if q > 1:
        assert Z % (q*gcd(l, Z)) == 0 and g == k


if __name__ == '__main__':
    labels = (3, 4, 5, 7, 11, 13)
    checks = [check_scale(*row) for row in permutations(labels, 3)]
    print(len(checks), 'scale constructions,', sum(checks), 'local depths')
    pairs = list(product(permutations(labels, 2), range(2, 257)))
    for (k, l), Z in pairs:
        check_content(k, l, Z)
    print(len(pairs), 'content checks')
