color_map = ['r', 'o', 'y', 'g', 'b', 'v']
def main():
    data = []
    with open("/home/drush/adventOfCode2026/day2/test_data.txt", "r") as file:
        data = file.read().split("\n")
    solve(data)

def solve(data: list):
    result = int()
    data = data[0]
    data = list(data)
    ideal_instructions = list()
    trimmed_map = sorted_distances('r', color_map)
    while len(data) > 0:
        furthest = trimmed_map[-1]
        while furthest in data:
            ideal_instructions.append(furthest)
            del data[data.index(furthest)]
        if len(trimmed_map) > 1:
            del trimmed_map[trimmed_map.index(furthest)]
            trimmed_map = sorted_distances(trimmed_map[-1], trimmed_map)
    print(calculate_distances(ideal_instructions))


def sorted_distances(cur_color: str, trimmed_map: list) -> dict:
    dist_dict = dict()
    for color in trimmed_map:
       dist_dict[color] = calculate_distance(cur_color, color) 
    dist_dict = sorted(dist_dict, key=dist_dict.get)
    return dist_dict

def calculate_distances(instructions: list):
    position = 'r' 
    result = int()
    for instruction in instructions:
        target = instruction 
        result += calculate_distance(position, target)
        position = instruction 
    return result

def calculate_distance(position: str, target: str) -> int:
    position_index = color_map.index(position)
    target_index = color_map.index(target)
    distance = target_index - position_index
    if distance <= 0:
        result = len(color_map) + distance
    else:
        result = distance
    return result


if __name__ == "__main__":
    main()