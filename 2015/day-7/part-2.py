from collections import defaultdict

def take_input():
    instructions = []
    with open("input.txt", "r") as f:
        instructions = f.read().splitlines()
    return instructions

def build_dependencies(instructions):
    and_instructions, or_instructions, not_instructions = defaultdict(list), defaultdict(list), defaultdict(list)
    lshift_instructions, rshift_instructions, plain_instructions = defaultdict(list), defaultdict(list), defaultdict(list)
    operator_map = {
        "AND": and_instructions, 
        "OR": or_instructions, 
        "NOT": not_instructions, 
        "LSHIFT": lshift_instructions, 
        "RSHIFT": rshift_instructions
        }
    signals = defaultdict(lambda: None)
    dependencies = defaultdict(list)

    for instruction in instructions:
        instruction_words = instruction.split(" ")
        # x AND y -> z
        if instruction_words[1] in ["AND", "OR", "LSHIFT", "RSHIFT"]:
            x, y, z, operator = instruction_words[0], instruction_words[2], instruction_words[4], instruction_words[1]
            instruction_map = operator_map[operator]
            instruction_map[z].append((x, y))
            if not x.isnumeric():
                dependencies[z].append(x)
            if not y.isnumeric():
                dependencies[z].append(y)
        elif "NOT" in instruction_words:
            x, z, operator = instruction_words[1], instruction_words[3], instruction_words[0]
            not_instructions[z].append(x)
            if not x.isnumeric():
                dependencies[z].append(x)
        else:
            x, z = instruction_words[0], instruction_words[2]
            if x.isnumeric():
                signals[z] = int(x)
            else:
                plain_instructions[z].append(x)
                dependencies[z].append(x)
    return signals, dependencies, and_instructions, or_instructions, not_instructions, lshift_instructions, rshift_instructions, plain_instructions

def top_sort(dependencies, current, visited, result):
    visited.add(current)
    for dependency in dependencies[current]:
        if dependency not in visited:
            top_sort(dependencies, dependency, visited, result)
    result.append(current)

def solve(instructions):
    signals, dependencies, and_instructions, or_instructions, not_instructions, lshift_instructions, rshift_instructions, plain_instructions = build_dependencies(instructions)
    result = []
    top_sort(dependencies, "a", set(), result)

    def get_value(start):
        for dependency in result:
            if dependency in signals:
                continue
            for (x, y) in and_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                y = int(y) if y.isnumeric() else (signals[y] if y in signals else None)
                if None not in [x, y]:
                    signals[dependency] = x & y
                    break

            if dependency in signals:
                continue

            for (x, y) in or_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                y = int(y) if y.isnumeric() else (signals[y] if y in signals else None)
                if None not in [x, y]:
                    signals[dependency] = x | y
                    break

            if dependency in signals:
                continue
            
            for (x, y) in lshift_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                y = int(y) if y.isnumeric() else (signals[y] if y in signals else None)
                if None not in [x, y]:
                    signals[dependency] = x << y
                    break

            if dependency in signals:
                continue
            
            for (x, y) in rshift_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                y = int(y) if y.isnumeric() else (signals[y] if y in signals else None)
                if None not in [x, y]:
                    signals[dependency] = x >> y
                    break

            if dependency in signals:
                continue
            
            for x in not_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                if x != None:
                    signals[dependency] = ~x
                    break
            
            if dependency in signals:
                continue

            for x in plain_instructions[dependency]:
                x = int(x) if x.isnumeric() else (signals[x] if x in signals else None)
                if x != None:
                    signals[dependency] = x
                    break
        return signals[start]
    new_b_value = get_value("a")
    signals, dependencies, and_instructions, or_instructions, not_instructions, lshift_instructions, rshift_instructions, plain_instructions = build_dependencies(instructions)
    signals["b"] = new_b_value
    return get_value("a")

print(solve(take_input()))