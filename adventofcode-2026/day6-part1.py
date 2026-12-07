# 7-8,16,18
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3,7,25
# 10-2,11,13
# 11-14
# 13-14,5,16
# 14-17
# 16-17,19
# 24-3,25,27
# 25-8,18,26
# 18-19,21
# 19-16,20,22
# 20-17,23
# 27-26
# 26-21
# 21-22
# 22-23
# 4--9--2--10--11
# |  |  |   |  | 
# 1--6--5--13--14
# |  |  |   |  |
# 3--8--7--16--17
# |  |  |   |  |
# 24--25--18--19--20
# |  |  |   |  | 
# 27--26--21--22--23

from collections import defaultdict, deque
import math
graph = defaultdict(set) #light: [connected lights]



def remove_graphs(graph):
    # remove the borders until len(graph) == 9 (because then we can eaasily take the middle value)r

    removed_lights = 0

    graph = dict(sorted(graph.items(), key=lambda x: len(x[1])))
    
    while len(graph) - removed_lights != 9:
        removed = set()
        for light in graph:
            if len(graph[light]) < 4 and len(graph[light]) > 0:
                graph[light] = set()
                removed_lights += 1
                removed.add(light)
        for n in graph:
            if len(graph[n]) < 1:
                continue
            for x in removed:
                if x in graph[n]:
                    graph[n].discard(x)

        graph = dict(sorted(graph.items(), key=lambda x: len(x[1])))

    return sorted(graph.items(), key=lambda x: len(x[1]), reverse=True)[0][0]

    

with open("day6-test-input.txt", "r") as file:
    for line in file.readlines():
        connections = line.strip().replace("-", ",")
        connections = connections.split(",")
        for light in connections[1:]:
            graph[light].add(connections[0])
            graph[connections[0]].add(light)


middle_id = remove_graphs(graph)

print(middle_id)