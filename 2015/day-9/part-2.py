from collections import defaultdict
import math

def take_input():
    raw_distances = []
    distances = []
    with open("input.txt", "r") as f:
        raw_distances = f.read().splitlines()
        for raw_distance in raw_distances:
            from_city, _, to_city, _, distance = raw_distance.split(" ")
            distances.append([from_city, to_city, int(distance)])
    return distances

def find_shortest(distance_map, current_city, current_distance, visited_cities):
    visited_cities.add(current_city)
    if len(visited_cities) == len(distance_map):
        visited_cities.remove(current_city)
        return current_distance
    shortest = -math.inf
    for destination, distance in distance_map[current_city]:
        if destination not in visited_cities:
            shortest = max(shortest, find_shortest(distance_map, destination, distance + current_distance, visited_cities))
    visited_cities.remove(current_city)
    return shortest


def solve(distances):
    distance_map = defaultdict(list)

    for from_city, to_city, distance in distances:
        distance_map[from_city].append([to_city, distance])
        distance_map[to_city].append([from_city, distance])
    shortest_distance = -math.inf
    for starting_city in distance_map.keys():
        meen = find_shortest(distance_map, starting_city, 0, set())
        shortest_distance = max(shortest_distance, meen)
    return shortest_distance


    
print(solve(take_input()))