import sys
def calculate_distance(x, y):
    return ((x[0] - y[0])**2 + (x[1] - y[1])**2 + (x[2] - y[2])**2)**0.5 

with open("input.txt", 'r') as f:
    coordinates = []
    for line in f:
        coordinates.append(tuple(int(x) for x in line.strip().split(',')))
    
    #print(coordinates)

    # Calculate distance between each point and take the minimum distance
    distances = {} ##Each in a Point: (Point, distance)
    for x in coordinates:
        min_distance = float('inf')
        min_point = None
        for y in coordinates:
            if x != y:
                curr_distance = calculate_distance(x, y)
                distances[curr_distance] = (x, y)
    #print(distances)
    # Order the distances in increasing order
    minimum_distances_sorted = {k: v for k, v in sorted(distances.items())}
    #print(minimum_distances_sorted)
    current_circuts = []
    first_n_distances = list(minimum_distances_sorted.keys())
    #print(minimum_distances_sorted)
    all_connected = 0
    merged = False
    #458.360120429341
    for distance in first_n_distances:
        x, y = minimum_distances_sorted[distance]
        found = False
        x_bracket = -1
        y_bracket = -1
        for i in range(len(current_circuts)):
            if x in current_circuts[i]:
                x_bracket = i
            if y in current_circuts[i]:
                y_bracket = i
        if y_bracket == x_bracket and x_bracket == -1 and y_bracket == -1:
            current_circuts.append([x, y])
            continue
        if x_bracket != -1 and y_bracket == -1:
            current_circuts[x_bracket].append(y)
        elif y_bracket != -1 and x_bracket == -1:
            current_circuts[y_bracket].append(x)
        elif y_bracket != x_bracket and y_bracket != -1 and x_bracket != -1:
            # Merge the brackets
            current_circuts[x_bracket] += current_circuts[y_bracket]
            current_circuts[y_bracket] = []
            number_of_lists = 0
        for s in current_circuts:
            if len(s) > 0 and len(s) == len(coordinates):
                all_connected = x[0]*y[0]
                print(all_connected)
                sys.exit(-1)

