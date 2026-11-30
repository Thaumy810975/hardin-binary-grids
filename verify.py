"""Check Hardin's binary array count using only the original local rules."""

import argparse
from itertools import product
from pathlib import Path


def formula(height, width):
    n, k = height - 1, width - 1
    a = 2 ** (n - 1)
    return a * k * k + (5 * a - 1) * k + 4 * a


def count_individual_grids(height, width):
    """Enumerate grids in row-major order and check every unit square."""
    count = 0
    for grid in product((0, 1), repeat=height * width):
        valid = True
        for row in range(height - 1):
            for col in range(width - 1):
                i = row * width + col
                a, b = grid[i], grid[i + 1]
                c, d = grid[i + width], grid[i + width + 1]
                if b - a > d - c or min(a, c) > min(b, d):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            count += 1
    return count


def compatible(left, right):
    """Implement the two monotonicity conditions on whole columns."""
    changes = [new - old for old, new in zip(left, right)]
    if any(a > b for a, b in zip(changes, changes[1:])):
        return False
    for i in range(len(left) - 1):
        if left[i] and left[i + 1] and not (right[i] and right[i + 1]):
            return False
    return True


def counts_by_width(height, max_width):
    columns = list(product((0, 1), repeat=height))
    successors = [
        [i for i, right in enumerate(columns) if compatible(left, right)]
        for left in columns
    ]
    ways = [1] * len(columns)
    yield sum(ways)
    for width in range(2, max_width + 1):
        next_ways = [0] * len(columns)
        for i, ends in enumerate(successors):
            for j in ends:
                next_ways[j] += ways[i]
        ways = next_ways
        yield sum(ways)


def check(height, width, observed):
    expected = formula(height, width)
    if observed != expected:
        raise ValueError(
            f"{height} x {width}: enumerated {observed}, formula gives {expected}"
        )


def check_oeis_table(path):
    index, n, k = 1, 1, 1
    for line in path.read_text(encoding="utf-8").splitlines():
        content = line.partition("#")[0].strip()
        if not content:
            continue
        row, observed = map(int, content.split())
        if row != index:
            raise ValueError(f"Expected table index {index}, found {row}")
        check(n + 1, k + 1, observed)
        index += 1
        if k == 1:
            n, k = 1, n + 1
        else:
            n, k = n + 1, k - 1
    if index == 1:
        raise ValueError("Empty table")
    print(f"PASS: {index - 1} consecutive entries in the supplied OEIS table.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oeis-table", type=Path, help="path to b250656.txt")
    table = parser.parse_args().oeis_table
    for height in range(2, 5):
        for width in range(2, 5):
            check(height, width, count_individual_grids(height, width))
    print("PASS: exhaustive enumeration of all grids for 2..4 rows and 2..4 columns.")
    for height in range(2, 9):
        for width, count in enumerate(counts_by_width(height, 41), start=1):
            check(height, width, count)
    print("PASS: column counts for 2..8 rows and 1..41 columns (287 sizes).")
    for side in (2, 3, 4):
        print(f"{side} x {side} = {formula(side, side)}")
    if table is not None:
        check_oeis_table(table)


if __name__ == "__main__":
    main()
