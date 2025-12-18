
def count_distinct_paths(graph, start_position, end_position):
    visited = set()
    distinct_paths = 0
    stack = [start_position]
    while stack:
        current_node = stack.pop()
        if current_node == end_position:
            distinct_paths += 1
        for neighbour in graph[current_node]:
            stack.append(neighbour)
            if neighbour not in visited:
                visited.add(neighbour)
    return distinct_paths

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
    print(count_distinct_paths(device_output, 'you', 'out'))
