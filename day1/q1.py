from collections import Counter
from pathlib import Path
from common.input_reader import get_int_lines

INPUT_FILE = Path(__file__).with_name("input.txt")

top_3_ids = Counter(get_int_lines(INPUT_FILE)).most_common(3)

top_3_product = 1

for id, _ in top_3_ids:
    top_3_product *= id

print(top_3_product)

