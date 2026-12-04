from collections import Counter
from math import prod

# read components into a list and create a counter object
components = []
with open('./1/input.txt',) as f:
    for component in f:
        components.append(component.strip())
component_counts = Counter(components)

# extract the top and bottom 3 most common components
top3 = [int(key) for key, _ in component_counts.most_common(3)]
bot3 = [int(key) for key, _ in component_counts.most_common()[:-4:-1]]

# calculate the products
top_total = prod(top3)
bot_total = prod(bot3)

print(f'Part 1 solution: {top_total}')
print(f'Part 2 solution: {bot_total}')