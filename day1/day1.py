import collections
def main():
    data = []
    with open("test_data.txt", "r") as file:
        data = file.read().split("\n")
    solve(data)

def solve(data: list):
    result = int()
    hash_map = collections.OrderedDict()
    for key in data:
        if key not in hash_map:
            hash_map[key] = 1
        else:
            hash_map[key] += 1
        sorted_data = dict(sorted(hash_map.items(), key=lambda item: item[1]))
    most_common = list(sorted_data.keys())[-3:0]
    result = int(most_common[0]) * int(most_common[1]) * int(most_common[2])
    print(result)
    

    


if __name__ == "__main__":
    main()