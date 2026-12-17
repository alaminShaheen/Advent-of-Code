from typing import List

def take_input():
    numbers = ""
    with open("input.txt", "r") as f:
        numbers = f.read()
    return list(numbers)

def solve(numbers: List[str]):
    iterations = 40
    for _ in range(iterations):
        i = 0
        new_numbers = []
        while i < len(numbers):
            j = i
            while j < len(numbers) and numbers[i] == numbers[j]:
                j += 1
            new_numbers.append(str(j - i))
            new_numbers.append(numbers[i])
            i = j
        numbers = new_numbers[:]
    return len(numbers)
    
print(solve(take_input()))