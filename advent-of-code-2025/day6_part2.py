with open("input.txt", 'r') as f:
    grid = []
    for line in f:
        grid.append(list(line.strip('\n')))   
    operations = [x for x in grid[-1] if x != ' ']
    ## Build digits
    new_grid = []
    for line in grid:
        curr_number = ''
        new_digit = True
        new_line = []
        for i in range(len(line)):
            if (grid[-1][i] == '*' or grid[-1][i] == '+') and new_digit is False:
                curr_number = curr_number[:-1]
                new_digit = True

            if new_digit and len(curr_number) > 0:
                new_line.append(curr_number)
                curr_number = ''
                curr_number += line[i]
                new_digit = False
            else:
                new_digit = False
                curr_number += line[i]
        new_line.append(curr_number)
        new_grid.append(new_line)

    results = []
    #print(new_grid)
    grid = new_grid[:-1]
    for column in range(len(grid[0])):
        curr_numbers = []
        for row in range(len(grid)):
            curr_numbers.append(grid[row][column])

        print(curr_numbers)        
        # Make a list from each number
        new_numbers = []
        for index in range(len(curr_numbers[0]) - 1, -1, -1):
            number = ''
            for x in curr_numbers:
                number += x[index]
            new_numbers.append(int(number.strip()))



        if operations[column] == '+':
            results.append(sum(new_numbers))
        else:
            multip = 1
            for x in new_numbers:
                multip *= int(x)
            results.append(multip)
    print(sum(results))
