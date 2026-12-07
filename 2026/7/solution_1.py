"""
This solution is only for part 1 of the problem.
this uses topological sort (kahn's algo)
part 2 cannot be solved by this approach.
"""

from collections import defaultdict, deque

rules: dict[str, tuple] = {}
coords: dict[str, tuple[int, int]] = {}
mp: dict[str, list[str]] = defaultdict(list)

with open("input.txt", "r") as file:
    for line in file:
        words = line.strip().split()
        var = words[0]

        if words[2] == "at":
            mp[var] = []
            x, y = map(int, words[3].split(','))
            coords[var] = (x, y)
        elif words[2] == "between":
            node1, node2 = words[-3], words[-1]
            rules[var] = ("between", node1, node2)
            mp[var].extend([node1, node2])
        else:
            dx, dy = map(int, words[2].split(','))
            node = words[-1]
            rules[var] = ("from", node, dx, dy)
            mp[var].append(node)

def toposort(adj: dict) -> list[str]:
    q: deque[str] = deque()
    indegree: dict[str, int] = defaultdict(int)
    ans: list[str] = []

    for i in adj.keys():
        for next in adj[i]:
            indegree[next] += 1
    
    for i in adj.keys():
        if indegree[i] == 0:
            q.append(i)
    
    while q:
        top = q.popleft()
        ans.append(top)
        for next in adj[top]:
            indegree[next] -= 1
            if indegree[next] == 0:
                q.append(next)
    return ans


for var in reversed(toposort(mp)):
    if var in rules:
        rule = rules[var]
        if rule[0] == "between":
            _, n1, n2 = rule
            if n1 in coords and n2 in coords:
                coords[var] = (
                    (coords[n1][0] + coords[n2][0]) // 2,
                    (coords[n1][1] + coords[n2][1]) // 2
                )
        else:
            _, node, dx, dy = rule
            if node in coords:
                coords[var] = (
                    coords[node][0] + dx,
                    coords[node][1] + dy
                )

# part 1
print(coords["SHOVEL"])