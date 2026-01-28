
# Reads sizes and grids
with open("test_input.txt", 'r') as f:
    grids = {} # index: grid
    sizes = {} # size: list of counts
    is_grid = False
    idx = 0
    curr_index = None
    curr_grid = []
    for line in f:
        line = line.strip().split(":")
        if line[0] == '':
            grids[int(curr_index)] = curr_grid
            is_grid = False
            curr_grid = []
            curr_index = None
            continue
        if is_grid:
            curr_grid.append(line[0])
        if line[0] in ('0', '1', '2', '3', '4', '5'):
            curr_index = line[0]
            is_grid = True

        # starts reading sizes
        if len(line) > 1 and line[-1] != '':
            sizes[(line[0], idx)] = list(line[1].strip().replace(' ', ''))
            idx += 1

print(sizes)
print(grids)

# Idea is to process each size with each present and check how many can we fit in one box