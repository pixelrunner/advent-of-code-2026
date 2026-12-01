from pathlib import Path

# Configuration
USE_EXAMPLE = False

def read_input(use_example):
    """Read the input file and return a list of lines."""
    filename = "example.txt" if use_example else "input.txt"
    filepath = Path(__file__).parent / filename

    with filepath.open("r", encoding="utf-8") as file:
        return file.read().splitlines()


def part1(data):
    from collections import Counter
    from math import prod

    numbers = data
    top_three = Counter(numbers).most_common(3)
    answer = prod(int(item[0]) for item in top_three)

    return(answer)


def part2(data):
    from collections import Counter
    from math import prod
    
    numbers = data
    bottom_three = Counter(numbers).most_common()[:-4:-1]
    answer = prod(int(item[0]) for item in bottom_three)
    return(answer)


def main():
    data = read_input(USE_EXAMPLE)

    print(f"Using {'example' if USE_EXAMPLE else 'puzzle'} input")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()