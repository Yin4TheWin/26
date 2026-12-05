from collections import Counter
from heapq import heapify, heappop, heappush, heappushpop
from pathlib import Path
from common.input_reader import get_int_lines

INPUT_FILE = Path(__file__).with_name("input.txt")

# greatest 3 ids

id_frequency = Counter(get_int_lines(INPUT_FILE))

top_3_ids = id_frequency.most_common(3)
top_3_product = 1

for id, _ in top_3_ids:
    top_3_product *= id

print(top_3_product)

# Follow up: least 3 ids
# min heap of size 3
id_heap = [(freq, id) for id, freq in id_frequency.items()]
heapify(id_heap)
least_3_ids = [heappop(id_heap)[1] for _ in range(3)]

least_3_product = 1

for id in least_3_ids:
    least_3_product *= id

print(least_3_product)
