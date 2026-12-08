from collections import defaultdict
from pathlib import Path
from common.input_reader import get_str_lines

# toggle debug mode
debug = len(sys.argv) > 1
file_name = "testing.txt" if debug else "input.txt"

INPUT_FILE = Path(__file__).with_name("input.txt")

def parse_between(line):
    parts = line.split()
    return parts[0], parts[3], parts[5]

def parse_at(line):
    parts = line.split()
    x, y = parts[3].split(",")
    return parts[0], (int(x), int(y))

def parse_from(line):
    parts = line.split()
    dx, dy = parts[2].split(",")
    return parts[0], (int(dx), int(dy)), parts[4]

known_coords = {} # str -> (x,y)
all_coords = set()
# rules to be evaluated because they need unknown coords
between_rules = defaultdict(list) # str -> (node1, node2)
at_rules = defaultdict(list) # str -> ((dx,dy), node1)

for line in get_str_lines(INPUT_FILE):
    # assume all input is valid
    if " is at " in line:
        node, pos = parse_at(line)
        known_coords[node] = pos
        all_coords.add(node)
    elif " is between " in line:
        node, node1, node2 = parse_between(line)
        between_rules[node].append((node1, node2))
        all_coords.update((node, node1, node2))
    else:
        node, offset, node1 = parse_from(line)
        at_rules[node].append((offset, node1))
        all_coords.update((node, node1))

# prevent cycles
visiting = set()

def solve(node):
    if node in known_coords:
        return known_coords[node]
    if node in visiting:
        return None
    visiting.add(node)
    # check "between" rules
    for node1, node2 in between_rules[node]:
        pos1 = solve(node1)
        pos2 = solve(node2)
        if pos2 is not None and pos1 is not None:
            posx1, posy1 = pos1
            posx2, posy2 =pos2
            res = ((posx1 + posx2) // 2, (posy1 + posy2) // 2)
            known_coords[node] = res
            visiting.remove(node)
            return res
    # check "is at" rules
    for (dx,dy), node1 in at_rules[node]:
        pos1 = solve(node1)
        if pos1 is not None:
            posx1, posy1 = pos1
            res = (posx1 + dx, posy1 + dy)
            known_coords[node] = res
            visiting.remove(node)
            return res
    # edge case for leaf nodes?
    visiting.remove(node)
    return None

# could also do solve(SHOVEL) and get rid of known_coords. but not sure if we need to construct the entire graph for part 2
for node in all_coords:
     known_coords[node] = solve(node)

print(known_coords["SHOVEL"])

# Follow up: where is the X?

# prints all instruction strings for a node
def find_instructions_for(node):
    for line in get_str_lines(INPUT_FILE):
    # assume all input is valid
        if " is at " in line:
            node1, _ = parse_at(line)
            if node1 == node:
                print(line)
        elif " is between " in line:
            node1, node2, node3 = parse_between(line)
            if node1 == node or node2 == node or node3 == node:
                print(line)
        else:
            node1, _, node2 = parse_from(line)
            if node1 == node or node2 == node:
                print(line)

'''
Notes:
X is between VHMPWK and JKFRJW
NGSRPC is between JKFRJW and VHMPWK
^^ implies X = NGRPC 

NGSRPC is +94,+163 from WDMHW
CTG is +94,+163 from WDMHW
^^ implies NGSRPC = CTG = X

let's dedupe the inputs before continuing.

'''
find_instructions_for("PPB")
print(solve("KRWMH"))