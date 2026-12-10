"""Compute the S4 edge transfer on normalized local prime-ideal valuations."""
from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path


IDENTITY = (0, 1, 2, 3)
POINTS = tuple((i,) for i in IDENTITY)
EDGES = tuple(combinations(IDENTITY, 2))
TRANS = (1, 0, 2, 3)
DOUBLE = (1, 0, 3, 2)
THREE = (1, 2, 0, 3)
FOUR = (1, 2, 3, 0)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def generated(*gens):
    group = {IDENTITY}
    todo = [IDENTITY]
    while todo:
        a = todo.pop()
        for b in gens:
            ab = tuple(a[i] for i in b)
            if ab not in group:
                group.add(ab)
                todo.append(ab)
    return group


def orbit(group, value):
    return {tuple(sorted(g[i] for i in value)) for g in group}


def orbits(group, values):
    return sorted({tuple(sorted(orbit(group, v))) for v in values})


def determinant(cols):
    if len(cols) == 1:
        return cols[0][0]
    return sum((-1)**i * c[0] * determinant(
        [d[1:] for j, d in enumerate(cols) if j != i]
    ) for i, c in enumerate(cols))


def index(cols):
    rank = len(cols[0])
    return reduce(gcd, (abs(determinant(c)) for c in combinations(cols, rank)))


def parity_span(cols):
    span = {0}
    for col in cols:
        word = sum((v % 2) << i for i, v in enumerate(col))
        span |= {k ^ word for k in span}
    return span


def local_row(label, h, inertia, expected):
    vs, es = orbits(h, POINTS), orbits(h, EDGES)
    vertex_e = [len(orbit(inertia, v[0])) for v in vs]
    vertex_f = [len(v) // e for e, v in zip(vertex_e, vs)]
    columns = []
    for edge_orbit in es:
        edge_e = len(orbit(inertia, edge_orbit[0]))
        edge_f = len(edge_orbit) // edge_e
        col = [Fraction(e * sum(v[0][0] in edge for edge in edge_orbit), edge_e)
               for v, e in zip(vs, vertex_e)]
        require(all(c.denominator == 1 for c in col), "nonintegral valuation")
        col = tuple(map(int, col))
        require(sum(c*f for c, f in zip(col, vertex_f)) == 2*edge_f, "norm identity")
        columns.append(col)

    kernel_index = 2 if any(f % 2 for f in vertex_f) else 1
    kernel = {n for n in range(1 << len(vs))
              if sum(f*((n >> i) & 1) for i, f in enumerate(vertex_f)) % 2 == 0}
    require(parity_span(columns) == kernel, "local parity kernel")
    require(index(columns) == kernel_index * expected, "integer transfer index")
    require(index(columns + [vertex_e]) == kernel_index, "scalar saturation")
    print(label, "vertex (e,f)", list(zip(vertex_e, vertex_f)), "columns",
          columns, "index in even-norm lattice", expected)


def check_local():
    trivial = generated()
    for label, permutation, target in [
        ("unramified identity", IDENTITY, 1), ("unramified transposition", TRANS, 1),
        ("unramified double transposition", DOUBLE, 1), ("unramified 3-cycle", THREE, 3),
        ("unramified 4-cycle", FOUR, 1),
    ]:
        local_row(label, generated(permutation), trivial, target)
    ramified = generated(TRANS)
    local_row("ramified transposition", ramified, ramified, 1)
    klein = generated(DOUBLE, (2, 3, 0, 1))
    local_row("totally ramified Klein four", klein, klein, 1)


def polynomial_value(polynomial, t, p):
    value = 0
    for c in reversed(polynomial):
        value = (value * t + c) % p
    return value


def derivative(polynomial):
    return [i * polynomial[i] for i in range(1, len(polynomial))]



def check_split_place():
    here = Path(__file__).resolve().parent
    DATA = here.parent / "data"
    data = json.loads((DATA / "QuarticField19.json").read_text())
    quartic = data["polynomial"]
    ymap = data["subfield_root_times_derivative"]
    base = json.loads((DATA / "CubicTower19.json").read_text())["reduced_F"]["polynomial"]
    p, y = 239, 191
    roots = (169, 205, 211, 226)
    require(polynomial_value(base, y, p) == 0 and polynomial_value(derivative(base), y, p),
            "base root must be simple")
    for r in roots:
        d = polynomial_value(derivative(quartic), r, p)
        require(polynomial_value(quartic, r, p) == 0 and d, "quartic root must be simple")
        require(polynomial_value(ymap, r, p) == y*d % p, "incorrect base place")
    print("Verified four distinct degree-one primes over the base place at 239.")


if __name__ == "__main__":
    check_local()
    check_split_place()
