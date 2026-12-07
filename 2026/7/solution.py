import numpy as np

rules = []
nodes: set[str] = set()

with open("input.txt", "r") as file:
    for line in file:
        words = line.strip().split()
        var = words[0]
        nodes.add(var)

        if words[2] == "at":
            x, y = map(int, words[3].split(','))
            rules.append(("at", var, x, y))
        elif words[2] == "between":
            node1, node2 = words[-3], words[-1]
            rules.append(("between", var, node1, node2))
            nodes.update([node1, node2])
        else:
            dx, dy = map(int, words[2].split(','))
            node = words[-1]
            rules.append(("from", var, node, dx, dy))
            nodes.add(node)

idx = {node: i for i, node in enumerate(sorted(nodes))}

"""
     A, B, C, D, E, F, ....
M = [0, 0, 0, 0, 0, 0, ....],
    [0, 0, 0, 0, 0, 0, ....],
    [0, 0, 0, 0, 0, 0, ....],
    ... rules

bx =  0,
      0,
      0,
      ... rules
      
"""
M = np.zeros((len(rules), len(nodes)))
bx = np.zeros(len(rules))
by = np.zeros(len(rules))

"""
1. A = (bx, by)
    1A = bx, by

2. A = B + (bx, by)
    1A - 1B = bx, by

3.  A = (B + C) / 2
    2A - 1B - 1C = 0
"""

for r, rule in enumerate(rules):
    if rule[0] == "at":
        _, var, x, y = rule
        M[r][idx[var]] = 1
        bx[r], by[r] = x, y
    elif rule[0] == "between":
        _, var, node1, node2 = rule
        M[r][idx[var]] = 2
        M[r][idx[node1]] = -1
        M[r][idx[node2]] = -1
    else:
        _, var, node, dx, dy = rule
        M[r][idx[var]] = 1
        M[r][idx[node]] = -1
        bx[r], by[r] = dx, dy

x, *_ = np.linalg.lstsq(M, bx, rcond=None)
y, *_ = np.linalg.lstsq(M, by, rcond=None)

# part 1
print(round(x[idx["SHOVEL"]]), round(y[idx["SHOVEL"]]))

# part 2
print(round(x[idx["X"]]), round(y[idx["X"]]))
        
