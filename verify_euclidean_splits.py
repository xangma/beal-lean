"""Replay exact two-power controls. Each obstruction is certified by a prime of depth one."""
from itertools import count, product
from math import comb, gcd, isqrt, prod


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def once(x, l):
    return x % l == 0 and x % (l*l) != 0


def crt(classes, lower=1):
    step = prod(classes)
    x = sum(a * (step // n) * pow(step // n, -1, n)
            for n, a in classes.items()) % step
    return x + max(0, (lower - x) // step + 1) * step


def check(x, y, towers, missing, marker):
    h = x + y
    assert 1 < x < y and gcd(x, y) == 1 and once(missing, marker)
    assert prime(marker) and {missing, *(a**e for a, e, *_ in towers)} == {x, y, h}
    checked = 0
    for a, e, root_prime, certificates in towers:
        assert prime(root_prime) and once(a, root_prime)
        term = a**e
        for j in range(1, e + 1):
            d = a**j
            if d == h:
                continue
            r = (y if term == x else x) % d
            assert min(r, d-r) > 1 and gcd(r, d) == 1
            if term == h:
                assert y % d == d-r
            else:
                assert h % d == r
            l, power = certificates[j]
            assert prime(l) and (once(r, l) or once(d-r, l))
            if power:
                base, exponent = power
                assert base > 1 and exponent >= 3 and base**exponent in (r, d-r)
            checked += 1
    return checked


def separated(p, q):
    # For the replay range, 11 and 13 exceed both exponents.
    w = 12
    a = crt({48: 1, 121: 1, 169: 14, 17**2: 17}, w**q + 2)
    x = a**p
    f = next(l for l in count(19) if prime(l) and a % l)
    b = crt({x: w, 4: 1, 169: 1, f*f: f}, 3*x)
    z = b**q
    towers = [(a, p, 17, {j: (11, (w, q)) for j in range(1, p+1)}),
              (b, q, f, {j: (13, (a, p)) for j in range(1, q+1)})]
    return check(x, z, towers, x+z, 2) + check(x, z-x, towers, z-x, 13)


def close(p, q):
    # Prescribe t,c modulo fresh prime squares, with b=t^p+c.
    tc = {11**2: 12, 13**2: 13, 17**2: 1, 19**2: 19, 23**2: 1}
    cc = {11**2: 1, 13**2: 14, 17**2: 17, 19**2: 1, 23**2: 22}
    left, right = {}, {}
    for i in range(1, q):
        def poly(z):
            return sum(comb(q, k) * z**k for k in range(i+1))

        for side in range(2):
            if side and i == q-1:
                continue
            l, z = next((l, z) for l in count(29) if prime(l) and l*l not in tc
                        for z in range(1, l-1) if poly(z) % l == 0
                        and (poly(z+l)-poly(z)) % (l*l))
            tc[l*l] = 1
            # z = 1/c on the left and z = -1-1/c on the right.
            cc[l*l] = next(pow(v if not side else -1-v, -1, l*l)
                           for v in (z, z+l) if once(poly(v), l))
            if side:
                right[i+1] = (l, None)
            else:
                for j in range(p*i+1, p*(i+1)+1):
                    left[j] = (l, None)
    c = crt(cc)
    # Only 17 among the prescribed primes divides c, and it does so once.
    assert once(c, 17) and gcd(c // 17, prod(tc)) == 1
    if c > 17:
        tc[c // 17] = 1
    t = crt(tc, 2**(q+1) * c**q + 2)
    b = t**p + c
    left.update({j: (11, (c, q)) for j in range(1, p+1)})
    right[1] = (13, (c, q))
    y, h = t**(p*q), b**q
    return check(h-y, y, [(t, p*q, 19, left), (b, q, 23, right)], h-y, 17)


if __name__ == "__main__":
    pairs = list(product(range(3, 10), repeat=2))
    for family in (separated, close):
        print(family.__name__, sum(family(p, q) for p, q in pairs), "splits verified")
