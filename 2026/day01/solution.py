import math
import sys
from collections import Counter
from pathlib import Path


def solve(input_file):
    with open(input_file, "r") as f:
        lst = [int(i.strip()) for i in f]
    mc = math.prod([i for i, j in Counter(lst).most_common(3)])
    lc = math.prod([i for i, j in Counter(lst).most_common()[-3:]])
    return mc, lc

def main():
    file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    file_path = (Path(__file__).parent / file_name)
    solution = solve(file_path)
    [print(x) for x in solution]

if __name__ == "__main__":
    main()
