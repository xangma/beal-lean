"""Light arithmetic checks for CubicTraceUnit.md. No equality search."""
from math import comb, factorial, gcd, isqrt, prod


def prime(p):
    return p > 1 and all(p % j for j in range(2,isqrt(p)+1))


def power_sums(m):
    # Coefficients of power sums in C by Newton's recurrence.
    coeff = [(-1)**j * comb(m,j) for j in range(m+1)]
    sums = [[m]]
    for j in range(1,m+1):
        poly = [0]*(j+1)
        poly[1] = -j*coeff[j]
        for i in range(1,j):
            for k,c in enumerate(sums[j-i]):
                poly[k+1] -= coeff[i]*c
        assert poly[0] == 0 and poly[j] == m**j
        sums.append(poly)
    return sums[-1][1:]


def split_checks(m,p):
    assert prime(p) and (p-1)%m == 0
    roots = [z for z in range(1,p) if pow(z,m,p) == 1]
    assert len(roots) == m
    poly = power_sums(m)
    count = 0
    for x in range(1,p):
        A = pow(x,m,p)
        if A == 1:
            continue
        C = pow(1-A,-1,p)
        P = [pow(1-z*x,-1,p) for z in roots]
        u = [(t**m-(t-1)**m)%p for t in P]
        assert all((t**m-C*w)%p == 0 for t,w in zip(P,u))
        assert prod(P)%p == C and (sum(P)-m*C)%p == 0
        assert prod(u)%p == 1 and sum(pow(w,-1,p) for w in u)%p == m
        assert (sum(u)-sum(c*C**j for j,c in enumerate(poly)))%p == 0
        count += 1
    # Synthetic local controls with v_p(C)=-n. Lift all m simple roots.
    for n in (1,2,4):
        A = 1-p**n
        for z in roots:
            t = z
            for j in range(1,n+1):
                mod = p**(j+1)
                t = (t-(t**m-A)*pow(m*t**(m-1),-1,mod))%mod
                assert (t**m-A)%mod == 0
            assert gcd(1-t,mod) == (p**n if z == 1 else 1)
        assert sum(n-m*(n if z==1 else 0) for z in roots) == 0
    return count


def controls(m,ell):
    assert prime(m) and prime(ell) and ell>m and ell%3 == 2
    assert (6*factorial(m)-1)%ell == 0
    L = 6*m*ell**2
    for B in (31,1+3*m**(m*m)):
        assert B%3 == 1 and L**3 < 2**124
        for eps,delta in [(1,-1),(1,1),(-1,1)]:
            # Work only modulo ell^2 for the large parameter.
            N0 = pow(2,4*B,ell**2)
            a = pow(eps*N0+ell,pow(3,-1,ell*(ell-1)),ell**2)
            V0 = (3*m+6*m*((a-3*m)*pow(6*m,-1,ell**2)%ell**2))
            assert 0<V0<L and V0%2 and V0%(3*m) == 0
            assert (V0**3-eps*N0)%ell**2 == ell
            if B == 31:
                N = 2**(4*B)
                V = V0+L*N if eps == delta == 1 else V0
                W = delta*(V**3-eps*N)
                assert W > 1
                assert gcd(W,6*m*N) == gcd(V,N) == 1 and W%ell**2 == delta*ell%ell**2
                assert max(N,V**3,W) == (N if delta<0 else W if eps<0 else V**3)


if __name__ == '__main__':
    checked = 0
    for m,p,ell in [(5,11,719),(7,29,11),(11,23,53),(13,53,17)]:
        checked += split_checks(m,p)
        controls(m,ell)
    print(checked, "split parameters, 12 local profiles, 12 full and 12 modular controls")
