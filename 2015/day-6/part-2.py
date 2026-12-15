from collections import defaultdict
from functools import reduce

def take_input():
    instructions = []
    with open("input.txt", "r") as f:
        instructions = f.read().splitlines()
    return instructions

def operation(coord_1, coord_2, type, brightness):
    x1, y1 = coord_1
    x2, y2 = coord_2
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if type == "on":
                brightness[(x, y)] += 1
            elif type == "toggle":
                brightness[(x, y)] += 2
            else:
                brightness[(x, y)] = max(brightness[(x, y)] - 1, 0)
    return

def solve(instructions):
    brightness = defaultdict(int)
    for instruction in instructions:
        instruction_words = instruction.split(" ")
        if instruction_words[1] in ["on", "off"]:
            coord_1 = tuple(map(int, instruction_words[2].split(",")))
            coord_2 = tuple(map(int, instruction_words[4].split(",")))
            operation(coord_1, coord_2, instruction_words[1], brightness)
        else:
            coord_1 = tuple(map(int, instruction_words[1].split(",")))
            coord_2 = tuple(map(int, instruction_words[3].split(",")))
            operation(coord_1, coord_2, instruction_words[0], brightness)
    return sum(brightness.values())

print(solve(take_input()))