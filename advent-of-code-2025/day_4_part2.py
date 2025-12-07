
def remove_rec(grid, removed=0, max_paper_rolls = 4,sum=0):
    possible_postions = [
            (-1, 0),
            (-1, -1),
            (0, 1),
            (0, -1),
            (1, 1),
            (1, -1),
            (1, 0),
            (-1, 1)
        ]
    grid = grid.copy()
    print(grid)
    curr_sum = sum
    for x in range(len(grid)):
        for y in range(len(grid[x])):
            curr_rolls = 0
            if grid[x][y] != '@':
                continue
            for position in possible_postions:
                x_prime = position[0]
                y_prime = position[1]
                if x + x_prime >= 0 and x + x_prime < len(grid[x]) and y + y_prime >= 0 and y + y_prime < len(grid):
                    if grid[x + x_prime][y + y_prime] == '@':
                        curr_rolls += 1
            if curr_rolls < max_paper_rolls:
                grid[x][y] = 'x'
                removed += 1
    if removed > 0:
        curr_sum += removed
        return remove_rec(grid, sum=curr_sum)
    else:
        return sum
    
with open("input.txt", 'r') as file:
    answer = 0
    grid = []
    # Create a grid
    for line in file:
        grid.append(list(line.strip()))
    answer = remove_rec(grid)
    print(answer)
