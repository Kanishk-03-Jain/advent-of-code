from collections import defaultdict
dic = defaultdict(int)

with open("input.txt", "r") as f:
    for line in f:
        num = int(line.strip())
        dic[num] += 1
mp = []
for k in dic.keys():
    mp.append([dic[k], k])

# part 1
mp.sort(reverse=True)
print(mp[0][1] * mp[1][1] * mp[2][1])

# part 2
print(mp[-1][1] * mp[-2][1] * mp[-3][1])