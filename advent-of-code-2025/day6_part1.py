with open("input.txt", 'r') as f:
    grid = []
    for line in f:
        grid.append(line.strip().split())
    results = []
    for x in range(len(grid)):
        pass

    operations = grid[-1]
    grid = grid[:-1]
    #print(grid)
    for column in range(len(grid[0])):
        curr_numbers = []
        for row in range(len(grid)):
            curr_numbers.append(int(grid[row][column]))
        #print(curr_numbers)
        #print(grid[-1][column])
        if operations[column] == '+':
            results.append(sum(curr_numbers))
        else:
            multip = 1
            for x in curr_numbers:
                multip *= int(x)
            results.append(multip)
    print(sum(results))
