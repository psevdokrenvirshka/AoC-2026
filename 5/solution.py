"""
Solution for day 5 of Advent of Code 2026
Total: 3.7736s across 100 runs | Average per run: 37.735926ms
"""

from pathlib import Path
from re import fullmatch

INPUT_PATH = Path("./5/input.txt")


def reachable_up_to_three_buttons(buttons: list):
    """Find all numbers reachable with up to three button presses starting at zero"""

    reached = {0: 0}
    stack = [(0, 0)]

    while stack:
        n, n_presses = stack.pop()
        if n_presses > 2:  # already 3 or more button presses, ignore
            continue
        for button in buttons:
            val = button(n)
            if (
                not val in reached or reached.get(val) > n_presses + 1
            ):  # if val was not reached or can be reached with fewer presses than before, explore it again
                reached.update({(val, n_presses + 1)})
                stack.append((val, n_presses + 1))

    return reached.keys()


def reachable_up_to_four_digits(buttons: list):
    """Find all numbers up to four digits reachable with a finite number of clicks starting at zero"""

    explored = {0}
    queue = [0]

    while queue:
        n = queue.pop()
        for button in buttons:
            val = button(n)
            if val <= 9999 and not val in explored:
                explored.add(val)
                queue.append(val)

    return explored


def main():

    buttons = []

    with open(INPUT_PATH) as f:
        for button in f.readline().strip().split():
            match button:
                case _ if m := fullmatch(r"\[(\d+)\]", button):  # [A]
                    (arg,) = m.groups()
                    func = lambda n, arg=arg: 10 * n + int(arg)
                    buttons.append(func)
                case _ if m := fullmatch(r"\[\*(\d+)\]", button):  # [*A]
                    (arg,) = m.groups()
                    func = lambda n, arg=arg: n * int(arg)
                    buttons.append(func)
                case _ if m := fullmatch(r"\[\/(\d+)\]", button):  # [/A]
                    (arg,) = m.groups()
                    func = lambda n, arg=arg: n // int(arg)
                    buttons.append(func)
                case _ if m := fullmatch(r"\[(\d+)->(\d+)\]", button):  # [A->B]
                    arg1, arg2 = m.groups()
                    func = lambda n, arg1=arg1, arg2=arg2: int(
                        str(n).replace(arg1, arg2)
                    )
                    buttons.append(func)
                case _ if fullmatch(r"\[oct\]", button):  # [oct]
                    func = lambda n: int(oct(n)[2:])
                    buttons.append(func)
                case _ if fullmatch(r"\[bksp\]", button):  # [bksp]
                    func = lambda n: n // 10
                    buttons.append(func)

    results_up_to_three_buttons = reachable_up_to_three_buttons(buttons)
    results_up_to_four_digits = reachable_up_to_four_digits(buttons)

    print(f"Part 1 solution: {sum(results_up_to_three_buttons)}")
    print(f"Part 2 solution: {sum(results_up_to_four_digits)}")


if __name__ == "__main__":
    main()
