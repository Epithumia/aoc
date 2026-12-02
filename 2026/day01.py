from collections import Counter

with open("2026/input/day01") as f:
    count = [c[0] for c in Counter(int(x) for x in f).most_common()]

print("Part 1:", count[0] * count[1] * count[2])
print("Part 2:", count[-1] * count[-2] * count[-3])

# Version sans Counter :

# from collections import defaultdict

# with open("2026/input/day01") as f:
#     lines = f.readlines()

# freq = defaultdict(int)
# for i in [int(line.strip()) for line in lines]:
#     freq[i] += 1

# sorted_data = [x[0] for x in sorted(freq.items(), key=lambda x: x[1])]

# print("Part 1:", sorted_data[-1] * sorted_data[-2] * sorted_data[-3])
# print("Part 2:", sorted_data[0] * sorted_data[1] * sorted_data[2])
