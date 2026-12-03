# .##..
# .##.#
# .....
# #.##.
# ..##.

# iterate throug the map: skip "." and create a foreset map
# if hashtag: check only to the right and down if it forms a square to avoid double counting (it needs to satisfy 3 corners)

def count_squares(forest, max_columns):
    counter = 0
    for row, col in forest:
        for y in range(col + 1, max_columns + 1):
            if (row, y) in forest: # we have the right top corner
                distance = y - col
                # check if there is a left bottom and right bottom corner
                if (row + distance, col) in forest and (row + distance, y) in forest:
                    counter += 1
    return counter

        


forest_map = set() # (row, column) trees positions

with open("day3-test-input.txt", "r") as file:
    rows = 0
    for line in file.readlines():
        columns = len(line.strip())
        for i, c in enumerate(list(line.strip())):
            if c == "#":
                forest_map.add((rows, i))
        rows += 1

print(count_squares(forest_map, columns))
