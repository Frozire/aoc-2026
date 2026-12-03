from collections.abc import Iterable
from functools import partial
from itertools import chain, pairwise, starmap
from pathlib import Path

WAYPOINTS = "roygbv"
INDEX = {color: i for i, color in enumerate(WAYPOINTS)}


def distance(src: str, dst: str) -> int:
    return (INDEX[dst] - INDEX[src]) % len(WAYPOINTS) or len(WAYPOINTS)


def part1(program: Iterable[str]) -> int:
    return sum(starmap(distance, pairwise(chain("r", program))))


def part2(program: Iterable[str]) -> int:
    return part1(sorted(program, key=partial(distance, "r"), reverse=True))


def main() -> None:
    assert part1("obbvb") == 16
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35

    assert part2("rybryb") == 32
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103

    program = Path(__file__).with_name("input.txt").read_text().strip()
    print(f"Part 1: {part1(program)}")
    print(f"Part 2: {part2(program)}")


if __name__ == "__main__":
    main()
