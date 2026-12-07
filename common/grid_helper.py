def is_valid_row(row, grid):
    return 0 <= row < len(grid)


def is_valid_col(col, grid):
    return bool(grid) and 0 <= col < len(grid[0])


def is_valid_pos(row, col, grid):
    return is_valid_row(row, grid) and 0 <= col < len(grid[row])

# checks if the position is valid before checking grid itself
def grid_safe_contains(row, col, grid, target):
    return is_valid_pos(row, col, grid) and grid[row][col] == target
