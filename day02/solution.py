from pathlib import Path


# Configuration
USE_EXAMPLE = False


def read_input(use_example, letters):
    """Read the input file and return a list of lines."""
    filename = "example.txt" if use_example else "input.txt"
    filepath = Path(__file__).parent / filename

    if letters == 2:
        with filepath.open("r", encoding="utf-8") as file:
            line = file.readline().strip()
        return [line[i:i+2] for i in range(len(line)-1)]
    elif letters == 1:
        with filepath.open("r", encoding="utf-8") as file:
            line = file.readline().strip()
        return list(line)

def calculate_distance(data, addInitialR):
        jump_values = {"ro" : 1, "oy" : 1, "yg" : 1, "gb" : 1, "bv" : 1, "vr" : 1,
                           "ry" : 2, "og" : 2, "yb" : 2, "gv" : 2, "br" : 2, "vo" : 2,
                           "rg" : 3, "ob" : 3, "yv" : 3, "gr" : 3, "bo" : 3, "vy" : 3,
                           "rb" : 4, "ov" : 4, "yr" : 4, "go" : 4, "by" : 4, "vg" : 4,
                           "rv" : 5, "or" : 5, "yo" : 5, "gy" : 5, "bg" : 5, "vb" : 5,
                           "rr" : 6, "oo" : 6, "yy" : 6, "gg" : 6, "bb" : 6, "vv" : 6}
        
        distance = 0

        if addInitialR:
            distance += jump_values["r" + data[0][0]]
    
        for travel_instruction in data:
            distance += jump_values[travel_instruction]
    
        return distance


def part1(data):
    # roygbv

    distance = calculate_distance(data, True)
    return distance

def part2(data):
    colour = "r"
    sorted_directions = []
    last_colour = "r"
    while data:
        for item in data[:]:
            if item == colour:
                sorted_directions.append(last_colour + colour)
                last_colour = colour
                data.remove(item)

        match colour:
            case "r":
                colour = "v"
            case "o":
                colour = "r"
            case "y":
                colour = "o"
            case "g":
                colour = "y"
            case "b":
                colour = "g"
            case "v":
                colour = "b"

    # print(sorted_directions)

    distance = calculate_distance(sorted_directions, False)

    return distance


def main():
    data = read_input(USE_EXAMPLE, 2)

    print(f"Using {'example' if USE_EXAMPLE else 'puzzle'} input")
    print(f"Part 1: {part1(data)}")

    data = read_input(USE_EXAMPLE, 1)
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()