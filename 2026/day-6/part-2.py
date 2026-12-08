from collections import defaultdict
from functools import reduce

def take_input():
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()
    return lines

def find_in_grid(grid, node):
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == node:
                return (i, j)
    return None

def build_grid(connections, top_left_corner):

    border_nodes = [node for node in connections if len(connections[node]) in [3, 2]]
    # +1 becausecorners shared between adjacent sides 
    top_border_node_count = (len(border_nodes) // 4) + 1
    grid_dimensions = top_border_node_count

    grid = []
    top_row = [top_left_corner]
    placed = set([top_left_corner])
    current_node = top_left_corner
    current_node = top_left_corner

    while True:
        for neighbor in connections[current_node]:
            if neighbor not in placed and len(connections[neighbor]) in (2, 3):
                top_row.append(neighbor)
                placed.add(neighbor)
                current_node = neighbor
                break
        # Stop as soon as we reach the adjacent corner!
        if len(connections[current_node]) == 2:
            break
    grid.append(top_row)

    # Build remaining rows
    while len(grid) < grid_dimensions:
        new_row = []
        for node in grid[-1]:
            neighbors = list(connections[node])
            for neighbor in neighbors:
                if neighbor not in placed:
                    new_row.append(neighbor)
                    placed.add(neighbor)
                    break
        grid.append(new_row)
    return grid


def is_valid_grid(grid, coords):
    r1, c1 = find_in_grid(grid, "1")
    r2, c2 = find_in_grid(grid, "2")
    r3, c3 = find_in_grid(grid, "3")

    # Compare exact signed differences (row -> x, col -> y)
    return (
        r2 - r1 == coords["2"][0] - coords["1"][0] and
        c2 - c1 == coords["2"][1] - coords["1"][1] and
        r3 - r1 == coords["3"][0] - coords["1"][0] and
        c3 - c1 == coords["3"][1] - coords["1"][1]
    )

    

def rotate_and_flip_grid(grid, coords):
    for _ in range(2):
        for _ in range(4):
            grid = [list(row) for row in zip(*grid[::-1])]
            if is_valid_grid(grid, coords):
                return grid

        # flip the grid
        grid = [row[::-1] for row in grid]


def solve(connections):
    edges = defaultdict(set)
    coords = defaultdict(tuple, {"1": (47, 30), "2": (29, 59), "3": (56, 35)})

    for connection in connections:
        a, b = connection.split("-")
        to_lights = b.split(",")

        for light in to_lights:
            edges[a].add(light)
            edges[light].add(a)


    corners = [node for node in edges if len(edges[node]) == 2]

    grid = build_grid(edges, corners[0])
    valid_grid = rotate_and_flip_grid(grid, coords)

    r1, c1 = find_in_grid(valid_grid, "1")
    r2026, c2026 = find_in_grid(valid_grid, "2026")

    x2026 = coords["1"][0] + (r2026 - r1)
    y2026 = coords["1"][1] + (c2026 - c1)
    return (x2026, y2026)


print(solve(take_input()))