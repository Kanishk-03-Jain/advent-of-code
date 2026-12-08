import math
seed = ""
start = length = 0
with open("input.txt", "r") as file:
    for line in file:
        words = line.strip().split()
        if words[0] == "Seed:":
            seed = words[-1]
        else:
            if words[1] == "start:":
                start = int(words[2])
            else:
                length = int(words[2])

# part 1 (naive approach)
password = seed[:]
n = 0
while len(password) < start + length:
    password += password[n : 2 * n + 1][::-1]
    n += 1
print("part 1: ", password[start - 1: start - 1 + length])


# part 2 (triangle numbers apprach)
start += 100000000000000

def triangle_num_to_n(num: int) -> int:
    """
    this function gives the upper bound of how much steps are done.
    x = n * (n + 1) / 2
    n = (-1 + sqrt(-1 + 8x)) / 2
    """
    return math.ceil((math.sqrt(1 + 8 * num) - 1) / 2)

def nth_triangle_num(n: int) -> int:
    """
    returns the nth triangle number, the last index of the string after nth step
    """
    return int((n + 1) * n // 2)

password = ""
for i in range(length):
    idx = i + start
    while idx >= len(seed):
        # get from which index copying was started
        nth_step = triangle_num_to_n(idx - len(seed))

        # get the last index of the nth step (where the nth char was put)
        last_index_of_nth_step = nth_triangle_num(nth_step) + len(seed)

        # get the index which was copied on idx on nth step
        idx = nth_step + (last_index_of_nth_step - idx)

    password += seed[idx - 1]
print("part 2: ", password)