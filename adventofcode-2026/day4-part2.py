
# rgbrgbrgbr - 3
# ?rv - 2
# o??v???y - 5

# we want to calcualte minimum instructions per barcode
# ? = any character
# we can add characters to the end

# for loop each character: start with 1 and check if it satisfies it. Then move to two, three etc. 
# if it's ? then we only use characters in a line
def calculate_barcode_instructions(barcode: str) -> int:

    unique_chars = set(barcode)
    unique_chars.discard("?")

    if len(unique_chars) == 1 or len(unique_chars) == 0:
        return 1

    r = len(unique_chars)

    barcode = list(barcode)

    while r < len(barcode):
        current_instruction = barcode[:r]

        intruction_pointer = 0
        minimum_instruction = True

        temp_barcode = barcode.copy()
        
        for i in range(len(temp_barcode[r:])):
            if temp_barcode[i + r] == "?" and current_instruction[intruction_pointer] != "?":
                temp_barcode[i + r] = current_instruction[intruction_pointer]
            elif current_instruction[intruction_pointer] == "?" and temp_barcode[i + r] != "?":
                current_instruction[intruction_pointer] = temp_barcode[i + r]

            if temp_barcode[i + r] != current_instruction[intruction_pointer]:
                minimum_instruction = False
                break
            else:
                if intruction_pointer == r - 1:
                    intruction_pointer = 0
                else:
                    intruction_pointer += 1
        if minimum_instruction:
            return r
        r += 1

    return r

with open("day4-test-input.txt", "r") as file:
    sum = 0
    string = ""
    for line in file.readlines():
        line = line.strip()
        string += line

    sum = calculate_barcode_instructions(string)

print(sum)



