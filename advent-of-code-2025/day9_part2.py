


with open("input.txt", 'r') as f:
    positions = []
    for line in f:
        coordinates = tuple([int(x) for x in line.strip().split(',')])
        positions.append(coordinates)

    # max_column = max([x for x, _ in positions])
    # max_row = max([y for _, y in positions])


    # #Make grid representation
    # grid = []
    # for row in range(max_row + 1):
    #     line = []
    #     for column in range(max_column + 1):
    #         if (column, row) in positions:
    #             line.append('#')
    #         else:
    #             line.append('.')
    #     grid.append(line)



    # X_positions = []

    # for x in positions:
    #     for y in positions:
    #         if x != y:
    #             if x[0] == y[0]:
    #                 if x[1] > y[1]:
    #                     for i in range(y[1] + 1, x[1]):
    #                         if (x[1], i) not in X_positions:
    #                             X_positions.append((x[1], i))
    #                         grid[i][x[0]] = 'X'
    #                 else:
    #                     for i in range(x[1] + 1, y[1]):
    #                         if (x[1], i) not in X_positions:
    #                             X_positions.append((x[1], i))
    #                         grid[i][x[0]] = 'X'
    #             elif x[1] == y[1]:
    #                 if x[0] > y[0]:
    #                     for i in range(y[0] + 1, x[0]):
    #                         if (i, x[1]) not in X_positions:
    #                             X_positions.append((i, x[1]))
    #                         grid[x[1]][i] = 'X'
    #                 else:
    #                     for i in range(x[0] + 1, y[0]):
    #                         if (i, x[1]) not in X_positions:
    #                             X_positions.append((i, x[1]))
    #                         grid[x[1]][i] = 'X'


    X_positions = []

    for x in range(len(positions) - 1):
        if positions[x][0] == positions[x + 1][0]:
            if positions[x][1] < positions[x + 1][1]:
                for y in range(positions[x][1] + 1, positions[x + 1][1]):
                    X_positions.append((positions[x][0], y))
                    #grid[y][positions[x][0]] = 'X'
            else:
                for y in range(positions[x + 1][1] + 1, positions[x][1]):
                    X_positions.append((positions[x][0], y))
                    #grid[y][positions[x][0]] = 'X'
        elif positions[x][1] == positions[x + 1][1]:
                if positions[x][0] < positions[x + 1][0]:
                    for y in range(positions[x][0] + 1, positions[x + 1][0]):
                        X_positions.append((y, positions[x][1]))
                        #grid[positions[x][1]][y] = 'X'
                else:
                    for y in range(positions[x + 1][0] + 1, positions[x][0]):
                        X_positions.append((y, positions[x][1]))
                        #grid[positions[x][1]][y] = 'X'
    

    ## ADD LAST TWO IF THERE IS A CONNECTION!

    last = positions[-1]
    first = positions[0]

    if last[0] == first[0]:
        if last[1] < first[1]:
            for y in range(last[1] + 1, first[1]):
                X_positions.append((last[0], y))
                #grid[y][last[0]] = 'X'
        else:
            for y in range(first[1] + 1, last[1]):
                X_positions.append((last[0], y))
                #grid[y][last[0]] = 'X'
    
    elif last[1] == first[1]:
            if last[0] < first[0]:
                for y in range(last[0] + 1, first[0]):
                    X_positions.append((y, last[1]))
                    #grid[last[1]][y] = 'X'
            else:
                for y in range(first[0] + 1, last[0]):
                    X_positions.append((y, last[1]))
                    #grid[last[1]][y] = 'X'

    X_positions += positions
    X_positions = sorted(X_positions, key=lambda xy: (xy[1], xy[0]))
    #print(X_positions)
    X_positions = set(X_positions)

    row_repr = {}
    for x in X_positions:
        if x[1] not in row_repr.keys():
            row_repr[x[1]] = [x]
        else:
            row_repr[x[1]].append(x)

    column_rep = {}
    for x in X_positions:
        if x[0] not in column_rep.keys():
            column_rep[x[0]] = [x]
        else:
            column_rep[x[0]].append(x)


    #print(row_repr)
    # CHECK IF THERE ARE X's OR #'s above/below and if the # is on the left check if there are X's on the right etc.!

    def calculate_area(x, y):
        ''' 
        Calculates rectangular area of two positions x, y
        Returns: Area as an integer
        '''
        return abs(x[0] - y[0] + 1) * abs((x[1] - y[1]) + 1)
    
    def check_corner_right(corner, row_repr=row_repr, column_rep=column_rep, top=False):
        # If they are at the same level they need to be connected
        column, row = corner
        found = 0
        for x in row_repr[row]:
            if x[0] >= column:
                found += 1
                break
        if top:
            for x in column_rep[column]:
                if x[1] <= row:
                    found += 1
                    break
        else:
            for x in column_rep[column]:
                if x[1] >= row:
                    found += 1
                    break

        if found == 2:
            return True
           
        return False
    
    def check_corner_left(corner, row_repr=row_repr, column_rep=column_rep, top=False):
        # If they are at the same level they need to be connected
        column, row = corner
        found = 0
        for x in row_repr[row]:
            if x[0] <= column:
                found += 1
                break
        if top:
            for x in column_rep[column]:
                if x[1] <= row:
                    found += 1
                    break
        else:
            for x in column_rep[column]:
                if x[1] >= row:
                    found += 1
                    break
        if found == 2:
            return True
        return False
    # print(X_positions)

    # Corners (#1 column, #2 row), (#2column, #1 row)


    max_area = 0
    for x in range(len(positions)):
        for y in range(len(positions)):
            if positions[x] != positions[y]:
                # If they are at the same level they need to be connected
                if positions[x][0] == positions[y][0] or positions[x][1] == positions[y][1]:
                    curr_area = calculate_area(positions[x], positions[y])
                    if max_area < curr_area:
                        max_area = curr_area
                    continue
                # Else Check the boundaries
                corner_right = [0, 0]
                corner_left = [0, 0]
                corner_left[0] = min(positions[x][0], positions[y][0])
                corner_right[0] = max(positions[x][0], positions[y][0])
                corner_left[1] = min(positions[x][1], positions[y][1]) ### left TOP
                corner_right[1] = max(positions[x][1], positions[y][1]) ### right bottom
                left_top = True
                right_top = False
                if tuple(corner_right) == positions[x] or tuple(corner_right) == positions[y]:
                    #Swap
                    corner_left[1] = max(positions[x][1], positions[y][1]) ### left bottom
                    corner_right[1] = min(positions[x][1], positions[y][1]) ### right top
                    left_top = False
                    right_top = True
                #print(positions[x], positions[y], corner_right, corner_left)
                # Corners are X's
                if tuple(corner_right) in X_positions and tuple(corner_left) in X_positions:
                    curr_area = calculate_area(positions[x], positions[y])
                    if max_area < curr_area:
                        max_area = curr_area
                    continue
                if check_corner_right(corner_right, top=right_top) == True and check_corner_left(corner_left, top=left_top) == True:
                    curr_area = calculate_area(positions[x], positions[y])
                    if max_area < curr_area:
                        max_area = curr_area
    print(max_area)