"""Finite CRT and valuation replays for QuarticInertia.md, Python >= 3.10."""

from math import gcd, isqrt, lcm, prod

from verify_square_target_levels import crt


def is_prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def lift_square(c, a, q, n):
    """One unit root of c*w^2 = a mod q^n at an odd prime or at 2."""
    end = q**n
    if q == 2:
        assert n >= 3 and a % 8 == c % 8 and c % 2
        w, m = 1, 8
        while m < end:
            if (c*w*w - a) % (2*m):
                w += m // 2
            m *= 2
    else:
        w = next(j for j in range(1, q) if (c*j*j - a) % q == 0)
        m = q
        while m < end:
            m = min(m*m, end)
            w = (w - (c*w*w - a) * pow(2*c*w, -1, m)) % m
    assert gcd(w, q) == 1 and (c*w*w - a) % end == 0
    return w, end


def fixed_square_class():
    # Genuine target T=(17*w^2)^r. H=((T+1)/2)^2 and V=((T-1)/2)^2.
    plus, minus, r, e, f = 137, 409, 419, 613, 953
    assert all(map(is_prime, (plus, minus, r, e, f, 13, 17, 19)))
    assert 19 < plus < minus < r < e < f and (f-1) % e != 0
    assert all(q % 68 == 1 for q in (plus, minus, e, f))
    # q, sign, valuation of T+sign
    depths = [(2, -1, f+1), (plus, 1, e), (minus, -1, f),
              (13, 1, 1), (19, -1, 1), (e, -1, f), (f, 1, e)]
    w = crt([(1, 17), (0, 3*r)] +
            [lift_square(17, -sign + q**n, q, n+1) for q, sign, n in depths])
    base = 17*w*w
    assert base % (17*17) == 17 and base % (3*r) == 0
    for q, sign, n in depths:
        # Reduce before exponentiating. Test full valuation plus one digit.
        modulus = q**(n+1)
        t = pow(base, r, modulus)
        assert (t+sign) % modulus == (r*q**n) % modulus != 0
        if q == 2:
            assert t % 4 == 1 and 2*(n-1) == 2*f
        elif q in (13, 19):
            assert 2*n == 2  # prevents the corresponding global higher power
        else:
            label = e if sign == 1 else f
            assert 2*n % 4 == 2 and n == label and gcd(label, q*(q-1)) == 1
            other = f if sign == 1 else e
            if q == other:
                assert (t-sign)**2 % (q*q) == 4  # other unit is 1 mod q^2
            else:
                assert gcd(other, q*(q-1)) == 1
    print("D=17: target label 419, two obstructions and all prescribed local depths verified")


def two_odd_powers():
    # Replay the residue classes, without selecting primes in the progressions.
    q, f = 2713, 127
    assert all(map(is_prime, (q, f, 113, 11))) and 113 < f < q and q % 452 == 1
    data = [(2, f), (q, 2*f)]
    classes = [(2, f), (5, 121), (1, 3)] + [
        lift_square(1, 113 + prime**n, prime, n+1) for prime, n in data]
    b = crt(classes)
    assert gcd(b, prod(m for _, m in classes)) == 1
    period = lcm(2**f, (q-1)*q**(2*f), 110)
    for prime, n in data + [(11, 1)]:
        modulus = prime**(n+1)
        assert period % ((prime-1)*prime**n) == 0
        v = (b*b-113) % modulus  # valid for both exponents 1 mod period
        assert v % prime**n == 0 and v != 0
        if prime != 11:
            assert v == prime**n and f != prime
    assert (113 - b*b) % 3 != 0 and gcd(f, 113*112) == 1
    assert (b*(b-1)) % f != 0
    print("Two odd powers: CRT class coprime, dyadic depth 127, depth 254 at 2713, depth 1 at 11")


if __name__ == "__main__":
    fixed_square_class()
    two_odd_powers()
