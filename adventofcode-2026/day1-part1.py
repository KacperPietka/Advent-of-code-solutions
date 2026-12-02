from collections import defaultdict

counts = defaultdict(int)

with open("day1-test-input.txt", "r") as file:

    for id in file.readlines():
        id = int(id.strip())
        counts[id] += 1


counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

answer = 1

for id, count in counts[:3]:
    answer *= id

print(answer)