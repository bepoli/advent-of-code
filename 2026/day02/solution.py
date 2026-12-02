import sys
from pathlib import Path

PATTERN = "roygbv"


def travel(pattern: str, target: str):
    if target == pattern[0]:
        return len(pattern), pattern
    target_position = pattern.index(target)
    new_pattern = pattern[target_position:] + pattern[:target_position]
    return target_position, new_pattern


def solve_first(program: str, initial_pattern: str = PATTERN):
    pattern = initial_pattern
    distance = 0
    for pos in program:
        step_distance, pattern = travel(pattern, pos)
        distance += step_distance
    return distance


def find_farthest(pattern: str, program: str):
    position = pattern[0]
    idx = pattern.index(position)
    farthest = position
    while farthest not in program:
        farthest = pattern[idx - 1]
        idx = pattern.index(farthest)
    return farthest


def solve_second(program: str, initial_pattern: str = PATTERN):
    pattern = initial_pattern
    distance = 0
    program = list(program)
    while program:
        farthest = find_farthest(pattern, program)
        step_distance, pattern = travel(pattern, farthest)
        distance += step_distance
        program.remove(farthest)
    return distance


def main():
    file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    file_path = Path(__file__).parent / file_name
    with open(file_path) as f:
        programs = [x.strip() for x in f]
    for program in programs:
        if file_name == "input.txt" or "_1" in file_name:
            solution = solve_first(program)
            print(solution)
        if file_name == "input.txt" or "_2" in file_name:
            solution2 = solve_second(program)
            print(solution2)


if __name__ == "__main__":
    main()
