from collections import Counter

def take_input():
    strings = []
    with open("input.txt", "r") as f:
        strings = f.read().splitlines()
    return strings

def solve(strings):
    nice_string_count = 0
    for chars in strings:

        similar_pair = False
        similar_between = False
        for i in range(1, len(chars)):
            pair = chars[i - 1] + chars[i]
            for j in range(i + 2, len(chars)):
                second_pair = chars[j - 1] + chars[j]
                similar_pair = similar_pair or pair == second_pair
            similar_between = similar_between or (i + 1 < len(chars) and chars[i - 1] == chars[i + 1])            
        nice_string_count += (similar_pair and similar_between)
    return nice_string_count


print(solve(take_input()))