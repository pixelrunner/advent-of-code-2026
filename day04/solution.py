from pathlib import Path


# Configuration
USE_EXAMPLE = False


def read_input(use_example, remove_crlf = False):
    """Read the input file and return a list of lines."""
    filename = "example.txt" if use_example else "input.txt"
    filepath = Path(__file__).parent / filename

    with filepath.open("r", encoding="utf-8") as file:
        if remove_crlf == False:
            return file.read().splitlines()
        else:
            return file.read().replace("\n", "")


def create_empty_list(length):
    test_list = []
    for i in range(length):
        test_list.append("?")
    return test_list


def get_minimum_instruction(barcode):
    shortest_instruction_found = False
    
    for modulus_test in range(1, len(barcode) + 1): # go through each modulus until lowest found
        modulus_test_list = create_empty_list(modulus_test) # creates an empty list to store instructions with a length of the modulus we are testing
        
        for instruction_index in range(len(barcode)): 
            modulus_group = instruction_index % modulus_test

            if barcode[instruction_index] != "?":
                if modulus_test_list[modulus_group] not in ("?", barcode[instruction_index]):
                    break #this modulus does not work, go to next

                if modulus_test_list[modulus_group] == "?": 
                    modulus_test_list[modulus_group] = barcode[instruction_index] #assign the instruction to the modulus array
            
            if instruction_index == len(barcode) - 1: shortest_instruction_found = True

        if shortest_instruction_found: break

    return(modulus_test)

def part1(data):
    total_instructions = 0
    for barcode in data:
        total_instructions += get_minimum_instruction(barcode)
    #print(data)

    return(total_instructions)


def part2(data):
    total_instructions = 0
    total_instructions += get_minimum_instruction(data)

    return(total_instructions)


def main():
    data = read_input(USE_EXAMPLE)

    print(f"Using {'example' if USE_EXAMPLE else 'puzzle'} input")
    print(f"Part 1: {part1(data)}")

    data = read_input(USE_EXAMPLE,True)
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()