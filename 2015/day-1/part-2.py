def take_input():
    floor_instructions = ""
    with open("input.txt", "r") as f:
        floor_instructions = f.read()
    return floor_instructions

def solve(floor_instructions):
    current_floor = 0
    for index, instruction in enumerate(floor_instructions):
        current_floor += (1 if instruction == "(" else -1)
        if current_floor == -1:
            return index + 1
    return len(floor_instructions)

print(solve(take_input()))