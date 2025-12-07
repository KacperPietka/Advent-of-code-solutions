def ids_add_rec(curr_left, curr_right, visited_ids, add_new_ranges):

    skip = False
    for s in visited_ids:
        if curr_left >= s[0] and curr_right <= s[1]:
            skip = True
            break
    if skip:
        return add_new_ranges
    
    is_new = True
    for left, right in visited_ids:
        if curr_left > right or curr_right < left:
            continue
        else:
            is_new = False
            break

    if is_new:
        add_new_ranges.add((curr_left, curr_right))

    for left, right in visited_ids:
        if  curr_left >= left and curr_right >= right and curr_left <= right:
            ids_add_rec(right + 1, curr_right, visited_ids, add_new_ranges)
        elif curr_left <= left and curr_right >= right:
            ids_add_rec(curr_left, left - 1, visited_ids, add_new_ranges)
            ids_add_rec(right + 1, curr_right, visited_ids, add_new_ranges)
        elif curr_left <= left and curr_right <= right and curr_right >= left:
            ids_add_rec(curr_left, left - 1, visited_ids, add_new_ranges)
        
    return add_new_ranges



with open("input.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]
    ranges = []
    white_space = False
    i = 0
    answer = 0
    while i < len(lines):
        if lines[i] == '':
            white_space = True
            i += 1
            continue
        if white_space is False: 
            ranges.append(tuple(int(x) for x in lines[i].split('-')))
        i += 1
    visited_ids = set()
    for curr_left, curr_right in ranges:
        print(curr_left, curr_right)
        new_ranges = ids_add_rec(curr_left, curr_right, visited_ids, set())
        for y in new_ranges:
            answer += y[1] - y[0] + 1
            visited_ids.add(y)
        print(visited_ids)
    print(answer)


