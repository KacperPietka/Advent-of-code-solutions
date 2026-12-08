# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B


# 3 instructions
# from (can be -0, +0) watch out!
# at
# between


instructions = {} # point: [intrsuction, optionally (coordinates), letter/s]
coordinates = {} #points: (coordinates)


def find_shovel():

    stack = ['SHOVEL']

    while stack:

        cur = stack[-1]
        if cur in coordinates:
            stack.pop()

        # check instruction
        if instructions[cur][0] == "at":
            coordinates[cur] = instructions[cur][1]

        elif instructions[cur][0] == "from":
            if instructions[cur][-1] not in instructions:
                continue
            if instructions[cur][-1] not in coordinates:
                stack.append(instructions[cur][-1])
            else:
                coordinates[cur] = (int(instructions[cur][1][0]) + int(coordinates[instructions[cur][-1]][0]), int(instructions[cur][1][1]) + int(coordinates[instructions[cur][-1]][1]))
        else:
            c1, c2 = instructions[cur][-1]

            if c1 in coordinates and c2 in coordinates:
                coordinates[cur] = ((int(coordinates[c1][0]) + int(coordinates[c2][0])) // 2, (int(coordinates[c1][1]) + int(coordinates[c2][1])) // 2)
            if c1 not in coordinates:
                stack.append(c1)
            if c2 not in coordinates:
                stack.append(c2)

    return coordinates['SHOVEL']



with open("inputs/day7-test-input.txt", "r") as file:
    for line in file.readlines():
        line = line.strip().replace("is", "")
        line = line.split(" ")

        # coordinates (from)
        if line[2][0] == "-" or line[2][0] == "+":
            instructions[line[0]] = [line[-2], tuple(line[2].split(",")), line[-1]]

        # at (no letters)
        if line[2][0] == "a":
            instructions[line[0]] = [line[2], tuple(line[-1].split(","))]

        # between
        if line[2][0] == "b":
           instructions[line[0]] = [line[2], tuple(), (line[-1], line[-3])]

print(find_shovel())     
print(coordinates)