# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the boundary theta and the bounded sextic fibres of both pointed covers."""

import json
from math import gcd, lcm, prod

from flint import fmpq_poly, fmpz, nmod_poly

from verify_canonical19 import HERE, check, fibre_at, indices
DATA = HERE.parent / "data"
from verify_cover19 import normalise, product, reduction
from verify_cover19_discriminant import scaled_rows
from verify_prym19 import total
from verify_tritangent19 import SECOND_TRITANGENT, TRITANGENT, plane_eliminant, subtract


def pencil(numerator, denominator=1):
    """Plane where f/f(O) equals numerator/denominator, in the stored order."""
    return [
        subtract(product((denominator, 0), product(SECOND_TRITANGENT[3], left)),
                 product(numerator, product(TRITANGENT[3], right)))
        for left, right in zip(TRITANGENT, SECOND_TRITANGENT, strict=True)
    ]


def boundary_theta():
    p, w = 31, 6
    adjoint = json.loads((DATA / "Canonical19Map.json").read_text())
    equation, coordinates = fibre_at(1, adjoint, scaled_rows())

    def at_place(pair):
        a, b = pair
        return nmod_poly([int(a[i] + w*b[i]) for i in range(max(len(a), len(b)))], p)

    x = nmod_poly([0, 1], p)
    h = nmod_poly([13, 29, 15, 27, 9, 11, 1], p)
    f = at_place(equation)
    check(f == f.leading_coefficient() * (x-1)**2 * h**3 and h(1)
          and h.gcd(h.derivative()).degree() == 0, "Wrong degree-six boundary support")
    norms = []
    for plane in (TRITANGENT, SECOND_TRITANGENT):
        value = total(product(line, point) for line, point in zip(plane, coordinates, strict=True))
        norms.append(int(h.resultant(at_place(value) % h)))
    check(norms == [2, 19] and prod(norms) % p == 10**2 % p, "Wrong boundary norm")
    torsion = 3*w*(9+w)*pow(2, -1, p) % p
    check((-3) % p == 11**2 % p and pow(torsion, 15, p) == p-1, "Theta ambiguity persists")


def family(model):
    """Interpolate the integral sextic in x with parameter v=f/f(O)."""
    # The raw eliminant has degree <=16 in v. Seventeen evaluations certify
    # its equality to (v-1)^12 times the reconstructed degree-four family.
    points = range(2, 19)
    samples = []
    for v in points:
        raw = plane_eliminant(model, pencil((v, 0)))[2]
        check(max(poly.degree() for poly in raw) <= 6, "Section exceeds degree six")
        samples.append([poly / (v-1)**12 for poly in raw])

    linear = fmpq_poly([0, 1])
    basis = []
    for v in points[:5]:
        others = [u for u in points[:5] if u != v]
        basis.append(prod((linear-u for u in others), start=fmpq_poly([1])) / prod(v-u for u in others))
    coefficients = []
    for j in range(7):
        pair = []
        for k in (0, 1):
            poly = sum((h*sample[k][j] for h, sample in zip(basis, samples[:5], strict=True)), fmpq_poly())
            check(all(poly(v) == sample[k][j] for v, sample in zip(points, samples, strict=True)),
                  "Pencil interpolation failed")
            pair.append(poly)
        coefficients.append(pair)
    denom = lcm(*(int(g.denom()) for pair in coefficients for g in pair))
    integral = [[(g*denom).numer() for g in pair] for pair in coefficients]
    content = gcd(*(int(g.content()) for pair in integral for g in pair))
    return [[g // content for g in pair] for pair in integral]


def degree_masks(coefficients, p, w):
    """Bits 0,1,2 record possible degrees 1,2,3 of a proper K-factor."""
    rows = [nmod_poly([int(a[i] + w*b[i]) for i in range(max(len(a), len(b)))], p)
            for a, b in coefficients]
    masks = [7] * p
    for v in range(p):
        f = nmod_poly([row(v) for row in rows], p)
        if v == 1 or f.degree() != 6 or f.gcd(f.derivative()).degree() != 0:
            continue
        subsets = 1  # the empty subset has degree zero
        for h, _ in f.factor()[1]:
            subsets |= subsets << h.degree()
        masks[v] = (subsets >> 1) & 7
    return masks


def bounded_fibres(model):
    height = 64
    coefficients = family(model)
    places = []
    for p in range(29, 192):
        if fmpz(p).is_prime():
            inverses = [0 if n % p == 0 else pow(n, -1, p) for n in range(1, height+1)]
            for w in range(p):
                if w*w % p == 5:
                    places.append((p, (1+w)*pow(2, -1, p) % p, inverses, degree_masks(coefficients, p, w)))
    survivors = {1: [], -19: []}
    count = 0
    for n in range(1, height+1):
        for a in range(height+1):
            for b in range(1 if a == 0 else -height, height+1):
                if gcd(a, b, n) != 1:
                    continue
                count += 1
                mask_o = mask_r = 7
                for p, phi, inverses, masks in places:
                    inverse = inverses[n-1]
                    if inverse:
                        square = ((a + b*phi)*inverse)**2 % p
                        mask_o &= masks[square]
                        mask_r &= masks[-19*square % p]
                    if not (mask_o or mask_r):
                        break
                if mask_o:
                    survivors[1].append((a, b, n))
                if mask_r:
                    survivors[-19].append((a, b, n))
    check(count == 442584 and survivors == {1: [(1, 0, 1)], -19: [(5, 8, 19)]},
          "Unexpected bounded fibre or parameter count")


def exceptional_quintic(model, cusp, order, plane, p, w, expected):
    """Include the cusp in an affine chart and certify its complementary quintic."""
    point = model["cusps"][cusp]
    check(any(point[order[0]]) and total(product(a, b) for a, b in zip(plane, point, strict=True)) == (0, 0),
          f"Missing marked point {cusp}")
    changed = {}
    for key, degree in (("quadric", 2), ("cubic", 3)):
        monomials = indices(degree)
        old = dict(zip(monomials, model[key], strict=True))
        changed[key] = [old[tuple(sorted(order[i] for i in m))] for m in monomials]
    u, _, raw = plane_eliminant(changed, [plane[i] for i in order])
    f = reduction(normalise(raw), p, w)
    factors = [(tuple(map(int, h.coeffs())), e) for h, e in f.factor()[1]]
    check(sorted(factors) == sorted((tuple(row), 1) for row in expected)
          and f.gcd(reduction(u, p, w)).degree() == 0, f"Wrong residual quintic at {cusp}")


if __name__ == "__main__":
    model = json.loads((DATA / "Canonical19.json").read_text())
    boundary_theta()
    bounded_fibres(model)
    exceptional_quintic(model, "O", (3, 1, 2, 0), pencil((1, 0)), 89, 70,
                        [[0, 1], [9, 35, 37, 35, 30, 1]])
    # -19*((9+4w)/19)^2 = -(161+72w)/19.
    exceptional_quintic(model, "R", (0, 1, 2, 3), pencil((-161, -72), 19), 29, 18,
                        [[8, 1], [26, 11, 25, 3, 8, 1]])
    print("Verified the boundary theta, 442584 nonzero parameters per cusp orientation, and both quintics.")
