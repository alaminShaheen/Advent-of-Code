import heapq

def take_input():
    raw_dimensions = []
    with open("input.txt", "r") as f:
        raw_dimensions = f.read().splitlines()
        dimensions = list(map(lambda x: tuple(list(map(int, x.split("x")))), raw_dimensions))
    return dimensions

def solve(dimensions):
    total = 0
    for (l,w,h) in dimensions:
        x, y = heapq.nsmallest(2, [l, w, h])
        total += (2 * (x + y) + (l * w * h))
    return total
print(solve(take_input()))