import functools
import operator
import os

from . import common

PROBLEM_NUMBER="1"


def find_three_most_or_least_common(id_numbers: list[int], reverse: bool) -> int:
    max_val = max(id_numbers)
    memo = [0] * (max_val + 1)
    for number in id_numbers:
        memo[number] += 1

    sorted_tuples = sorted(zip(memo, range(len(memo))), key=lambda x: x[0], reverse=reverse)

    ids = [ind for ind in [tup[1] for tup in [pair for pair in sorted_tuples if pair[0] > 0][:3]]]

    return functools.reduce(operator.mul, ids)


def main(reverse: bool):
    input_file = os.path.join(
        common.INPUT_DIRECTORY,
        common.INPUT_FILENAME_FSTRING.format(PROBLEM_NUMBER),
    )

    with open(input_file, 'r') as fh:
        input_strings = fh.readlines()

    input_numbers = [int(n) for n in input_strings]

    solution = find_three_most_or_least_common(input_numbers, reverse)

    print(solution)
