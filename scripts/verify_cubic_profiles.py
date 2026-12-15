"""Finite checks of the CRT construction without factoring the large G."""
from itertools import product
from math import gcd, isqrt, lcm, prod

from verify_cubic_jacobi import factors


def primes_one_mod(step):
    n = step+1
    while True:
        if all(n % j for j in range(2, isqrt(n)+1)):
            yield n
        n += step


def root(order, p, depth):
    """Exact order modulo p^depth, failing the defining power at depth+1."""
    modulus = p**depth
    for x in range(2, p):
        y = pow(x, (p-1)//order, p)
        if all(pow(y, order//j, p) != 1 for j in factors(order)):
            y = pow(y, p**(depth-1), modulus)
            if pow(y, order, modulus*p) == 1:
                y += modulus
            assert pow(y, order, modulus) == 1 != pow(y, order, modulus*p)
            return y
    raise AssertionError


def crt(pairs):
    m = prod(d for d, _ in pairs)
    return sum(z*(m//d)*pow(m//d, -1, d) for d, z in pairs) % m


def jacobi(a, n):
    sign = 1
    while a:
        while not a % 2:
            a //= 2
            if n % 8 in (3, 5):
                sign *= -1
        if a % 4 == n % 4 == 3:
            sign *= -1
        a, n = n % a, a
    return sign if n == 1 else 0


def check(r, s, u, extra):
    L = lcm(r, s, u)
    primes = primes_one_mod(36*r*s*u)
    q, p = next(primes), next(primes)
    ell = next(j for j in primes_one_mod(2*L) if j not in (q, p))
    c = 1
    while pow(3, q-1, q**(c+1)) == 1:
        c += 1
    n = c+extra
    cutoff = q**(n-c)
    assert cutoff > 4*L
    k = 18*q**(n+1)*p**2*ell**2
    m, w = 0, 1
    while w <= k or m % q == 0:
        m += 1
        w *= 3
    z = w+crt([(18,10-w), (q**(n+1), w*(root(3*L,q,n)-1)),
               (p*p,w*(root(3*L,p,1)-1)), (ell*ell,w*(root(2*L,ell,1)-1))])
    assert w < z < 2*w and z % 18 == 10
    X, Y = z**L, w**L
    H, G = X+Y, X*X+X*Y+Y*Y
    assert gcd(X,Y) == 1 and min(X,Y)**2 > H and G % 72 == 1
    assert H % ell == 0 and H % (ell*ell) and G % p == 0 and G % (p*p)
    assert G % q**n == 0 and G % q**(n+1)
    assert pow(Y, (q-1)*cutoff, q**n) == 1
    assert pow(Y, (q-1)*(cutoff//q), q**n) != 1
    unity = crt([(p,root(u,p,1)), (G//p,1)])
    assert pow(unity,u,G) == 1 and jacobi(unity,G) == 1
    assert pow(unity,(p-1)//3,p) == 1
    A, B = z**(L//r), w**(L//s)
    C = -pow(z,2*(L//u),G)*pow(w,-(L//u),G)*unity % G
    assert pow(C,u,G) == (H if u != 4 else G-H)
    assert all(jacobi(a,G) == 1 for a in (A,B,C))
    # Exhaust the horizontal residues in the half-open label box.
    t = X*pow(Y,-1,G) % G
    mu = {sgn*pow(t,j,G) % G for sgn in (-1,1) for j in range(3)}
    tested = 0
    for i,j,h in product(range(r),range(s),range(u)):
        v = i*(L//r)+j*(L//s)+h*(L//u)
        if v % L:
            continue
        value = pow(A,i,G)*pow(B,j,G)*pow(C,h,G)*pow(Y,-(v//L),G) % G
        assert (value in mu) == (i == j == h == 0)
        tested += 1
    assert tested == r*s*u//L
    # All integral scaled triples in the closed formal log body.
    axes = [(1,0,0), (0,1,0), (0,0,1)]
    expected = {tuple(a-b for a,b in zip(v,w1)) for v in axes for w1 in axes}
    actual = {v for v in product((-1,0,1),repeat=3) if sum(v) == 0 and
              all(prod(d for d,i in zip((X,Y,H),v) if i == sign) <= H
                  for sign in (-1,1))}
    assert actual == expected
    print((r,s,u), 'q,p,ell,n', (q,p,ell,n), 'height bits', H.bit_length(),
          'horizontal classes', tested, 'D multiple', cutoff)
    return tested


if __name__ == '__main__':
    labels = [(3,3,3),(4,4,4),(4,4,3),(3,4,4),(5,7,5),(3,3,7),
              (5,5,5),(4,3,5),(5,7,11),(11,7,5)]
    print('total classes',sum(check(*e,extra) for e in labels for extra in (1,2)))
