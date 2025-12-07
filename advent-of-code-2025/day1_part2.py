
with open("pass.txt", 'r') as f:
    curr = 50
    zero_count = 0
    for line in f:
        number = int(line[1:])
        rotation = line[0]
        print(rotation, number, curr, zero_count)
        if rotation == 'L':
            zero_count += ((100 - curr) + number) // 100
            if curr - number >= 0:
                curr -= number
            else:
                if curr == 0:
                    zero_count -= 1
                curr = (curr - number) % 100
        else:
            zero_count += (curr + number) // 100
            if curr + number <= 99:
                curr += number
            else:
                curr = (curr + number) % 100
        
print(zero_count)
