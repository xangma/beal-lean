"""Exact generalized lattice tests. No three-power seed is presumed."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd, prod

from verify_cubic_jacobi import factors


@cache
def mult(x):
    return gcd(*factors(x).values()) if x > 1 else 0


def check(X, Y, a, b, c, stats):
    H = X+Y
    P, Q, R = X//a, Y//b, H//c
    step = a*b*c
    rows = {}
    for sign in (1, -1):
        l = (-sign*b*pow(P, -1, R)) % R
        m, n = (l*P+sign*b)//R, (l*Q-sign*a)//R
        x, y, h = a*m, b*n, c*l
        assert x+y == h and 0 < h < H and x*y != 0
        assert m*Q-n*P == sign*c and m*R-l*P == sign*b and l*Q-n*R == sign*a
        assert (x > 0 and y > 0) == (l*(Y if sign == 1 else X) > a*b)
        rows[sign] = x, y, h
        if min(x, y) < 0:
            continue
        g = gcd(x,y)
        losses = gcd(n,l), gcd(m,l), gcd(m,n)
        assert g == prod(losses)
        assert all(gcd(g,d) == loss for d,loss in zip((a,b,c),losses))
        for v, w, d, t, loss in zip((X,Y,H), (x,y,h), (a,b,c), (m,n,l), losses):
            retained, extra = d//loss, t//(g//loss)
            assert retained == gcd(v,w//g) and gcd(v,extra) == 1
            assert w//g == retained*extra
            assert mult(w//g) == gcd(mult(retained),mult(extra))
            assert (w//g > 1 and mult(w//g) >= 3) == (gcd(mult(retained),mult(extra)) >= 3)
            if extra > 1 and mult(extra) < 3:
                stats['weak cofactor'] += 1
        stats['positive'] += 1
        stats['normalization'] += g > 1
    assert tuple(sum(z) for z in zip(*rows.values())) == (X,Y,H)
    assert gcd(gcd(*rows[1]),gcd(*rows[-1])) == 1
    num = sum(min(row)>0 for row in rows.values())
    stats[num] += 1
    represented = any(c-u*Q > 0 and (c-u*Q) % P == 0 for u in range(1,c//Q+1))
    assert (num == 2) == (not represented)
    assert num or c > P*Q
    # Enumerate every positive lattice point independently by its x-coordinate.
    inv = pow(b, -1, c)
    nearest = Counter()
    for x in range(a, H, a):
        y0 = b*((-x*inv) % c or c)
        for y in range(y0, H-x, b*c):
            stats['points'] += 1
            h = x+y
            det = x*Y-y*X
            assert det and det % step == 0
            sign = 1 if det > 0 else -1
            X1,Y1,h1 = rows[sign]
            assert min(X1,Y1)>0
            d = abs(det)//step
            assert h <= d*h1 and (h == d*h1) == ((x,y) == (d*X1,d*Y1))
            nearest[sign] += h == d*h1
            if h == d*h1:
                stats['nearest'] += 1
            g = gcd(x,y)
            U,V,W = x//g,y//g,h//g
            ds = gcd(X,U),gcd(Y,V),gcd(H,W)
            inverse = (abs(U*Y-V*X) == prod(ds)
                       and all(j % k == 0 for j,k in zip((a,b,c),ds))
                       and W*(step//prod(ds)) < H)
            assert inverse == (h == d*h1)
    for sign, row in rows.items():
        assert nearest[sign] == ((H-1)//row[2] if min(row)>0 else 0)


if __name__ == '__main__':
    limit = 2000
    divisors = {}
    for x in range(2, limit+1):
        rad = prod(factors(x))
        if x % (rad*rad) == 0:
            divisors[x] = [d for d in range(2,x) if x % (d*rad) == 0]
    stats = Counter()
    for X,Y in product(divisors, repeat=2):
        if X+Y in divisors and gcd(X,Y) == 1:
            stats['seeds'] += 1
            for a,b,c in product(divisors[X], divisors[Y], divisors[X+Y]):
                check(X,Y,a,b,c,stats)
    print(stats)
