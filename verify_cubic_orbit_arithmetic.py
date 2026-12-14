"""Exact orbit, class and separation checks for CubicOrbitArithmetic.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, isqrt

p = 23
chi = [0] + [1 if pow(b, 11, p) == 1 else -1 for b in range(1, p)]
assert all(chi[-b] == -chi[b] for b in range(p))
# Gauss product as coefficients on powers of xi before using Phi_23.
assert [sum(chi[b]*chi[(b-j) % p] for b in range(p))
        for j in range(p)] == [22] + [-1]*22

unseen = set(permutations(range(1, p), 3))
counts = Counter()
while unseen:
    t = min(unseen)
    orbit = {tuple(a*x % p for x in v)
             for a in range(1, p) for v in permutations(t)}
    assert len(orbit) == 132 and orbit <= unseen
    unseen -= orbit
    types = {(abs(sum(chi[b] for b in v)), any(-b % p in v for b in v))
             for v in orbit}
    assert len(types) == 1
    counts[types.pop()] += 1
assert counts == {(3, False): 15, (1, True): 10, (1, False): 45}
print("15 monochromatic, 55 mixed, including 10 inverse-pair orbits")

for t in product(range(p), repeat=3):
    signed = [t.count(b)-t.count(-b % p) for b in range(p)]
    assert sum(signed[b] for b in range(p) if chi[b] == 1) == sum(chi[b] for b in t)
    full = 0 not in t and len(set(t)) == 3 and all(-b % p not in t for b in t)
    assert (sum(d > 0 for d in signed) == 3) == full
    if full:
        assert max(signed) == 1 and sum(map(abs, signed)) == 6
print("12167 signed supports and class projections checked")


def norm_pairs(q):
    return {(isqrt(4*q-23*y*y), y) for y in range(isqrt(4*q//23)+1)
            if isqrt(4*q-23*y*y)**2 == 4*q-23*y*y}


assert not norm_pairs(2) and (3, 1) in norm_pairs(8)
for q in (277, 2347):
    assert all(q % d for d in range(2, isqrt(q)+1))
    assert q % 69 == 1 and pow(8388607, (q-1)//3, q) == 1
assert not norm_pairs(277) and (44, 18) in norm_pairs(2347)
print("Nonprincipal 277 and principal 2347 verified")

err = Q(4, 1000)
share = Q(57*132, 12167)
assert (share+err)/(share-err) < Q('1.02')
deleted = Q(10*132, 12167)+err+3*(Q(3*132, 12167)+err)
assert deleted < Q('.223') and deleted*Q('2.02') < Q('.451')
assert Q('.451') < 22*(Q(1, 46)-Q(5, 8*10**17))
assert Q(10**11)*1000**2*8 == 8*10**17
# Taylor lower sums for exp(5)>100 and exp(7)>1000.
for x, bound in [(5, 100), (7, 1000)]:
    assert sum(Q(x**k, factorial(k)) for k in range(20)) > bound
print("Separation after 13 deletions verified")
