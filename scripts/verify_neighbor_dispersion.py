"""Arithmetic controls for NeighborDispersion.md, using exact integer operations."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, prod

from verify_neighbor_carries import direct


def neighbors():
    # All power presentations of degrees >=2 through 20000, including hidden ones.
    powers = defaultdict(list)
    for a in range(2, 142):
        e = 2
        while a**e <= 20000:
            powers[a**e].append((a, e))
            e += 1
    stats = Counter()
    for X,Y in product(powers, repeat=2):
        H = X+Y
        if not (X < Y and H in powers and gcd(X,Y) == 1):
            continue
        for (A,r),(B,s),(C,u) in product(powers[X], powers[Y], powers[H]):
            stats['grids'] += 1
            I,J,K = r//2,s//2,u//2
            corner = F(I,r)+F(J-1,s)+F(K-1,u)-1
            omitted = sum(F(i,r)+F(v,s)+F(w,u) >= 1
                          for i,v,w in product(range(1,I+1),range(J),range(K)))
            assert 6*omitted >= r*s*u*max(0,corner)**3
            nodes = {(i,j,k): (A**i,B**j,C**k) for i,j,k in
                     product(range(1,r),range(1,s),range(1,u))}
            rows = defaultdict(set)
            for node,ds in nodes.items():
                i,j,k = node
                for sign in [1,-1]:
                    x,y,h = direct(X,Y,*ds,sign)
                    assert 0 < h < H and x*Y-y*X == sign*prod(ds)
                    if i <= I and j <= J and k <= K:
                        assert 0 < x < X and 0 < y < Y
                    if min(x,y) > 0:
                        g = gcd(x,y)
                        rows[x//g,y//g].add(node)
                        stats['positive'] += 1
            for (U,V),occ in rows.items():
                stats['targets'] += 1
                d = abs(U*Y-V*X)
                diag = gcd(U,X),gcd(V,Y),gcd(U+V,H)
                assert prod(diag) == d
                assert occ == {node for node,ds in nodes.items()
                               if all(a % b == 0 for a,b in zip(ds,diag))
                               and prod(ds)*(U+V) < H*d}
                i0,j0,k0 = map(min,zip(*occ))
                assert (i0,j0,k0) in occ
                box = [(i,j,k) for i,j,k in occ if i <= I and j <= J and k <= K]
                assert len(box)+omitted <= I*J*K
                for i,j,k in box:
                    assert A**i * B**(j-j0) * C**(k-k0) < X
                    assert A**(i-i0) * B**j * C**(k-k0) < Y
                stats['box_repeats'] += max(0,len(box)-1)
    print(stats)


def thresholds():
    # Synthetic rational log weights only. These need not arise from sums.
    cases = exits = 0
    for (r,s,u),lam,mu in product([(64,65,67),(65,131,137),(127,127,127),
                                    (83,257,263),(257,521,1031)],
                                   [F(1,10),F(1,2),F(63,64)], [F(63,64),F(1)]):
        n = int(min(s,u,r*mu/lam))
        a = lam/r
        strides = (ceil(F(s,n)),ceil(F(u,n)))
        b,c = strides[0]*mu/s,F(strides[1],u)
        assert a <= min(b,c)
        j0,k0 = [1+stride*(e//(16*stride)) for e,stride in zip((s,u),strides)]
        assert all(32*(1+e//(16*stride)) >= n for e,stride in zip((s,u),strides))
        for T in {lam, lam/2, F(40,n), F(399,10*n)}:
            if T > lam:
                continue
            cases += 1
            cap = (1+64*n*T/63)**2
            if n*T < 40:
                assert cap <= 42**2
                continue
            js,ks = [range(ceil(3*T/(10*h)),int(2*T/(5*h))+1) for h in (b,c)]
            assert cap <= 42**2 * len(js)*len(ks)
            for j,k in product(js,ks):
                l = ceil((T-b*j-c*k)/a)
                delta = a*l+b*j+c*k
                assert l > 0 and 1+l <= r//2
                assert j0+j*strides[0] <= s//2 and k0+k*strides[1] <= u//2
                assert delta >= T and all(0 <= delta-step < T for step in (a,b,c))
                exits += 1
    print(cases, 'thresholds,', exits, 'boundary nodes')


if __name__ == '__main__':
    neighbors()
    thresholds()
