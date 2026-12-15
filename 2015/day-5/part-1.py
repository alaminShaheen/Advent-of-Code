from collections import Counter

def take_input():
    strings = []
    with open("input.txt", "r") as f:
        strings = f.read().splitlines()
    return strings

def solve(strings):
    nice_string_count = 0
    vowels = list("aeiou")
    forbidden = ["ab", "cd", "pq", "xy"]
    for chars in strings:
        contains_duplicate = False
        contains_forbidden = False
        current_vowel = Counter()
        for index, char in enumerate(chars):
            if char in vowels:
                current_vowel[char] += 1
            contains_duplicate = contains_duplicate or (index > 0 and char == chars[index - 1])
            contains_forbidden = contains_forbidden or (index > 0 and (chars[index - 1] + char) in forbidden)
        nice_string_count += sum(current_vowel.values()) > 2 and contains_duplicate and not contains_forbidden
    return nice_string_count


print(solve(take_input()))