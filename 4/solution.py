from itertools import combinations

# read input
barcodes = []
with open('./4/input.txt') as f:
    for line in f.readlines():
        barcodes.append(line.strip())

# return True if two strings can be printed with the same instructions, False otherwise
def equal_substrings(str1:str, str2:str):
    for ch1, ch2 in zip(str1,str2):
        if not (ch1 == '?' or ch2 == '?' or ch1 == ch2):
            return False
    return True

# pad the barcode with '?' if needed and split it into segments of equal length
def split_barcode(barcode:str, len_segment:int):
    if len(barcode) % len_segment != 0:
        barcode = barcode + '?'*(len_segment - (len(barcode) % len_segment))
    segments = [barcode[i:i+len_segment] for i in range(0, len(barcode), len_segment)]
    return segments

# return the minimum number of instructions needed to print a barcode
def min_code_per_barcode(barcode:str):
    for len_segment in range(1,len(barcode)):
        segments = split_barcode(barcode,len_segment)
        for str1, str2 in combinations(segments,2):
            if not equal_substrings(str1,str2):
                break
        else:
            return len_segment
    return len(barcode)

code_lengths = map(min_code_per_barcode, barcodes)

new_barcode = ''.join(barcodes)
code_length_new_barcode = min_code_per_barcode(new_barcode)

print(f'Part 1 solution: {sum(code_lengths)}')
print(f'Part 2 solution: {code_length_new_barcode}')