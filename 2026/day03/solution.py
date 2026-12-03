import sys
from pathlib import Path


def count_squares(lines, size):
    squares = 0

    for row in range(size):
        for col in range(size):
            if lines[row][col] != "#":
                continue

            for side in range(1, size - max(row, col)):
                bottom = row + side
                right = col + side

                if (
                    lines[row][right]
                    == lines[bottom][col]
                    == lines[bottom][right]
                    == "#"
                ):
                    squares += 1

    return squares


def count_rotated_squares(lines, size):
    squares = 0

    for row in range(size):
        for col in range(size):
            if lines[row][col] != "#":
                continue

            for bottom in range(row, size):
                for right in range(col + 1, size):
                    if lines[bottom][right] != "#":
                        continue

                    width = right - col
                    height = bottom - row

                    r1, c1 = row + width, col - height
                    r2, c2 = bottom + width, right - height

                    if not all(0 <= i < size for i in (r1, c1, r2, c2)):
                        continue

                    if lines[r1][c1] == lines[r2][c2] == "#":
                        squares += 1

    return squares


def main():
    file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    file_path = Path(__file__).parent / file_name
    lines = [
        "".join(char for char in line) for line in file_path.read_text().splitlines()
    ]
    size = len(lines)

    if file_name == "input.txt" or file_name[-6] == "e":
        print(count_squares(lines, size))
    if file_name == "input.txt" or file_name[-6] == "1":
        print(count_rotated_squares(lines, size))


if __name__ == "__main__":
    main()
