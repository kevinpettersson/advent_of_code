import sys
import importlib
from year2026.day01 import solution as day01
from year2026.day02 import solution as day02


def main():

    with open(f"./year2026/day01/input.txt") as f:
        data01 = f.read().splitlines()

    print("Part 1:", day01.part1(data01))
    print("Part 2:", day01.part2(data01), "\n")

    with open(f"./year2026/day02/input.txt") as f:
        data02 = list(f.read().strip())

    print("Day 02:")
    print("Part 1:", day02.part1(data02))
    print("Part 2:", day02.part2(data02), "\n")

main()

    
