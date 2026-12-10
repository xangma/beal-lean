"""Certify rank at most 2 for the genus-two isogeny Jacobian over Q(sqrt(5)).

Run with SageMath's Python. All number-field class and unit calls request proof.
"""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from itertools import product

from sage.all import AA, GF, PolynomialRing, QuadraticField, matrix, prod


def verify():
    K = QuadraticField(5, "w")
    w = K.gen()
    phi = (1+w)/2
    R = PolynomialRing(K, "T")
    T = R.gen()
    H = ((120-15*phi)*T + (428*phi-388)*T**2 + (428*phi-410)*T**3
         + (84*phi-56)*T**4 + (13*phi+3)*T**5)
    h = H((phi-1)*T) / (3-2*w)**2
    q = h // T
    assert h == T*q and h.is_monic() and q.is_irreducible()

    S = (2, 3, 5, 11)
    assert all(set(c.denominator().prime_factors()).issubset(S) for c in h)
    assert all(P.smallest_integer() in S for P, _ in K.ideal(h.discriminant()).factor())
    Lrel = K.extension(q, "theta")
    L = Lrel.absolute_field("a")
    to_relative, from_relative = L.structure()
    theta = from_relative(Lrel.gen())

    def embed(c):
        return from_relative(Lrel(c))

    assert L.signature() == (4, 2) and L.discriminant() == 2**8*5**4*11**4
    assert L.class_number(proof=True) == 1
    prime_ideals = {p: L.primes_above(p) for p in S}
    gens = list(L.unit_group(proof=True).gens_values())
    assert len(gens) == 6
    for p in S:
        for prime in prime_ideals[p]:
            uniformizer = prime.gens_reduced()[0]
            assert L.ideal(uniformizer) == prime
            gens.append(uniformizer)
    assert len(gens) == 15

    def hilbert_operand(t):
        # The local Tate pairing with a point descends to a product on L.
        # For the Weierstrass point t=0 the Kummer image is (q(0),-theta).
        return -embed(q[0])*theta if t == 0 else embed(t)*(embed(t)-theta)

    rows = []
    for v in K.embeddings(AA):
        t = K(0) if v(w) < 0 else (3*w-9)/2
        assert v(h(t)) >= 0
        places = [u for u in L.embeddings(AA) if u(embed(w)) == v(w)]
        operand = hilbert_operand(t)
        rows.append([sum(1 for u in places if u(g) < 0 and u(operand) < 0) % 2
                     for g in gens])

    witnesses = [
        (2, K(2), [2, -1, w, phi], [-11, -7]),
        (3, K(3), [3, phi], [0, -12]),
        (5, -w, [-w, phi], [0, -15]),
        (11, (3*w-1)/2, [(3*w-1)/2, -1], [0]),
        (11, (3*w+1)/2, [(3*w+1)/2, -1], [-15, -9, -(7*w+21)/22]),
    ]
    for p, pi, square_basis, parameters in witnesses:
        P = K.ideal(pi)
        assert P.is_prime() and P.smallest_integer() == p
        places = [u for u in prime_ideals[p] if embed(pi).valuation(u) > 0]
        basis = list(map(K, square_basis))
        gram = matrix(GF(2), [[(1-K.hilbert_symbol(a, b, P))//2 for b in basis] for a in basis])
        assert gram.rank() == len(basis) == (4 if p == 2 else 2)
        for t in map(K, parameters):
            if t:
                assert all(K.hilbert_symbol(h(t), b, P) == 1 for b in basis)
            operand = hilbert_operand(t)
            rows.append([0 if prod(L.hilbert_symbol(g, operand, u) for u in places) == 1
                         else 1 for g in gens])

    pairing = matrix(GF(2), rows)
    assert pairing.dimensions() == (12, 15) and pairing.rank() == 12
    # The normalized descent coordinate [T] is the norm of the quartic
    # component. Its squareclass for an ordinary point is [u/(phi-1)].
    norm_generators = [-3*phi*(3+phi), 3*w*(3+phi), K(-11)]
    expected = [prod((g for g, use in zip(norm_generators, bits) if use), K(1))
                for bits in product((0, 1), repeat=3)]
    norms = []
    for v in pairing.right_kernel():
        g = prod((g for g, use in zip(gens, v) if use), L(1))
        norms.append(to_relative(g).relative_norm())
    assert all(sum((a/b).is_square() for b in expected) == 1 for a in expected)
    assert all(any((a/b).is_square() for a in norms) for b in expected)
    assert len(norms) == len(expected) == 8

    residue_candidates = [3*(3+phi), 3*w, phi, phi*w*(3+phi),
                          -3*(4-phi), -33*w, -11*phi, -phi*w*(4-phi)]
    remaining = [u for u in residue_candidates
                 if any((u/((phi-1)*g)).is_square() for g in expected)]
    assert remaining == [phi, -11*phi]
    print("Certified class number 1, six unit squareclasses, nine primes above S.")
    print("Local Hilbert-symbol matrix: 12 rows, 15 columns, rank 12.")
    print("2-Selmer dimension at most 3. Rational 2-torsion dimension 1. Rank at most 2.")
    print("Norm image of the pairing kernel: <-3phi(3+phi), 3sqrt(5)(3+phi), -11>.")
    print("Intersection with the eight residue candidates for [u]: phi and -11phi.")


if __name__ == "__main__":
    verify()
