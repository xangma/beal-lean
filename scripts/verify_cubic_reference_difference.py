"""Exact local controls for CubicReferenceDifference.md, standard library only."""

P = 2**23-1
assert P == 47*178481 and P % 9 == 4
one = (1, 0, 0)


def add(x, y):
    return tuple((a+b) % mod for a, b in zip(x, y))


def scale(k, x):
    return tuple(k*a % mod for a in x)


def mul(x, y):
    a, b, c = x
    d, e, f = y
    return ((a*d+P*(b*f+c*e)) % mod, (a*e+b*d+P*c*f) % mod,
            (a*f+b*e+c*d) % mod)


def power(x, n):
    y = one
    while n:
        if n % 2:
            y = mul(y, x)
        x = mul(x, x)
        n //= 2
    return y


def norm(x):
    a, b, c = x
    return a**3+P*b**3+P**2*c**3-3*P*a*b*c


def depth(x, p):
    assert x % mod
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def check(C, R, p, jdepth, idepth):
    target = add(scale((2*h)**23, one), scale(R, (1, -1, 1)))
    assert power(C, 23) == target
    assert (norm(C)**23-4**23*((R+h**23)**3+P*h**69)) % mod == 0
    J = norm(add(C, scale(-2*h, one)))
    I = C[1]**3-P*C[2]**3
    assert (depth(J, p), depth(I, p)) == (jdepth, idepth)


# Linear idempotent and quadratic complement at 2.
mod = 2**128
t = pow(P, pow(3, -1, mod), mod)
assert pow(t, 3, mod) == P
lin = scale(pow(3*t*t, -1, mod), (t*t, t, 1))
quad = add(one, scale(-1, lin))
assert mul(lin, lin) == lin
root = pow(23, -1, 3*mod)
for j in (1, 2):
    for sign in (-1, 1):
        h = sign*P**j
        for b in (0, 1, 2, 3):
            V = 2 if not b else -h**23*t+2**(23*b)*3
            R = V-h**23
            e = depth(R, 2)
            target = (2*h)**23+R*(1-t+t*t)
            unit, rem = divmod(target, 2**(23*b))
            assert rem == 0 and unit % 2
            left = scale(2**b*pow(unit, root, mod), lin)
            # g inverse on the quadratic component via its finite unit group.
            inv = power(mul(quad, (1, 1, 0)), 3*mod-1)
            right = power(add(scale(h**23, quad), scale(R, inv)), root)
            C = add(left, scale(2, right))
            assert all(x % 2 == int(b == 0) for x in C)
            assert depth(norm(C), 2) == b+2
            check(C, R, 2, 3*e-20 if b else 2, 3*e-43 if b else 1)
print("16 dyadic lifts modulo 2^128 with exact denominator and index depths")


def lift(r, n, a, p, steps):
    for k in range(1, steps):
        r += p**k*((a-r**n)//p**k*pow(n*r**(n-1), -1, p) % p)
    assert (r**n-a) % p**steps == 0
    return r


h = -P
for p in (3, 23, 47, 178481):
    mod = p**12
    R = 1-h**23 if P % p == 0 else p**3
    target = add(scale(h**23, one), scale(R*pow(P+1, -1, mod), (1, -1, 1)))
    if p == 23:
        c = scale(h, one)
        for k in range(2, 12):
            err = add(target, scale(-1, power(c, 23)))
            assert all(x % 23**k == 0 for x in err)
            c = add(c, tuple(x//23 for x in err))  # h^22 = 1 mod 23
    else:
        c = power(target, pow(23, -1, (2 if p == 3 else 1)*p**13))
    assert power(c, 23) == target and norm(c) % p
    if p in (3, 23):
        check(scale(2, c), R, p, 9 if p == 3 else 6, 9 if p == 3 else 6)
print("Local patches at 3, 23 and both divisors of P modulo p^12")

p = 277
mod = p**12
roots = [lift(t, 3, P, p, 12) for t in (6, 129, 142)]
xi = lift(next(t for t in range(2, p) if pow(t, 23, p) == 1), 23, 1, p, 12)
R = p**3
for i in range(23):
    for j in range(23):
        for k in (0, 1):
            exps = (i, j, k)
            C = (0, 0, 0)
            for r, l in zip(roots, exps):
                a = h**23+R*pow(1+r, -1, mod)
                y = lift(h*pow(xi, l, p) % p, 23, a, p, 12)
                C = add(C, scale(2*y*pow(3*r*r, -1, mod), (r*r, r, 1)))
            pairs = (i == j)+(j == k)+(i == k)
            check(C, R, p, 3*exps.count(0), 3*pairs)
            assert ((norm(C)-8*h**3) % R == 0) == (sum(exps) % 23 == 0)
print("1058 split component controls at depth 3, including norm-product test")
