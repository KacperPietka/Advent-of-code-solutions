def check_fresh(id, ranges):
    id = int(id)
    for left, right in ranges:
        if id >= left and id <= right:
            return True
    return False


with open("input.txt", 'r') as file:
    lines = [line.strip() for line in file.readlines()]
    ranges = []
    ids = []
    white_space = False
    i = 0
    count_fresh = 0
    while i < len(lines):
        if lines[i] == '':
            white_space = True
            i += 1
            continue
        if white_space is False: 
            ranges.append(tuple(int(x) for x in lines[i].split('-')))
        else:
            ids.append (lines[i])
        i += 1
    for id in ids:
        if check_fresh(id, ranges):
            count_fresh += 1
    print(count_fresh)