def take_input():
    floor_instructions = ""
    with open("input.txt", "r") as f:
        floor_instructions = f.read()
    return floor_instructions

def solve(floor_instructions):
    current_floor = 0
    for instruction in floor_instructions:
        current_floor += (1 if instruction == "(" else -1)
    return current_floor

print(solve(take_input()))