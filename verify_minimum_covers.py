"""Finite CRT controls for MinimumCovers.md. No factorization of row entries."""
from itertools import combinations, count, product
from math import gcd, prod

from verify_neighbor_carries import crt, prime


def outside(n, support):
    while (g := gcd(n, support)) > 1:
        n //= g
        support = g
    return n


def control(r, s, u):
    p = next(q for q in count(max(r, s, u)+1) if prime(q))
    w = (1+p*p)**r
    C = next(q for q in count(8*p*p+1, 8*p*p) if prime(q))
    m = C**u
    xi = -1
    if r == 4:
        xi = next(t for t in range(2, C) if pow(t, 4, C) == C-1)
        for h in range(1, u):
            xi -= (xi**4+1)*pow(4*xi**3, -1, C**(h+1))
            xi %= C**(h+1)
    f = next(q for q in count(5) if prime(q) and w*C*p % q)
    A, step = crt([(4*w*w, 1), (p*p, 1+p), (m, xi*pow(1+p*p, -s, m)), (f*f, f)])
    A += (1+2*m*w**s//step)*step
    X = A**r
    assert A > 2*m*w**s and A % (f*f) == f
    K = X*w**s
    z = -1
    for mod in [w*w, 4*w*w]:
        z = (z-(z**3+1-w)*pow(3*z*z, -1, mod)) % mod
    conditions = [(4*w*w, z), (m*p, 0)]
    conditions += [(q, 0) for q in range(2, 101) if prime(q) and w*C*p % q]

    axes = list(product(range(1, r), range(1, s), range(1, u)))
    avoid = prod(A**(r-i)-C**k*w**v for i,v,k in axes)

    def marker(poly):
        for q in count(101):
            if not prime(q) or avoid % q == 0 or K % q == 0 or any(n % q == 0 for n,_ in conditions):
                continue
            for a in range(1, q):
                if poly(1+X*a**3) % q == 0:
                    for b in (a, a+q):
                        if poly(1+X*b**3) % (q*q):
                            conditions.append((q*q, b))
                            return q

    beta = marker(lambda t: t)
    cover = {p} if s > 3 else set()
    ds = [d for d in range(2, s-2) if prime(d)]
    end = [v for v in [s-2, s-1] if prime(v)]
    if end:
        cover.add(beta)
    if s > 3:
        cover.add(marker(lambda t: K+t**s-t**(s-1)))
    for d in ds:
        cover.add(marker(lambda t: sum(t**i for i in range(d))))
    Z, step = crt(conditions)
    for retry in range(100):
        T = 1+X*Z**3
        B = T//w
        if gcd(B, avoid) == 1:
            break
        Z += step
    else:
        raise AssertionError("base gcd")
    Y = B**s
    assert T == w*B and B % (4*w) == 1 and gcd(X, Y) == 1
    assert B % beta == 0 and B % (beta*beta) and (X+Y) % m == 0 and (X+Y) % 4 == 2
    rows = set()
    upper = {}
    for i,v,k in axes:
        a, b, c = A**i, B**(s-v), C**k
        x, y = a*c*w**v, a*c*b*((T**v-1)//X)
        assert x*Y-y*X == a*b*c and (x+y) % c == x % a == y % b == 0
        for l,h,g in [(x,y,a*c), (X-x,Y-y,1)]:
            assert gcd(l,h) == g
            row = l//g, h//g, (l+h)//g
            assert min(row) > 1
            rows.add(row)
            if g > 1:
                assert upper.setdefault(v,row) == row
            elif i == v == k == 1:
                lower = row
    assert all(any(prod(row) % q == 0 and prod(row) % q**3 for q in cover) for row in rows)
    if s > 3:
        selected = [upper[v] for v in [1]+ds+end[:1]]
        # w and Z are deep throughout these uppers. B can witness at most one.
        assert all(row[0] % (1+p*p)**3 == 0 and row[1] % Z**3 == 0 for row in selected)
        deep = selected[:-1] if end else selected
        assert all(prod(row) % B**3 == 0 for row in deep+[lower])
        residual = [outside(prod(row), w*Z*B) for row in selected+[lower]]
        assert all(gcd(x,y) == 1 for x,y in combinations(residual,2))
        assert len(selected)+1 == len(cover)
    assert len(cover) == (1 if s == 3 else 3 if s == 4 else 2+len(ds)+len(end))
    print((r,s,u), len(axes), len(rows), len(cover))


if __name__ == '__main__':
    for labels in [(3,3,3),(4,4,4),(3,5,4),(5,7,3),(4,11,5),(7,13,7)]:
        control(*labels)
