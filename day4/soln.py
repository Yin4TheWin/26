from collections import Counter
from pathlib import Path
from common.input_reader import get_str_lines, get_raw_text
import sys

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"
INPUT_FILE = Path(__file__).with_name(file_name)

# part 1: Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?
barcodes = get_str_lines(INPUT_FILE)

# check if an instruction length works
def is_valid_instruction(barcode, instruction_len):
    # least wildcards
    pattern = list(barcode[0 : instruction_len])
    for i in range(0, len(barcode), instruction_len):
        chunk = barcode[i : i + instruction_len]
        for j, c in enumerate(chunk):
            if pattern[j] == c or c == '?' or pattern[j] == '?':
                if c != '?':
                    pattern[j] = c
            else:
                return False
    return True

# find smallest valid instruction length (cannot binary search because patters are not monotonic)
def find_min_instruction(barcode):
    for i in range(1, len(barcode) + 1):
        if is_valid_instruction(barcode, i):
            return i
    return len(barcode)

print(sum(map(lambda barcode: find_min_instruction(barcode), barcodes)))

# follow up: What is the fewest number of instructions required to reprint the single giant barcode?
long_barcode = get_raw_text(INPUT_FILE).replace("\n", "")
print(find_min_instruction(long_barcode))