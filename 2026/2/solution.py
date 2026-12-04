mp = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
with open("input.txt", "r") as f:
    instructions = f.readline().strip()

def part1(instructions: str) -> int:
    dis = 0
    cur = 0
    for i in instructions:
        if mp[i] == cur:
            dis += 6
        dis += (mp[i] - cur + 6) % 6
        cur = mp[i]
    return dis

def part2(instructions: str) -> str:
    count = [0] * 6
    for i in instructions:
        count[mp[i]] += 1

    new_instruction = ""

    for k in ["r", "v", "b", "g", "y", "o"]:
        new_instruction += count[mp[k]] * k
    return new_instruction

# part 1
print(part1(instructions))

#part 2
print(part1(part2(instructions)))