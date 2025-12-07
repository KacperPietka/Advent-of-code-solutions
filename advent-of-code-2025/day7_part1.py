def split_rec(grid, position_tachyom, sum_of_splits):


    if position_tachyom[0] >= len(grid) - 1:
        return sum_of_splits, grid

    grid = grid.copy()
    #print(grid)
    #print(sum_of_splits)
    #print(grid[position_tachyom[0] + 1][position_tachyom[1] + 0])
    if grid[position_tachyom[0] + 1][position_tachyom[1] + 0] == '.':
        grid[position_tachyom[0] + 1][position_tachyom[1] + 0] = '|'
        position_tachyom[0] = position_tachyom[0] + 1
        position_tachyom[1] = position_tachyom[1] + 0
        split_rec(grid, position_tachyom, sum_of_splits)
    elif grid[position_tachyom[0] + 1][position_tachyom[1] + 0] == '^':
        # Move left
        split_rec(grid, [position_tachyom[0], position_tachyom[1] - 1], sum_of_splits)
        # Move right
        split_rec(grid, [position_tachyom[0], position_tachyom[1] + 1], sum_of_splits)

    return sum_of_splits, grid




with open("test.txt", 'r') as f:
    grid = []
    for line in f:
        grid.append(list(line.strip()))

    #print(grid)
    current_position = (-1, -1)
    for x in range(len(grid)):
        for y in range(len(grid[x])):
            if grid[x][y] == 'S':
                current_position = [x, y]
                break

    result, grid = split_rec(grid, current_position, 0)

    count_splits = 0

    for x in range(len(grid)):
        print(grid[x])

    for x in range(len(grid) - 1):
        for y in range(len(grid) - 1):
            if grid[x][y] == '|' and grid[x + 1][y] == '^':
                count_splits += 1

    print(count_splits)
    
