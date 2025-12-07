def split_rec(grid, position_tachyom, sum_of_splits):


    if position_tachyom[0] >= len(grid) - 1:
        return sum_of_splits, grid

    grid = grid.copy()
    #print(grid)
    #print(sum_of_splits)
    #print(grid[position_tachyom[0] + 1][position_tachyom[1] + 0])
    if grid[position_tachyom[0] + 1][position_tachyom[1] + 0] == '.':
        grid[position_tachyom[0] + 1][position_tachyom[1] + 0] = '|'
        split_rec(grid, [position_tachyom[0] + 1,position_tachyom[1] + 0], sum_of_splits)
    elif grid[position_tachyom[0] + 1][position_tachyom[1] + 0] == '^':
        # Move left
        split_rec(grid, [position_tachyom[0], position_tachyom[1] - 1], sum_of_splits)
        # Move right
        split_rec(grid, [position_tachyom[0], position_tachyom[1] + 1], sum_of_splits)

    return sum_of_splits, grid

def graph_representation(grid, start):
    graph = {} ## Graph of format {(position): [(position1), (position2), (position3), etc.]}

    for x in range(len(grid)):
        for y in range(len(grid[x])):
            if grid[x][y] == '|' or grid[x][y] == 'S':
                current_position = (x, y)
                graph[current_position] = []
                if x != len(grid) - 1:
                    if grid[x + 1][y] == '|':
                        graph[current_position].append((x + 1, y))
                    elif grid[x + 1][y] == '^':
                        graph[current_position].append((x + 1, y - 1))
                        graph[current_position].append((x + 1, y + 1))
    return graph


# Works but it's too slow! (NEED TO USE TOPOLOGICAL SORT)
# def count_distinct_paths(graph, start_position, end_position):
#     visited = set()
#     distinct_paths = 0
#     stack = [start_position]
#     while stack:
#         current_node = stack.pop()
#         if current_node == end_position:
#             distinct_paths += 1
#         for neighbour in graph[current_node]:
#             stack.append(neighbour)
#             if neighbour not in visited:
#                 visited.add(neighbour)
#     return distinct_paths




with open("pass.txt", 'r') as f:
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
    
    graph = graph_representation(grid, tuple(current_position))
    # Count distinct paths for each endpoint!
    endpoints = []
    for position in graph.keys():
        if position[0] == len(grid) - 1:
            endpoints.append(position)
    result = 0
    for end in endpoints:
        result += count_distinct_paths(graph, tuple(current_position), end)
    print(result)

    
