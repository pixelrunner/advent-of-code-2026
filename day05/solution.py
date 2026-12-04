from pathlib import Path


# Configuration
USE_EXAMPLE = True


def read_input(use_example):
    """Read the input file and return a list of lines."""
    filename = "example.txt" if use_example else "input.txt"
    filepath = Path(__file__).parent / filename

    with filepath.open("r", encoding="utf-8") as file:
        return file.read().splitlines()


def part1(data):
    # TODO: Solve Part 1.
    pass


def part2(data):
    # TODO: Solve Part 2.
    pass


def main():
    data = read_input(USE_EXAMPLE)

    print(f"Using {'example' if USE_EXAMPLE else 'puzzle'} input")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()