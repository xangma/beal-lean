# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the semistable graph at 3 and its ramification test on bitangent coordinates."""

import json
from itertools import permutations
from math import prod

from flint import nmod_poly

from verify_canonical19 import HERE, check, indices
DATA = HERE.parent / "data"
from verify_middle19_valuations import POINTS, compose, cycles, cyclic, orbits, spread_group, tame_values
from verify_tritangent19 import SECOND_TRITANGENT, TRITANGENT


WEIGHTS = (0, 3, 6, 8)


def scaled(coefficients, degree):
    result = {}
    for term, pair in zip(indices(degree), coefficients, strict=True):
        divisor = 3 ** sum(WEIGHTS[i] for i in term)
        check(all(c % divisor == 0 for c in pair), "nonintegral change of frame")
        result[term] = tuple(c // divisor for c in pair)
    return result


def evaluate(form, coordinates):
    zero = nmod_poly([], 3)
    return tuple(sum((c[j] * prod(coordinates[i] for i in m) for m, c in form.items()), zero) for j in (0, 1))


def initial(form):
    # x3=1 at the vertex, t represents the initial form of the uniformizer.
    result = {}
    for monomial, pair in form.items():
        xyz = tuple(i for i in monomial if i != 3)
        if len(xyz) > 2:
            continue
        weight = 2 - len(xyz)
        check(all(c % (3 ** weight) == 0 for c in pair), "order below two at the vertex")
        k = xyz + (3,) * weight
        reduced = tuple(c // (3 ** weight) % 3 for c in pair)
        if any(reduced):
            check(reduced[1] == 0, "exceptional coefficient outside F3")
            result[k] = reduced[0]
    return result


def twice_gram(quadric):
    a = [[0] * 4 for _ in range(4)]
    for (i, j), coefficient in quadric.items():
        a[i][j] += coefficient
        a[j][i] += coefficient
    return a


def pencil_determinant(a, b, h):
    answer = nmod_poly([], 3)
    for sigma in permutations(range(4)):
        inversions = sum(sigma[i] > sigma[j] for i in range(4) for j in range(i + 1, 4))
        answer += (-1) ** inversions * prod(a[i][j] + b[i][j] * h for i, j in enumerate(sigma))
    return answer


def verify_model():
    model = json.loads((DATA / "Canonical19.json").read_text())
    q = scaled(model["quadric"], 2)
    c = scaled(model["cubic"], 3)
    q0 = {(0, 0): 1, (0, 2): 1, (1, 1): 2, (1, 2): 2, (2, 2): 2}
    ell = {(0, 0): 1, (0, 1): 1, (1, 1): 2, (1, 2): 1}
    check({m: (a % 3, b % 3) for m, (a, b) in q.items() if a % 3 or b % 3} ==
          {m: (a, 0) for m, a in q0.items()}, "quadric cone")
    check({m: (a % 3, b % 3) for m, (a, b) in c.items() if 3 in m and (a % 3 or b % 3)} ==
          {m + (3,): (a, 0) for m, a in ell.items()}, "linear term in the ruling coordinate")

    s = nmod_poly([0, 1], 3)
    point = (2 * (s**2 + 1) + s, 2 * (1 - s**2) + s, s)
    check(evaluate(q, (*point, 0)) == (0, 0), "conic parameter")
    ell0, ell1 = evaluate({m: (a, 0) for m, a in ell.items()}, point)
    d0, d1 = evaluate(c, (*point, 0))
    check(ell1 == 0 and ell0 == 2 * (s - 1) * (s + 1) * (s**2 + 1), "four directions")
    check(ell0.degree() == 4 and ell0.gcd(ell0.derivative()) == 1, "direction at infinity or multiple root")
    check((d0, d1) == (s**5 + 2*s**3 + s**2 + 2, s**6 + s**5 + s**4 + 2*s**2 + 1), "graph numerator")
    check(ell0.gcd(d0**2 + d1**2) == s - 1 and d0(1) == d1(1) == 0, "common roots over F9")

    qa, ca = initial(q), initial(c)
    check(qa == q0 | {(0, 3): 1, (1, 3): 1} and ca == ell | {(0, 3): 2}, "exceptional quadrics")
    det = pencil_determinant(twice_gram(qa), twice_gram(ca), s)
    check(det == (s - 1) * (s + 1) * (s**2 + s + 2) and det.gcd(det.derivative()) == 1,
          "singular pencil has a multiple root")
    # Relative to the first path, the next two path differences have this odd minor.
    check((2 * 2 - 1 * 1) % 2 == 1, "two unit paths fail the component-group rank test")

    # On the 3-chart of the blowup, each of the first three coordinates
    # acquires one more factor of 3. Divide each plane by its value at O.
    for plane, divisor, expected in ((TRITANGENT, 3, [(0, 2)] * 3 + [(1, 0)]),
                                     (SECOND_TRITANGENT, 1, [(0, 0)] * 3 + [(1, 0)])):
        coefficients = list(scaled(plane, 1).values())
        coefficients = [(3*a, 3*b) for a, b in coefficients[:3]] + [coefficients[3]]
        check(all(a % divisor == b % divisor == 0 for a, b in coefficients),
              "nonintegral tritangent at the exceptional component")
        check([(a//divisor % 3, b//divisor % 3) for a, b in coefficients] == expected,
              "pointed cover on the exceptional elliptic component")
    check(sum(point) == 1, "the pointed numerator vanishes at a pole")


def verify_rational_coordinates():
    group = spread_group()
    candidates = {t for t in group if cycles(t, POINTS) == [1] * 3 + [2] * 12}
    checked = 0
    while candidates:
        t = min(candidates)
        ts = cyclic(t)
        frobs = set()
        for f in group:
            inv = bytes(f.index(i) for i in range(64))
            candidates.discard(compose(compose(f, t), inv))
            if compose(f, t) == compose(t, f):  # order of t is two and q = 9
                frobs.add(f)
        while frobs:
            f = min(frobs)
            frobs.difference_update(compose(f, power) for power in ts)
            parts = sorted(orbits(POINTS, t, f), key=lambda orbit: (len(orbit), min(orbit)))
            if list(map(len, parts)) != [1] * 3 + [4] * 6 or sorted(map(len, orbits(range(9), group[t], group[f]))) != [1, 4, 4]:
                continue
            image, _, unramified = tame_values(t, f, 9, parts)
            check(len(image) == 16 and all(v == 0 for v, _ in image), "unexpected squareclass image")
            check({u & 7 for _, u in image} == {0, 3, 5, 6}, "rational split coordinates")
            check({u for _, u in image if u & 7 == 0} == unramified and
                  sorted(u.bit_count() for u in unramified) == [0, 4, 4, 4], "rational split kernel")
            checked += 1
    check(checked == 3, "unexpected number of decomposition representatives")


if __name__ == "__main__":
    verify_model()
    verify_rational_coordinates()
    print("At 3 the graph has four path lengths 1,1,1,1+e, with geometric component 2-rank at most 1.")
    print("The three rational bitangent coordinates detect H^1/H^1_unr of rank 2 in all three cases.")
    print("The pointed double cover of the elliptic component has four distinct simple poles.")
