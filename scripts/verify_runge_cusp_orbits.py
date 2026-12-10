"""Verify the two Kummer residue matrices at 617 in MovingSupportRunge.md."""

from itertools import permutations
from math import isqrt, prod


PRIME = 617


def node_branches(root, index, level, plus):
    if plus:
        return pow(root, index, PRIME), pow(root, -index, PRIME)
    half_index = index * pow(2, -1, level) % level
    branch = (pow(root, half_index, PRIME) - pow(root, -half_index, PRIME)) % PRIME
    return branch, -branch % PRIME


def period_matrix(level, characteristic, root, log_base, plus):
    genus = (level - 1) // 2
    real_order = next(
        i for i in range(1, level) if pow(characteristic, i, level) in (1, level - 1)
    )
    assert real_order == genus
    assert root != 1 and pow(root, level, PRIME) == 1
    logs = {pow(log_base, i, PRIME): i for i in range(characteristic)}
    assert len(logs) == characteristic and pow(log_base, characteristic, PRIME) == 1

    rows = []
    for embedding in range(1, genus):
        image = pow(root, embedding, PRIME)
        x, y = node_branches(image, 1, level, plus)
        row = []
        for index in range(2, genus + 1):
            s, t = node_branches(image, index, level, plus)
            ratio = (x - s) * (y - t) * pow((x - t) * (y - s), -1, PRIME) % PRIME
            row.append(logs[pow(ratio, (PRIME - 1) // characteristic, PRIME)])
        rows.append(row)
    return rows


def determinant(rows):
    indices = range(len(rows))
    result = 0
    for perm in permutations(indices):
        inversions = sum(perm[i] > perm[j] for i in indices for j in range(i + 1, len(rows)))
        result += (-1) ** inversions * prod(row[j] for row, j in zip(rows, perm))
    return result


if __name__ == "__main__":
    assert all(PRIME % i for i in range(2, isqrt(PRIME) + 1))
    plus = period_matrix(11, 7, 31, 142, True)
    minus = period_matrix(7, 11, 142, 31, False)
    assert determinant(plus) % 7 == 2
    assert determinant(minus) % 11 == 8
    print(f"Plus mod 7 gives {plus}, determinant 2. Minus mod 11 gives {minus}, determinant 8.")
