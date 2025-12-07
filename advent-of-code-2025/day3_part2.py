with open("input.txt", 'r') as file:
    joltage_sum = 0
    for bank in file:
        bank = list(bank.strip())
        # Change to numbers
        bank = [int(x) for x in bank]
        number = ""
        num_len = 12
        right = len(bank) - num_len + 1
        left = 0
        while right <= len(bank):
            current_bank = bank[left:right]
            curr = max(current_bank)
            ## Find the postion
            for x in range(left, right):
                if bank[x] == curr:
                    left = x + 1
                    break
                
            right += 1
            number += str(curr)
        print(number)
        joltage_sum += int(number)
    print(joltage_sum)
