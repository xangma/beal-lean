"""Independent small-field checks for JointRemainderTraces.md, no label search."""

from itertools import product
from math import isqrt


def chi(a, p):
    t = pow(a, (p-1)//2, p)
    return -1 if t == p-1 else t


def trace(p, a2, a4, a6):
    return -sum(chi(((x+a2)*x+a4)*x+a6, p) for x in range(p))


def inert(p, rad, a2, real, skew):
    """Curve y²=x³+a2*x²+(real+skew*sqrt(rad))*x, with rad inert."""
    assert chi(rad, p) == -1

    # F_(p²) as pairs. Its character is chi of the norm.
    def norm(a):
        return (a[0]**2-rad*a[1]**2) % p

    def plus(a, b):
        return ((a[0]+b[0]) % p, (a[1]+b[1]) % p)

    def times(a, b):
        return ((a[0]*b[0]+rad*a[1]*b[1]) % p, (a[0]*b[1]+a[1]*b[0]) % p)

    def scale(t, a):
        return (t*a[0] % p, t*a[1] % p)

    def inv(a):
        return scale(pow(norm(a), -1, p), (a[0], -a[1]))

    zero, one = (0, 0), (1, 0)
    a = (a2 % p, 0)
    b, bc = (real % p, skew % p), (real % p, -skew % p)
    assert norm(b) and (a2**2-4*real) % p == (4*real) % p
    field = list(product(range(p), repeat=2))
    iota = next(t for t in field if times(t, t) == (-2 % p, 0))
    count_trace = -sum(chi(norm(times(x, plus(times(x, plus(x, a)), b))), p)
                       for x in field)

    # Independent fixed point count for the degree-2p endomorphism D.
    # Coefficients in ascending order. Zero polynomial is [] after trimming.
    def trim(f):
        while f and f[-1] == zero:
            f.pop()
        return f

    def mul(f, g):
        h = [zero]*(len(f)+len(g)-1)
        for i, x in enumerate(f):
            for j, y in enumerate(g):
                h[i+j] = plus(h[i+j], times(x, y))
        return trim(h)

    def gcd_degree(f, g):
        f, g = trim(f[:]), trim(g[:])
        while g:
            c = inv(g[-1])
            while len(f) >= len(g):
                k = len(f)-len(g)
                t = times(f[-1], c)
                for j, y in enumerate(g):
                    f[k+j] = plus(f[k+j], scale(-1, times(t, y)))
                trim(f)
            f, g = g, f
        return len(f)-1

    # x^p+a2+bc/x^p = -2x, y^p(1-bc/x^(2p)) = iota^3 y.
    # P'(x)=2x^p and P(0) != 0. Count geometric roots by gcd degrees.
    P = [zero]*(2*p+1)
    P[0], P[p], P[p+1], P[2*p] = bc, a, (2, 0), one
    S = [zero, b, a, one]
    Q = [scale(-1, bc)] + [zero]*(2*p-1) + [one]
    for _ in range((p-1)//2):
        Q = mul(Q, S)
    zero_y = gcd_degree(P, S)
    for sign in (1, -1):
        eq = Q[:]
        eq[2*p] = plus(eq[2*p], scale(2*sign, iota))
        # D fixes infinity, x=0 maps to infinity. A root with y!=0 gives two points.
        t = 2*p - zero_y - 2*gcd_degree(P, eq)
        assert t*t == 4*p - 2*chi(-2, p)*count_trace
    return 2*p - chi(-2, p)*count_trace


def quartic(p, sign, z, w):
    # a=8, square coefficient 1. w is the other companion's square root.
    rad, u = -8*sign, 8*z
    a2, real, skew = 4*u, 2*u*u, 16*w
    if chi(rad, p) == -1:
        out = inert(p, rad, a2, real, skew)
        assert isqrt(2*out)**2 == 2*out
        return out
    h = next(i for i in range(p) if (i*i-rad) % p == 0)
    t, tc = (trace(p, a2, real+e*skew*h, 0) for e in (1, -1))
    assert t == chi(-2, p)*tc
    return t*t


def mixed(p, sign, z, w):
    # a=12, signed cubic coordinate ±6z², square coefficient 1.
    t = trace(p, 0, sign*216*z*z, 24*w)
    assert t == chi(-1, p)*trace(p, 0, sign*216*z*z, -24*w)
    return t*t


def main():
    # All four odd residue classes modulo eight. Include 3 on the quartic side.
    primes = (3, 5, 7, 17)
    assert {p % 8 for p in primes} == {1, 3, 5, 7}
    for d, C, test in ((4, 8, quartic), (6, 2592, mixed)):
        split = inert_count = count = 0
        for p in primes:
            if d == 6 and p == 3:
                continue
            for M, N in [(1, i) for i in range(p)]+[(0, 1)]:
                z = M*N % p
                x, y = ((M**d+e*(C//4)*N**d) % p for e in (1, -1))
                assert (x*x-y*y-C*z**d) % p == 0
                if x*y == 0:
                    continue
                values = test(p, 1, z, y), test(p, -1, z, x)
                assert all(0 <= v <= 4*p for v in values)
                if d == 4:
                    for sign in (1, -1):
                        if chi(-8*sign, p) == -1:
                            inert_count += 1
                        else:
                            split += 1
                count += 1
                if N == 0:
                    assert (x, y, z) == (1, 1, 0)
                    if p == 5:
                        assert values == ((2, 18) if d == 4 else (0, 0))
                    print(f"d={d}, prime {p}, boundary q times projective traces {values}")
        print(f"d={d}, {count} good parameter pairs"
              + (f", {split} split and {inert_count} inert reductions" if d == 4 else ""))


if __name__ == "__main__":
    main()
