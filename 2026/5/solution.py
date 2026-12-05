import sys
sys.setrecursionlimit(1000000)

def append(curr: int, symbol: str) -> int:
    return curr * 10 + int(symbol)

def mul(curr: int, symbol: str) -> int:
    return curr * int(symbol[1])

def div(curr: int, symbol: str) -> int:
    return curr // int(symbol[1])

def oct(curr: int):
    if curr == 0:
        return curr
    o = ""
    while curr > 0:
        rem = curr % 8
        o += str(rem)
        curr //= 8
    return int(o[::-1])

def bksp(curr: int):
    return curr // 10

def replace(curr: int, symbol: str):
    u = symbol[0]
    v = symbol[3]
    s = str(curr)
    return int(s.replace(u, v))

def getNewNum(symbol: str, num: int) -> int:
    symbol = symbol.rstrip(']').lstrip('[')
    if symbol == 'oct':
        new_num = oct(num)
    elif symbol == 'bksp':
        new_num = bksp(num)
    elif symbol.find('*') != -1:
        new_num = mul(num, symbol)
    elif symbol.find('/') != -1:
        new_num = div(num, symbol)
    elif symbol.find('->') != -1:
        new_num = replace(num, symbol)
    else:
        new_num = append(num, symbol)
    return new_num


with open("input.txt", "r") as f:
    symbols = f.readline().strip().split()

st = set()

def part1(num: int, count: int) -> None:
    if count > 3:
        return
    st.add(num)
    
    for symbol in symbols:
        new_num = getNewNum(symbol, num)
        part1(new_num, count + 1)

part1(0, 0)
print(sum(st))
        

# part 2
st.clear()
def part2(num: int) -> None:
    if len(str(num)) > 4 or num in st:
        return
    st.add(num)
    
    for symbol in symbols:
        new_num = getNewNum(symbol, num)
        part2(new_num)

part2(0)
print(sum(st))
        

