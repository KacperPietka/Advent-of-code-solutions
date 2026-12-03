# ..#..
# .....
# #...#
# .....
# ..#..

# iterate throug the map: skip "." and create a foreset map
# if hashtag: check only to the right and down if it forms a square to avoid double counting (it needs to satisfy 3 corners)
# adding rotation: still check only to the right but now also check to the right bottom (check for other 2 corner based on the rotation)

def count_squares_with_rotations(forest, max_rows, max_columns):
    counter = 0
    for row, col in forest:
        for x in range(row, max_rows + 1):
            for y in range(col + 1, max_columns + 1):
                # check straight squares
                if x == row:
                    if (x, y) in forest: # we have the right top corner
                        distance = y - col
                        # check if there is a left bottom and right bottom corner
                        if (x + distance, col) in forest and (x + distance, y) in forest:
                            counter += 1

                # check rotated squares
                else:
                    if (x, y) in forest: # we have the right top corner
                        # calculate the roation
                        rotation_left = x - row 
                        rotation_down = y - col

                        # check bottom left and right bottom corners
                        if (row + rotation_down, col - rotation_left) in forest and (x + rotation_down, y - rotation_left) in forest:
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

print(count_squares_with_rotations(forest_map, rows, columns))
