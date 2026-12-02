import os

from . import common


PROBLEM_NUMBER="2"
SEQUENCE = "roygbv"
LEN_SEQUENCE = len(SEQUENCE)


def distance_to_stop(current: str, stop: str) -> int:
    if current == stop:
        return LEN_SEQUENCE

    ind_current = SEQUENCE.index(current)
    ind_next = SEQUENCE.index(stop)

    if ind_next > ind_current:
        return ind_next - ind_current
    else:
        return len(SEQUENCE[ind_current:]) + ind_next

def find_distance_traveled(program: str) -> int:
    distance = 0
    last = 'r'
    for stop in program:
        distance += distance_to_stop(last, stop)
        last = stop

    return distance


def main():
    input_file = os.path.join(
        common.INPUT_DIRECTORY,
        common.INPUT_FILENAME_FSTRING.format(PROBLEM_NUMBER),
    )

    with open(input_file, 'r') as fh:
        input_string = fh.read().strip()

    solution = find_distance_traveled(input_string)

    print(solution)
