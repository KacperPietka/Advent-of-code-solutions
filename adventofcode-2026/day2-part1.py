# roygbv
# roygbv #roygbv
# vbgyor

# {r: 1, o: 1, }...
# robot cannot go more than 6 steps  
# distance
# vbgyor = distance 30
# initial pisiton = "r"
# if an index is > current index: simply substract and add the number of steps
# if index == current index: 6 steps
# if an index is < current index (this means we need to travel to the next word) 6 - current index + index

with open("day2-test-input.txt") as file:
    for line in file.readlines():
        line = line.strip()
        robot_map = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6} # color: index
        answer = 0
        current_position = 1
        for color in line:
            next_position = robot_map[color]
            if next_position > current_position:
                answer += next_position - current_position
                current_position = next_position
            elif next_position == current_position:
                answer += 6
            else:
                answer += 6 - current_position + next_position
                current_position = next_position

print(answer)
        
