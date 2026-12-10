# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check strict localization at 31's odd bad places and the Prym congruence layers."""

import argparse
import json
import lzma
import subprocess
from collections import Counter, deque
from itertools import permutations, product
from pathlib import Path

from recover_cover19 import recover
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_pole_chart31 import HERE, origin_chart
DATA = HERE.parent / "data"


def linear(columns):
    values = [0]
    for col in columns:
        values += [x ^ col for x in values]
    return values


def transpose(action):
    return linear([sum(((action[1 << i] >> j) & 1) << i for i in range(5)) for j in range(5)])


def orbit_types(frob, inertia):
    """Count inertia orbits of size e in Frobenius cycles of length f."""
    remaining = set(range(1, 32))
    counts = Counter()
    while remaining:
        start = current = min(remaining)
        cycle = 0
        while True:
            remaining.discard(inertia[current])
            remaining.discard(current)
            current = frob[current]
            cycle += 1
            if current in (start, inertia[start]):
                break
        counts[1 + (inertia[start] != start), cycle] += 1
    return counts


def undetected_size(frob, inertia):
    fixed = {v for v in range(32) if v == inertia[v]}
    boundaries = {v ^ frob[v] for v in fixed}
    candidates = fixed.copy()
    power = list(range(32))
    sums = [0] * 32
    for _ in range(1, 17):
        power = [frob[x] for x in power]
        sums = [frob[x] ^ v for v, x in enumerate(sums)]
        for g in (power, [power[x] for x in inertia]):
            image = {x ^ gx for x, gx in enumerate(g)}
            candidates = {v for v in candidates if sums[v] in image}
        if power == list(range(32)):
            break
    check(power == list(range(32)) and boundaries <= candidates, "Cocycle enumeration")
    return len(candidates) // len(boundaries)


def local_kernel():
    inertia = linear([1, 2, 4, 8, 17])
    dual = transpose(inertia)
    required = Counter({(1, 1): 6, (1, 2): 8, (1, 4): 2, (2, 2): 4, (2, 4): 2})
    results = Counter()
    for b, c, d in permutations(range(2, 16), 3):
        if len(set(linear([1, b, c, d]))) != 16:
            continue
        for e in range(16, 32):
            frob = linear([1, b, c, d, e])
            other = transpose(frob)
            if orbit_types(frob, inertia) + orbit_types(other, dual) == required:
                results[undetected_size(frob, inertia), undetected_size(other, dual)] += 1
    check(results == {(1, 2): 336, (2, 1): 336}, "One undetected local dimension at 3")


def dyadic_inertia():
    """Compare cyclically invisible cocycles with coboundaries on both dyadic inertia images."""
    basis = [1, 2, 4, 8, 16]
    generators = [linear([v ^ int(v == k) for v in basis]) for k in (2, 4, 8)]
    for actions, expected in ((generators, 8), (list(map(transpose, generators)), 2)):
        boundaries = {tuple(g[v] ^ v for g in actions) for v in range(32)}
        images = [{g[v] ^ v for v in range(32)} for g in actions]
        invisible = set()
        for values in product(*images):
            valid = True
            for mask in range(8):
                action = list(range(32))
                value = 0
                for j, g in enumerate(actions):
                    if mask & (1 << j):
                        value ^= action[values[j]]
                        action = [action[g[v]] for v in range(32)]
                if value not in {w ^ v for v, w in enumerate(action)}:
                    valid = False
                    break
            if valid:
                invisible.add(values)
        check(invisible == boundaries and len(invisible) == expected,
              "Field characters detect every ramified dyadic class")
    # Composition of point evaluation with its trace transpose is the zero pairing.
    columns = [sum(1 << x for x in range(1, 32) if x & v) for v in basis]
    check(all((a & b).bit_count() % 2 == 0 for a in columns for b in columns)
          and all(a.bit_count() == 16 for a in columns), "Point evaluation pairing")


def entries(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def adjoint_algebra():
    """Generate the matrix algebra on traceless 5-by-5 matrices over F_2."""
    mask = (1 << 24) - 1
    generators = [[], []]
    for i in range(24):
        # Drop the final diagonal coordinate, determined by the other four.
        a = (1 << i) | (int(i % 6 == 0) << 24)
        cycle = sum(1 << (5 * ((k // 5 + 1) % 5) + (k % 5 + 1) % 5) for k in entries(a))
        a ^= (a >> 5) & 31  # add row 1 to row 0
        a ^= (a & sum(1 << (5 * j) for j in range(5))) << 1  # add column 0 to column 1
        for generator, col in zip(generators, (cycle, a), strict=True):
            generator.append(tuple(entries(col & mask)))

    pivots = {}
    todo = deque([tuple(1 << i for i in range(24))])
    while todo:
        cols = todo.popleft()
        word = sum(c << (24 * i) for i, c in enumerate(cols))
        while word and word.bit_length() in pivots:
            word ^= pivots[word.bit_length()]
        if word:
            pivots[word.bit_length()] = word
            for gen in generators:
                product = []
                for source in gen:
                    col = 0
                    for i in source:
                        col ^= cols[i]
                    product.append(col)
                todo.append(product)
    check(len(pivots) == 24**2, "Absolutely irreducible adjoint module")


def verify(data, gp):
    dyadic_inertia()
    local_kernel()
    adjoint_algebra()
    with lzma.open(DATA / "DescentField31.json.xz", "rt") as handle:
        cert = json.load(handle)
    groups = [*cert["sums"], *cert["mixed"], cert["product"]]
    arguments = ",".join(json.dumps(v, separators=(",", ":")) for v in (cert["polynomial"], groups))
    chart = json.dumps(origin_chart(data), separators=(",", ":"))
    source = "\n".join((HERE / name).read_text() for name in ("singer_point31.gp", "pole_chart31.gp", "strict_boundary31.gp"))
    source += f"\niferr(print(strictboundary({arguments},polefunctions(polejets({chart})))),err,print(err);quit(1));\n"
    result = subprocess.run([gp, "-fq", "-s", "650000000"], input=source, text=True, capture_output=True)
    check(result.returncode == 0 and result.stdout.strip() == "1" and not result.stderr,
          f"Strict boundary at 3 failed. {result.stdout[:400]} {result.stderr[:400]}")
    print("The known class is strict. One local dimension is invisible to field evaluations at 3.")
    print("The Prym congruence layers have only trivial and 24-dimensional simple factors.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)), args.gp)
