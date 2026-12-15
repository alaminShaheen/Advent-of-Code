import math

def take_input():
    instructions = ""
    with open("input.txt", "r") as f:
        instructions = f.read()
    return instructions

def solve(instructions):
    visited = set()
    current = (0, 0)
    deltas = {"^": (0, -1), "v": (0, 1), ">": (1, 0), "<": (-1, 0)}
    for instruction in instructions:
        delta_x, delta_y = deltas[instruction]
        x, y = current
        destination = (x + delta_x, y + delta_y)
        visited.add(destination)
        current = destination
    return len(visited)

print(solve(take_input()))