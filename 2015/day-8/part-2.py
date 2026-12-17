from collections import defaultdict

def take_input():
    strings = []
    with open("input.txt", "r") as f:
        strings = f.read().splitlines()
    return strings

def solve(strings):
    total = 0
    for chars in strings:
        literal_chars = 2
        i = 0
        while i < len(chars):
            char = chars[i]
            if char in ["\"", "\\"]:
                literal_chars += 1
            literal_chars += 1
            i += 1
        total += (literal_chars - len(chars))
    return total
print(solve(take_input()))