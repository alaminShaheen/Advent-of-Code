
def take_input():
    grid = []
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    for line in lines:
        grid.append(line)
    return grid

def solve(grid):
    tree = "#"
    square_trees = 0
    all_tree_coords = set()

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            entity = grid[row][col]
            if entity == tree:
                all_tree_coords.add((row, col))

    for (row, col) in all_tree_coords:
        square_trees += find_square_trees(all_tree_coords, (row, col))
    return square_trees // 8

def find_square_trees(all_tree_cords, square_coords):
  (r1, c1) = square_coords
  squares = 0
Advent
  for (r2, c2) in all_tree_cords:
      if (r2, c2) == (r1, c1):
          continue
      del_row, del_col = r1 - r2, c1 - c2
      r3_1, c3_1 = r1 + del_col, c1 - del_row
      r4_1, c4_1 = r2 + del_col, c2 - del_row

      if (r3_1, c3_1) in all_tree_cords and (r4_1, c4_1) in all_tree_cords:
          squares += 1

      r3_2, c3_2 = r1 - del_col, c1 + del_row
      r4_2, c4_2 = r2 - del_col, c2 + del_row

      if (r3_2, c3_2) in all_tree_cords and (r4_2, c4_2) in all_tree_cords:
          squares += 1
  return squares

print(solve(take_input()))