from pathlib import Path

MAX_DISPLAY_VALUE = 9999
EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def parse_buttons(text: str) -> list[str]:
    return [token.strip("[]") for token in text.split()]


def press_button(displayed: int, button: str) -> int:
    if button == "oct":
        next_value = int(format(displayed, "o"))
    elif button == "bksp":
        next_value = displayed // 10
    elif button.startswith("*"):
        factor = int(button.removeprefix("*"))
        next_value = displayed * factor
    elif button.startswith("/"):
        divisor = int(button.removeprefix("/"))
        next_value = displayed // divisor
    elif "->" in button:
        old_digits, new_digits = button.split("->")
        next_value = int(str(displayed).replace(old_digits, new_digits))
    else:
        next_value = int(button) if displayed == 0 else int(f"{displayed}{button}")

    if next_value > MAX_DISPLAY_VALUE:
        return displayed
    return next_value


def reachable_numbers(buttons: list[str], max_presses: int | None = None) -> set[int]:
    reachable = {0}
    to_explore = {0}
    presses = 0

    while to_explore and (max_presses is None or presses < max_presses):
        next_numbers = {
            press_button(displayed, button)
            for displayed in to_explore
            for button in buttons
        }
        to_explore = next_numbers - reachable
        reachable |= to_explore
        presses += 1

    return reachable


def part1(buttons: list[str]) -> int:
    return sum(reachable_numbers(buttons, max_presses=3))


def part2(buttons: list[str]) -> int:
    return sum(reachable_numbers(buttons))


def main() -> None:
    example_buttons = parse_buttons(EXAMPLE)
    assert part1(example_buttons) == 4268
    assert part2(example_buttons) == 35332647

    buttons = parse_buttons(Path(__file__).with_name("input.txt").read_text())
    print(f"Part 1: {part1(buttons)}")
    print(f"Part 2: {part2(buttons)}")


if __name__ == "__main__":
    main()
