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

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            entity = grid[row][col]
            if entity == tree:
                square_trees += is_square_tree(grid, row, col)
    return square_trees

def is_square_tree(grid, row, col):
  dims = min(len(grid), len(grid[0]))
  squares = 0
  tree = "#"

  for lenn in range(1, dims + 1):
    # print(r + lenn, c + lenn, dims)
    if 0 <= row + lenn < len(grid) and 0 <= col + lenn < len(grid[0]) and grid[row + lenn][col + lenn] == grid[row][col + lenn] == grid[row + lenn][col] == tree:
      squares += 1
  return squares

print(solve(take_input()))


# (0, 1), (3, 0) == 4
# (0, 1), (1, 4) == 4
# # .#...
# # ....#
# # .....
# # #....
# # ...#.