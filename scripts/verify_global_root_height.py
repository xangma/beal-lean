"""Finite algebra controls for GlobalRootHeight.md. No search for integer sums."""
from itertools import permutations
from math import comb, gcd, prod


def component(k, start, edges):
    seen = {start}
    for _ in range(k):
        for a,b in edges:
            if a in seen or b in seen:
                seen.update([a,b])
    return len(seen)


def check_edges(k):
    assert component(k,0,[(i,(i+1)%k) for i in range(k)]) == k
    if k != 4:
        for b in range(k):
            edges = [(j*b%k,j*(b+1)%k) for j in range(1,k)]
            size = component(k,b,edges)
            if b in (0,k-1):
                assert size == k
            else:
                assert size == 2 if (2*b+1)%k == 0 else size >= 3


def check_field(k,m,p):
    assert p > m > k and gcd(m,p-1) == 1
    roots = [z for z in range(1,p) if pow(z,k,p) == 1]
    assert len(roots) == k
    inv = pow(m,-1,p-1)
    count = 0
    for V in range(1,p):
        if V in roots:
            continue
        factors = [V-z for z in roots]
        assert (prod(factors)-V**k+1)%p == 0
        for i,j,l in permutations(range(k),3):
            a,b,c = (pow(factors[h]*pow(factors[i],-1,p),inv,p) for h in (i,j,l))
            t = (c-a)*pow(b-a,-1,p)%p
            x = a*pow(b-a,-1,p)%p
            lam = (roots[i]-roots[l])*pow(roots[i]-roots[j],-1,p)%p
            assert t not in (0,1) and lam not in (0,1)
            coeffs = [comb(m,h)*(pow(t,h,p)-lam)%p for h in range(1,m+1)]
            assert any(coeffs[:2]) and bool(coeffs[0]) == (t != lam)
            assert sum(v*pow(x,m-1-jj,p) for jj,v in enumerate(coeffs))%p == 0
            y = pow((x+1)*pow(x,-1,p),m,p)
            assert (y*roots[i]-roots[j])*pow(y-1,-1,p)%p == V
            count += 1
    # Exercise the exceptional leading cancellation independently of the triples.
    for t in range(2,p):
        assert comb(m,2)*(t*t-t)%p
    return count


def main():
    count = 0
    for k,m,p in [(3,5,13),(4,7,17),(5,7,31),(7,11,29),(11,13,23)]:
        check_edges(k)
        count += check_field(k,m,p)
    assert 6*(4*3*3+2) == 76*3
    assert 76+2+9+9+1 <= 100
    assert 1+3*680//3+100 <= 2**10
    assert 2*4**3*2**10 == 2**17
    print(count, "field triples; edge and constant checks passed")


if __name__ == '__main__':
    main()
