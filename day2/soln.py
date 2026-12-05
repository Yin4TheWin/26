from collections import Counter
from pathlib import Path
from common.input_reader import get_raw_text
import sys

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"
INPUT_FILE = Path(__file__).with_name(file_name)

colors = get_raw_text(INPUT_FILE)

# periodic with ROYGBV (size 6)
color_to_index = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def find_distance(curr_pos, new_pos):
    if new_pos > curr_pos:
        return new_pos - curr_pos
    else:
        return (6 - curr_pos) + new_pos

# assume c is valid
curr_pos, distance = 0, 0
for c in colors:
    new_pos = color_to_index[c]
    distance += find_distance(curr_pos, new_pos)
    curr_pos = new_pos

print(distance)

# Follow up: maximize distance travelled given ability to rearrange path
max_distance = 0

# step 1: get a frequency count of all the colors
color_frequency_map = Counter(colors)
# path technically starts at r
color_frequency_map['r'] += 1

# hypothesis: answer is sum([6 * count(c) + max_dist(to different character) for unique c in sorted_path])
# and to find max_dist here just go backwards in the sorted_path. custom sort function to get  r->v->b->...
sorted_path = sorted(color_frequency_map.items(), key=lambda x: -6 if x[0] == 'r' else -color_to_index[x[0]])
if debug:
    print(sorted_path)


for i, (color, freq) in enumerate(sorted_path):
    max_distance += 6 * (freq - 1) 
    if i < len(sorted_path) - 1:
        max_distance += find_distance(color_to_index[color], color_to_index[sorted_path[i+1][0]])

print(max_distance)