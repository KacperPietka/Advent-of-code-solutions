with open("input.txt", 'r') as file:
    joltage_sum = 0
    for bank in file:
        bank = bank.strip()
        best_joltage = 0
        for x in range(len(bank)):
            for y in range(x + 1, len(bank)):
                curr_joltage = int(bank[x] + bank[y])
                if curr_joltage > best_joltage:
                    best_joltage = curr_joltage
        joltage_sum += best_joltage
    print(joltage_sum)
