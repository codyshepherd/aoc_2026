import os

from . import common


PROBLEM_NUMBER="2"
SEQUENCE = "roygbv"
LEN_SEQUENCE = len(SEQUENCE)


def sort_program(program: str) -> str:
    sorted_program = []
    best_distance_sequence = "rvbgyo"
    for item in best_distance_sequence:
        sorted_program.append([s for s in program if s==item])

    flattened = [item for sublist in sorted_program for item in sublist]

    sorted_program = ''.join(flattened)

    return sorted_program


def create_max_distance(program: str) -> int:
    sorted_program = sort_program(program)

    return find_distance_traveled(sorted_program)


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


def main(max: bool):
    input_file = os.path.join(
        common.INPUT_DIRECTORY,
        common.INPUT_FILENAME_FSTRING.format(PROBLEM_NUMBER),
    )

    with open(input_file, 'r') as fh:
        input_string = fh.read().strip()

    if max:
        solution = create_max_distance(input_string)
    else:
        solution = find_distance_traveled(input_string)

    print(solution)
