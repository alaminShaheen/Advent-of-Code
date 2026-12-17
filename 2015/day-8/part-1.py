from collections import defaultdict

def take_input():
    strings = []
    with open("input.txt", "r") as f:
        strings = f.read().splitlines()
    return strings

def solve(strings):
    total = 0

    for chars in strings:
        literal_chars = i = 0
        while i < len(chars):
            char = chars[i]
            if char == "\"":
                i += 1
                continue
            elif char == "\\" and (i + 1) < len(chars) and (char + chars[i + 1] in ["\\\\", "\\\""]):
                i += 1
            elif i + 1 < len(chars) and (char + chars[i + 1] == "\\x"):
                i += 3
            literal_chars += 1
            i += 1
        total += (len(chars) - literal_chars)
    return total
print(solve(take_input()))