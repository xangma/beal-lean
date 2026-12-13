"""Check the carry identities, residue constraint and relaxed grids."""
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt, prod

from verify_cubic_jacobi import factors


def prime(n):
    return all(n % j for j in range(2, isqrt(n)+1))


def direct(X, Y, a, b, c, sign):
    P, Q, R = X//a, Y//b, (X+Y)//c
    l = -sign*b*pow(P, -1, R) % R
    return (a*((l*P+sign*b)//R), b*((l*Q-sign*a)//R), c*l)


def grid(X, Y, axes, stats, witness=None):
    seed = X,Y,X+Y
    H = X+Y
    base = direct(X,Y,1,1,1,1)
    rows = {}
    for ds in product(*axes):
        pair = []
        for sign in (1,-1):
            D = sign*prod(ds)
            k = D*base[2]//H
            raw = direct(X,Y,*ds,sign)
            assert raw == tuple(D*t-k*z for t,z in zip(base,seed))
            g = gcd(*raw)
            assert g == gcd(D,k)
            row = tuple(t//g for t in raw)
            assert all(gcd(t,z) == d//gcd(g,d) for t,z,d in zip(row,seed,ds))
            if witness:
                p,w,s,j = witness(ds)
                assert min(row)>1 and gcd(p,prod(seed)) == 1
                assert row[1 if sign==1 else 0] % (p*p) in range(p,p*p,p)
                if sign == 1:
                    assert g == ds[0]*ds[2] and row[0] == w**(s-j)
                else:
                    assert g == 1
            pair.append(raw)
            rows[ds,sign] = (D//g,k//g,row,raw,g)
        assert tuple(map(sum,zip(*pair))) == seed and gcd(gcd(*pair[0]),gcd(*pair[1])) == 1
        stats['nodes'] += 1
    for (a,b,V,raw,g),(c,d,W,new,f) in combinations(rows.values(),2):
        delta = abs(a*d-b*c)
        assert (V == W) == (delta == 0)
        assert all(gcd(x,y) == gcd(x,delta) for x,y in zip(V,W))
        stats['pairs'] += 1
    for (ds,sign),(_,_,V,raw,g) in rows.items():
        for j,axis in enumerate(axes):
            for value in axis:
                if value <= ds[j] or value % ds[j]:
                    continue
                step = value//ds[j]
                target = (ds[:j]+(value,)+ds[j+1:],sign)
                _,_,W,new,f = rows[target]
                carry = step*raw[2]//H
                assert carry+(step*(H-raw[2])//H) == step-1
                assert new == tuple(step*x-carry*z for x,z in zip(raw,seed))
                assert gcd(g,f) == gcd(g,carry) and gcd(step,f) == gcd(step,carry)
                assert (carry == 0) == (V == W)
                assert min(raw)>0 or min(new)<0
                stats['zero' if not carry else 'nonzero'] += 1


def generalized():
    divisors = {}
    for x in range(2,2001):
        rad = prod(factors(x))
        if x % (rad*rad) == 0:
            divisors[x] = [d for d in range(2,x) if x % (d*rad) == 0]
    stats = Counter()
    for X,Y in product(divisors,repeat=2):
        if X+Y in divisors and gcd(X,Y) == 1:
            grid(X,Y,[divisors[t] for t in (X,Y,X+Y)],stats)
    print('generalized', stats)


def crt(pairs):
    m = prod(n for n,_ in pairs)
    return sum(t*(m//n)*pow(m//n,-1,n) for n,t in pairs) % m,m


def control(r,s,u,p,stats):
    assert prime(p) and p>max(r,s,u)
    C = 8*p*p+1
    while not prime(C):
        C += 8*p*p
    w = (1+p*p)**3
    J = C**u
    a,step = crt([(4*w*J,1),(p*p,1+p)])
    A = a+step*(2*J*w**s//step+1)
    X = A**r
    root = J-1
    if s == 4:
        t = next(i for i in range(2,C) if pow(i,4,C) == C-1)
        root = pow(t,C**(u-1),J)
    assert pow(root,s,J) == J-1
    b,step = crt([(X,pow(w,-1,X)),(J,root),(4*w,1),(p*p,1+p)])
    avoid = prod(A**i-C**k*w**v for i,k,v in product(range(1,r),range(1,u),range(1,s)))
    B = b+step
    while gcd(B,avoid)>1:
        B += step
    Y = B**s
    assert gcd(B,w*avoid) == 1 and B > X
    assert (X+Y)%J == 0 and (X+Y)%4 == 2 and gcd(X,Y)==1
    axes = [[D**i for i in range(1,e)] for D,e in zip((A,B,C),(r,s,u))]
    grid(X,Y,axes,stats,lambda ds:(p,w,s,axes[1].index(ds[1])+1))


def residue_test():
    count = 0
    for p in range(11,501):
        if not prime(p):
            continue
        for t in range(1,p-1):
            if any(pow(z,6,p)!=1 for z in (t,t+1)):
                continue
            assert (t*t+t+1)%p == 0
            assert len({sign*z%p for z in (t,t+1,t*(t+1)) for sign in (1,-1)}) == 6
            count += 1
    print('sixth-root pairs',count)


if __name__ == '__main__':
    generalized()
    residue_test()
    stats = Counter()
    for r,s,u in product((3,4,5), repeat=3):
        control(r,s,u,7,stats)
    print('relaxed',stats)
