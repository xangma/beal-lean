"""Exact common trace norm controls on one primitive conic sum. Requires cypari."""

from collections import Counter
from fractions import Fraction
from math import gcd

from cypari import pari


def valuation(value, prime):
    assert value
    depth = 0
    while value % prime == 0:
        value //= prime
        depth += 1
    return depth


def crt(congruences):
    value, modulus = 0, 1
    for residue, new_modulus in congruences:
        digit = (residue - value) * pow(modulus, -1, new_modulus) % new_modulus
        value += modulus * digit
        modulus *= new_modulus
    return value


def local_coordinate(ell, q, depth):
    """Lift the split q-root and prescribe z = ell^depth mod ell^(depth+1)."""
    primitive = int(pari.znprimroot(ell).lift())
    zeta = pow(primitive, (ell - 1) // q, ell)
    assert zeta != 1 and pow(zeta, q, ell) == 1
    square = -zeta * pow(7, -1, ell) % ell
    a = pow(square, (ell + 1) // 4, ell)
    assert -7 * a**2 % ell == zeta
    derivative = 14 * q * a * pow(7 * a**2, q - 1, ell)
    modulus = ell
    for _ in range(depth):
        next_modulus = modulus * ell
        error = (pow(7 * a**2, q, next_modulus) + 1 - 2 * ell**depth) % next_modulus
        assert error % modulus == 0
        digit = -(error // modulus) * pow(derivative, -1, ell) % ell
        a += digit * modulus
        modulus = next_modulus
    return a, modulus


def common_norm_control():
    p, q = 23, 29
    cases = [(46691, 2, 1), (166867, 4, 11)]
    dyadic = next(a for a in range(1, 64, 2) if pow(7 * a**2, q, 64) == 7)
    congruences = [(dyadic, 64), (1, 7), (1, 9), (5, 121)]
    for ell, depth, _ in cases:
        assert pari.isprime(ell) and ell % 4 == 3 and ell % (7 * q) == 1
        congruences.append(local_coordinate(ell, q, depth))

    a = crt(congruences)
    root = 7 * a**2
    z = (root**q + 1) // 2
    u = z - 1
    v = 7**((q - 1) // 2) * a**q
    assert u**2 + 7 * v**2 == z**2 and 7 * v**2 == root**q
    assert gcd(u, z) == 1 and min(u, v, z) > 1
    assert valuation(u, 3) == valuation(z, 11) == 1 and valuation(root**q, 7) == q
    assert valuation(z, 2) == 2 and (z // 4) % 8 == 1
    assert (7 * v)**2 - 7 * z**2 == -7 * u**2 and 14 * v % 3 != 0
    x_q = -root
    assert x_q**q * (u - z) == u + z
    print(f"D=7, a={a}. Primitive sum, maximal whole exponents (2,{q},2).")

    for ell, depth, expected_degree in cases:
        assert valuation(z, ell) == depth and (z // ell**depth) % ell == 1
        assert u**2 % ell == 1 and pow(x_q, q, ell) == 1 and x_q % ell != 1
        assert valuation((x_q**q - 1) // (x_q - 1), ell) == depth
        assert int(pari.kronecker(7, ell)) == -1 and (ell - 1) % q == 0
        assert (ell + 1) % p != 0 and 7 * v % ell != 0
        assert 8**2 - 7 * 3**2 == 1 and gcd(p, ell + 1) == 1

        residue_field = f"my(t=ffgen(Mod(1,{ell})*(y^2-7),'t));"
        unit_check = pari(residue_field +
                          f"my(u=8+3*t); t^2==7 && (u^{pow(p,-1,ell+1)})^{p}==u")
        assert unit_check

        # Factor over the actual (inert quadratic) residue field. The omitted
        # linear factor X-1 is the unique missing-root choice of valuation zero.
        degrees = list(map(int, pari(
            residue_field + f"apply(poldegree,factor((1+0*t)*polcyclo({p}))[,1])"
        )))
        assert Counter(degrees) == {expected_degree: (p - 1) // expected_degree}
        assert sum(degrees) + 1 == p
        full_degree = 2 * p
        norm_weight = Fraction(2 * depth * sum(2 * f for f in degrees), full_degree)
        assert norm_weight == Fraction(2 * depth * (p - 1), p)

        # Polynomials of possible order-p residues fixed by rational Frobenius,
        # respectively inverted by it. The true sign at this prime is inversion.
        def signed_degree(sign):
            return int(pari(
                residue_field + f"my(P=(1+0*t)*polcyclo({p}));"
                f"poldegree(gcd(P,lift(Mod(x,P)^{ell-sign}-1)))"
            ))

        assert signed_degree(-1) == 0
        assert signed_degree(1) == (p - 1 if ell % p == 1 else 0)
        print(f"ell={ell}: relative degrees {dict(Counter(degrees))} on Phi_{p}, "
              f"v(E)={2*depth}, normalized={norm_weight}, signed=0.")

    for r in (p, q):
        assert pari(f"polresultant(x^{r}-y,polcyclo({r}),x) == (y-1)^({r}-1)")


def simultaneous_orbit_weights():
    """Both missing, relative Frobenius acts by -1 on each residue exponent."""
    p, q = 23, 29
    remaining = {(a, b) for a in range(p) for b in range(q)}
    weights = Counter()
    contributing_orbits = 0
    while remaining:
        a, b = next(iter(remaining))
        orbit = {(a, b), (-a % p, -b % q)}
        remaining.difference_update(orbit)
        weights[(a != 0, b != 0)] += len(orbit)
        if a and b:
            assert len(orbit) == 2
            contributing_orbits += 1
    assert weights == {(False, False): 1, (True, False): p-1,
                       (False, True): q-1, (True, True): (p-1)*(q-1)}
    assert contributing_orbits == 308
    print("Two-slot permutation control: 308 common orbits of degree 2, weighted count 616.")


if __name__ == "__main__":
    print("PARI", pari("version()"))
    common_norm_control()
    simultaneous_orbit_weights()
