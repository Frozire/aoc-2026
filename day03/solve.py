from itertools import combinations
from pathlib import Path


def parse(text: str) -> list[complex]:
    return [
        complex(c, r)
        for r, row in enumerate(text.strip().splitlines())
        for c, ch in enumerate(row)
        if ch == "#"
    ]


def count_squares(trees: list[complex], *, rotated: bool) -> int:
    tree_set = set(trees)
    return sum(
        p0 + (d := p1 - p0) * 1j in tree_set and p1 + d * 1j in tree_set
        for p0, p1 in combinations(trees, 2)
        if (p1.real > p0.real if rotated else p1.imag == p0.imag)
    )


def part1(trees: list[complex]) -> int:
    return count_squares(trees, rotated=False)


def part2(trees: list[complex]) -> int:
    return count_squares(trees, rotated=True)


def main() -> None:
    for ex in (
        "#...#\n.....\n.....\n.....\n#...#",
        ".#..#\n.....\n.....\n.#..#\n.....",
        ".....\n.....\n.##..\n.##..\n.....",
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
    ):
        assert part1(parse(ex)) == 1

    for ex in (
        "#..#\n.##.\n.##.\n#..#",
        "#...#\n.....\n..#.#\n.....\n#.#.#",
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        ".##..\n.##.#\n.....\n#.##.\n..##.",
    ):
        assert part1(parse(ex)) == 2

    assert part1(parse("#.#.#\n.....\n#.#.#\n.....\n#.#.#")) == 5
    assert part1(parse("\n".join(["#" * 5] * 5))) == 30

    for ex in (
        "#...#\n.....\n.....\n.....\n#...#",
        ".#...\n....#\n.....\n#....\n...#.",
        "..#..\n.....\n#...#\n.....\n..#..",
        "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
    ):
        assert part2(parse(ex)) == 1

    for ex in (
        "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
    ):
        assert part2(parse(ex)) == 6

    assert part2(parse("#.###\n.##.#\n##.##\n.#.#.\n.##.#")) == 5
    assert part2(parse("\n".join(["#" * 7] * 7))) == 196

    trees = parse(Path(__file__).with_name("input.txt").read_text())
    print(f"Part 1: {part1(trees)}")
    print(f"Part 2: {part2(trees)}")


if __name__ == "__main__":
    main()
