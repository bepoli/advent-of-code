import sys
from pathlib import Path


def make_instructions(barcode: str):
    for length in range(1, len(barcode) + 1):
        instructions = ["?"] * length
        for i, color in enumerate(barcode):
            position = i % length
            if color != "?":
                if instructions[position] not in ("?", color):
                    break
                instructions[position] = color
        else:
            instr = "".join(color if color != "?" else "b" for color in instructions)
            # print(barcode, instr)
            return instr


def count_instructions(instructions: list):
    return sum(len(x) for x in instructions)


def main():
    file_name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    file_path = Path(__file__).parent / file_name

    barcodes = file_path.read_text().splitlines()

    if file_name[:-4] in ("input", "example"):
        instructions = [make_instructions(x) for x in barcodes]
        print(count_instructions(instructions))

    if file_name[:-4] in ("input", "example2"):
        print(len(make_instructions("".join(barcodes))))


if __name__ == "__main__":
    main()
