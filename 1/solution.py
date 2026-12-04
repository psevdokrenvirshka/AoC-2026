from collections import Counter
from math import prod

# create a Counter object based on input
with open('./1/input.txt',) as f:
    component_counts = Counter(line.strip() for line in f)

# extract the top and bottom 3 most common components
top3 = [int(key) for key, _ in component_counts.most_common(3)]
bot3 = [int(key) for key, _ in component_counts.most_common()[:-4:-1]]

# calculate the products
top_total = prod(top3)
bot_total = prod(bot3)

print(f'Part 1 solution: {top_total}')
print(f'Part 2 solution: {bot_total}')