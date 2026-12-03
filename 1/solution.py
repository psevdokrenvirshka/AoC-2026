from math import prod

# initialize components dict, then for each time a component is read from the input, increment its value in the dict
components = {}
with open('./1/input.txt',) as f:
    for component in f:
        component = component.strip()
        val = components.get(component)
        if val is None:
            components.update({component:1})
        else:
            components.update({component:val+1})

# sort key:value pairs in ascending order of the values
pairs = sorted(components.items(),key= lambda x:x[1])

# extract the keys from the top and bottom three pairs
top3 = map(lambda x: int(x[0]), pairs[-3:])
bot3 = map(lambda x: int(x[0]), pairs[:3])

# calculate the products
top_total = prod(top3)
bot_total = prod(bot3)

print(f'Part 1 solution: {top_total}')
print(f'Part 2 solution: {bot_total}')


