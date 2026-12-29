import sys

input_file = sys.argv[1]

with open(input_file) as f:
    lines = f.readlines()

waypoints = {
    'r': 0,
    'o': 1, # << curr 
    'y': 2,
    'g': 3,
    'b': 4, # << target
    'v': 5,
}

input_str = lines[0].strip()

def calc_total_dist(input_str: str) -> int:
    current_waypoint = input_str[0]
    total_distance = 0

    for step in input_str:
        # print(f"{current_waypoint=}")
        # print(f"{step=}")
        if current_waypoint == step:
            total_distance += 6
        elif waypoints[current_waypoint] < waypoints[step]:
            total_distance += waypoints[step] - waypoints[current_waypoint] 
        else:
            total_distance += 6 + waypoints[step] - waypoints[current_waypoint]

        current_waypoint = step
    return total_distance

# part 1:
print(f"total_distance={calc_total_dist(input_str)}")


# part 2:
waypoints = {
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
    'r': 6,
}

modified_input = ''.join(sorted([char for char in lines[0].strip()], key=lambda x: waypoints[x], reverse=True))

print(f"total_distance={calc_total_dist(modified_input)}")
