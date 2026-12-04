# read input
original_program : str
with open('./2/input.txt') as f:
    original_program = f.readline().strip()

# declare waypoint order
waypoints = 'roygbv'

# distance matrix to save already calculated distances between waypoints
distances = [[None for _ in waypoints] for _ in waypoints]

# return the distance between two waypoints
def calculate_distance(waypoint1:str, waypoint2:str):
    # get the indices of the two waypoints in the waypoint order
    i_waypoint1 = waypoints.index(waypoint1)
    i_waypoint2 = waypoints.index(waypoint2)

    # distance has already been calculated, return it
    if distances[i_waypoint1][i_waypoint2] is not None:
        return distances[i_waypoint1][i_waypoint2]

    if i_waypoint2 > i_waypoint1: # waypoint 2 is after waypoint1
        distance = i_waypoint2-i_waypoint1
        distances[i_waypoint1][i_waypoint2] = distance
        return distance
    elif i_waypoint1 > i_waypoint2: # waypoint1 is after waypoint2
        distance = len(waypoints[i_waypoint1:]) + len(waypoints[:i_waypoint2])
        distances[i_waypoint1][i_waypoint2] = distance
        return distance
    else: # the waypoints are the same
        distance = len(waypoints)
        distances[i_waypoint1][i_waypoint2] = distance
        return distance

# calculate the total path length for a specific starting waypoint and program
def path_length(start:str, program:str):
    current_waypoint = start
    path_length = 0
    for next_waypoint in program:
        path_length += calculate_distance(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return path_length

# starting with 'r', for each waypoint, the furthest waypoint is itself, afterwards, its furthest neighbor is the one before it
# the optimal sorting is therefore 'r' followed by the rest of the order inversed
program_sorting_key = waypoints[0] + waypoints[:0:-1]
updated_program = sorted(original_program,key= lambda x: program_sorting_key.index(x))

# calculate the path lengths
original_path_length = path_length('r', original_program)
updated_path_length = path_length('r',updated_program)

print(f'Part 1 solution: {original_path_length}')
print(f'Part 2 solution: {updated_path_length}')