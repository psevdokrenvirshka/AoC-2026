"""
Solution for day 2 of Advent of Code 2026
Total: 0.1082s across 100 runs | Average per run: 1.082460ms
"""

from pathlib import Path

INPUT_PATH = Path("./2/input.txt")

# declare waypoint order
WAYPOINTS = "roygbv"


def calculate_distance(waypoint1: str, waypoint2: str):
    """Calculate the distance between the provided waypoints"""

    # get the indices of the two waypoints in the waypoint order
    i_waypoint1 = WAYPOINTS.index(waypoint1)
    i_waypoint2 = WAYPOINTS.index(waypoint2)

    if i_waypoint2 > i_waypoint1:  # waypoint 2 is after waypoint1
        return i_waypoint2 - i_waypoint1
    elif i_waypoint1 > i_waypoint2:  # waypoint1 is after waypoint2
        return len(WAYPOINTS) - i_waypoint1 + i_waypoint2
    else:  # the waypoints are the same
        return len(WAYPOINTS)


def path_length(start: str, program: str):
    """Calculate the total path length for a specific starting waypoint and program"""

    current_waypoint = start
    path_length = 0
    for next_waypoint in program:
        path_length += calculate_distance(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return path_length


def main():

    original_program: str
    with open(INPUT_PATH) as f:
        original_program = f.readline().strip()

    # starting with 'r', for each waypoint, the furthest waypoint is itself, afterwards, its furthest neighbor is the one before it
    # the optimal sorting for the updated program is therefore 'r' followed by the rest of the waypoint order reversed
    program_sorting_key = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    updated_program = sorted(
        original_program, key=lambda x: program_sorting_key.index(x)
    )

    # calculate the path lengths
    original_path_length = path_length("r", original_program)
    updated_path_length = path_length("r", updated_program)

    print(f"Part 1 solution: {original_path_length}")
    print(f"Part 2 solution: {updated_path_length}")


if __name__ == "__main__":
    main()
