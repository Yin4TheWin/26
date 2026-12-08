from day7.soln import parse_at, parse_between, parse_from

def rule_key(rule):
    if rule[0] == "between":
        _, node, n1, n2 = rule
        return ("between", node, tuple(sorted((n1, n2))))
    return rule


def merge_node(rules, old_node, new_node):
    if old_node == new_node:
        return list(rules)

    def canonical_node(node):
        return new_node if node == old_node else node

    seen = set()
    updated = []
    for rule in rules:
        kind = rule[0]
        if kind == "at":
            _, node, x, y = rule
            new_rule = ("at", canonical_node(node), x, y)
        elif kind == "between":
            _, node, n1, n2 = rule
            new_rule = ("between", canonical_node(node), canonical_node(n1), canonical_node(n2))
        else:
            _, node, dx, dy, n1 = rule
            new_rule = ("from", canonical_node(node), dx, dy, canonical_node(n1))

        key = rule_key(new_rule)
        if key not in seen:
            seen.add(key)
            updated.append(new_rule)

    return updated


def serialize_rules(rules):
    output_lines = []
    for rule in rules:
        kind = rule[0]
        if kind == "at":
            _, node, x, y = rule
            output_lines.append("{} is at {},{}".format(node, x, y))
        elif kind == "between":
            _, node, n1, n2 = rule
            output_lines.append("{} is between {} and {}".format(node, n1, n2))
        else:
            _, node, dx, dy, n1 = rule
            output_lines.append("{} is {:+d},{:+d} from {}".format(node, dx, dy, n1))
    return output_lines

def simplify_instructions(input_lines, known_coords):
    rules = []
    for line in input_lines:
        if " is at " in line:
            node, (x, y) = parse_at(line)
            rules.append(("at", node, x, y))
        elif " is between " in line:
            node, node1, node2 = parse_between(line)
            rules.append(("between", node, node1, node2))
        else:
            node, (dx, dy), node1 = parse_from(line)
            rules.append(("from", node, dx, dy, node1))

    output_lines = []

    # step 1: merge nodes with the exact same coords
    # canoncial node will just be the first encountered one in rules list
    coord_to_canonical = {}
    for node, pos in known_coords.items():
        if pos is None:
            continue
        if pos in coord_to_canonical:
            canoncial_node = coord_to_canonical[pos]
            # prefer SHOVEL and X because they are puzzle solutions
            if node in {"SHOVEL", "X"} and canoncial_node not in {"SHOVEL", "X"}:
                rules = merge_node(rules, canoncial_node, node)
                coord_to_canonical[pos] = node
            else:
                rules = merge_node(rules, node, canoncial_node)
        else:
            coord_to_canonical[pos] = node

    # step 2: merge nodes with identical 'from' rules. eg A is +1/-1 from B, C is +1/-1 from B
    while True:
        # should break once no merges happen in one cycle
        merge_occurred = False
        if not merge_occurred:
            break
    # step 3: merge nodes with identical 'between' rules. eg A is between B and C, D is between B and C
    while True:
        # should break once no merges happen in one cycle
        merge_occurred = False
        if not merge_occurred:
            break
    # dedupe and convert back to string
    output_lines = serialize_rules(rules)

    with open("testing.txt", "w", encoding="utf-8") as f:
        if output_lines:
            f.write("\n".join(output_lines) + "\n")