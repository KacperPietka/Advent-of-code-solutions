with open("input.txt", 'r') as file:
    answer = 0
    grid = []
    # Create a grid
    for line in file:
        grid.append(list(line.strip()))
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
    max_paper_rolls = 4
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
                answer += 1
    print(answer)

