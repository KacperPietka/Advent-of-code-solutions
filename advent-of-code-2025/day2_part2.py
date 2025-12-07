def check_sequence(number):
    for x in range(1, len(number)):
        curr_seq = number[:x]
        for i in range(2, len(number) + 1):
            if len(curr_seq * i) > len(number):
                break
            if curr_seq * i == number:
                return True
    return False



with open("pass.txt", 'r') as f:
    lines = f.readlines()
    ranges = lines[0].split(',')
    ids_sum = 0
    for i in ranges:
        left_range = int(i.split('-')[0])
        right_range = int(i.split('-')[1])
        for number in range(left_range, right_range + 1):
            if check_sequence(str(number)):
                ids_sum += number


    print(ids_sum)

        