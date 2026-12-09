# Seed: abcde
# Password start: 60
# Password length: 8

# answer = dceacbed
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc


def get_password(seed, length, start):
    step = 1
    while len(seed) < start + length:
        addition = seed[step - 1:step*2 - 1]

        seed += addition[::-1]
        step += 1

    return seed[start - 1: start + length - 1]



with open("inputs/day-8-test-input.txt", "r") as file:
    seed = file.readline().strip().split(":")[1][1:]
    password_start = int(file.readline().strip().split(":")[1])
    password_length = int(file.readline().strip().split(":")[1])

print(get_password(seed, password_length, password_start))

# print(seed)
# print(password_length)
# print(password_start)
