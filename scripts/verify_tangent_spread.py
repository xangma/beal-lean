"""Exhaust the small heights in the neighbouring-integer tangent test."""
from itertools import combinations_with_replacement
from math import gcd

limit = 2**15
# Include every exponent >= 3. At 32 even the cube reaches the cutoff,
# and at exponent 15 even base 2 reaches it. Only the values matter here.
powers = {a**r for a in range(2, 32) for r in range(3, 15) if a**r < limit}
pairs = [(x, y) for x, y in combinations_with_replacement(sorted(powers), 2)
         if x + y < limit and gcd(x, y) == 1]
hits = [(x, y, x + y) for x, y in pairs if x + y in powers]
print(f"{len(powers)} powers, {len(pairs)} eligible summand pairs, {len(hits)} hits")
if hits:
    raise SystemExit(f"Primitive equalities below {limit}: {hits}")
