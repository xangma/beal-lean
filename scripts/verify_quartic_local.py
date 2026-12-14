# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Reproduce the split local witnesses and compare them with Lean's inputs."""

import sys
from math import prod
from pathlib import Path

from verify_quartic_support import SPLIT, coeffs, evalmod, fields, p, setup

FILE = Path(__file__).resolve().parents[1] / "lean/QuarticLocal.lean"
MARKER = "-- Generated witnesses\n"


def witnesses(m, w, l, forms):
    powers = {pow(t, m, l): t for t in range(1, l)}
    squares = {pow(t, 2, l): t for t in range(1, l)}
    found = {}
    for z in range(l + 1):
        A, B = (1, z) if z < l else (0, 1)
        if (A * A + w * B * B) % l == 0:
            continue
        tr = [(a * A + b * B) % l for a, b, _ in forms]
        K = [(b * A - w * a * B) % l for a, b, _ in forms]
        if not all(tr) or not all(K):
            continue
        Y = prod(K) * pow(2 * (-w) ** ((m + 1) // 2), -1, l) % l
        V2 = prod(tr) * pow(2, -1, l) % l
        for e in range(2 * m):
            if e in found:
                continue
            h = powers.get(pow(w, e, l) * pow(Y, -1, l) % l)
            if not h:
                continue
            v = squares.get(V2 * pow(h, m, l) % l)
            roots = [
                squares.get(2 * h * t * pow(u, -1, l) % l)
                for t, (_, _, u) in zip(tr, forms, strict=True)
            ]
            if v and all(roots):
                found[e] = (h * A % l, h * B % l, v, roots)
        if len(found) == 2 * m:
            break
    rows = []
    for e in range(2 * m):
        change = e not in found
        j = (e + 2 * (2 * e + 1)) % (2 * m) if change else e
        A, B, V, roots = found[j]
        rows.append(f"⟨{str(change).lower()}, {A}, {B}, {V}, {roots}⟩")
    return rows


def certificates():
    p.setrand(1)
    checked = set()
    for m, w, j, c, g in fields():
        if (m, w) not in SPLIT:
            continue
        checked.add((m, w))
        _, _, _, _, L, M, pairs = setup(m, w, j, c, g)
        for i, u in enumerate(dict.fromkeys(u for u, _ in pairs)):
            for l in SPLIT[m, w]:
                roots = sorted(map(int, g.polrootsmod(l)))
                assert len(roots) == m and all(g(t) % l == 0 for t in roots)
                forms = [
                    tuple(evalmod(coeffs(x, l), t, l) for x in (L, M, u)) for t in roots
                ]
                rows = witnesses(m, w, l, forms)
                fs = ", ".join(f"⟨{a}, {b}, {v}⟩" for a, b, v in forms)
                rs = ",\n    ".join(rows)
                name = f"m{m}w{w}u{i}l{l}"
                yield (
                    f"theorem {name} : covers {m} {w} {l}\n"
                    f"   [{fs}]\n   [{rs}] = true := by decide +kernel\n"
                )
    assert checked == set(SPLIT)


if __name__ == "__main__":
    text = FILE.read_text()
    prefix, marker, _ = text.partition(MARKER)
    assert marker
    body = "\n".join(certificates())
    result = prefix + marker + body + "\nend Beal.QuarticLocal\n"
    if sys.argv[1:] == ["--write"]:
        FILE.write_text(result)
    else:
        assert not sys.argv[1:] and text == result
    print(
        body.count("theorem"),
        "tables,",
        body.count("⟨true") + body.count("⟨false"),
        "witnesses,",
        body.count("⟨true"),
        "changes",
    )
