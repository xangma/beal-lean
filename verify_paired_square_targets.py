"""Exact control for PairedSquareTargetCurves.md. Run with Python 3.10+."""

from math import gcd, isqrt

from verify_square_target_levels import crt, prime_root_residue


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def trace_and_node(z, signed_even, prime):
    """Count F_prime points on the completed E3 cubic, including infinity.

    For a singular cubic this returns the corresponding ±1 local coefficient.
    """
    tau = pow(8, -1, prime)
    a2 = 2 * tau * (z % prime) % prime
    a4 = tau**2 * (signed_even % prime) % prime
    squares = {y*y % prime for y in range(1, prime)}
    trace = 0
    singular = []
    for x in range(prime):
        value = x * (x*x + a2*x + a4) % prime
        if value:
            trace += -1 if value in squares else 1
        elif (3*x*x + 2*a2*x + a4) % prime == 0:
            singular.append(x)
    return trace, singular


def check():
    p, e1, e2 = 167, 3, 5
    q1, q2 = 160319, 30059
    assert all(is_prime(x) for x in (p, e1, e2, q1, q2))
    assert (q1 % 8, q2 % 8) == (7, 3)
    assert all((q+1) % (p*e1*e2) == 0 for q in (q1, q2))
    j, = (j for j in (3, 5, 7, 9, 11) if p*j % 5 == 2)
    a = p*j-2
    conditions = [prime_root_residue(a, 10*p, q1, 1, e1),
                  prime_root_residue(a, 10*p, q2, -1, e2), (1, 2)]
    conditions.extend((t, t*t) for t in {3, 5, p})
    c = crt(conditions)
    k = 2**a * c**(10*p)
    u, v, w = 4*k, (k-1)**2, (k+1)**2
    assert u+v == w and gcd(v, u) == 1
    assert u == (2**j*c**10)**p == 2*(2**((p*j-1)//2)*c**(5*p))**2
    assert gcd(p*j, 10*p) == p and c % 9 == 3
    assert k == (2**(a//5)*c**(2*p))**5 and k > 9
    for q, term, e in ((q1, v, e1), (q2, w, e2)):
        assert term % q**(2*e+1) == q**(2*e)
        assert gcd(e1*e2, q*(q-1)) == 1
    for t in {3, 5, p}:
        assert v % (t*t) == w % (t*t) == 1
    assert (p*j-6) % p != 0
    print(f"Exact primitive sum with D=2, maximal even exponent {p}; "
          f"depths {2*e1} at {q1} and {2*e2} at {q2}.")

    for z, signed_even, own, other in ((1+k, u, q1, q2), (1-k, -u, q2, q1)):
        assert z*z == signed_even + (v if own == q1 else w)
        assert (z-1) % 8 == 0 and signed_even % 128 == 0
        for prime, expected, good in ((3, 1, False), (own, -1, False), (other, 0, True)):
            trace, nodes = trace_and_node(z, signed_even, prime)
            assert trace == expected and len(nodes) == (0 if good else 1)
        print(f"Weighted prime {own}: split at 2 and 3, nonsplit at {own}, "
              f"good trace 0 at {other}.")


if __name__ == "__main__":
    check()
