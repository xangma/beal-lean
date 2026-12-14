# /// script
# requires-python = ">=3.10"
# dependencies = ["cypari2==2.2.4", "numpy==2.5.5"]
# ///
"""Replay the extension and verify local size bounds and two-prime certificates."""

import json
from pathlib import Path

from verify_quartic_power import CASES, fields, p, projections, setup

DATA = Path(__file__).resolve().parents[1] / "data/quartic_power_211_499.json"


def size_check(m, a, q, count):
    N, T, h = (count[key] for key in ("points", "trace_zero", "h_zero"))
    d = 2 ** (m - 1)
    # Weighted Hasse-Weil estimate, squared after clearing denominators.
    assert (d * (2 * N - T) - 2 * (q + 1)) ** 2 <= ((m - 4) * d + 4) ** 2 * q
    assert 0 <= T <= m and h in (0, 1, m)
    assert 0 < count["vectors"] <= N + (a - 1) * h < a ** (m - 1)
    numerator, scale = (7301, 10**9) if m == 5 else (8042, 10**14)
    assert count["vectors"] * scale < numerator * a ** (m - 1)


def verify(info, row):
    m, w, a = row["m"], row["w"], row["p"]
    assert (m, w) == info[:2]
    counts = []
    local = []
    surviving = []
    stream = projections(info, a, diagnostics=counts)
    for test in row["tests"]:
        q, sets = next(stream)
        assert q == test["q"]
        local.append(sets)
        surviving = (
            sets if len(local) == 1 else [s & v for s, v in zip(surviving, sets)]
        )
        for i, r in enumerate(counts[-1]):
            r.update(vectors=len(sets[i]), remaining=len(surviving[i]))
            size_check(m, a, q, r)
        assert counts[-1] == test["classes"]
    assert not any(surviving)
    assert len(local) in (2, 3)
    assert any(s & v for s, v in zip(local[0], local[1])) == (len(local) == 3)
    if len(local) == 3:
        pairs = [
            (i + 1, 3)
            for i in (0, 1)
            if not any(s & v for s, v in zip(local[i], local[2]))
        ]
        print("Alternate pairs", m, w, a, pairs, flush=True)
        assert (1, 3) in pairs


def main():
    p.setrand(1)
    rows = json.loads(DATA.read_text())
    assert len(rows) == 441
    lookup = {(r["m"], r["w"], r["p"]): r for r in rows}
    for m, w, j, c, g in fields():
        if w not in CASES.get(m, []) or w % m == 0:
            continue
        info = setup(m, w, j, c, g)
        for a in range(211, 500):
            if p.isprime(a):
                verify(info, lookup.pop((m, w, a)))
        print("Verified", m, w, flush=True)
    assert not lookup
    tests = [t for r in rows for t in r["tests"]]
    assert len(tests) == 886 and sum(t["q"] + 1 for t in tests) == 171091622
    print("441 cases, 886 projections, 171091622 directions")


if __name__ == "__main__":
    main()
