def calculate_area(x, y):
    ''' 
    Calculates rectangular area of two positions x, y
    Returns: Area as an integer
    '''
    return abs(x[0] - y[0] + 1) * abs((x[1] - y[1]) + 1)


with open("input.txt", 'r') as f:
    positions = []
    for line in f:
        coordinates = tuple([int(x) for x in line.strip().split(',')])
        positions.append(coordinates)


    # max_column = max([x for x, _ in positions])
    # max_row = max([y for _, y in positions])


    # # Make grid representation
    # grid = []
    # for row in range(max_row + 1):
    #     line = []
    #     for column in range(max_column + 1):
    #         if (column, row) in positions:
    #             line.append('#')
    #         else:
    #             line.append('.')
    #     grid.append(line)

    # for x in grid:
    #     print(x)

    max_area = 0
    for x in positions:
        for y in positions:
            if x != y:
                curr_area = calculate_area(x, y)
                if max_area < curr_area:
                    max_area = curr_area
    print(max_area)