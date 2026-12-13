"""Finite split controls and direct positive-box cover tests."""
from itertools import product
from math import gcd
from verify_neighbor_carries import crt, direct


def lift(z, f, p, n):
    for i in range(1,n):
        z = next(v for j in range(p) if f(v := z+j*p**i) % (p**(i+1)) == 0)
    return z


def digits(A,r,s,p,q):
    w,lower = 0,1
    for d in range(1,r):
        mod = A*lower
        t0,_ = crt([(p, -w*pow(lower,-1,p)),(q,(mod-w)*pow(lower,-1,q))])
        for t in range(t0,A,p*q):
            z = w+t*lower
            if z % (p*p) == 0 or (mod-z) % (q*q) == 0:
                continue
            if all((v := pow(z,j,mod)) % p == 0 and v % (p*p) and
                   (mod-v) % q == 0 and (mod-v) % (q*q) for j in range(2,s)):
                if gcd(z,A) == 1:
                    w = z
                    break
        else:
            raise ValueError('no digit')
        lower = mod
    return w


def order(a,p):
    return next(i for i in range(1,p) if pow(a,i,p)==1)


def check(r,s,u,P,Q):
    p,q = P[0],Q[0]
    a,m = crt([(4,1),(p,P[1]),(q,Q[1])])
    A = a+m*(p*q)**s
    X = A**r
    w = digits(A,r,s,p,q)
    t,_ = crt([(2*s,0),(p,P[3]),(q,Q[3])])
    C = 1+X*t**s
    b0 = pow(t,-1,C)
    for i in range(1,u):
        b0 = (b0-(b0**s+X)*pow(s*b0**(s-1),-1,C**(i+1))) % C**(i+1)
    B,m = crt([(4,1),(X,pow(w,-1,X)),(C**u,b0)]+
              [(l**3,lift(b,lambda z: z**s+X-C**u,l,3)) for l,_,b,_ in (P,Q)])
    B += m*X**2
    Y = B**s
    H = X+Y
    assert gcd(X,Y)==1 and H%4==2 and H%C**u==0 and (H-C**u)%(p*q)**3==0
    grid = {}
    orders = [[order(a,l) for a in (A,B,C)] for l in (p,q)]
    assert min(map(min,orders)) > 7
    for pos in product(range(1,r), range(1,s), range(1,u)):
        ds = tuple(a**j for a,j in zip((A,B,C),pos))
        rows = [direct(X,Y,*ds,e) for e in (1,-1)]
        assert tuple(map(sum,zip(*rows))) == (X,Y,H)
        for row,l,h in zip(rows,(p,q),(q,p)):
            g = gcd(*row)
            x,y,z = [a//g for a in row]
            assert min(x,y,z)>1 and x%l==0 and x%(l*l) and (x*y*z)%h
        grid[pos] = rows
    edges = 0
    for pos,rows in grid.items():
        for j,d in enumerate((A,B,C)):
            target = tuple(a+int(i==j) for i,a in enumerate(pos))
            if target not in grid:
                continue
            carries = [d*row[2]//H for row in rows]
            assert sum(carries)==d-1
            for row,new,k,l in zip(rows,grid[target],carries,(p,q)):
                assert k%l==0 and k>0
                assert tuple(d*v-k*z for v,z in zip(row,(X,Y,H)))==new
            edges += 1
    print((r,s,u),p,q,orders,len(grid),edges)


if __name__=='__main__':
    for data in [(3,3,3,(17,2,8,4),(23,2,4,5)),
                 (4,3,3,(17,3,6,13),(19,2,16,10)),
                 (3,3,4,(11,2,2,6),(17,3,7,14)),
                 (5,3,5,(17,6,9,3),(23,4,2,2)),
                 (4,4,3,(17,6,6,3),(19,3,9,7))]:
        check(*data)
