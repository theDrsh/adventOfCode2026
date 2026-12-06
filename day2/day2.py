color_map = ['r', 'o', 'y', 'g', 'b', 'v']
def main():
    data = []
    with open("test_data.txt", "r") as file:
        data = file.read().split("\n")
    solve(data)

def solve(data: list):
    result = int()
    data = data[0]
    result = calculate_distances(data)
    print(result)

def calculate_distances(instructions: list):
    position = color_map.index('r')
    result = int()
    for instruction in instructions:
        target = color_map.index(instruction)
        result += calculate_distance(position, target)
        position = color_map.index(instruction)
    return result

def calculate_distance(position, target):
    distance = target - position
    if distance <= 0:
        result = len(color_map) + distance
    else:
        result = distance
    return result


if __name__ == "__main__":
    main()