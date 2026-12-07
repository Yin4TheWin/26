from collections import Counter
from pathlib import Path
from common.input_reader import get_str_grid
from common.grid_helper import grid_safe_contains
import sys

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"
INPUT_FILE = Path(__file__).with_name(file_name)

forest_map = get_str_grid(INPUT_FILE)

num_squares = 0

# brute force it :)
def squares_from_grid_pos(starting_row, starting_col):
    num_squares_from_here, square_len = 0, 0
    for r in range(starting_row + 1, len(forest_map)):
        square_len += 1
        if forest_map[r][starting_col] == '#':
            # we have two potential points of the square. check if the other two are valid as well
            if grid_safe_contains(r, starting_col + square_len, forest_map, '#') and grid_safe_contains(starting_row, starting_col + square_len, forest_map, '#'):
                num_squares_from_here += 1
    return num_squares_from_here


for r in range(len(forest_map)):
    for c in range(len(forest_map[0])):
        if forest_map[r][c] == '#':
            num_squares += squares_from_grid_pos(r, c)

print(num_squares)