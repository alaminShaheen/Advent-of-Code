from collections import defaultdict

def take_input():
    with open("input.txt", "r") as f:
        instructions = f.read().splitlines()
    return instructions

def build_dependencies(instructions):
    coords = defaultdict(tuple)
    dependencies = defaultdict(list)
    between_instructions = defaultdict(list)
    from_instructions = defaultdict(list)

    for instruction in instructions:
        entities = instruction.split(" ")
        if "between" in instruction:
            entity_1 = entities[0]
            entity_2 = entities[-1]
            entity_3 = entities[-3]
            dependencies[entity_1].append(entity_2)
            dependencies[entity_1].append(entity_3)
            between_instructions[entity_1].append([entity_2, entity_3])
        elif "at" in instruction:
            entity = entities[0]
            coords[entity] = tuple(map(int, entities[-1].split(",")))
        else:
            entity_1 = entities[0]
            entity_2 = entities[-1]
            distance = tuple(map(int, entities[2].split(",")))
            dependencies[entity_1].append(entity_2)
            from_instructions[entity_1].append([entity_2, distance])
    return coords, dependencies, between_instructions, from_instructions

def top_sort(dependencies, current, visited, result):
    visited.add(current)
    for dependency in dependencies[current]:
        if dependency not in visited:
            top_sort(dependencies, dependency, visited, result)
    result.append(current)

def clean_instructions(coords, between_instructions):
    for entity in coords.keys():
        if entity in between_instructions:
            del between_instructions[entity]
    

def solve(instructions):
    coords, dependencies, between_instructions, from_instructions = build_dependencies(instructions)

    result = []
    top_sort(dependencies, "SHOVEL", set([]), result)
    clean_instructions(coords, between_instructions)

    while "SHOVEL" not in coords:
        for entity in result:
            if entity in coords:
                continue
            if entity in from_instructions:
                entity_2, delta = from_instructions[entity][0]
                x, y = delta
                x1, y1 = coords[entity_2]
                coords[entity] = (x1 + x, y1 + y)
            elif entity in between_instructions:
                entity_2, entity_3 = between_instructions[entity][0]
                x2, y2 = coords[entity_2]
                x3, y3 = coords[entity_3] 
                coords[entity] = ((x2 + x3) // 2, (y2 + y3) // 2)
    return coords["SHOVEL"]
print(solve(take_input()))