from pathlib import Path

UNKNOWN = "?"

EXAMPLE_PART1 = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

EXAMPLE_PART2 = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


def parse_barcodes(text: str) -> list[str]:
    return text.split()


def can_print(barcode: str, instruction_count: int) -> bool:
    for position in range(instruction_count):
        known_colors = set(barcode[position::instruction_count]) - {UNKNOWN}
        if len(known_colors) > 1:
            return False
    return True


def fewest_instructions(barcode: str) -> int:
    for instruction_count in range(1, len(barcode)):
        if can_print(barcode, instruction_count):
            return instruction_count
    return len(barcode)


def part1(barcodes: list[str]) -> int:
    return sum(fewest_instructions(barcode) for barcode in barcodes)


def part2(barcodes: list[str]) -> int:
    giant_barcode = "".join(barcodes)
    return fewest_instructions(giant_barcode)


def main() -> None:
    example_barcodes = parse_barcodes(EXAMPLE_PART1)
    assert [fewest_instructions(barcode) for barcode in example_barcodes] == [3, 2, 5, 4, 1, 1]
    assert part1(example_barcodes) == 16
    assert part2(parse_barcodes(EXAMPLE_PART2)) == 16

    barcodes = parse_barcodes(Path(__file__).with_name("input.txt").read_text())
    print(f"Part 1: {part1(barcodes)}")
    print(f"Part 2: {part2(barcodes)}")


if __name__ == "__main__":
    main()
