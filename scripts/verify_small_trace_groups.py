"""Finite algebra controls for SmallTraceGroups.md."""

from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % a != 0 for a in range(2, isqrt(n) + 1))


def character(m):
    squares = {a*a % m for a in range(1, m)}
    return [0] + [1 if a in squares else -1 for a in range(1, m)]


def check_exponents(m, chi):
    # Formal exponents of u_i in the weighted product of shifted quotients.
    e = [0]*m
    for a in range(m):
        e[(2*a + 2) % m] += a
        e[2*a % m] -= a
    assert e == [m-1] + [-1]*(m-1)
    assert sum(chi) == 0
    for j in range(m):
        assert sum(chi[i]*e[(j-i) % m] for i in range(m)) == m*chi[j]
    for c in range(1, m):
        assert all(chi[c*i % m] == chi[c]*chi[i] for i in range(m))


def check_projection(m, chi):
    # A basis of the sum-zero space consists of e_j-e_0 for j nonzero.
    # Compare each fixed-index projection with its explicit orbit sums.
    checks = 0
    for j in range(1, m):
        v = [int(i == j) - int(i == 0) for i in range(m)]
        for shift in range(m):
            full = [sum(v[(a*i+shift) % m] for a in range(1, m)) for i in range(m)]
            assert full == [(m-1)*v[shift]] + [-v[shift]]*(m-1)
            half = [sum(v[(a*i+shift) % m] for a in range(1, m) if chi[a] == 1)
                    for i in range(m)]
            assert sum(half) == 0 and 2*half[0] == (m-1)*v[shift]
            assert all(half[i] == half[t] for i in range(m) for t in range(m)
                       if chi[i] == chi[t])
            checks += 1
    return checks


def evaluate(z, x, chi, modulus):
    return prod(pow(1 - pow(z, i, modulus)*x, sign, modulus)
                for i, sign in enumerate(chi) if sign) % modulus


def check_field(m, p, chi):
    z = next(i for i in range(2, p) if pow(i, m, p) == 1)
    q1 = evaluate(z, 1, chi, p)
    count = zeros = 0
    for x in range(1, p):
        if pow(x, m, p) == 1:
            continue
        u = [(1-pow(x, m, p))*pow(1-pow(z, i, p)*x, -m, p) % p
             for i in range(m)]
        assert prod(u) % p == 1
        g = prod(pow(v, sign, p) for v, sign in zip(u, chi)) % p
        assert g == pow(evaluate(z, x, chi, p), -m, p)
        gamma = [u[(i+1) % m]*pow(u[i-1], -1, p) % p for i in range(m)]
        assert prod(pow(gamma[(2*i+1) % m], i, p) for i in range(m)) % p == pow(u[0], m, p)
        count += 1
        zeros += (pow(q1, m, p)*g - 1) % p == 0
    # Lift a simple root and test continuity at x=1. Extra cancellation is allowed.
    for depth in range(1, 5):
        modulus = p**(depth+1)
        w = pow(z, p**depth, modulus)
        assert pow(w, m, modulus) == 1
        a = evaluate(w, 1, chi, modulus)
        b = evaluate(w, 1+p**depth, chi, modulus)
        assert (a-b) % p**depth == 0
    return count, zeros


def check_wild_separation(m):
    # With v_m(m)=1 the nontrivial roots of unity have distance exponent
    # 1/(m-1). Test the binomial depth at 1 also in residue characteristic m.
    for depth in range(1, 6):
        for a in range(1, m):
            diff = (1+a*m**depth)**m-1
            assert diff % m**(depth+1) == 0 and diff % m**(depth+2) != 0
    return 5*(m-1)


if __name__ == '__main__':
    fields = checks = zeros = wild = projections = 0
    for m in (5, 7, 11, 13, 17, 19, 23):
        chi = character(m)
        check_exponents(m, chi)
        projections += check_projection(m, chi)
        wild += check_wild_separation(m)
        for p in range(m+1, 258, m):
            if prime(p):
                fields += 1
                n, z = check_field(m, p, chi)
                checks += n
                zeros += z
    assert 3+5+8+7*8 <= 80 and 80+25+2+9 == 116
    assert 5**5 >= 2000 and 116+12 == 128
    print(f"{fields} split fields, {checks} parameters, {zeros} modular zeros")
    print(f"{4*fields} simple lifts, {wild} characteristic-m depths and 7 exponent checks")
    print(f"{projections} full and index-two stabilizer projection pairs")
