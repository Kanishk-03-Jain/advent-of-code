from collections import defaultdict, deque

grid = defaultdict(set)
with open("input.txt", "r") as file:
    for line in file:
        u, nbrs = line.strip().split('-')
        for v in nbrs.split(','):
            grid[u].add(v)
            grid[v].add(u)

def distance(source: str, target: str) -> int:
    q = deque()
    q.append(source)
    dis = {source: 0}

    while q:
        node = q.popleft()
        if node == target:
            return dis[node]
        for nbr in grid[node]:
            if nbr not in dis:
                dis[nbr] = dis[node] + 1
                q.append(nbr)
    return dis[target]

# get adjacent corners
corners = []
for node in grid.keys():
    if len(grid[node]) == 2:
        corners.append(node)

width = int(1e18)
corner1, corner2 = corners[0], ""
for i in range(1, 3):
    dis = distance(corner1, corners[i])
    if dis < width:
        corner2 = corners[i]
        width = dis


def bfs(source: str) -> dict:
    q = deque()
    q.append(source)
    dis = {source: 0}

    while q:
        node = q.popleft()
        for nbr in grid[node]:
            if nbr not in dis:
                dis[nbr] = dis[node] + 1
                q.append(nbr)
    return dis

dis1, dis2 = bfs(corner1), bfs(corner2)

untangled = []
for r in range(width + 1):
    row = [node for node in grid if (dis1[node] + dis2[node] == width + 2 * r)]
    row.sort(key=lambda nd: dis1[nd])
    untangled.append(row)

# part 1
print(untangled[width//2][width//2])

    
# part 2
coordinates = {}
for r, row in enumerate(untangled):
    for c, val in enumerate(row):
        coordinates[val] = (r, c)

anchors = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35)
}

transformations = [
    lambda r, c: ( r,  c),
    lambda r, c: ( r, -c),
    lambda r, c: (-r,  c),
    lambda r, c: (-r, -c),
    lambda r, c: ( c,  r),
    lambda r, c: ( c, -r),
    lambda r, c: (-c,  r),
    lambda r, c: (-c, -r),
]

def findCoordinates(target: str) -> list:
    uc1 = coordinates['1']
    tc1 = anchors['1']
    possible = []

    for transformation in transformations:
        r1_, c1_ = transformation(*uc1)
        dr, dc = tc1[0] - r1_, tc1[1] - c1_

        ok = True
        for node in ('2', '3'):
            ur, uc = coordinates[node]
            tr, tc = anchors[node]
            r_, c_ = transformation(ur, uc)

            if dr + r_ != tr or dc + c_ != tc:
                ok = False
                break
        if ok:
            tr, tc = transformation(*coordinates[target])
            possible.append([tr + dr, tc + dc])
    return possible

print(findCoordinates('2026'))



