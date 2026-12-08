from collections import Counter, defaultdict

def take_input():
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()
    return lines

def solve(connections):
    edges = defaultdict(set)

    for connection in connections:
        a, b = connection.split("-")
        to_lights = b.split(",")

        for light in to_lights:
            edges[a].add(light)
            edges[light].add(a)

    outer_layer = set([id for id, nodes in edges.items() if len(nodes) in [2, 3]])
    visited = set()

    while len(outer_layer) > 1:
        new_outer_layer = set()
        for node in outer_layer:
            visited.add(node)
            for neighbor in edges[node]:
                if neighbor not in outer_layer and neighbor not in visited:
                    new_outer_layer.add(neighbor)
        outer_layer.clear()
        outer_layer.update(new_outer_layer)

    return list(outer_layer)[0]

print(solve(take_input()))