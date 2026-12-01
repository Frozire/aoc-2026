"""Advent of Code 2026 — Day 1: Dusty Shed."""

from collections import Counter
from heapq import nlargest, nsmallest
from math import prod
from pathlib import Path

EXAMPLE = """
    57 57 55 57 76 78 57
    45 43 78 43 76 43 78
    57 45 57 76 43 43 76
"""


def parse(text: str) -> Counter[int]:
    """Count occurrences of each container ID."""
    return Counter(map(int, text.split()))


def part1(counts: Counter[int], k: int = 3) -> int:
    """Multiply the k most common container IDs."""
    return prod(nlargest(k, counts, key=counts.__getitem__))


def part2(counts: Counter[int], k: int = 3) -> int:
    """Multiply the k least common container IDs."""
    return prod(nsmallest(k, counts, key=counts.__getitem__))


def main() -> None:
    example_counts = parse(EXAMPLE)
    assert part1(example_counts) == 186_276
    assert part2(example_counts) == 193_050

    counts = parse(Path(__file__).with_name("input.txt").read_text())
    print(f"Part 1: {part1(counts)}")
    print(f"Part 2: {part2(counts)}")


if __name__ == "__main__":
    main()
