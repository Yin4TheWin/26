from collections import Counter
from pathlib import Path
from common.input_reader import get_str_grid
from common.grid_helper import grid_safe_contains, is_valid_pos
import sys

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"
INPUT_FILE = Path(__file__).with_name(file_name)

# part 1: how many squares in this grid (side > 1)?
forest_map = get_str_grid(INPUT_FILE)
ROWS = len(forest_map)
COLS = len(forest_map[0])

num_squares = 0

# brute force it :)
def squares_from_grid_pos(starting_row, starting_col):
    num_squares_from_here, square_len = 0, 0
    for r in range(starting_row + 1, ROWS):
        square_len += 1
        if forest_map[r][starting_col] == '#':
            # we have two potential points of the square. check if the other two are valid as well
            if grid_safe_contains(r, starting_col + square_len, forest_map, '#') and grid_safe_contains(starting_row, starting_col + square_len, forest_map, '#'):
                num_squares_from_here += 1
    return num_squares_from_here


for r in range(ROWS):
    for c in range(COLS):
        if forest_map[r][c] == '#':
            num_squares += squares_from_grid_pos(r, c)

print(num_squares)

# FOLLOW UP: what if squares could be rotated?
num_rotated_squares = 0

# same idea as before, but check diagonals as well
def count_diagonal_squares(starting_row, starting_col):
    num_squares_from_here, r_distance, c_distance = 0, 0, 0
    for r in range(starting_row + 1, ROWS):
            r_distance += 1
            c_distance = 0
            for c in range(starting_col, COLS):
                if forest_map[r][c] == '#':
                    # we have two potential points of the square. check if the other two are valid as well
                    if grid_safe_contains(r + c_distance, c - r_distance, forest_map, '#') and grid_safe_contains(starting_row + c_distance, starting_col - r_distance, forest_map, '#'):
                        num_squares_from_here += 1
                c_distance += 1
    return num_squares_from_here


for r in range(ROWS):
    for c in range(COLS):
        if forest_map[r][c] == '#':
            num_rotated_squares += count_diagonal_squares(r, c)

print(num_rotated_squares)