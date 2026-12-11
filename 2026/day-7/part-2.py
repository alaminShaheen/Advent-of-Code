from collections import defaultdict

def take_input():
    with open("input.txt", "r") as f:
        instructions = f.read().splitlines()
    return instructions

def build_dependencies(instructions):
    coords = defaultdict(tuple)
    dependencies = defaultdict(list)
    between_instructions = defaultdict(list)
    beyond_instructions = defaultdict(list)
    from_instructions = defaultdict(list)

    for instruction in instructions:
        entities = instruction.split(" ")
        if "between" in instruction:
            entity_1 = entities[0]
            entity_2 = entities[-1]
            entity_3 = entities[-3]
            # a1 = (b2 + c3) // 2
            dependencies[entity_1].append(entity_2)
            dependencies[entity_1].append(entity_3)
            between_instructions[entity_1].append([entity_2, entity_3])

            # b2 = 2 * a1 - c3
            dependencies[entity_2].append(entity_1)
            dependencies[entity_2].append(entity_3)
            beyond_instructions[entity_2].append([entity_1, entity_3])

            # c3 = 2 * a1 - b2
            dependencies[entity_3].append(entity_1)
            dependencies[entity_3].append(entity_2)
            beyond_instructions[entity_3].append([entity_1, entity_2])
        elif "at" in instruction:
            entity = entities[0]
            coords[entity] = tuple(map(int, entities[-1].split(",")))
        else:
            entity_1 = entities[0]
            entity_2 = entities[-1]
            distance = tuple(map(int, entities[2].split(",")))
            reverse_distance = tuple(map(lambda x: -int(x), entities[2].split(",")))
            # a = d + x
            dependencies[entity_1].append(entity_2)
            from_instructions[entity_1].append([entity_2, distance])
            
            # x = a - d
            dependencies[entity_2].append(entity_1)
            from_instructions[entity_2].append([entity_1, reverse_distance])
    return coords, dependencies, between_instructions, from_instructions, beyond_instructions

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
    coords, dependencies, between_instructions, from_instructions, beyond_instructions = build_dependencies(instructions)
    element = "X"
    result = []
    top_sort(dependencies, element, set([]), result)
    print(result)
    
    progress = True
    while element not in coords and progress:
        progress = False
        for entity in result:
            if entity in coords:
                continue

            for entity_2, (dx, dy) in from_instructions[entity]:
                if entity_2 in coords:
                    x2, y2 = coords[entity_2]
                    coords[entity] = (x2 + dx, y2 + dy)
                    progress = True
                    # break as we already got the coords for entity
                    break
            
            if entity in coords:
                continue

            for entity_2, entity_3 in beyond_instructions[entity]:
                if entity_2 in coords and entity_3 in coords:
                    x2, y2 = coords[entity_2]
                    x3, y3 = coords[entity_3]
                    coords[entity] = (2 * x2 - x3, 2 * y2 - y3)
                    progress = True
                    break

            if entity in coords:
                continue

            for entity_2, entity_3 in between_instructions[entity]:
                if entity_2 in coords and entity_3 in coords:
                    x2, y2 = coords[entity_2]
                    x3, y3 = coords[entity_3]
                    coords[entity] = ((x2 + x3) // 2, (y2 + y3) // 2)
                    progress = True
                    break

    if element in coords and len(coords[element]) == 2:
        return coords[element]
    return solve_remaining_linear(coords, between_instructions, from_instructions)



from fractions import Fraction

def solve_remaining_linear(coords, between_instructions, from_instructions):
    # Collect all unique equations: sum(coeff * var) = rhs
    equations = []
    seen_vars = set()

    # 1. Known coordinates
    for ent, (cx, cy) in coords.items():
        if len(coords[ent]) == 2:
            equations.append(({ent: Fraction(1)}, Fraction(cx), Fraction(cy)))
            seen_vars.add(ent)

    # 2. From rules: e1 - e2 = (dx, dy)
    for e1, rules in from_instructions.items():
        for e2, (dx, dy) in rules:
            equations.append(({e1: Fraction(1), e2: Fraction(-1)}, Fraction(dx), Fraction(dy)))
            seen_vars.update([e1, e2])

    # 3. Between rules: 2*e1 - e2 - e3 = (0, 0)
    for e1, rules in between_instructions.items():
        for e2, e3 in rules:
            coeffs = defaultdict(Fraction)
            coeffs[e1] += 2
            coeffs[e2] -= 1
            coeffs[e3] -= 1
            equations.append((dict(coeffs), Fraction(0), Fraction(0)))
            seen_vars.update([e1, e2, e3])

    vars_list = sorted(seen_vars)
    col_idx = {v: i for i, v in enumerate(vars_list)}
    n_vars = len(vars_list)

    # Build augmented matrix [coeffs | rhs_x | rhs_y]
    mat = []
    for coeffs, rx, ry in equations:
        row = [Fraction(0)] * (n_vars + 2)
        for v, c in coeffs.items():
            row[col_idx[v]] = c
        row[n_vars] = rx
        row[n_vars + 1] = ry
        mat.append(row)

    # Reduced Row Echelon Form (RREF)
    pivot_row = 0
    for col in range(n_vars):
        if pivot_row >= len(mat):
            break
        # Find pivot
        sel = next((r for r in range(pivot_row, len(mat)) if mat[r][col] != 0), None)
        if sel is None:
            continue
        mat[pivot_row], mat[sel] = mat[sel], mat[pivot_row]
        div = mat[pivot_row][col]
        mat[pivot_row] = [val / div for val in mat[pivot_row]]
        for r in range(len(mat)):
            if r != pivot_row and mat[r][col] != 0:
                factor = mat[r][col]
                mat[r] = [mat[r][c] - factor * mat[pivot_row][c] for c in range(n_vars + 2)]
        pivot_row += 1

    # Extract "X"
    x_col = col_idx["X"]
    for row in mat:
        if row[x_col] == 1 and all(row[c] == 0 for c in range(n_vars) if c != x_col):
            return (int(row[n_vars]), int(row[n_vars + 1]))
    return None
print(solve(take_input()))