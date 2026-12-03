import os

from . import common


PROBLEM_NUMBER="3"
MAX_L = 0


def find_squares_in_row(lines: list[str], top: int, dimension: int) -> int:
    
    bottom_row_index = top + dimension
    if bottom_row_index >= MAX_L:
        return 0

    count = 0

    l = 0
    r = dimension

    top_row = lines[top]
    bottom_row = lines[bottom_row_index]
    while r < MAX_L:
        tl = top_row[l]
        tr = top_row[r]
        bl = bottom_row[l]
        br = bottom_row[r]
        if all([c == '#' for c in [tl,tr,bl,br]]):
            count += 1
        l += 1
        r += 1

    return count


def find_squares(lines: list[str]) -> int:

    squares_count = 0
    for dimension in reversed(range(1, MAX_L)):
        working_top = 0
        working_bottom = working_top + dimension
        while working_bottom < MAX_L:
            squares_count += find_squares_in_row(lines, working_top, dimension)
            working_top += 1
            working_bottom = working_top + dimension

    return squares_count


def main():
    input_file = os.path.join(
        common.INPUT_DIRECTORY,
        common.INPUT_FILENAME_FSTRING.format(PROBLEM_NUMBER),
    )

    with open(input_file, 'r') as fh:
        input_lines = fh.readlines()

    global MAX_L
    MAX_L = len(input_lines)

    result = find_squares(input_lines)

    print(f"Day 3 Part 1: {result}")
    
