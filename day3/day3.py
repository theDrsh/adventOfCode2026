def main():
    data = []
    with open("/home/drush/adventOfCode2026/day3/example2.txt", "r") as file:
        data = file.read().split("\n")
    solve(data)

def count_squares(data: list, x: int, y: int, square_count: int):
    return find_top_right(data, x, y, square_count)

def find_top_right(data: list, x: int,y: int, square_count: int):
    width = len(data[0]) - 1
    height = len(data) - 1
    for x_right, point in enumerate(data[y][x+1:]):
        if point == '#':
            right_corner_x = x_right + 1
            square_size = (right_corner_x - x)
            if find_bottom_left(data, x, y + square_size) and find_bottom_right(data, right_corner_x, y + square_size):
                square_count += 1
            if right_corner_x < width and y < height:
                square_count += find_top_right(data, right_corner_x, y, square_count)
            return square_count

def find_bottom_left(data: list, x_left, y_bottom):
    if y_bottom < len(data):
        return data[y_bottom][x_left] == '#'
    return False


def find_bottom_right(data: list, x_right, y_bot):
    if x_right < len(data[0]):
        return data[y_bot][x_right] == "#"
    return False

def solve(data: list):
    result = int()
    x = 0
    y = 0
    for (y_seek, row) in enumerate(data):
        if '#' in row:
            x = row.index('#')
            y = y_seek
            break
    result = count_squares(data, x, y, result)
    print(result)

if __name__ == "__main__":
    main()