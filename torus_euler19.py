"""Exact good Euler factors for the rank-six incidence torus over Q(sqrt(5))."""

from functools import cache

from flint import ctx, fmpz, fmpz_mat, fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly
from verify_bitangent19_field import absolute
from verify_canonical19 import check
from verify_incidence_layers19 import SINGULAR_TRIPLES, derived, structure
from verify_middle19_incidence import conjugate_models, integral_coefficients, read_data, root_polynomial
from verify_middle19_valuations import (
    IDENTITY,
    POINTS,
    SPREAD,
    compose,
    cycles,
    cyclic,
    pairing,
    spread_group,
)
from verify_torus_units19 import integral_kernel

EXCLUDED_PRIMES = (2, 3, 5, 19)
RESIDUAL = tuple(sorted(SINGULAR_TRIPLES - set(SPREAD), key=sorted))


@cache
def equations():
    """Two monic integral equations for each orbit, ordered as blocks, points, residual triples."""
    with ctx.workprec(12000):
        models = conjugate_models(read_data())
        result = []
        for name in ("spread", "points", "residual"):
            pair = []
            for generator in ("compact", "theta"):
                polys = []
                for model in models:
                    x = getattr(model, generator)
                    roots = x if name == "points" else [sum(x[j] for j in t) for t, _ in getattr(model, name)]
                    polys.append(root_polynomial(roots))
                pair.append(integral_coefficients(*polys))
            result.append(tuple(pair))
    return tuple(result)


def kernel_character(g):
    # Trace of the permutation times I - A^t A/6 + allOnes/18.
    fixed = sum(s == g[s] for s in POINTS)
    gram_trace = sum(5 if s == g[s] else 1 - pairing(s, g[s]) for s in POINTS)
    value, remainder = divmod(6 * fixed - gram_trace + 9, 6)
    check(remainder == 0, "Nonintegral incidence character")
    return value


@cache
def splitting_table():
    group = spread_group()
    residual_index = {t: i for i, t in enumerate(RESIDUAL)}
    character = {g: kernel_character(g) for g in group}
    table = {}
    for g, blocks in group.items():
        residual = [residual_index[frozenset(g[i] for i in t)] for t in RESIDUAL]
        key = (tuple(cycles(blocks, range(9))), tuple(cycles(g, POINTS)), tuple(cycles(residual, range(36))))
        powers = cyclic(g)
        traces = tuple(character[powers[i % len(powers)]] for i in range(1, 7))
        check(table.setdefault(key, traces) == traces, "Ambiguous full splitting type")
    check(len(table) == 17, "Expected 17 splitting types in the full incidence group")
    return table


def residue_field(p, phi):
    if phi is None:
        modulus = fmpz_mod_poly_ctx(p)([-1, -1, 1])
        if not modulus.is_irreducible():
            raise ValueError("Pass a root of phi²−phi−1 at a split prime")
        field = fq_default_ctx(modulus=modulus, var="w")
        return fq_default_poly_ctx(field), field.gen()
    phi = int(phi) % p
    if (phi * phi - phi - 1) % p:
        raise ValueError("Invalid residue of phi")
    make = (lambda c: nmod_poly(c, p)) if p < 2**63 else fmpz_mod_poly_ctx(p)
    return make, make([phi])[0]


def splitting_shape(coefficients, make, phi):
    polynomial = make([a + b * phi for a, b in coefficients])
    if polynomial.gcd(polynomial.derivative()).degree() != 0:
        return None
    return tuple(sorted(f.degree() for f, _ in polynomial.factor()[1]))


def good(p, phi=None):
    """Return Tr(Frob^j), j=1,...,6. Supply a root of phi²−phi−1 at split p and None at inert p."""
    if p in EXCLUDED_PRIMES or p < 2 or not fmpz(p).is_prime():
        raise ValueError("Expected a prime outside 2, 3, 5, 19")
    make, residue = residue_field(p, phi)
    candidates = list(splitting_table().items())
    for i, models in enumerate(equations()):
        for coefficients in models:
            shape = splitting_shape(coefficients, make, residue)
            if shape is not None:
                candidates = [(k, traces) for k, traces in candidates if k[i] == shape]
                break
        remaining = {traces for _, traces in candidates}
        if len(remaining) == 1:
            return next(iter(remaining))
    raise ArithmeticError(f"Unresolved splitting data at {(p, phi)}")


def characteristic(traces):
    """Return det(1−Frob X) in ascending degree, using Newton's identities."""
    if len(traces) != 6:
        raise ValueError("Expected six power traces")
    result = [1]
    for k in range(1, 7):
        value = -sum(result[k - j] * traces[j - 1] for j in range(1, k + 1))
        coefficient, remainder = divmod(value, k)
        if remainder:
            raise ValueError("Nonintegral Newton coefficient")
        result.append(coefficient)
    return result


