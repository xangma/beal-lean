"""Check the finite quadratic-algebra templates, without sampling labels or primes."""

from fractions import Fraction as Q
from math import comb, gcd


def mul(a, b, d):
    # Pairs in Q[rho], rho^2=d.
    x, y = a
    z, w = b
    return x*z + d*y*w, x*w + y*z


def power(a, k, d):
    out = (1, 0)
    for _ in range(k):
        out = mul(out, a, d)
    return out


def norm(a, d):
    return a[0]**2 - d*a[1]**2


def times(f, g):
    # Binary form coefficients in increasing powers of the second variable.
    out = [0] * (len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return out


def check_basis(n, A, d, h):
    # Basis of O, or of the norm-two ideal for d=-6.
    half = (Q(1, 2), Q(1, 2))
    w = half if d == -3 else (0, 1)
    v = (h, 0)
    assert 4*d*(v[0]*w[1])**2 == (-3 if d == -3 else 4*d)*h*h
    R = [Q(norm(v, d), h), 2*w[0], Q(norm(w, d), h)]
    assert all(Q(z).denominator == 1 for z in R)
    rhs = [1]
    for _ in range(n):
        rhs = times(rhs, R)

    # The identities are quadratic in the two coordinates of the generator.
    # Its two integral basis elements and their sum determine all coefficients.
    for alpha in [(1, 0), w, (1+w[0], w[1])]:
        F, G = [], []
        for j in range(n+1):
            beta = mul(power(v, n-j, d), power(w, j, d), d)
            a, b = mul(alpha, beta, d)
            k = Q(comb(n, j), h**(n//2))
            F.append(k*a/A)
            G.append(k*b)
        assert all((2*A*c).denominator == 1 for c in F)
        assert all((2*c).denominator == 1 for c in G)
        assert [A*A*f-d*g for f, g in zip(times(F, F), times(G, G))] == [
            norm(alpha, d)*c for c in rhs
        ]


def main():
    signs = {(-u*v, -u*i) for i, u, v in ((-1, 1, 1), (1, -1, 1), (1, 1, -1))}
    assert signs == {(-1, 1), (1, 1), (1, -1)}
    split = fields = bases = 0
    for n, support in ((4, 2), (6, 6)):
        pairs = [(a, b) for a in (1, 3) for b in (1, 2, 3, 6)
                 if support % (a*b) == 0 and gcd(a, b) == 1]
        assert len(pairs) == (2 if n == 4 else 6)
        for a, b in pairs:
            for delta, _ in signs:
                d = delta*a*b
                if d == 1:
                    assert a == b == 1
                    split += 1
                    continue
                fields += 1
                for h in ((1, 2) if d == -6 else (1,)):
                    check_basis(n, a, d, h)
                    bases += 1
    print(f"{split} split and {fields} nonsplit signed allocations, "
          f"{bases} quadratic bases: norm identities and denominators checked")


if __name__ == "__main__":
    main()
