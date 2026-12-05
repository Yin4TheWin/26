from collections import Counter
from heapq import heapify, heappop, heappush, heappushpop
from pathlib import Path
from common.input_reader import get_raw_text

INPUT_FILE = Path(__file__).with_name("input.txt")

directions = get_raw_text(INPUT_FILE)

# periodic with ROYGBV (size 6)
color_to_index = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

# assume c is valid
curr_pos, distance = 0, 0
for c in directions:
    new_pos = color_to_index[c]

    if new_pos > curr_pos:
        distance += new_pos - curr_pos
    else:
        distance += (6 - curr_pos) + new_pos
    curr_pos = new_pos
print(distance)