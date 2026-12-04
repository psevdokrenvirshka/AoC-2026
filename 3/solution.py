"""Solution for day 3 of Advent of Code 2026"""

TREE = "#"
GROUND = "."


# count all grid aligned squares that have point (i_row, i_left_col) as their top left corner
def grid_squares_starting_at_point(forest, i_row, i_left_col):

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


# count all skewed squares that have (row,col) as their top corner
def skewed_squares_starting_at_point(forest, i_row, i_col):

    # return True if the coordinates are valid coordinates in a row after i_row
    def in_bounds(r=0, c=0):
        return i_row <= r < len(forest) and 0 <= c < len(forest[0])

    skewed_squares = 0

    # no skewed squares can have an edge point as their top corner
    if i_col == 0 or i_col == len(forest[0]) - 1:
        return skewed_squares

    # for all in-bounds steps to the right and down, check if they form a valid square
    for r in range(1, len(forest) - i_row):
        for c in range(1, len(forest[0]) - i_col):
            if (  # noqa: SIM102
                forest[i_row + r][i_col + c] == TREE
            ):  # right corner, the coordinates are in bounds by definition
                if (  # noqa: SIM102
                    in_bounds(i_row + r + c, i_col - r + c)
                    and forest[i_row + r + c][i_col - r + c] == TREE
                ):  # bottom corner, rotate steps by 90 degrees clockwise
                    if (
                        in_bounds(i_row + c, i_col - r)
                        and forest[i_row + c][i_col - r] == TREE
                    ):
                        skewed_squares += 1
    return skewed_squares


def main():

    forest = []
    with open("./3/input.txt") as f:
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
