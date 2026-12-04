grid = []
with open("input.txt", "r") as f:
    for line in f:
        grid.append(line.strip())

n = len(grid)

# part 1
count = 0
for r in range(n):
    for c in range(n):
        for l in range(1, n):
            if r + l < n and c + l < n:
                if grid[r][c] == grid[r + l][c] == grid[r][c + l] == grid[r + l][c + l] == '#':
                    count += 1
print(count)

# part 2:
for r in range(n):
    for c in range(n):
        for l in range(1, n):
            for m in range(r):
                diff = m - r
                if c + l < n and m + l < n and r + l < n and n > c + l - diff > 0 and n > c - diff > 0:
                    if grid[r][c] == grid[m][c + l] == grid[m + l][c + l - diff] == grid[r + l][c - diff] == '#':
                        count += 1
print(count)
