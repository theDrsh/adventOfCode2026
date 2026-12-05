import collections

color_map = ['r', 'o', 'y', 'g', 'b', 'v']
def main():
    data = []
    with open("test_data.txt", "r") as file:
        data = file.read().split("\n")
    solve(data)

def solve(data: list):
    result = int()
    data = data[0]
    position = color_map.index('r')
    distance = int()
    for instruction in data:
        target = color_map.index(instruction)
        distance = target - position
        if distance <= 0:
            result += len(color_map) + distance
        else:
            result += distance
        position = target
    print(result)
    

    


if __name__ == "__main__":
    main()