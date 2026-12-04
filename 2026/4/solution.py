def compare(p: str, q: str) -> tuple:
    p_ = [c for c in p]
    for i in range(len(q)):
        if p_[i] == '?':
            p_[i] = q[i]
        else:
            if q[i] != '?' and p_[i] != q[i]:
                return False, ""
    p = "".join(c for c in p_)
    return True, p

def getMinCount(s: str) -> int:
    for n in range(1, len(s)):
        period = s[:n]
        i = 0
        flag = True
        while i < len(s):
            flag, period = compare(period, s[i:i+n])
            flag = flag and f
            if not flag:
                break
            i += n
        if flag:
            return n
    return len(s)

count = 0
long_s = ""
with open("input.txt", "r") as f:
    for l in f:
        s = l.strip()
        long_s += s
        count += getMinCount(s)

# part 1        
print(count)

# part 2
print(getMinCount(long_s))