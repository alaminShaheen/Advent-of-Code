def take_input():
    raw_dimensions = []
    with open("input.txt", "r") as f:
        raw_dimensions = f.read().splitlines()
        dimensions = list(map(lambda x: tuple(list(map(int, x.split("x")))), raw_dimensions))
    return dimensions

def solve(dimensions):
    total = 0
    for (l,w,h) in dimensions:
        total += (2 * l * w) + (2 * w * h) + (2 * l * h) + min(l * w, w * h, l * h)
    return total
print(solve(take_input()))