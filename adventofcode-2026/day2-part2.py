def total_distance(input):
    robot_map = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6} # color: index
    answer = 0
    current_position = 1
    for color in input:
        next_position = robot_map[color]
        if next_position > current_position:
            answer += next_position - current_position
            current_position = next_position
        elif next_position == current_position:
            answer += 6
        else:
            answer += 6 - current_position + next_position
            current_position = next_position
    return answer

def rearenge_input(input_file):
    with open(input_file, "r") as file:
        for line in file.readlines():
            line = line.strip()

            rearenged_string = ""
            counter = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0} # color: count (inversed)
            for color in line:
                counter[color] += 1

    for color in counter:
        rearenged_string += color * counter[color]
        
    return rearenged_string

new_string = rearenge_input("day2-test-input.txt")
print(total_distance(new_string))