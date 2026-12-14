"""Small exact checks for CubicSplitMass.md. No candidate search."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb

m = 23
good = set(permutations(range(1, m), 3))
assert len(good) == 9240
assert sum(sum(t) % m != 0 for t in good) == 8844
unseen = good.copy()
count = 0
while unseen:
    t = min(unseen)
    orbit = {tuple(a*x % m for x in p)
             for a in range(1, m) for p in permutations(t)}
    assert len(orbit) == 132 and orbit <= unseen
    unseen -= orbit
    count += 1
assert count == 70
print("9240 distinct nonzero triples, 8844 with nonzero sum, 70 orbits")

# Multiply h_20 by the Vandermonde and compare to the alternant.
def alternant(powers):
    return {p: (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
            for p in permutations(powers)}


terms = [(a, b, c, 20-a-b-c) for a, b, c in product(range(21), repeat=3)
         if a+b+c <= 20]
assert len(terms) == comb(23, 3) == 1771
assert sum(t[3] == 0 for t in terms) == comb(22, 2) == 231
assert 231 % 47
out = {}
for p, sign in alternant((0, 1, 2, 3)).items():
    for t in terms:
        key = tuple(a+b for a, b in zip(p, t))
        out[key] = out.get(key, 0) + sign
assert {k: v for k, v in out.items() if v} == alternant((0, 1, 2, 23))
print("Degree-20 divided difference verified over Z, including reduction count")

# Coarse rational envelopes in units r^2(1+log r), using log r <= r,
# log(12168)<10, log 2<1 and log 23<4.
assert 12167*(11+25) < 10**6
assert 12167*(10**6+11)+24*529*90 < 2*10**10
assert 90*2+10**6+11+23+8 < 10**11//100
assert Q(67, 23)+Q(1, 100) < 3
assert Q(17, 23) < Q(9240, 12167) < Q(20, 23)
assert Q(132, 12167) > Q(4, 500)
assert 10**11*500**2*8 == 2*10**17  # log 500 < 7
for s in range(12168):
    for r in (1, 2, 23, 500):
        d = 66+(s*r+528)//529
        assert 12167*(1+(d-66)//23) > s*r
        assert d <= 90*r and 529*d >= s*r
print("Constants and 48672 dimension margins checked")
