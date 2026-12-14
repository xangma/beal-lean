"""Finite local and algebraic checks for RankOneCubicRatio.md."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm


def primes(n):
    return [p for p in range(2,n+1) if all(p%q for q in range(2,isqrt(p)+1))]


def valuation(a,p):
    assert a
    v = 0
    while a%p == 0:
        v += 1
        a //= p
    return v


def local(p):
    # Unramified quadratic model theta^2 = b theta + a, Frobenius theta -> b-theta.
    b,a = (1,1) if p == 2 else (0,next(x for x in range(2,p) if pow(x,(p-1)//2,p) != 1))
    modulus = p**32

    def mul(z,t):
        x,y = z
        u,v = t
        return ((x*u+a*y*v)%modulus,(x*v+y*u+b*y*v)%modulus)

    def power(z,k):
        out = (1,0)
        while k:
            if k%2:
                out = mul(out,z)
            k //= 2
            z = mul(z,z)
        return out

    def depth(z,t):
        return valuation(gcd(modulus,z[0]-t[0],z[1]-t[1]),p)

    c = 1
    while c < 2*120:
        c *= p
    count = 0
    for i in range(min(p,8)):
        eta = (i,1)
        conjugate = (i+b,-1)
        left = power(eta,p)
        assert depth(left,conjugate) >= 1
        left,right = power(left,2*c),power(conjugate,2*c)
        v = depth(left,right)
        assert F(1,p-1) < v < 26
        for D in (1,2,3,5,p,p*p,p**4):
            assert depth(power(left,D),power(right,D)) == v+valuation(D,p)
            count += 1
    return count


def main():
    ps = primes(47)
    profiles = 0
    for m in ps[2:]:
        assert len({(2*i)%m for i in range(m)}) == m
        for b in range(4,101):
            t = F(b,3)
            assert t > F(m,m-1)
            e = lcm(m-1,t.denominator)
            excess = e*(t-1-F(1,m-1))
            assert excess == ((m-1)*b-3*m)//gcd(3,(m-1)*b) > 0
            assert t.denominator*t == b//gcd(3,b)
            assert (lcm(2,t.denominator)*(t+F(1,2))).denominator == 1
            profiles += 1
    lifts = 0
    for p in ps:
        for n in range(2,501):
            c,v = 1,F(1,n)
            while c < 2*n:
                v = min(p*v,1+v)
                c *= p
            assert v > F(1,p-1) and c <= 2*n*p
            lifts += 1
    local_tests = sum(local(p) for p in ps)
    identities = 0
    for m,p in [(5,11),(7,29),(11,23),(13,53)]:
        xi = next(z for z in range(2,p) if pow(z,m,p)==1)
        for x in range(1,p):
            if pow(x,m,p) == 1:
                continue
            s = [(1-x*pow(xi,i,p))%p for i in range(m)]
            for i in range(m):
                t = x*pow(xi,i,p)%p
                r = (t-xi)*pow(1-xi*t,-1,p)%p
                gamma = pow(s[i-1]*pow(s[(i+1)%m],-1,p),m,p)
                assert (gamma+r**m)%p == 0
                assert ((r-1)*(1-xi*t)-(1+xi)*(t-1))%p == 0
                identities += 1
    print(profiles,"depth profiles,",lifts,"lift bounds,",local_tests,
          "quadratic local tests,",identities,"ratio identities")


if __name__ == '__main__':
    main()
