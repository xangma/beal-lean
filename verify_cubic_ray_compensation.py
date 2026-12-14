"""Small exact checks for CubicRayCompensation.md, no ray-field construction."""
from collections import Counter
from itertools import permutations, product
from math import comb, isqrt

P = 8388607
remaining = set(product(range(23), repeat=3))
sizes = Counter()
good = 0
while remaining:
    t = min(remaining)
    orbit = {tuple(b*a % 23 for b in v)
             for v in permutations(t) for a in range(1, 23)}
    assert orbit <= remaining
    remaining -= orbit
    sizes[len(orbit)] += 1
    good += int(len(set(t)) == 3 and 0 not in t)
assert sizes == {132: 80, 66: 24, 22: 1, 1: 1} and good == 70
assert sum(s*n for s, n in sizes.items()) == 12167
assert [x for x in range(277) if (x**3-P) % 277 == 0] == [6, 129, 142]
assert all(isqrt(1108-23*y*y)**2 != 1108-23*y*y
           for y in range(isqrt(1108//23)+1))
for b in range(1, 23):
    t = (1, 2, 21)
    assert t.count(b)-t.count(23-b) == int(b == 1)-int(b == 22)
print("106 orbits, 70 good, mixed nonprincipal starting contribution at 277")


def mul(x, y, m):
    a, b, c = x
    d, e, f = y
    return ((a*d+P*(b*f+c*e)) % m, (a*e+b*d+P*c*f) % m,
            (a*f+b*e+c*d) % m)


def power(x, n, m):
    y = (1, 0, 0)
    while n:
        if n % 2:
            y = mul(y, x, m)
        n //= 2
        x = mul(x, x, m)
    return y


def norm(x, m):
    a, b, c = x
    return (a**3+P*b**3+P**2*c**3-3*P*a*b*c) % m


def log_test(p, j, sign):
    h = sign*P**j
    k = 11*j+1
    m = p**k
    inv = pow(1+P, -1, m)
    target = mul((1, h**23, 0), (inv, -inv, inv), m)
    # Target is a principal unit in the totally ramified cubic ring.
    c = power(target, pow(23, -1, p**(3*k)), m)
    assert power(c, 23, m) == target and c[0] % p == 1
    root = next(pow(a, (p-1)//23, p) for a in range(2, p)
                if pow(a, (p-1)//23, p) != 1)
    w = pow(root, p**k, m)
    assert pow(w, 23, m) == 1 and w % p != 1

    def D(t):
        return norm((c[0]-h*t, c[1], c[2]), m)

    values = []
    for i in range(23):
        t = pow(w, i, m)
        a = D(t)*pow(D(pow(t, -1, m)), -1, m) % m
        assert (a-1) % p**j == 0
        if i:
            assert (a-1) % p**(j+1) != 0
            gauss = sum((1 if pow(b, 11, 23) == 1 else -1)*pow(t, b, m)
                        for b in range(1, 23)) % m
            assert (gauss**2+23) % m == 0
            beta = gauss*(1+a)
            bar = -gauss*(1+pow(a, -1, m))
            assert -beta*pow(bar, -1, m) % m == a
        values.append(-sum(pow(1-a, n, m)*pow(n, -1, m)
                           for n in range(1, 12)) % m)
    for l in range(1, 12):
        coeff = sum(v*pow(w, -i*l, m) for i, v in enumerate(values))
        coeff = coeff*pow(23, -1, m) % m
        assert coeff % p**(j*l) == 0
        assert (coeff*l+3*h**l) % p**(j*l+1) == 0
        assert coeff % p**(j*l+1) != 0


for p, j, sign in product((47, 178481), (1, 2), (-1, 1)):
    log_test(p, j, sign)
print("Eight local cubics, 176 split evaluations, 88 logarithmic depths and digits")

# The auxiliary condition works in the full cyclotomic algebra.
assert set(range(4)).isdisjoint(8-i for i in range(4))
assert 8 < 22

# At 23 use x=xi in (Z/23^n)[x]/Phi_23, with conjugation x -> 1/x.
# Check the cross products before division by the nonunit D(x^-1).
def evaluate_D(c, h, reverse, m):
    a, b, d = c
    coeffs = [norm(c, m), -3*h*(a*a-P*b*d), 3*h*h*a, -h**3]
    terms = [0]*23
    for l, value in enumerate(coeffs):
        terms[-l if reverse else l] = value
    return [(t-terms[-1]) % m for t in terms[:-1]]


def multiply(x, y, m):
    t = [0]*23
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            t[(i+j) % 23] += a*b
    return [(v-t[-1]) % m for v in t[:-1]]


def root23(h, R, m):
    inv = pow(1+P, -1, m)
    target = ((h**23+R*inv) % m, -R*inv % m, R*inv % m)
    c = (h, 0, 0)
    for n in range(2, 16):
        error = [(a-b) % m for a, b in zip(target, power(c, 23, m))]
        assert all(v % 23**n == 0 for v in error)
        c = tuple(a+v//23 for a, v in zip(c, error))
    assert power(c, 23, m) == target
    return c


m = 23**16
for h in (P, -P):
    pairs = []
    for R in (529, 529+23**14):
        c = root23(h, R, m)
        A, B = [evaluate_D(c, h, reverse, m) for reverse in (False, True)]
        # lambda-adic orders 3 for each evaluation, >=4 for the sum.
        def order(v):
            return next((n for n in range(22)
                         if sum(a*comb(i, n) for i, a in enumerate(v)) % 23), 22)
        assert order(A) == order(B) == 3
        assert order([a+b for a, b in zip(A, B)]) >= 4
        pairs.append((A, B))
    (A, B), (C, D) = pairs
    assert all((a-b) % 23**13 == 0
               for a, b in zip(multiply(A, D, m), multiply(B, C, m)))
print("Auxiliary disjoint powers and four local evaluations at 23 checked")
