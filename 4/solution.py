from itertools import zip_longest

# read input
barcodes = []
with open('./4/input.txt') as f:
    for line in f.readlines():
        barcodes.append(line.strip())

# return True if all segments have the same value or '?' in the same positions, False otherwise
def equal_segments(segments:list[str]):
    return all(len(set(position) - {'?'}) <= 1 for position in zip_longest(*segments, fillvalue='?'))

# return the minimum number of instructions needed to print a barcode
def min_code_per_barcode(barcode:str):
    for len_segment in range(1,len(barcode)):
        segments = (barcode[i:i+len_segment] for i in range(0, len(barcode), len_segment))
        if equal_segments(segments):
            return len_segment
    return len(barcode)

code_lengths = map(min_code_per_barcode, barcodes)

new_barcode = ''.join(barcodes)
code_length_new_barcode = min_code_per_barcode(new_barcode)

print(f'Part 1 solution: {sum(code_lengths)}')
print(f'Part 2 solution: {code_length_new_barcode}')