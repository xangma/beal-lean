"""Arithmetic controls for TangentRows.md. Python standard library."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import gcd, lcm, prod

from verify_auxiliary_divisibility import basis


def bezout(a,b):
    if not b:
        return a,1,0
    d,x,y = bezout(b,a%b)
    return d,y,x-(a//b)*y


def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def area(a,b):
    return a[0]*b[1]-a[1]*b[0]


def data(roots,labels,stats):
    r,s,u = labels
    p = tuple(x**(e-1) for x,e in zip(roots,labels))
    grad = tuple(x*y for x,y in zip(p,(r,s,-u)))
    h,g = gcd(*labels),gcd(*grad)
    N = tuple(x//g for x in grad)
    t,x,y = bezout(*N[:2])
    v = (N[1]//t,-N[0]//t,0)
    w = (x*N[2],y*N[2],-t)
    assert cross(v,w) == N
    rows = [(x*a,x*b) for x,a,b in zip(p,v,w)]
    minors = cross(*zip(*rows))
    L = prod(p)*h//g
    assert minors == tuple(L*a//h for a in (r,s,-u))
    assert gcd(*minors) == L and gcd(*(x for row in rows for x in row)) == 1
    assert dot(N,v) == dot(N,w) == 0
    stats['gradients'] += 1
    stats['g>h'] += g>h
    stats['h>1'] += h>1
    return p,v,w,rows,L


def gram_det(rows):
    # Fraction-free elimination on a positive definite Gram matrix.
    mat = [[dot(x,y) for x in rows] for y in rows]
    prev = 1
    for j in range(len(mat)-1):
        pivot = mat[j][j]
        assert pivot > 0
        for i in range(j+1,len(mat)):
            for k in range(j+1,len(mat)):
                val = pivot*mat[i][k]-mat[i][j]*mat[j][k]
                assert val % prev == 0
                mat[i][k] = val//prev
        prev = pivot
    return mat[-1][-1]


def check(roots,labels,stats):
    p,v,w,rows,L = data(roots,labels,stats)
    A,B,C = roots
    r,s,u = labels
    X,Y,H = terms = tuple(x**e for x,e in zip(roots,labels))
    T = prod(terms)
    assert X+Y == H and 2*H < T
    # Find a bounded pair of tangent rows attaining the minor gcd.
    h = gcd(*labels)
    signed = (r,s,-u)
    for i,j,k in permutations(range(3)):
        if gcd(labels[j],labels[k]) == h:
            _,x,y = bezout(labels[j],labels[k])
            x *= signed[j]//labels[j]
            y *= signed[k]//labels[k]
            pair = tuple(y*a-x*b for a,b in zip(rows[j],rows[k]))
            assert abs(area(rows[i],pair)) == L
            assert 2*(abs(y)*terms[j]+abs(x)*terms[k]) <= T
            stats['basis pairs'] += 1
            break
    # Scale projected exponent coordinates by den to stay integral.
    den = lcm(r,s,u*H,2)
    g = gcd(*(d*e for d,e in zip(p,labels)))
    for twice in (2,3,4):
        cap = twice*lcm(*labels)//2
        points = []
        jets = []
        for i,j,k in basis(labels,cap):
            m = A**i*B**j*C**k
            da,db,dc = i*m//A,j*m//B,k*m//C
            jets.append((i+j+k,m,da,db,dc))
            # Taylor subtraction kills the full first jet.
            assert m-da*A-db*B-dc*C == (1-i-j-k)*m
            if twice == 2 and i+j+k >= 2:
                assert 2*(i+j+k)*m <= T
            z = (i*den//r+k*X*den//(u*H),j*den//s+k*Y*den//(u*H))
            assert min(z)>=0 and sum(z)<=den*twice//2
            for tangent in (v,w):
                assert (
                    dot((da,db,dc),tangent)*den*A*B ==
                    m*(z[0]*r*tangent[0]*B+z[1]*s*tangent[1]*A))
            points.append(z)
        assert area((r*v[0],r*w[0]),(s*v[1],s*w[1])) == -r*s*u*H//(C*g)
        if twice == 2:
            jets.sort(key=lambda t: t[0])
            jets[1:4] = reversed(jets[1:4])
            # First four columns are constant, c, b, a in this order.
            assert [t[1] for t in jets[:4]] == [1,C,B,A]
            N = len(jets)
            kernel = [[(u*H-r*X-s*Y)//h, -u*p[2]//h, s*p[1]//h, r*p[0]//h]+[0]*(N-4)]
            for idx,(deg,m,da,db,dc) in enumerate(jets[4:],4):
                row = [(deg-1)*m,-dc,-db,-da]+[0]*(N-4)
                row[idx] = 1
                kernel.append(row)
            phi = [[t[1] for t in jets]]+[
                [dot(t[2:],vec) for t in jets] for vec in (v,w)]
            assert all(dot(x,y)==0 for x in kernel for y in phi)
            assert gram_det(kernel)*h*h == gram_det(phi)*g*g
            assert max(abs(area((b[0]-a[0],b[1]-a[1]),(c[0]-a[0],c[1]-a[1])))
                       for a,b,c in combinations(points,3)) == den**2
        stats['spaces'] += 1


def main():
    synthetic = Counter()
    for roots,labels in product(permutations((2,3,5,7),3),product((3,4,5,7),repeat=3)):
        data(roots,labels,synthetic)
        assert gcd(*labels) in {gcd(x,y) for x,y in combinations(labels,2)}
    print("formal gradients only",synthetic)
    powers = defaultdict(list)
    for a in range(2,142):
        e = 2
        while a**e <= 20000:
            powers[a**e].append((a,e))
            e += 1
    sums = Counter()
    for X,Y in product(powers,repeat=2):
        if X+Y in powers and gcd(X,Y) == 1:
            for triple in product(powers[X],powers[Y],powers[X+Y]):
                roots,labels = zip(*triple)
                check(roots,labels,sums)
    print("relaxed sums",sums)


if __name__ == '__main__':
    main()
