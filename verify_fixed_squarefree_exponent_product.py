# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""One exact D=10 triple, including both concentration estimates at every term."""

from math import gcd, prod

from flint import arb, ctx, fmpz


def least_label(depths):
    index = gcd(*depths)
    labels = [p for p in range(3, index + 1, 2) if index % p == 0 and fmpz(p).is_prime()]
    if index % 4 == 0:
        labels.append(4)
    return min(labels)


def check():
    ctx.prec = 192
    k, s, r = 7, 101, 1201
    a, b = 11, 2040138366011
    q = 122071799927331024412423815146493620768103723608676150900405669254637189810425935109608409
    assert all(fmpz(n).is_prime() for n in (k, s, r, a, b, q))
    assert a % 200 == b % 200 == 11
    w, B, A = 10 * q**4, b*b, a*a
    labels = (k, s, r)
    bases = (w, B, A)
    X, Y, H = terms = tuple(base**e for base, e in zip(bases, labels))
    factors = ({2: k, 5: k, q: 4*k}, {b: 2*s}, {a: 2*r})
    assert all(gcd(terms[i], terms[j]) == 1 for i, j in ((0, 1), (0, 2), (1, 2)))
    assert all(prod(p**v for p, v in f.items()) == n for f, n in zip(factors, terms))
    assert tuple(least_label(f.values()) for f in factors) == labels
    assert prod(p for f in factors for p, v in f.items() if v % 2) == 10

    defect = X + Y - H
    assert fmpz(Y)**(16*k) > fmpz(H)**(16*k-1)
    assert fmpz(Y)**(32*k) < fmpz(H)**(32*k-1)
    assert Y < 8*k*defect and 4*k*defect < Y
    assert 0 < 2*Y < H < 2*X and X < H
    assert defect % 10**(k+1) == 0
    assert (H-Y) % 10**(k+1) == 10**k
    assert (H-Y) % q**(4*k) != 0

    L = arb(H).log()
    assert w % 4 == 2 and (A*A-1) % 32 == (B*B-1) % 32 == 16
    G = arb(w).log()/4  # beta = 1, E = 4
    assert G > 1
    assert k*s/L < 400000 * arb(k)/r * G * (1 + G.log())**2
    assert k*s*arb(k*s).sqrt() < 6000000 * L**2 * (1 + L.log())

    active = []
    for i, f in enumerate(factors):
        j, h = (i + 1) % 3, (i + 2) % 3
        T = labels[j]*labels[h]/L
        t = L / (arb(bases[j]).log() * arb(bases[h]).log())
        if T >= 16:
            active.append(i)
        else:
            assert T < 16

        def loss(cutoff):
            high = 1
            for prime, depth in f.items():
                if arb(prime) > cutoff:
                    high *= prime**depth
                else:
                    assert arb(prime) <= cutoff
            return (L - arb(high).log()) / L

        fourth_root = T.sqrt().sqrt()
        assert loss(fourth_root) < 500 * 35 / fourth_root
        # The left side of (8) is constant between jumps, the right side increasing.
        for cutoff in sorted({2, *f}):
            assert loss(cutoff) < 35 * (1 + 4*cutoff**2) * (10 + t.log())**2 / t
    assert active == [0]  # (7) and (8) were checked on all three, also below T=16.

    R = tau = 1
    for n, e, f in zip(terms, labels, factors):
        R_i = prod(f)
        highest = max(f.values())
        tau_i = prod(1+v for v in f.values())
        assert e <= min(f.values()) and R_i**e <= n <= R_i**highest
        assert (1+e)**(len(f)-1) * (1+highest) <= tau_i
        R *= R_i
        tau *= tau_i
    assert tau < R  # Both upper bounds in (5) follow. The preceding bounds enclose its mean.
    print("D=10, least labels (7,101,1201), full digits at 2 and 5, 0 < 28*defect < Y")
    print("Q^(4k) does not divide H-Y. (1), (5), (7) and all cutoffs of (8) pass.")
    print(f"tau={tau}. The companion-label product divided by log H exceeds 16 at X.")


if __name__ == "__main__":
    check()
