from collections import deque

# TOO SLOW BUT WORKS!
# def count_distinct_paths(graph, start_position, end_position):
#     visited = set()
#     distinct_paths = 0
#     stack = [start_position]
#     splits = []
#     found = False
#     current_path = []
#     while stack:
#         if found and len(splits) > 0 and splits[-1] in current_path:
#             curr_split_index = current_path.index(splits[-1]) 
#             splits.pop()
#             current_path = current_path[0:curr_split_index + 1]
#             found = False
#         elif found:
#             current_path = [start_position]
#             found = False
#         current_node = stack.pop()
#         current_path.append(current_node)
#         if current_node == end_position:
#             if 'fft' in current_path and 'dac' in current_path:
#                 distinct_paths += 1
#                 if len(splits) > 0:
#                     splits.pop()
#                     found = True
#             else:
#                 if len(splits) > 0:
#                     splits.pop()
#                     found = True
#         for neighbour in graph[current_node]:
#             if len(graph[current_node]) > 1:
#                 splits.append(current_node)
#             stack.append(neighbour)
#             if neighbour not in visited:
#                 visited.add(neighbour)
#     return distinct_paths


def count_distinct_paths(graph, start_position, end_position):
    q = deque()
    # Count incomming edges for each node
    indegree = {}
    
    #print(graph.values())
    for connections in graph.values():
        for connection in connections:

            if connection in indegree.keys():
                indegree[connection] += 1
            else:
                indegree[connection] = 1
    #print(indegree)


    for i in graph.keys():
        if i not in indegree.keys():
            q.append(i)
    topological_order = []
    while q:
        node = q.popleft()
        topological_order.append(node)

        for neighbour in graph[node]:
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                q.append(neighbour)
    
    dp = {node: [0, 0, 0, 0] for node in graph}

    
    dp[start_position][0] = 1

    # State	Meaning
    # 0	seen neither
    # 1	seen fft
    # 2	seen dac
    # 3	seen both


    

    # Traverse in topological order
    for node in topological_order:
        for state in range(4):
            count = dp[node][state]
            for neighbour in graph[node]:
                new_state = state
                if neighbour == 'fft':
                    new_state |= 1   # add fft
                if neighbour == 'dac':
                    new_state |= 2   # add dac


                dp[neighbour][new_state] += count
                



    return dp[end_position][3]

with open('input.txt', 'r') as f:
    device_output = {}
    for line in f:
        device = line.strip().split(":")[0]
        output = line.strip().split(":")[-1].split()
        if device not in device_output.keys():
            device_output[device] = output
        else:
            device_output[device].append(output)
    device_output['out'] = []
    #print(device_output)
    print(count_distinct_paths(device_output, 'svr', 'out'))
