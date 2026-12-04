"""Compute cubic character restrictions on the coefficient assignment for one cube-free n."""

import argparse

from verify_retained_prime_allocations import character, factor


MOD_NINE = {pow(2, k, 9): k % 3 for k in range(6)}


def partition_rows(n):
    powers = factor(n)
    if any(exponent > 2 for exponent in powers.values()):
        raise ValueError("n must be cube-free")
    primes = list(powers)
    rows = {}
    for diagonal, q in enumerate(primes):
        if q != 3 and q % 3 != 1:
            continue
        row = []
        for t in primes:
            if t == q:
                row.append(0)
                continue
            value = MOD_NINE[t % 9] if q == 3 else character(3, q, t)
            row.append(powers[t] * value % 3)
        row[diagonal] = -sum(row) % 3
        rows[q] = row
    return primes, rows


def rank_mod_three(rows, width):
    matrix = [row.copy() for row in rows]
    rank = 0
    for column in range(width):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        # Each nonzero element of F_3 is its own inverse.
        unit = matrix[rank][column]
        basis = [unit * value % 3 for value in matrix[rank]]
        for i in range(rank + 1, len(matrix)):
            scale = matrix[i][column]
            matrix[i] = [(a - scale * b) % 3 for a, b in zip(matrix[i], basis)]
        rank += 1
    return rank


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="positive cube-free product")
    args = parser.parse_args()
    try:
        primes, rows = partition_rows(args.n)
    except ValueError as error:
        parser.error(str(error))
    rank = rank_mod_three(rows.values(), len(primes))
    print("columns", primes)
    for q, row in rows.items():
        print(q, row)
    print("rank", rank, "nullity", len(primes) - rank)
    if args.n == 1:
        print("All three terms are cubes. Fermat excludes the equality.")
    elif len(primes) - rank != 1:
        print("The matrix admits nonconstant assignments.")
    elif args.n % 2 == 0:
        print("Only constant assignments. Two cubes cannot give the even perfect power.")
    else:
        print("Only constant assignments. A solution would require two cubes and an odd target.")


if __name__ == "__main__":
    main()
