from collections import deque
from pathlib import Path
from common.input_reader import get_raw_text
import sys

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"
INPUT_FILE = Path(__file__).with_name(file_name)

# part 1: what is the sum of every number reachable in at most three button presses?
inputs = list(map(lambda text: text.replace("[", "").replace("]", ""), get_raw_text(INPUT_FILE).split(" ")))

def append_fun(num, A):
    str_num = str(num)
    str_A = str(A)
    if num == 0:
        return A
    return int(str_num + str_A)

def mult_fun(num, A):
    return num * A

def div_fun(num, A):
    return num // A

def replace_fun(num, A, B):
    str_num = str(num)
    str_A = str(A)
    str_B = str(B)
    return int(str_num.replace(str_A, str_B))

def oct_fun(num):
    return int(f"{num:o}")

def bksp_fun(num):
    str_num = str(num)
    # assume no negatives (but can use abs)
    if len(str_num) == 1:
        return 0
    return int(str_num[:-1])

# apply instruction to num
def apply_instruction(instruction: str, num):
    # assume instructions are valid
    if "*" in instruction:
        return mult_fun(num, int(instruction[1:]))
    if "/" in instruction:
        return div_fun(num, int(instruction[1:]))
    if "-" in instruction:
        operators = instruction.split("->")
        return replace_fun(num, int(operators[0]), int(operators[1]))
    if "oct" in instruction:
        return oct_fun(num)
    if "bksp" in instruction:
        return bksp_fun(num)
    return append_fun(num, int(instruction))

# (counting each distinct number only once) as per problem constrain
reachable = set()

for inst1 in inputs:
    n1 = apply_instruction(inst1, 0)
    reachable.add(n1)
    for inst2 in inputs:
        n2 = apply_instruction(inst2, n1)
        reachable.add(n2)
        for inst3 in inputs:
            n3 = apply_instruction(inst3, n2)
            reachable.add(n3)

print(sum(reachable))

# FOLLOW UP: What is the sum of every number reachable in any number of button presses? (<= 4 digits)

# BFS on possible button presses
next_nums = deque([0])
visited = set()

while next_nums:
    num = next_nums.popleft()
    for inst in inputs:
        next_num = apply_instruction(inst, num)
        if next_num not in visited and next_num < 10000:
            visited.add(next_num)
            next_nums.append(next_num)

print(sum(visited))