from collections import Counter

def take_input():
    instructions = []
    with open("input.txt", "r") as f:
        instructions = f.read().splitlines()
    return instructions

def operation(coord_1, coord_2, type, on_lights):
    x1, y1 = coord_1
    x2, y2 = coord_2

    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if type == "on" or (type == "toggle" and (x, y) not in on_lights):
                on_lights.add((x, y))
            elif (x, y) in on_lights and type in ["off", "toggle"]:
                on_lights.remove((x, y))
    return

def solve(instructions):
    on_lights = set()
    for instruction in instructions:
        instruction_words = instruction.split(" ")
        if instruction_words[1] in ["on", "off"]:
            coord_1 = tuple(map(int, instruction_words[2].split(",")))
            coord_2 = tuple(map(int, instruction_words[4].split(",")))
            operation(coord_1, coord_2, instruction_words[1], on_lights)
        else:
            coord_1 = tuple(map(int, instruction_words[1].split(",")))
            coord_2 = tuple(map(int, instruction_words[3].split(",")))
            operation(coord_1, coord_2, instruction_words[0], on_lights)
    return len(on_lights)

print(solve(take_input()))