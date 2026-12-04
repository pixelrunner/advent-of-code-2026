from pathlib import Path


# Configuration
USE_EXAMPLE = False
DEBUG = False


def read_input(use_example):
    """Read the input file and return a list of lines."""
    filename = "example.txt" if use_example else "input.txt"
    filepath = Path(__file__).parent / filename

    with filepath.open("r", encoding="utf-8") as file:
        return [list(line) for line in file.read().splitlines()]

    """
    This creates a list of lists so the following 

    ABCDE
    FGHIJ
    KLMNO
    PQRST
    
    would become 

    [
    ['A', 'B', 'C', 'D', 'E'],
    ['F', 'G', 'H', 'I', 'J'],
    ['K', 'L', 'M', 'N', 'O'],
    ['P', 'Q', 'R', 'S', 'T']
    ]

    example
    A = data[0][0]
    N = data[2][3]
    """


def part1(data):
    """
    PSEUDO:
    square_counter = 0
    row = -1
    col = 0
    
    *add 1 to row
    Check if char at data[col][row] is tree or ground (# or .)
    If tree(1) then
        mark the original_marker as that grid ref
        keep stepping until you get to the next tree(2) (#) or the end of the line
        case:
            - if end of the line then go back to original_marker move to the next char and go back to * to start the next check
            - if tree(2) found then square_size = current_marker(col) - original_marker(col)
                    go down square_size rows (if poss) and check char
                        case:
                            - if end of the column then go back to original_marker move to the next char and go back to * to start the next check
                            - if tree(3) found then 
                                check char at data[original_marker(col)][original_marker(col+square_size)]
                                if tree(4) found (then square found) add 1 to square_counter
                                then go back to original_marker move to the next char and go back to * to start the next check

    - find 1st tree
    - find 2nd tree on same row
    - from 1st and 2nd tree we know size of square
    - find 3rd tree (by going down square size rows)
    - find 4th tree (if so add 1 to counter and move to next space on row and start looking for 1st tree)
    """

    square_counter = 0
    main_row = 0
    rows_max = len(data)
    cols_max = len(data[0])

    while main_row < rows_max:
        main_col = 0
        while main_col < cols_max:
            if data[main_row][main_col] == "#": #tree 1 found
                sq_search_col = main_col + 1
                
                while sq_search_col < cols_max:
                    sq_search_row = main_row
                    if data[sq_search_row][sq_search_col] == "#": #tree 2 found
                        square_size = sq_search_col - main_col
                        sq_search_row = main_row + square_size
                        if sq_search_row < rows_max:
                            if data[sq_search_row][main_col] == "#": #tree 3 found
                                if data[sq_search_row][sq_search_col] == "#": #tree 4 found
                                    square_counter += 1
                    sq_search_col += 1
            main_col += 1
        main_row += 1
        

    return(square_counter)


def part2(data):
    """
    - find 1st tree
    - find 2nd tree either on same row or across and down
    - from 1st and 2nd tree we know reference of where to look for trees 3 and 4
    - find 3rd tree (by going down square size rows)
    - find 4th tree (if so add 1 to counter and move to next space on row and start looking for 1st tree)
    """

    square_counter = 0
    main_row = 0
    rows_max = len(data)
    cols_max = len(data[0])
    tree_coordinates = [0,0]

    while main_row < rows_max:
        main_col = 0
        while main_col < cols_max:
            if data[main_row][main_col] == "#": #tree 1 found
                t2_search_col = main_col + 1
                t2_search_row = main_row
                # search for second tree
                while t2_search_row < rows_max:
                    while t2_search_col < cols_max:
                        if data[t2_search_row][t2_search_col] == "#": #tree 2 found
                            tree_coordinates = [t2_search_row - main_row,t2_search_col - main_col]
                            t3_search_row = t2_search_row + tree_coordinates[1]
                            t3_search_col = t2_search_col - tree_coordinates[0]
                            t4_search_row = t3_search_row - tree_coordinates[0]
                            t4_search_col = t3_search_col - tree_coordinates[1]
                            
                            if 0 <= t3_search_row < rows_max and 0 <= t3_search_col < cols_max:
                                if data[t3_search_row][t3_search_col] == "#": #tree 3 found

                                    if 0 <= t4_search_row < rows_max and 0 <= t4_search_col < cols_max:
                                        if data[t4_search_row][t4_search_col] == "#": #tree 4 found (square found)
                                            square_counter += 1
                        t2_search_col += 1
                    t2_search_row += 1
                    t2_search_col = main_col + 1
            main_col += 1
        main_row += 1

    return(square_counter)


def main():
    data = read_input(USE_EXAMPLE)

    print(f"Using {'example' if USE_EXAMPLE else 'puzzle'} input")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()