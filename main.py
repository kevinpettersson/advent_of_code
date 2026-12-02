import sys
import importlib

def main():

    day = int(sys.argv[1])
    directory = f"day{day:02d}"

    with open(f"{directory}/input.txt") as f:
        data = f.read().splitlines()

    solution = importlib.import_module(f"{directory}.solution")

    print("Day 01:")
    print("Part 1:", solution.part1(data))
    print("Part 2:", solution.part2(data), "\n")
