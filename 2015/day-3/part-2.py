import math

def take_input():
    instructions = ""
    with open("input.txt", "r") as f:
        instructions = f.read()
    return instructions

def solve(instructions):
    visited = set([(0, 0)])
    santa_current, robo_santa_current = (0, 0), (0, 0)
    deltas = {"^": (0, -1), "v": (0, 1), ">": (1, 0), "<": (-1, 0)}
    for index, instruction in enumerate(instructions):
        delta_x, delta_y = deltas[instruction]
        x, y = santa_current if index % 2 == 0 else robo_santa_current
        destination = (x + delta_x, y + delta_y)
        visited.add(destination)
        if index % 2 == 0:
            santa_current = destination
        else:
            robo_santa_current = destination
    return len(visited)

print(solve(take_input()))