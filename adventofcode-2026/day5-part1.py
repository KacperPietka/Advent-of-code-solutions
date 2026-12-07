# [9] [*9] [/2] [1->9] [oct] [bksp]

# 0: (no buttons pushed)
# 1: [9][oct][bksp]
# 2: [9][/2][/2]
# 4: [9][/2]
# 5: [9][oct][/2]
# 8: [9][*9][bksp]
# 9: [9]
# 11: [9][oct]
# 13: [9][oct][oct]
# 36: [9][/2][*9]
# 40: [9][*9][/2]
# 49: [9][9][/2]
# 81: [9][*9]
# 89: [9][*9][1->9]
# 99: [9][9]
# 119: [9][oct][9]
# 121: [9][*9][oct]
# 143: [9][9][oct]
# 729: [9][*9][*9]
# 819: [9][*9][9]
# 891: [9][9][*9]
# 999: [9][9][9]


# [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
# [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
# [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
# [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
# [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

combinations = {} #number: current_combination

# at most 3 buttons!

def calculate_combination(combination: list) -> int:

    value = "0"

    if len(combination) == 0:
        combinations[0] = []
        return
    
    for button in combination:
        button = str(button).strip("[]") 

        # [A] append to the value
        if len(button) == 1:
            if value == "0":
                value = button
            else:
                value += button

        # [*A] multiply the value by A
        elif button[0] == "*":
            value = str(int(value) * int(button[1]))

        # [/A] divides the value (rounded down)
        elif button[0] == "/":
            value = str(int(value) // int(button[1]))
        
        # [A-->B] replaces every A with B
        elif button[1] == "-":
            value = value.replace(button[0], button[3])

        # [oct] change to octal representation
        elif button[0] == "o":
            value = str(oct(int(value)))[2:]

        elif button[0] == "b":
            if len(value) == 1:
                value = "0"
            else:
                value = value[:len(value) - 1]

    if int(value) not in combinations:
        combinations[int(value)] = combination
    return

def every_possible_combination(available_buttons: list, current_combination: list) -> list:

    if len(current_combination) == 3:
        return

    current_combination = current_combination.copy()

    for button in available_buttons:

        current_combination.append(button)
        calculate_combination(current_combination.copy())
        every_possible_combination(available_buttons, current_combination)
        current_combination.pop()


        
    return
        



with open("day5-test-input.txt", "r") as file:
    input = file.readline().strip()
    input = input.split(" ")


# input = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")

every_possible_combination(input, [])


combinations = dict(sorted(combinations.items(), key=lambda x: x[0]))

for x in combinations:
    print(x, combinations[x])
print(sum(combinations))