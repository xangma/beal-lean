"""Finite controls for AuxiliaryDivisibility.md, using only the standard library."""
from itertools import product
from math import comb, gcd, lcm, prod


def rank(rows, p):
    """Sparse elimination over F_p, with rows given as index-to-entry dicts."""
    pivots = {}
    for row in rows:
        v = {k: x % p for k,x in row.items() if x % p}
        while v:
            j = max(v)
            if j not in pivots:
                inv = pow(v[j], -1, p)
                pivots[j] = {k: x*inv % p for k,x in v.items()}
                break
            t = v[j]
            for k,x in pivots[j].items():
                v[k] = (v.get(k,0)-t*x) % p
                if not v[k]:
                    del v[k]
    return len(pivots)


def basis(labels, cap):
    r,s,u = labels
    L = lcm(*labels)
    x,y,z = (L//e for e in labels)
    for h in range(min(u,cap//z+1)):
        for j in range((cap-h*z)//y+1):
            for i in range((cap-h*z-j*y)//x+1):
                yield i,j,h


def intersections():
    total = 0
    for labels in [(3,3,3),(3,4,5),(4,5,4),(5,3,7)]:
        r,s,u = labels
        L = lcm(*labels)
        for i,j,k in product(*[(0,1,e,e+1) for e in labels]):
            cost = i*(L//r)+j*(L//s)+k*(L//u)
            for cap in [cost-1,cost,cost+L]:
                if cap < 0:
                    continue
                # Project the c^k multiplication matrix away from the
                # common coordinate subspace for a^i and b^j.
                cols = []
                for a,b,c in basis(labels,cap-k*(L//u)):
                    q,h = divmod(c+k,u)
                    cols.append({(a+r*t,b+s*(q-t),h): comb(q,t)
                                 for t in range(q+1)})
                projected = [{v:x for v,x in col.items() if v[0]<i or v[1]<j}
                             for col in cols]
                expected = len(list(basis(labels,cap-cost)))
                for p in (2,3,7):
                    assert rank(cols,p) == len(cols)
                    assert len(cols)-rank(projected,p) == expected
                    total += 1
    print(total, "truncated intersection dimensions")


def ball(weights, bound):
    if not weights:
        yield ()
        return
    w = weights[-1]
    for x in range(-(bound//w),bound//w+1):
        for tail in ball(weights[:-1],bound-w*abs(x)):
            yield tail+(x,)


def minima():
    tests = 0
    for weights in [(1,), (1,1,2), (1,2,3,5), (1,2,7,19), (1,4,5,8)]:
        for T in range(1,16):
            predicted = sorted([T]+[w+min(w%T,(-w)%T) for w in weights[1:]])
            vectors = []
            for coeffs in ball(weights,predicted[-1]):
                val = sum(x*w for x,w in zip(coeffs,weights))
                if val % T == 0:
                    norm = sum(abs(x)*w for x,w in zip(coeffs,weights))
                    vectors.append((norm,val,dict(enumerate(coeffs))))
            assert min(t for t,v,_ in vectors if v) == T
            # A nonzero minor mod p certifies rational independence.
            # Hadamard via row l1 <= 32 and dimension <= 4 gives the converse.
            assert predicted[-1] <= 32
            for t in range(predicted[-1]+1):
                assert rank((row for norm,_,row in vectors if norm<=t),2147483647) == sum(
                    x<=t for x in predicted)
                tests += 1
    print(tests, "ball rank checks")


def sums():
    count = 0
    for roots,labels in [((3,4,5),(2,2,2)), ((2,11,5),(2,2,3)),
                         ((2,7,3),(5,2,4)), ((2,3,5),(4,2,2))]:
        terms = [a**e for a,e in zip(roots,labels)]
        X,Y,H = terms
        assert X+Y == H and gcd(X,Y) == 1
        T = prod(terms)
        for half in range(11):
            cap = half*lcm(*labels)//2
            mons = list(basis(labels,cap))
            weights = [prod(a**e for a,e in zip(roots,m)) for m in mons]
            assert weights[0] == 1
            for m,w in enumerate(weights[1:],1):
                idx = next(i for i,e in enumerate(mons[m]) if e)
                parent = list(mons[m])
                parent[idx] -= 1
                assert w == roots[idx]*weights[mons.index(tuple(parent))]
                assert (w-w%T) % X == (w-w%T) % Y == (w-w%T) % H == 0
            if half >= 6:
                assert X**2*Y+X*Y**2 == T
                assert (2*labels[0],labels[1],0) in mons
                assert (labels[0],2*labels[1],0) in mons
            count += 1
    print(count, "relaxed sum spaces")


if __name__ == '__main__':
    intersections()
    minima()
    sums()