def affine_image(actions, heisenberg, oriented):
    translations = {tuple(actions[g]) for g in heisenberg}
    identity = tuple(range(9))
    u = min(translations - {identity})
    v = min(translations - {identity, u, tuple(u[i] for i in u)})
    coordinates = {}
    origin = 0
    for i in range(3):
        point = origin
        for j in range(3):
            coordinates[point] = i, j
            point = v[point]
        origin = u[origin]
    check(len(coordinates) == 9 and len(translations) == 9, "Heisenberg translations on nine blocks")
    image = set()
    for g in oriented:
        loc = {coordinates[i]: coordinates[j] for i, j in enumerate(actions[g])}
        a, b = loc[0, 0]
        c, d = loc[1, 0]
        e, f = loc[0, 1]
        c, d, e, f = (c - a) % 3, (d - b) % 3, (e - a) % 3, (f - b) % 3
        check(
            (c * f - d * e) % 3 == 1
            and all(((a + c * i + e * j) % 3, (b + d * i + f * j) % 3) == t for (i, j), t in loc.items()),
            "Expected an affine transformation of determinant one",
        )
        image.add((a, b, c, d, e, f))
    check(len(image) == 216, "The projective action must realize all of ASL(2,3)")


def representation():
    actions = spread_group()
    inverse, _, _, _, _ = structure(actions)
    heisenberg = set(actions)
    for _ in range(4):
        heisenberg = derived(heisenberg, inverse)
    centre = {g for g, a in actions.items() if a == list(range(9))}
    z = min(centre - {IDENTITY})
    oriented = {g for g in actions if compose(g, z) == compose(z, g)}
    check(
        (len(heisenberg), len(centre), len(oriented)) == (27, 3, 648), "Heisenberg subgroup and orientation"
    )
    check(
        {g for g in actions if all(compose(g, h) == compose(h, g) for h in heisenberg)} == centre,
        "The centralizer of the Heisenberg subgroup must equal its centre",
    )
    chi = {g: kernel_character(g) for g in actions}
    check(
        chi[IDENTITY] == 6
        and {chi[h] for h in centre - {IDENTITY}} == {-3}
        and {chi[h] for h in heisenberg - centre} == {0},
        "Wrong Heisenberg restriction",
    )
    check(
        sum(v * v for v in chi.values()) == len(actions), "The degree-six representation must be irreducible"
    )
    affine_image(actions, heisenberg, oriented)

    check(
        all(chi[g] <= 6 if g in oriented else chi[g] == 0 for g in actions), "Quadratic Euler-trace majorant"
    )
    # Independent integral 6-by-6 determinant for every distinct six-trace vector.
    incidence = fmpz_mat([[int(i in line) for i in POINTS] for line in SINGULAR_TRIPLES])
    basis = integral_kernel(incidence.transpose())
    right = basis.transpose() * (basis * basis.transpose()).inv()
    unseen = set(splitting_table().values())
    for g in actions:
        powers = cyclic(g)
        traces = tuple(chi[powers[k % len(powers)]] for k in range(1, 7))
        if traces in unseen:
            perm = [POINTS.index(g[i]) for i in POINTS]
            moved = fmpz_mat([[row[j] for j in perm] for row in basis.tolist()])
            matrix, denom = (moved * right).numer_denom()
            check(denom == 1 and matrix * basis == moved, "Invalid matrix on the incidence kernel")
            check(characteristic(traces) == list(reversed(matrix.charpoly().coeffs())), "Newton determinant")
            unseen.remove(traces)
    check(not unseen, "Missed Frobenius trace vectors")


def model_indices():
    expected = [set(), {29}, {13, 29}]
    for pair, degree, exceptions in zip(equations(), (9, 27, 36), expected, strict=True):
        discriminants = []
        for coefficients in pair:
            poly = absolute(coefficients)
            check(
                poly.degree() == 2 * degree and poly.leading_coefficient() == 1, "Wrong absolute model degree"
            )
            discriminants.append(abs(poly.resultant(poly.derivative())))
        common = discriminants[0].gcd(discriminants[1])
        check(common != 0, "The orbit values must be distinct in characteristic zero")
        for p in set(EXCLUDED_PRIMES) | exceptions:
            if p in exceptions:
                check(common % p == 0, "Missing common index prime")
            while common % p == 0:
                common //= p
        check(common == 1, "Unaccounted common prime of two integral model discriminants")
    samples = {
        (13, None): (-2, 6, -2, 6, -2, 6),
        (29, 6): (0, 2, 0, -2, 0, 2),
        (29, 24): (0, 6, 0, 6, 0, 6),
        (11, 8): (1, -3, -2, -3, 1, 6),
    }
    for place, expected in samples.items():
        check(good(*place) == expected, "Exceptional place or calibration mismatch")
