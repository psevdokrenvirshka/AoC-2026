"""
Solution for day 3 of Advent of Code 2026
Total: 115.1385s across 100 runs | Average per run: 1151.385110ms
"""

from pathlib import Path

INPUT_PATH = Path("./3/input.txt")

TREE = "#"
GROUND = "."


def grid_squares_starting_at_point(forest: list[str], i_row: int, i_left_col: int):
    """Count all grid-aligned squares that have point (i_row, i_left_col) as their top left corner"""

    grid_squares = 0

    # find all trees to the right of the current one
    for i_right_col, rightchar in enumerate(
        forest[i_row][i_left_col + 1 :], start=i_left_col + 1
    ):
        if rightchar == GROUND:
            continue
        # the next row should be the same distance as the two trees in the current row to form a square
        i_next_row = i_row + (i_right_col - i_left_col)
        if not i_next_row < len(forest):
            continue
        if (
            forest[i_next_row][i_left_col] == TREE
            and forest[i_next_row][i_right_col] == TREE
        ):
            grid_squares += 1
    return grid_squares


def skewed_squares_starting_at_point(forest, i_row, i_col):
    """Count all skewed squares that have point (i_row, i_col) as their top corner"""

    def in_bounds(r=0, c=0):
        """Return True if the coordinates are valid coordinates in a row after i_row"""
        return i_row <= r < len(forest) and 0 <= c < len(forest)

    skewed_squares = 0

    # no skewed squares can have an edge point as their top corner
    if i_col == 0 or i_col == len(forest) - 1:
        return skewed_squares

    # for all in-bounds steps to the right and down, check if they form a valid square
    for r in range(1, len(forest) - i_row):
        for c in range(1, len(forest) - i_col):
            if (
                forest[i_row + r][i_col + c]
                == TREE  # right corner, coordinates are in bounds by definition
                and in_bounds(i_row + r + c, i_col - r + c)  # bottom corner
                and forest[i_row + r + c][i_col - r + c] == TREE
                and in_bounds(i_row + c, i_col - r)  # left corner
                and forest[i_row + c][i_col - r] == TREE
            ):
                skewed_squares += 1
    return skewed_squares


def main():

    forest = []
    with open(INPUT_PATH) as f:
        for line in f:
            forest.append(line.strip())

    grid_squares = 0
    skewed_squares = 0
    for i_row, line in enumerate(forest):
        for i_col, symbol in enumerate(line):
            if symbol == GROUND:
                continue
            grid_squares += grid_squares_starting_at_point(forest, i_row, i_col)
            skewed_squares += skewed_squares_starting_at_point(forest, i_row, i_col)

    print(f"Part 1 solution: {grid_squares}")
    print(f"Part 2 solution: {grid_squares + skewed_squares}")


if __name__ == "__main__":
    main()
