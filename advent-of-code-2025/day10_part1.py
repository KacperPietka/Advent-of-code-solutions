def build_goal_indicator(current_indicator, goal_indicator, depth, schematics, max_depth, previously_clicked, current_minimum):
    # Base case
    if depth >= current_minimum or max_depth == depth:
        return current_minimum
    # print(current_indicator)
    if goal_indicator == current_indicator:
        if depth < current_minimum:
            current_minimum = depth
        return current_minimum

    # Build the indicator
    best = current_minimum
    for schema in schematics:
        current_indicator_copy = current_indicator.copy()
        if schema == previously_clicked:
            continue
        previously_clicked = schema
        for index in schema:
            index = int(index)
            if index in current_indicator_copy:
                current_indicator_copy.discard(index)
            else:
                current_indicator_copy.add(index)
        candidate = build_goal_indicator(current_indicator_copy, goal_indicator, depth + 1, schematics, max_depth, previously_clicked, best)
        best = min(candidate, current_minimum)
    return best

with open("pass.txt", 'r') as f:
    indicator_lights = []
    schematics = []
    joltage_requirements = []
    for line in f:
        indicator_lights.append(list(line.strip().split()[0].strip('[]')))
        schematics.append([tuple(x.strip('()').split(',')) for x in line.strip().split()[1:-1]])
        joltage_requirements.append(set(line.strip().split()[-1].strip('{}').split(',')))
    # print(indicator_lights)
    # print(schematics)
    # print(joltage_requirements)

    i = 0
    answer = 0
    while i < len(indicator_lights):
        print(i)
        goal_indicator = set()
        for x in range(len(indicator_lights[i])):
            if indicator_lights[i][x] == '#':
                goal_indicator.add(x)

        current_schematics = schematics[i]

        # Build goal indicator where all are of
        current_indicator = set()
        max_depth = len(current_schematics)

        # Group the indicators together
        current_minimum = max_depth
        current_minimum = build_goal_indicator(current_indicator, goal_indicator, 0, current_schematics, max_depth, None, current_minimum)
        answer += current_minimum
        i += 1
    print(answer)