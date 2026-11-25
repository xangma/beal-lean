# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify two independent reduction-graph cycles at the place sqrt(5) = 9 mod 19."""

import json
from math import prod

from flint import fmpz_mpoly_ctx, nmod_mat, nmod_mpoly_ctx, nmod_poly

from verify_canonical19 import HERE, check, indices
from verify_middle19_valuations import POINTS, cycles, spread_group


P = 19


def verify():
    model = json.loads((HERE / "Canonical19.json").read_text())
    w = next(n for n in range(9, P**3, P) if (n*n - 5) % P**3 == 0)

    def value(name, coords):
        degree = 2 if name == "quadric" else 3
        return sum((a + w*b) * prod(coords[i] for i in monomial)
                   for monomial, (a, b) in zip(indices(degree), model[name], strict=True))

    def projection(a, b, c):
        # The coefficient of the original fourth coordinate in Q is L.
        # On L != 0 these three homogeneous coordinates recover the point on Q.
        quadric = value("quadric", (a, b, c, 0))
        linear = value("quadric", (a, b, c, 1)) - quadric
        cubic = value("cubic", (a*linear, b*linear, c*linear, -quadric))
        check(cubic % linear == 0, "the projected quintic is not integral")
        return linear, cubic // linear

    plane = nmod_mpoly_ctx.get(("a", "b", "c"), P, "lex")
    a, b, c = plane.gens()
    linear, quintic = projection(a, b, c)
    conic = a*a + 13*a*b + 5*a*c + 14*b*b
    simple = a + 8*b + 14*c
    doubled = a + 2*b + 13*c
    check(linear == 11*a + 5*b and quintic == 10 * pow(11, -1, P)*conic*simple*doubled**2,
          "central factorization")
    hessian = nmod_mat([[int(conic.derivative(i).derivative(j)[(0, 0, 0)]) for j in range(3)]
                        for i in range(3)], P)
    check(hessian.rank() == 3, "the reduced conic is singular")

    t = nmod_poly([0, 1], P)
    def conic_at(z):
        return t**2 + 13*t + 5*t*z + 14

    simple_z = -(t + 8) * pow(14, -1, P)
    doubled_z = -(t + 2) * pow(13, -1, P)
    check(conic_at(simple_z) == 2*(t-15)*(t-3), "conic and simple line intersections")
    check(conic_at(doubled_z) == 5*(t-2)*(t-9), "conic and doubled line intersections")
    check(t + 8 + 14*doubled_z == -t*pow(13, -1, P), "intersection of the two lines")
    check(all((11*s+5) % P for s in (0, 2, 9, 15)), "boundary of the projection chart")

    chart = fmpz_mpoly_ctx.get(("s", "j"), "lex")
    s, j = chart.gens()
    _, pulled = projection(13*s, 13, -s-2 + P*j)
    check(all(int(c) % P**2 == 0 for c in pulled.coeffs()), "strict transform below order two")
    ring = nmod_mpoly_ctx.get(("s", "j"), P, "lex")
    transformed = ring.from_dict({m: int(coeff)//P**2 % P for m, coeff in pulled.terms()
                                  if int(coeff)//P**2 % P})
    s, j = ring.gens()
    a2 = 17*s**2 + 3*s + 2
    a1 = 4*s**3 + 13*s**2 + 11*s + 17
    a0 = s**4 + 10*s**3 + 9*s**2 + 8*s + 10
    component = a2*j**2 + a1*j + a0
    check(transformed == 16*s*component, "exceptional equations")
    p0, p1, p2 = (nmod_poly([int(a[(i, 0)]) for i in range(5)], P) for a in (a0, a1, a2))
    check(p0.gcd(p1).gcd(p2) == 1, "vertical factor in the quadratic component")
    check(16**2 * (p1**2 - 4*p2*p0) == 7*t**3*(t-9)*(t-3)**2,
          "quadratic double-cover discriminant")
    check(16*t*p2 == 6*t*(t-2)*(t-9), "three distinct crossings at j infinity")
    check(p2(0)*t**2 + p1(0)*t + p0(0) == 2*(t-10)**2, "affine exceptional junction")

    actions = [g for g in spread_group() if cycles(g, POINTS) == [1, 2, 8, 8, 8]]
    check(len(actions) == 324 and all(sum(g[x] == x for x in range(64)) == 2 for g in actions),
          "inertia fixed dimension")
    print("At 19+ the blowup exhibits five distinct junctions on four components, giving two independent cycles.")
    print("All 324 compatible tame inertia actions have a one-dimensional fixed space on W.")


if __name__ == "__main__":
    verify()
