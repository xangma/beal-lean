"""Construct the finite comparison list of FixedFreyTargets.md over Q."""

import argparse
from heapq import heappop, heappush
from math import isqrt, prod


def prime_support(bound):
    if bound < 3:
        raise ValueError("B must be at least three")
    primes = []
    for n in range(2, bound + 1):
        if all(n % q for q in primes if q * q <= n):
            primes.append(n)
    return primes


def cutoff_parameters(primes):
    """Return base, exponent and J in P0=max(4B,base^exponent), h<=2^J."""
    dimension_bound = 2 * prod(q + 1 for q in primes if q != 2)
    base = 2 + isqrt(dimension_bound - 1)
    unit_constant = 128 * prod(primes)
    height_bits = 3 * unit_constant * (unit_constant - 1).bit_length() ** 2 + 130
    return base, 2 * dimension_bound, height_bits


def smooth_numbers(primes, limit=None):
    """Yield positive smooth integers in order, by nondecreasing prime factors."""
    heap = [(1, 0)]
    while heap:
        n, first = heappop(heap)
        if limit is not None and n > limit:
            return
        yield n
        for i in range(first, len(primes)):
            child = n * primes[i]
            if limit is not None and child > limit:
                break
            heappush(heap, (child, i))


def models(bound, max_height=None):
    """Yield (d,u,v) for y^2=x(x-du)(x+dv). A height limit checks a prefix."""
    primes = prime_support(bound)
    if bound < 5:
        return
    _, _, height_bits = cutoff_parameters(primes)
    for h in smooth_numbers(primes, max_height):
        if (h - 1).bit_length() > height_bits:
            break
        available = [q for q in primes if h % q]
        for u in smooth_numbers(available, h // 2):
            v = h - u
            cofactor = v
            for q in available:
                while cofactor % q == 0:
                    cofactor //= q
            if cofactor != 1 or all((u * v * h) % q for q in primes if q >= 5):
                continue
            for d in (1, -1, 2, -2):
                yield d, u, v


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, metavar="B")
    parser.add_argument("--list", action="store_true", help="stream the model triples")
    parser.add_argument("--height", type=int, help="truncate the list at u+v <= HEIGHT")
    args = parser.parse_args()
    base, exponent, height_bits = cutoff_parameters(prime_support(args.bound))
    print(f"P0 = max({4 * args.bound}, {base}^{exponent}), u+v <= 2^{height_bits}")
    if args.list or args.height is not None:
        for model in models(args.bound, args.height):
            print(*model)
