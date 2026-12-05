"""
Solution for day 1 of Advent of Code 2026
Total: 0.1312s across 100 runs | Average per run: 1.312140ms
"""

from collections import Counter
from math import prod
from pathlib import Path

INPUT_PATH = Path("./1/input.txt")


def main():

    # create a Counter object based on input
    with open(INPUT_PATH) as f:
        component_counts = Counter(line.strip() for line in f)

    # extract the top and bottom 3 most common components
    top3 = [int(key) for key, _ in component_counts.most_common(3)]
    bot3 = [int(key) for key, _ in component_counts.most_common()[:-4:-1]]

    # calculate the products
    top_total = prod(top3)
    bot_total = prod(bot3)

    print(f"Part 1 solution: {top_total}")
    print(f"Part 2 solution: {bot_total}")


if __name__ == "__main__":
    main()
