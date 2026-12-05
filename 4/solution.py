"""
Solution for day 4 of Advent of Code 2026
Total: 12.1243s across 100 runs | Average per run: 121.242680ms
"""

from itertools import zip_longest
from pathlib import Path

INPUT_PATH = Path("./4/input.txt")


def equal_segments(segments: list[str]):
    """Check if all segments can be printed with the same instructions"""

    return all(
        len(set(position) - {"?"}) <= 1
        for position in zip_longest(*segments, fillvalue="?")
    )


def min_code_per_barcode(barcode: str):
    """Calculate the minimum number of instructions needed to print a barcode"""

    for len_segment in range(1, len(barcode)):
        segments = (
            barcode[i : i + len_segment] for i in range(0, len(barcode), len_segment)
        )
        if equal_segments(segments):
            return len_segment
    return len(barcode)


def main():

    barcodes = []
    with open(INPUT_PATH) as f:
        for line in f:
            barcodes.append(line.strip())

    code_lengths = map(min_code_per_barcode, barcodes)

    new_barcode = "".join(barcodes)
    code_length_new_barcode = min_code_per_barcode(new_barcode)

    print(f"Part 1 solution: {sum(code_lengths)}")
    print(f"Part 2 solution: {code_length_new_barcode}")


if __name__ == "__main__":
    main()
